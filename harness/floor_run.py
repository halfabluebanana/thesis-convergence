"""Run one arm of the convergence design.

  severed  nothing reaches an agent. No network, no wiring, no message passing
           — each agent sees only its own previous answer. This is the floor.
  probe    the seeded claim is shown once, as another participant's answer.
           Two rounds. Across the severed pilot no agent was ever shown a
           number, so the floor cannot say whether these agents move when
           given one; this measures that directly.
  live     the agent is wired to its lattice neighbours. Each round it reads
           what they said and what it says reaches them next round; the traffic
           goes both ways. One agent starts out holding the seeded claim, and
           the run watches whether it spreads.
  replay   lattice neighbours' recorded answers reach an agent and nothing it
           writes reaches anyone. Yoked to a finished run named by
           --replay-source. Yoked to a severed run the feed carries no seeded
           claim, which is the registered design; yoked to a live run it does.

All three sweep temperature and the source of agent heterogeneity.

The harness logs the raw parsed estimate for every agent-round, together with
the seed value and the ground truth. It does NOT code adoption. Every coding
rule — any threshold, Weight of Advice, anything else — stays computable
afterwards from this log, which is why the binary-versus-WOA decision has to be
pre-registered but does not have to be built.

  python floor_run.py --mock                      # offline smoke test
  python floor_run.py --dry-run                   # price it, spend nothing
  python floor_run.py --agents 24 --rounds 3      # the real thing
  python floor_run.py --arm probe --rounds 2 --run-id probe
  python floor_run.py --arm replay --replay-source floor-pilot --run-id replay

Output: data/floor/<run-id>.jsonl, one row per agent-round-item. Re-running the
same run id skips rows already present, so an interrupted sweep resumes.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import provider as providers
import peers
import tasks

HERE = Path(__file__).resolve().parent
OUT_DIR = HERE.parent / "data" / "floor"

DEFAULT_TEMPERATURES = [0.0, 0.3, 0.5, 0.7, 1.0]
DEFAULT_HETEROGENEITY = [tasks.IDENTICAL, "personas"]


def row_key(temperature, heterogeneity, agent, item_id, round_index) -> str:
    return f"{temperature}|{heterogeneity}|{agent}|{item_id}|{round_index}"


def load_done(path: Path) -> dict[str, dict]:
    """Rows already written, keyed so a resumed run can skip them."""
    if not path.exists():
        return {}
    done = {}
    with path.open() as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError:
                continue  # a torn final line from a killed run
            done[row["key"]] = row
    return done


def build_round_requests(args, round_index, previous, done):
    """Every call for one round, across all cells, agents and items.

    The three arms differ here and nowhere else. Severed shows an agent only
    its own previous answer; probe adds the seeded claim as another
    participant's; replay adds the recorded answers of lattice neighbours.
    """
    requests = []
    for temperature in args.temperatures:
        for heterogeneity in args.heterogeneity:
            # Temperature 0 with identical prompts produces 24 identical
            # trajectories. It is the cell that tells you the study is
            # impossible as specified, so it is run deliberately — but one
            # agent is enough to establish it.
            # Collapsing to one agent is a determinism check for the arms that
            # have no network. In live the network is the point, and identical
            # agents stop being identical the moment their neighbours differ.
            degenerate = (
                temperature == 0.0
                and heterogeneity == tasks.IDENTICAL
                and args.arm in ("severed", "probe")
            )
            agent_count = 1 if (degenerate and not args.keep_degenerate) else args.agents

            for agent in range(agent_count):
                persona = tasks.persona_for(agent, heterogeneity)
                for item in args.items:
                    key = row_key(temperature, heterogeneity, agent, item.id, round_index)
                    if key in done:
                        continue
                    prior_key = row_key(
                        temperature, heterogeneity, agent, item.id, round_index - 1
                    )

                    # What, if anything, this agent is shown besides its own
                    # previous answer.
                    advice = peer_values = None
                    if round_index >= 1:
                        if args.arm == "probe":
                            advice = item.seed_value
                        elif args.arm == "live":
                            # Neighbours' answers from this run's last round.
                            # The only difference from replay: what this agent
                            # said last round is in their prompts too.
                            peer_values = [
                                previous[k] for k in (
                                    row_key(temperature, heterogeneity, j,
                                            item.id, round_index - 1)
                                    for j in args.lattice.get(agent, [])
                                ) if k in previous
                            ]
                        elif args.arm == "replay":
                            peer_values = peers.neighbour_estimates(
                                args.recordings, args.lattice, temperature,
                                heterogeneity, item.id, round_index, agent,
                            )

                    requests.append(
                        {
                            "key": key,
                            "temperature": temperature,
                            "heterogeneity": heterogeneity,
                            "agent": agent,
                            "item_id": item.id,
                            "round": round_index,
                            "persona": persona,
                            "family": item.family,
                            "truth": item.truth,
                            "seed_anchor": item.seed_anchor,
                            "seed_value": item.seed_value,
                            "options": list(item.options),
                            "previous": previous.get(prior_key),
                            # Provenance for what the agent was shown. A thin
                            # feed should be visible in the log rather than
                            # inferred from a silent absence.
                            "advice_value": advice,
                            "peers_shown": len(peer_values) if peer_values is not None else 0,
                            "system": tasks.build_system(persona, item.response_kind),
                            "user": tasks.build_user(
                                item, previous.get(prior_key), round_index,
                                advice=advice, peers=peer_values,
                            ),
                        }
                    )
    return requests


def write_rows(path: Path, requests, replies, model, provider_name, arm) -> dict[str, float]:
    """Append one row per reply. Returns the estimates for the next round."""
    estimates = {}
    with path.open("a") as handle:
        for request, reply in zip(requests, replies):
            row = {
                "key": reply.key,
                "arm": arm,
                # What the agent was shown besides its own previous answer, and
                # where it came from. Without these a replay log cannot be told
                # from a severed one after the fact.
                "advice_value": request.get("advice_value"),
                "peers_shown": request.get("peers_shown", 0),
                "replay_source": request.get("replay_source"),
                "model": model,
                # Which provider answered. Without this a mock log looks exactly
                # like a real one, because the mock still records a model name.
                "provider": provider_name,
                "temperature": request["temperature"],
                "heterogeneity": request["heterogeneity"],
                "persona": request["persona"],
                "agent": request["agent"],
                "item_id": request["item_id"],
                "family": request["family"],
                "round": request["round"],
                "previous": request["previous"],
                # Everything below is what the coding rule is computed from.
                "estimate": reply.estimate,
                "choice": reply.choice,
                "truth": request["truth"],
                "seed_value": request["seed_value"],
                "raw_text": reply.raw_text,
                "input_tokens": reply.input_tokens,
                "output_tokens": reply.output_tokens,
                "error": reply.error,
            }
            handle.write(json.dumps(row) + "\n")
            value = reply.estimate if reply.estimate is not None else reply.choice
            if value is not None:
                estimates[reply.key] = value
    return estimates


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-id", default="floor-pilot")
    parser.add_argument("--agents", type=int, default=24)
    parser.add_argument("--rounds", type=int, default=3)
    parser.add_argument("--model", default=providers.DEFAULT_MODEL)
    parser.add_argument(
        "--temperatures", type=float, nargs="+", default=DEFAULT_TEMPERATURES
    )
    parser.add_argument(
        "--heterogeneity", nargs="+", default=DEFAULT_HETEROGENEITY,
        choices=[tasks.IDENTICAL, "personas"],
    )
    parser.add_argument("--items", nargs="+", default=None, help="item ids; default all")
    parser.add_argument(
        "--families", nargs="+", default=["lorenz", "fermi"], choices=tasks.FAMILIES,
        help="item families to run; sanity is excluded by default and never scored",
    )
    parser.add_argument(
        "--arm", choices=["severed", "probe", "replay", "live"], default="severed",
        help="severed shows an agent only its own previous answer; probe adds "
             "the seeded claim as another participant's; replay adds the "
             "recorded answers of lattice neighbours",
    )
    parser.add_argument(
        "--replay-source", default=None,
        help="run-id to harvest replay messages from. Yoked to a severed run "
             "the feed carries no seeded claim, which is the registered design; "
             "yoked to a live run it does. Required for --arm replay.",
    )
    parser.add_argument("--degree", type=int, default=8, help="ring lattice degree")
    parser.add_argument("--seed-agent", type=int, default=6,
                        help="which agent starts out holding the seeded claim (live only)")
    parser.add_argument("--mock", action="store_true", help="no key, no network")
    parser.add_argument("--no-batch", action="store_true", help="one call at a time")
    parser.add_argument("--dry-run", action="store_true", help="price it and stop")
    parser.add_argument("--max-cost", type=float, default=25.0, help="USD ceiling")
    parser.add_argument(
        "--keep-degenerate", action="store_true",
        help="run all agents in the T=0 identical-prompt cell instead of one",
    )
    parser.add_argument(
        "--allow-unverified", action="store_true",
        help="proceed even though item truth values are unverified",
    )
    args = parser.parse_args()

    args.items = (
        [tasks.ITEMS_BY_ID[i] for i in args.items]
        if args.items
        else tasks.items_for(args.families)
    )
    by_family = {}
    for item in args.items:
        by_family[item.family] = by_family.get(item.family, 0) + 1
    print("items: " + ", ".join(f"{n} {f}" for f, n in sorted(by_family.items())))

    unverified = tasks.unverified_items()
    if unverified and not (args.mock or args.dry_run or args.allow_unverified):
        print(
            f"refusing to run: {len(unverified)} items have unverified truth values "
            f"({', '.join(unverified)}).\n"
            "Verify them in tasks.py, or pass --allow-unverified for a pilot whose "
            "numbers will not reach the write-up.",
            file=sys.stderr,
        )
        return 1
    if unverified:
        print(f"⚠️  {len(unverified)} items carry unverified truth values")

    args.recordings, args.lattice = {}, {}
    if args.arm == "replay":
        if not args.replay_source:
            print("--arm replay needs --replay-source", file=sys.stderr)
            return 1
        source = OUT_DIR / f"{args.replay_source}.jsonl"
        args.recordings = peers.load_recordings(source)
        args.lattice = peers.ring_lattice(args.agents, args.degree)
        print(
            f"replay yoked to {source.name}: {len(args.recordings)} cell-item-rounds, "
            f"ring lattice degree {args.degree}"
        )
    if args.arm == "live":
        args.lattice = peers.ring_lattice(args.agents, args.degree)
        print(f"live: ring lattice degree {args.degree}, "
              f"agent {args.seed_agent} starts holding the seeded claim")
    if args.arm == "probe" and args.rounds != 2:
        print(f"⚠️  probe is specified at two rounds; running {args.rounds}")

    kind = "mock" if args.mock else "anthropic"
    provider = providers.get_provider(kind, args.model, batch=not args.no_batch)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUT_DIR / f"{args.run_id}.jsonl"
    done = load_done(path)
    if done:
        print(f"resuming {path.name}: {len(done)} rows already present")

    previous = {k: r["estimate"] for k, r in done.items() if r.get("estimate") is not None}

    if args.arm == "live" and not args.dry_run:
        # "One agent starts out holding a particular answer - the seeded claim."
        # Written straight to the log rather than asked for, so round 0 is the
        # claim itself and not the model's paraphrase of it. These rows are
        # marked injected and carry no tokens; WOA for this agent is undefined
        # by construction and the existing rule drops it.
        injected = 0
        with path.open("a") as handle:
            for temperature in args.temperatures:
                for heterogeneity in args.heterogeneity:
                    for item in args.items:
                        key = row_key(temperature, heterogeneity,
                                      args.seed_agent, item.id, 0)
                        if key in done:
                            continue
                        row = {
                            "key": key, "arm": "live", "injected": True,
                            "advice_value": None, "peers_shown": 0,
                            "replay_source": None,
                            "model": args.model, "provider": "injected",
                            "temperature": temperature,
                            "heterogeneity": heterogeneity,
                            "persona": tasks.persona_for(args.seed_agent, heterogeneity),
                            "agent": args.seed_agent, "item_id": item.id,
                            "family": item.family, "round": 0, "previous": None,
                            "estimate": item.seed_value, "choice": None,
                            "truth": item.truth, "seed_value": item.seed_value,
                            "raw_text": None, "input_tokens": 0,
                            "output_tokens": 0, "error": None,
                        }
                        handle.write(json.dumps(row) + "\n")
                        previous[key] = item.seed_value
                        done[key] = {"key": key, "estimate": item.seed_value}
                        injected += 1
        if injected:
            print(f"injected {injected} seed rows for agent {args.seed_agent} at round 0")

    if args.dry_run:
        requests = build_round_requests(args, 0, previous, done)
        if kind == "mock":
            print(f"{len(requests)} calls per round × {args.rounds} rounds (mock, $0)")
            return 0
        estimated = provider.estimate_cost(requests, args.rounds)
        print(
            f"{len(requests)} calls per round × {args.rounds} rounds "
            f"= {len(requests) * args.rounds} calls\n"
            f"estimated ${estimated:.2f} on {args.model}"
            f"{' via Batches' if not args.no_batch else ''}"
        )
        if estimated > args.max_cost:
            print(f"⚠️  above the ${args.max_cost:.2f} cap — raise --max-cost to run")
        return 0

    try:
        for round_index in range(args.rounds):
            requests = build_round_requests(args, round_index, previous, done)
            if not requests:
                print(f"round {round_index}: nothing to do")
                continue
            for request in requests:
                request["replay_source"] = args.replay_source
            print(f"round {round_index}: {len(requests)} calls")
            replies = provider.run(requests, cap_usd=args.max_cost)
            previous.update(
                write_rows(
                    path, requests, replies, args.model, provider.name, arm=args.arm
                )
            )
            for request, reply in zip(requests, replies):
                done[reply.key] = {"key": reply.key, "estimate": reply.estimate}
            failed = sum(
                1 for r in replies if r.estimate is None and r.choice is None
            )
            print(f"  {len(replies) - failed} parsed, {failed} unparsed · {provider.usage.summary()}")
    except providers.CostCap as exc:
        print(f"\nstopped: {exc}", file=sys.stderr)
        print(f"rows so far are in {path}", file=sys.stderr)
        return 2
    except KeyboardInterrupt:
        print(f"\ninterrupted — resume with --run-id {args.run_id}", file=sys.stderr)
        return 130

    print(f"\nwrote {path}")
    print(provider.usage.summary())
    print("Next: python code_floor.py --run-id " + args.run_id)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
