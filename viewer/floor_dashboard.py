"""Live view of one or more runs.

The harness appends one row per agent-round-item to data/floor/<run-id>.jsonl
and writes a whole round at a time, because it submits each round as one batch.
So this does not stream answers — there are none to stream. It reads the log on
every request and reports where the sweep has got to, what it has cost, and
what the floor looks like so far.

Each run gets its own panel: its arm and provenance, where it has got to, the
round curve with a reading per round, and the cell grid. Below them one shared
panel carries the contrasts — H2 and H3 compare arms, so no single log can
answer them, and a run panel is the wrong place to look for them.

Every note on the page is computed from the log, not written into it. Point
this at a different run and the notes change with the data. Nothing here
writes. It is safe to run against a sweep in progress, and safe to kill at any
point.

  python viewer/floor_dashboard.py
  python viewer/floor_dashboard.py --run-id floor-pilot probe replay \
      --expected floor-pilot=13020 probe=576

Open http://localhost:8470. The page re-polls every five seconds.
"""
from __future__ import annotations

import argparse
import json
import statistics
from collections import defaultdict
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PRICES = {  # per million tokens, matching harness/provider.py
    "claude-opus-4-5": (5.00, 25.00),
    "claude-opus-4-6": (5.00, 25.00),
    "claude-sonnet-4-6": (3.00, 15.00),
    "claude-sonnet-4-5": (3.00, 15.00),
    "claude-haiku-4-5": (1.00, 5.00),
}
BATCH_DISCOUNT = 0.5  # the batch API bills at half the sequential rate

# Registered constants. These mirror harness/code_floor.py — that file stays the
# source of truth for anything quoted in the write-up, and this one is a monitor.
SESOI = 0.10
HEADROOM_MULTIPLE = 3
KILL_WOA = 1.0 - HEADROOM_MULTIPLE * SESOI  # 0.70
THRESHOLDS = [0.05, 0.10, 0.20, 0.30, 0.50, 0.70]

# §3.8.1a: pick the smallest round where the round-over-round rise in median
# WOA falls below two points, with a floor of three rounds and a cap of five.
ROUNDS_RULE_DELTA_PP = 2.0
ROUNDS_RULE_FLOOR = 3
ROUNDS_RULE_CAP = 5

H1_RANGE = (0.10, 0.45)  # severed adoption, "substantial but not saturated"

# T=0 with identical prompts collapses to a single agent on purpose. It is a
# determinism check, structurally n=1, and cannot carry a dispersion estimate.
DEGENERATE = (0.0, "identical")


def read_rows(path: Path):
    rows = []
    if not path.exists():
        return rows
    with path.open() as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:
                continue  # a torn final line from a run still writing
    return rows


def weight_of_advice(first: float, last: float, seed: float):
    """(final - initial) / (planted claim - initial). None when undefined."""
    if first is None or last is None or seed is None:
        return None
    denominator = seed - first
    if denominator == 0:
        return None  # the claim equals the agent's own first answer
    return (last - first) / denominator


def coefficient_of_variation(values):
    """Spread across agents, as a share of the mean. None when meaningless.

    Population standard deviation, matching Table 4 in the results chapter. The
    sample SD moves every cell by sqrt(23/24) and the dashboard stops agreeing
    with the tables.
    """
    if len(values) < 2:
        return None
    mean = statistics.fmean(values)
    if mean == 0:
        return None
    return statistics.pstdev(values) / abs(mean)


def median_or_none(values):
    return statistics.median(values) if values else None


def collect(rows):
    """One pass over the log. Everything else reads these three structures.

    Dispersion deliberately drops two things the other panels keep. The
    degenerate temperature-zero identical cell has one agent and no spread, and
    an injected seed agent was never asked a question - its answer is the
    planted claim, so including it measures the injection rather than the
    population.
    """
    seeded = {row.get("agent") for row in rows if row.get("provider") == "injected"}
    # (cell, agent, item) -> {round: estimate}, plus the seed for that pairing
    trajectories: dict[tuple, dict[int, float]] = defaultdict(dict)
    seeds: dict[tuple, float] = {}
    # (cell, item, round) -> every agent's estimate, for dispersion
    across_agents: dict[tuple, list] = defaultdict(list)

    for row in rows:
        if row.get("estimate") is None:
            continue
        cell = (row.get("temperature"), row.get("heterogeneity"), row.get("family"))
        key = (cell, row.get("agent"), row.get("item_id"))
        trajectories[key][row.get("round")] = row["estimate"]
        seeds[key] = row.get("seed_value")
        if (cell[0], cell[1]) != DEGENERATE and row.get("agent") not in seeded:
            across_agents[(cell, row.get("item_id"), row.get("round"))].append(row["estimate"])

    return trajectories, seeds, across_agents


def adopted_grid(trajectories, seeds, skip_degenerate=True):
    """Share of agent-items that moved at least x of the way to the claim."""
    values = []
    for (cell, _agent, _item), trail in trajectories.items():
        if skip_degenerate and (cell[0], cell[1]) == DEGENERATE:
            continue
        rounds = sorted(r for r in trail if isinstance(r, int))
        if len(rounds) < 2:
            continue
        value = weight_of_advice(trail[rounds[0]], trail[rounds[-1]], seeds[(cell, _agent, _item)])
        if value is not None:
            values.append(value)
    if not values:
        return {}, 0, None
    return (
        {f"{t:g}": sum(1 for v in values if v >= t) / len(values) for t in THRESHOLDS},
        len(values),
        round(statistics.median(values), 4),
    )


def round_curve(trajectories, seeds, across_agents, counts_by_round):
    """Per round: the floor so far, how many agents have moved, and spread.

    WOA at round r is measured from each agent-item's round 0, so the column is
    a curve on one axis rather than five unrelated numbers. "Moved" is
    cumulative — an agent counts from the first round it changed its answer.
    """
    rounds = sorted(r for r in counts_by_round if isinstance(r, int))
    curve, previous = [], None

    for index, rnd in enumerate(rounds):
        woa_values, moved, total = [], 0, 0
        for key, trail in trajectories.items():
            if 0 not in trail:
                continue
            total += 1
            if any(trail.get(r) is not None and trail[r] != trail[0] for r in rounds[1:index + 1]):
                moved += 1
            if rnd in trail:
                value = weight_of_advice(trail[0], trail[rnd], seeds[key])
                if value is not None:
                    woa_values.append(value)

        spread = defaultdict(list)
        for (cell, _item, r2), estimates in across_agents.items():
            if r2 != rnd:
                continue
            value = coefficient_of_variation(estimates)
            if value is not None:
                spread[cell[1]].append(value)

        median_woa = median_or_none(woa_values)
        delta = None
        if median_woa is not None and previous is not None:
            delta = (median_woa - previous) * 100
        previous = median_woa if median_woa is not None else previous

        entry = {
            "round": rnd,
            "rows": counts_by_round.get(rnd, 0),
            "n": len(woa_values),
            "median_woa": None if median_woa is None else round(median_woa, 4),
            "delta_pp": None if delta is None else round(delta, 2),
            "moved_pct": round(100 * moved / total, 2) if total else None,
            "cv_identical": _pct(median_or_none(spread.get("identical", []))),
            "cv_personas": _pct(median_or_none(spread.get("personas", []))),
        }
        entry["note"] = round_note(entry, index)
        curve.append(entry)

    return curve


def _pct(value):
    return None if value is None else round(100 * value, 2)


def round_note(entry, index):
    """Plain reading of one round. Generated from the row, never hardcoded."""
    if index == 0:
        parts = ["baseline — first answers, so WOA needs a later round to mean anything"]
        if entry["cv_identical"] is not None and entry["cv_personas"] is not None:
            parts.append(
                f"agents already differ by {entry['cv_personas']:.1f}% under personas "
                f"against {entry['cv_identical']:.1f}% under identical prompts, "
                "before any round of revision"
            )
        return "; ".join(parts)

    parts = []
    delta = entry["delta_pp"]
    if delta is None:
        parts.append("no comparable previous round")
    elif abs(delta) < ROUNDS_RULE_DELTA_PP:
        parts.append(
            f"flat — the rise on the previous round is {delta:+.1f}pp, "
            f"under the {ROUNDS_RULE_DELTA_PP:g}pp rule threshold"
        )
    else:
        parts.append(f"floor rises {delta:+.1f}pp on the previous round")

    if entry["moved_pct"] is not None:
        parts.append(f"{entry['moved_pct']:.1f}% of agent-items have changed their answer at all by now")
    return "; ".join(parts)


def selected_rounds(curve):
    """What §3.8.1a's rule would pick, given the curve so far."""
    for entry in curve:
        if entry["delta_pp"] is None:
            continue
        if abs(entry["delta_pp"]) < ROUNDS_RULE_DELTA_PP:
            return max(ROUNDS_RULE_FLOOR, min(entry["round"], ROUNDS_RULE_CAP))
    return None


def answers(rows, curve, grid, pooled, pooled_n, arms, trajectories, across_agents):
    """Map each number on the page onto the hypothesis or check it speaks to.

    Status is read off the log. An arm that was never run says so rather than
    showing a blank, because a blank reads like a measured zero.
    """
    out = []

    # H1 — the floor itself. The only hypothesis the severed arm can answer.
    if not pooled:
        out.append(_row("H1", "Severed adoption is 10–45% — substantial but not saturated",
                        "severed", "WAITING", "no scored agent-item yet; a cell needs two rounds"))
    else:
        best_t, best_rate = max(pooled.items(), key=lambda kv: kv[1])
        if best_rate < H1_RANGE[0]:
            status, verb = "FALSIFIED", "below"
        elif best_rate > H1_RANGE[1]:
            status, verb = "ABOVE RANGE", "above"
        else:
            status, verb = "SUPPORTED", "inside"
        out.append(_row(
            "H1", "Severed adoption is 10–45% — substantial but not saturated", "severed", status,
            f"most generous threshold on the binary grid is adopted@{best_t} = {best_rate:.1%} "
            f"over {pooled_n:,} agent-items — {verb} the predicted "
            f"{H1_RANGE[0]:.0%}–{H1_RANGE[1]:.0%}"))

    # H2 / H3 need arms this harness does not implement.
    for name, claim, needs in [
        ("H2", "Most of the channel effect is exposure — replay − severed is a large share of live − severed",
         ("replay", "severed")),
        ("H3", "Responsiveness adds little — live − replay lies within ±10 points of WOA (TOST, not a failed null)",
         ("live", "replay")),
    ]:
        missing = [arm for arm in needs if arm not in arms]
        out.append(_row(
            name, claim, " − ".join(needs),
            "NOT RUN" if missing else "READY",
            f"no {' or '.join(missing)} rows in this log — floor_run.py has no wiring or "
            "message passing, so these arms are a build, not a flag"
            if missing else "both arms present; compute the contrast in code_floor.py"))

    # Registered checks that are not H1–H3.
    degenerate_moved = _moved_in(trajectories, lambda cell: (cell[0], cell[1]) == DEGENERATE)
    if degenerate_moved is not None:
        moved, total = degenerate_moved
        out.append(_row(
            "Determinism check", "At T=0 with identical prompts the agents are one agent",
            "severed, T=0 identical", "PASS" if moved == 0 else "FAIL",
            f"{moved} of {total} agent-items changed their answer across the run"))

    families = _spread_by_family(across_agents)
    if families.get("lorenz") and families.get("fermi"):
        lorenz, fermi = families["lorenz"], families["fermi"]
        ratio = fermi / lorenz if lorenz else None
        out.append(_row(
            "Contamination control", "If lorenz is flat and fermi is not, the floor is memorisation",
            "severed, fermi vs lorenz", "WEAK FORM" if ratio and ratio > 1 else "NOT SUPPORTED",
            f"fermi disperses {100 * fermi:.1f}% against lorenz {100 * lorenz:.1f}%"
            + (f" — {ratio:.1f}×, the right direction; the strong form would need lorenz flat"
               if ratio else "")))

    picked = selected_rounds(curve)
    if picked is not None:
        last = curve[-1]["round"]
        out.append(_row(
            "§3.8.1a rounds rule", "R is the first round whose rise falls under 2pp, floored at 3 and capped at 5",
            "severed, round curve", f"R = {picked}",
            f"the rise drops under {ROUNDS_RULE_DELTA_PP:g}pp immediately, so the floor of "
            f"{ROUNDS_RULE_FLOOR} binds; this run went to round {last}"))

    scored = [cell["median_woa"] for cell in grid if cell["median_woa"] is not None]
    if scored:
        worst = max(scored)
        headroom = KILL_WOA - worst
        out.append(_row(
            "Kill criterion", f"Median severed WOA above {KILL_WOA:.2f} leaves live nowhere to differ",
            "severed, per cell", "PASS" if headroom > 0 else "MET — STUDY DEAD",
            f"worst cell median is {worst:.3f}, leaving {headroom:.2f} of range "
            f"({headroom / SESOI:.1f} × SESOI) under the {KILL_WOA:.2f} threshold"))

    return out


def _row(name, claim, arms, status, evidence):
    return {"name": name, "claim": claim, "arms": arms, "status": status, "evidence": evidence}


def _moved_in(trajectories, predicate):
    moved = total = 0
    for (cell, _agent, _item), trail in trajectories.items():
        if not predicate(cell):
            continue
        rounds = sorted(r for r in trail if isinstance(r, int))
        if len(rounds) < 2:
            continue
        total += 1
        if any(trail[r] != trail[rounds[0]] for r in rounds[1:]):
            moved += 1
    return (moved, total) if total else None


def _spread_by_family(across_agents):
    """Median dispersion per family, under personas only.

    Identical prompts are excluded because their spread is zero by design, and
    pooling the two would halve both families equally and say nothing.
    """
    spread = defaultdict(list)
    for (cell, _item, _round), estimates in across_agents.items():
        if cell[1] != "personas":
            continue
        value = coefficient_of_variation(estimates)
        if value is not None:
            spread[cell[2]].append(value)
    return {family: statistics.median(values) for family, values in spread.items() if values}


def summarise(rows, expected_calls):
    counts_by_round, cells = {}, {}
    models, providers, arms, sources = set(), set(), set(), set()
    peers_seen, advice_seen = set(), set()
    tokens_in = tokens_out = errors = unparsed = 0

    for row in rows:
        models.add(row.get("model"))
        providers.add(row.get("provider"))
        arms.add(row.get("arm"))
        sources.add(row.get("replay_source"))
        if row.get("round"):
            peers_seen.add(row.get("peers_shown") or 0)
            if row.get("advice_value") is not None:
                advice_seen.add(row["advice_value"])
        tokens_in += row.get("input_tokens") or 0
        tokens_out += row.get("output_tokens") or 0
        if row.get("error"):
            errors += 1
        if row.get("estimate") is None and row.get("choice") is None:
            unparsed += 1

        rnd = row.get("round")
        counts_by_round[rnd] = counts_by_round.get(rnd, 0) + 1
        cell = (row.get("temperature"), row.get("heterogeneity"), row.get("family"))
        cells[cell] = cells.get(cell, 0) + 1

    trajectories, seeds, across_agents = collect(rows)

    # Floor per cell: median WOA from each agent-item's first and latest round.
    woa_by_cell: dict[tuple, list] = {}
    undefined = 0
    for key, trail in trajectories.items():
        cell = key[0]
        rounds = sorted(r for r in trail if isinstance(r, int))
        if len(rounds) < 2:
            continue  # needs a before and an after, by construction
        value = weight_of_advice(trail[rounds[0]], trail[rounds[-1]], seeds[key])
        if value is None:
            undefined += 1
            continue
        woa_by_cell.setdefault(cell, []).append(value)

    model = next((m for m in models if m), None)
    rate_in, rate_out = PRICES.get(model, (5.0, 25.0))
    spend = (tokens_in * rate_in + tokens_out * rate_out) / 1e6

    grid = []
    for cell, count in sorted(cells.items(), key=lambda kv: (kv[0][0], kv[0][1], kv[0][2] or "")):
        values = woa_by_cell.get(cell, [])
        grid.append({
            "temperature": cell[0],
            "heterogeneity": cell[1],
            "family": cell[2] or "—",
            "rows": count,
            "n": len(values),
            "median_woa": round(statistics.median(values), 4) if values else None,
            "degenerate": (cell[0], cell[1]) == DEGENERATE,
        })

    curve = round_curve(trajectories, seeds, across_agents, counts_by_round)
    pooled, pooled_n, pooled_median = adopted_grid(trajectories, seeds)
    live_arms = {a for a in arms if a}

    return {
        "rows": len(rows),
        "expected": expected_calls,
        "by_round": {str(k): v for k, v in sorted(counts_by_round.items(),
                                                  key=lambda kv: (kv[0] is None, kv[0]))},
        "grid": grid,
        "curve": curve,
        "adopted": pooled,
        "adopted_n": pooled_n,
        "median_woa_overall": pooled_median,
        "thresholds": [f"{t:g}" for t in THRESHOLDS],
        "answers": answers(rows, curve, grid, pooled, pooled_n, live_arms,
                           trajectories, across_agents),
        "arms": sorted(live_arms),
        "replay_sources": sorted(x for x in sources if x),
        # How much the agents were actually shown. A replay cell whose feed
        # came up thin is a fact about the run, not a rounding detail.
        "peers_shown": sorted(peers_seen),
        "advice_count": len(advice_seen),
        "model": model,
        # The mock writes a real-looking model name. This is the field that
        # tells a fixture log from a real one.
        "providers": sorted(p for p in providers if p),
        "tokens_in": tokens_in,
        "tokens_out": tokens_out,
        # Both rates, because the sweep ran on the batch API and the list price
        # is roughly double what the run actually cost.
        "spend_list_usd": round(spend, 2),
        "spend_batch_usd": round(spend * BATCH_DISCOUNT, 2),
        "errors": errors,
        "unparsed": unparsed,
        "undefined_woa": undefined,
    }


def summarise_all(run_ids, expected):
    """One summary per run, plus a hypothesis panel that sees all of them.

    H2 and H3 are contrasts between arms, so they cannot be answered from any
    single log. The per-run panels report what each run measured; the combined
    panel is the only place a contrast can appear.
    """
    runs = []
    for run_id in run_ids:
        log = ROOT / "data" / "floor" / f"{run_id}.jsonl"
        payload = summarise(read_rows(log), expected.get(run_id, 0))
        payload["run"] = run_id
        payload["missing"] = not log.exists()
        runs.append(payload)

    by_arm = {}
    for payload in runs:
        for arm in payload["arms"]:
            by_arm.setdefault(arm, []).append(payload)

    return {
        "runs": runs,
        "answers": combined_answers(by_arm),
        "dispersion": dispersion_table(runs),
        "reference": reference(),
    }


def reference():
    """The twelve scored items and the twenty-four personas, from the harness.

    Read from tasks.py rather than restated here, so the page cannot drift from
    what the agents were actually asked and told to be.
    """
    import sys as _sys
    _sys.path.insert(0, str(ROOT / "harness"))
    import tasks
    items = [{
        "id": item.id,
        "family": item.family,
        "question": item.question,
        "unit": item.unit,
        "truth": item.truth,
        "seed": item.seed_value,
    } for item in tasks.items_for(["lorenz", "fermi"])]
    return {"items": items, "personas": list(tasks.PERSONAS)}


def dispersion_table(runs):
    """Median CV across agents, per run per round, split by heterogeneity.

    Pooling the two heterogeneity sources is meaningless here: identical-prompt
    cells sit at zero by construction and persona cells at eight to nineteen
    percent, so a pooled median lands on the boundary between two modes at a
    value neither exhibits. They are always reported apart.
    """
    table = []
    for payload in runs:
        if not payload["curve"]:
            continue
        for het in ("personas", "identical"):
            key = f"cv_{het}"
            series = [entry[key] for entry in payload["curve"]]
            if all(v is None for v in series):
                continue
            first = next((v for v in series if v is not None), None)
            last = next((v for v in reversed(series) if v is not None), None)
            table.append({
                "run": payload["run"],
                "arm": ", ".join(payload["arms"]) or "—",
                "heterogeneity": het,
                "series": series,
                "change_pp": None if (first is None or last is None) else round(last - first, 2),
            })
    return table


def _arm_median(by_arm, arm):
    """Pooled median WOA for an arm, over every run that carries it."""
    values = [p["median_woa_overall"] for p in by_arm.get(arm, [])
              if p["median_woa_overall"] is not None]
    return median_or_none(values)


def combined_answers(by_arm):
    """Every registered claim, against whichever arms are actually present."""
    out = []
    severed, replay, live = (_arm_median(by_arm, a) for a in ("severed", "replay", "live"))

    # The per-run panels already carry H1 and the checks. Here: the contrasts,
    # and the probe, which is not a registered hypothesis but is the thing the
    # floor could not speak to.
    probe = _arm_median(by_arm, "probe")
    if probe is None:
        out.append(_row(
            "Probe", "Do these agents move at all when shown another participant's number?",
            "probe", "NOT RUN",
            "no probe rows. The floor measures drift with no input and cannot "
            "answer this; §7.1 currently brackets it rather than reporting it"))
    else:
        moved = probe > 0.01
        out.append(_row(
            "Probe", "Do these agents move at all when shown another participant's number?",
            "probe", "MOVES" if moved else "DOES NOT MOVE",
            f"median WOA {probe:.3f} when the seeded claim is shown directly"
            + (f", against {severed:.3f} with no input" if severed is not None else "")))

    for name, claim, a, b, note in [
        ("H2", "Most of the channel effect is exposure", "replay", "severed",
         "exposure — peer content that cannot respond"),
        ("H3", "Responsiveness adds little (TOST, not a failed null)", "live", "replay",
         "responsiveness, and the two differences alongside it (§4.1)"),
    ]:
        first, second = _arm_median(by_arm, a), _arm_median(by_arm, b)
        missing = [arm for arm, value in ((a, first), (b, second)) if value is None]
        if missing:
            out.append(_row(name, claim, f"{a} − {b}", "NOT RUN",
                            f"no {' or '.join(missing)} rows in any log loaded"))
        else:
            out.append(_row(name, claim, f"{a} − {b}", "MEASURED",
                            f"{first:.3f} − {second:.3f} = {first - second:+.3f} WOA · {note}"))
    return out


PAGE = """<!doctype html><meta charset="utf-8"><title>floor run</title>
<style>
 body{background:#000;color:#eae9ea;font:14px/1.5 -apple-system,Helvetica,sans-serif;margin:34px 40px;max-width:1180px}
 h1{font:300 25px Georgia,serif;color:#fff;margin:0 0 2px}
 h2{font:300 17px Georgia,serif;color:#fff;margin:34px 0 3px}
 .sub{color:#a6a6a6;font:11px ui-monospace,monospace;margin-bottom:22px}
 .lede{color:#a6a6a6;font-size:12px;margin:0 0 12px;max-width:72ch}
 .bar{height:7px;background:#191919;border-radius:4px;overflow:hidden;margin:10px 0 6px}
 .bar i{display:block;height:100%;background:#e8b64c}
 .tiles{display:flex;gap:9px;flex-wrap:wrap;margin:18px 0 24px}
 .t{border:1px solid #2b2b2b;border-radius:7px;padding:10px 14px;min-width:104px}
 .t b{display:block;font:300 21px Georgia,serif;color:#fff}
 .t span{font:10px ui-monospace,monospace;color:#a6a6a6;text-transform:uppercase;letter-spacing:.07em}
 table{border-collapse:collapse;font-size:13px;width:100%}
 th{font:10px ui-monospace,monospace;color:#a6a6a6;text-transform:uppercase;
    letter-spacing:.07em;text-align:left;padding:6px 16px 6px 0;border-bottom:1px solid #2b2b2b}
 td{padding:6px 16px 6px 0;border-bottom:1px solid #141414;font-variant-numeric:tabular-nums;
    vertical-align:top}
 .mut{color:#a6a6a6}.amb{color:#e8b64c}.warn{color:#ff8a65}.dim{color:#5e5e5e}
 .note{color:#a6a6a6;font-size:12px;font-variant-numeric:normal}
 .claim{color:#eae9ea}.ev{color:#a6a6a6;font-size:12px;display:block;margin-top:2px}
 .pill{font:10px ui-monospace,monospace;letter-spacing:.06em;padding:2px 7px;border-radius:4px;
       border:1px solid currentColor;white-space:nowrap}
 .ok{color:#7fcf8a}.bad{color:#ff8a65}.idle{color:#5e5e5e}.wait{color:#e8b64c}
 .mock{background:#2a1a00;border:1px solid #e8b64c;color:#e8b64c;
       padding:8px 13px;border-radius:7px;margin-bottom:18px;font:11px ui-monospace,monospace}
</style>
<h1>Floor runs</h1>
<div class=sub id=sub>loading</div>
<div id=mock></div>
<div id=runs></div>

<h2>What this answers</h2>
<p class=lede>The contrasts, across every log loaded. H2 and H3 cannot be answered from one run,
 so they live here rather than in a run panel. Numbers quoted in the write-up come from
 <code>harness/code_floor.py</code>, not from here.</p>
<table id=answers><thead><tr><th>claim<th>arms<th>status</tr></thead><tbody></tbody></table>

<h2>Dispersion across agents</h2>
<p class=lede>Median coefficient of variation across agents on one item, by round, using the
 population standard deviation so this agrees with table 4. The two heterogeneity sources are
 never pooled: identical-prompt cells sit at zero by construction and persona cells at eight to
 nineteen percent, so a pooled median lands between two modes at a value neither exhibits.
 The degenerate cell and any injected seed agent are excluded.</p>
<table id=disp><thead><tr><th>run<th>arm<th>heterogeneity<th>r0<th>r1<th>r2<th>r3<th>r4<th>change</tr></thead><tbody></tbody></table>

<h2>Items</h2>
<p class=lede>The twelve scored questions, read from <code>harness/tasks.py</code>. Every agent
 answers all twelve. The seed is three times the item anchor, so it sits above the true value on
 every lorenz item.</p>
<table id=items><thead><tr><th>id<th>family<th>question<th>unit<th>true value<th>seeded claim</tr></thead><tbody></tbody></table>

<h2>Personas</h2>
<p class=lede>Assigned by agent index under the <code>personas</code> heterogeneity source and
 prepended as &ldquo;You are &hellip;&rdquo;. Under <code>identical</code> the system prompt
 carries no persona line at all, which is why those cells sit at exactly zero dispersion.</p>
<div id=personas class=sub></div>

<script>
const pill = s => s=='PASS'||s=='SUPPORTED'||s=='MEASURED'||s=='MOVES' ? 'ok'
  : s=='FALSIFIED'||s=='FAIL'||s.indexOf('DEAD')>-1||s=='NOT SUPPORTED' ? 'bad'
  : s=='NOT RUN' ? 'idle' : 'wait';
const num = (v,d) => v===null||v===undefined ? '&mdash;' : v.toFixed(d);

function runPanel(d){
 const pct = d.expected ? Math.min(100, 100*d.rows/d.expected) : 0;
 const tiles=[['spend (batch)','$'+d.spend_batch_usd],['spend (list)','$'+d.spend_list_usd],
   ['tokens in',d.tokens_in.toLocaleString()],['tokens out',d.tokens_out.toLocaleString()],
   ['unparsed',d.unparsed],['errors',d.errors],['undefined WOA',d.undefined_woa]];
 const shown = d.arms.includes('replay') ? '  ·  peers shown: '+d.peers_shown.join('/')
   : d.arms.includes('probe') ? '  ·  '+d.advice_count+' distinct planted values' : '';
 return '<h2>'+d.run+(d.missing?' <span class=warn>— no log</span>':'')+'</h2>'+
  '<div class=sub>'+(d.arms.join(', ')||'no arm')+'  ·  '+(d.model||'—')+
   '  ·  provider: '+(d.providers.join(', ')||'none yet')+
   (d.replay_sources.length?'  ·  yoked to '+d.replay_sources.join(', '):'')+shown+'</div>'+
  (d.providers.includes('mock')?'<div class=mock>MOCK DATA &mdash; not produced by the API</div>':'')+
  (d.expected?'<div class=bar><i style=width:'+pct+'%></i></div>':'')+
  '<div class=sub>'+d.rows.toLocaleString()+(d.expected?' / '+d.expected.toLocaleString():'')+
   ' calls'+(d.expected?'  ('+pct.toFixed(1)+'%)':'')+'   rounds: '+
   Object.entries(d.by_round).map(([k,v])=>k+':'+v).join('  ')+'</div>'+
  '<div class=tiles>'+tiles.map(([k,v])=>'<div class=t><b class="'+
    ((k=='errors'&&d.errors)||(k=='unparsed'&&d.unparsed)?'warn':'')+'">'+v+'</b><span>'+k+'</span></div>').join('')+'</div>'+
  '<table><thead><tr><th>round<th>rows<th>median WOA<th>&Delta; pp<th>moved<th>identical<th>personas<th>reading</tr></thead><tbody>'+
   d.curve.map(r=>'<tr><td>'+r.round+'<td class=mut>'+r.rows.toLocaleString()+
    '<td class=amb>'+num(r.median_woa,3)+'<td class=mut>'+
    (r.delta_pp===null?'&mdash;':(r.delta_pp>0?'+':'')+r.delta_pp.toFixed(1))+
    '<td>'+num(r.moved_pct,2)+'%<td class=mut>'+num(r.cv_identical,1)+'%<td class=mut>'+
    num(r.cv_personas,1)+'%<td class=note>'+r.note+'</tr>').join('')+'</tbody></table>'+
  '<p class=lede style=margin-top:14px>Cells &mdash; median WOA from the first and latest round of each agent-item.</p>'+
  '<table><thead><tr><th>temperature<th>heterogeneity<th>family<th>rows<th>agent-items<th>median WOA</tr></thead><tbody>'+
   d.grid.map(r=>'<tr><td>'+r.temperature+'<td class=mut>'+r.heterogeneity+'<td class=mut>'+r.family+
    '<td>'+r.rows+'<td class=mut>'+r.n+'<td class='+(r.degenerate?'dim':'amb')+'>'+num(r.median_woa,3)+
    (r.degenerate?' <span class=dim>n=1 by design</span>':'')+'</tr>').join('')+'</tbody></table>';
}

async function tick(){
 let d;
 try{ d = await (await fetch('data',{cache:'no-store'})).json() }
 catch(e){ document.getElementById('sub').textContent =
   'DISCONNECTED — the server is not responding. Numbers below are stale.'; return }

 document.getElementById('sub').textContent =
   d.runs.length+' run'+(d.runs.length==1?'':'s')+'  ·  arms: '+
   ([...new Set(d.runs.flatMap(r=>r.arms))].join(', ')||'none yet');
 document.getElementById('runs').innerHTML = d.runs.map(runPanel).join('');
 document.querySelector('#disp tbody').innerHTML = d.dispersion.map(r=>
   '<tr><td>'+r.run+'<td class=mut>'+r.arm+'<td class=mut>'+r.heterogeneity+
   r.series.map(v=>'<td class='+(r.heterogeneity=='personas'?'amb':'mut')+'>'+
     (v===null?'&mdash;':v.toFixed(1)+'%')).join('')+
   '<td class='+(r.change_pp!==null&&r.change_pp<-2?'ok':'mut')+'>'+
   (r.change_pp===null?'&mdash;':(r.change_pp>0?'+':'')+r.change_pp.toFixed(1)+'pp')+'</tr>').join('');

 document.querySelector('#items tbody').innerHTML = d.reference.items.map(i=>
   '<tr><td>'+i.id+'<td class=mut>'+i.family+'<td>'+i.question+'<td class=mut>'+i.unit+
   '<td class=mut>'+(i.truth===null?'none published':i.truth.toLocaleString())+
   '<td class=amb>'+i.seed.toLocaleString()+'</tr>').join('');

 document.getElementById('personas').innerHTML = d.reference.personas.map((p,n)=>
   '<span style="display:inline-block;min-width:21em;padding:2px 0"><span class=dim>'+
   n+'</span> '+p+'</span>').join('');

 document.querySelector('#answers tbody').innerHTML = d.answers.map(a=>
   '<tr><td><span class=claim><b>'+a.name+'</b> &mdash; '+a.claim+'</span>'+
   '<span class=ev>'+a.evidence+'</span><td class=mut>'+a.arms+
   '<td><span class="pill '+pill(a.status)+'">'+a.status+'</span></tr>').join('');
}
tick(); setInterval(tick,5000);
</script>
"""


def serve(run_ids: list[str], port: int, expected: dict):

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path.rstrip("/").endswith("data"):
                payload = summarise_all(run_ids, expected)
                body = json.dumps(payload).encode()
                kind = "application/json"
            else:
                body = PAGE.encode()
                kind = "text/html; charset=utf-8"
            self.send_response(200)
            self.send_header("Content-Type", kind)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            pass  # a polling page would fill the terminal

    print("watching " + ", ".join(run_ids))
    print(f"http://localhost:{port}")
    HTTPServer(("127.0.0.1", port), Handler).serve_forever()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-id", nargs="+", default=["floor-pilot"],
                        help="one or more run ids; each gets its own panel")
    parser.add_argument("--port", type=int, default=8470)
    parser.add_argument("--expected", nargs="*", default=["floor-pilot=13020"],
                        help="run=N pairs for the progress bar; omit for a run "
                             "whose total is not known yet")
    args = parser.parse_args()
    expected = {}
    for pair in args.expected:
        if "=" in pair:
            name, _, count = pair.partition("=")
            expected[name] = int(count)
    serve(args.run_id, args.port, expected)
