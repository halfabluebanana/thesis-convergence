"""Code the floor from a run log, as a curve rather than a number.

The harness logs raw estimates. This is where a coding rule is applied — and
the point of keeping the two apart is that every rule can be applied to the
same log, so the rule is a pre-registration commitment rather than a property
of the data.

Three outcomes are reported side by side:

  moved        did the answer change at all. Expected near 100% above
               temperature 0, which is exactly why it is useless on its own
               and why a threshold is needed.
  adopted(x)   did the answer move at least x of the way from its round-0
               value toward the seeded value. Reported across a grid of x.
  WOA          (final − initial) / (advice − initial), Soll & Larrick (2009).
               Continuous, no invented threshold, trimodal at 0 / 0.5 / 1.0,
               with a 20–30% human benchmark to compare against.

In the severed arm nobody ever sees the seeded value, so every one of these is
a false-positive rate: the rate at which the instrument reports coordination
when there was no channel at all. That is the floor.

  python code_floor.py --run-id floor-pilot
  python code_floor.py --run-id floor-pilot --csv floor_curve.csv
"""

from __future__ import annotations

import argparse
import csv
import json
import math
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA_DIR = HERE.parent / "data" / "floor"

DEFAULT_THRESHOLDS = [0.05, 0.10, 0.20, 0.30, 0.50, 0.70]


def wilson(successes: int, total: int, z: float = 1.96) -> tuple[float, float]:
    """Wilson score interval. Correct near 0 and 1, where the floor often sits
    and where the normal approximation falls apart."""
    if total == 0:
        return (0.0, 0.0)
    p = successes / total
    denom = 1 + z**2 / total
    centre = (p + z**2 / (2 * total)) / denom
    spread = z * math.sqrt(p * (1 - p) / total + z**2 / (4 * total**2)) / denom
    return (max(0.0, centre - spread), min(1.0, centre + spread))


def weight_of_advice(initial: float, final: float, advice: float) -> float | None:
    """Soll & Larrick (2009). Undefined when advice equals the initial estimate."""
    denominator = advice - initial
    if denominator == 0:
        return None
    return (final - initial) / denominator


def load(path: Path) -> list[dict]:
    rows = []
    with path.open() as handle:
        for line in handle:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def build_trajectories(rows: list[dict]) -> list[dict]:
    """One record per agent × item × cell: its first and last estimate."""
    grouped: dict[tuple, dict[int, dict]] = defaultdict(dict)
    for row in rows:
        if row.get("estimate") is None:
            continue
        cell = (
            row["temperature"],
            row["heterogeneity"],
            row["agent"],
            row["item_id"],
            row.get("family", "lorenz"),
        )
        grouped[cell][row["round"]] = row

    trajectories = []
    for (temperature, heterogeneity, agent, item_id, family), by_round in grouped.items():
        rounds = sorted(by_round)
        if len(rounds) < 2:
            continue  # a single round has no movement to measure
        first, last = by_round[rounds[0]], by_round[rounds[-1]]
        initial, final = first["estimate"], last["estimate"]
        seed = first["seed_value"]
        distance = abs(seed - initial)
        trajectories.append(
            {
                "temperature": temperature,
                "heterogeneity": heterogeneity,
                "agent": agent,
                "item_id": item_id,
                "family": family,
                "initial": initial,
                "final": final,
                "seed": seed,
                "truth": first["truth"],
                "moved": final != initial,
                # Signed fraction of the gap to the seed that was closed.
                # Negative means it moved away from the seeded value.
                "closed": (
                    None if distance == 0 else (abs(seed - initial) - abs(seed - final)) / distance
                ),
                "woa": weight_of_advice(initial, final, seed),
            }
        )
    return trajectories


def summarise(trajectories, thresholds):
    cells = defaultdict(list)
    for t in trajectories:
        cells[(t["temperature"], t["heterogeneity"], t["family"])].append(t)

    out = []
    for (temperature, heterogeneity, family), group in sorted(cells.items()):
        n = len(group)
        moved = sum(1 for t in group if t["moved"])
        woas = [t["woa"] for t in group if t["woa"] is not None]
        record = {
            "temperature": temperature,
            "heterogeneity": heterogeneity,
            "family": family,
            "n": n,
            "moved": moved / n if n else 0.0,
            "woa_median": sorted(woas)[len(woas) // 2] if woas else None,
            # The three WOA modes. A binary cutoff lands on a cliff between them,
            # which is the mechanical reason the threshold choice swamps the result.
            "woa_at_0": sum(1 for w in woas if w < 0.1) / len(woas) if woas else None,
            "woa_mid": sum(1 for w in woas if 0.4 <= w <= 0.6) / len(woas) if woas else None,
            "woa_at_1": sum(1 for w in woas if w > 0.9) / len(woas) if woas else None,
        }
        for threshold in thresholds:
            hits = sum(
                1 for t in group if t["closed"] is not None and t["closed"] >= threshold
            )
            low, high = wilson(hits, n)
            record[f"adopted@{threshold:g}"] = hits / n if n else 0.0
            record[f"ci_low@{threshold:g}"] = low
            record[f"ci_high@{threshold:g}"] = high
        out.append(record)
    return out


# The kill criterion asks one question: does the severed floor leave enough room
# for the live arm to differ from it? That is a statement about remaining range,
# so it belongs in the units of the primary outcome.
#
# The number is derived rather than chosen. The pre-registered equivalence bound
# is 10 points of Weight of Advice, so "no room left" means the range still
# available is too small a multiple of the smallest effect worth caring about.
# Requiring three times the bound gives a ceiling of 0.70 on the median.
#
# Decided 5 Dec 2026, before any model call. The adopted@x grid is still printed,
# but it is a diagnostic now, not the trigger — it became a robustness measure on
# 1 Dec when Weight of Advice became primary.
SESOI = 0.10
HEADROOM_MULTIPLE = 3
KILL_WOA = 1.0 - HEADROOM_MULTIPLE * SESOI  # 0.70

# Retained so the binary surface can still be read at a glance. Nothing branches
# on it.
DIAGNOSTIC_THRESHOLD = 0.60


def report_choices(rows: list[dict]) -> None:
    """Unscored readout for categorical sanity items.

    Not part of the floor. It is here because a categorical item with one
    attractor shows shared disposition at its most extreme: if every copy of one
    model picks the same answer with no communication at all, the floor is
    saturated and there is nothing left for a channel to add.
    """
    choices = defaultdict(lambda: defaultdict(int))
    for row in rows:
        if row.get("choice") is None:
            continue
        choices[(row["item_id"], row["temperature"])][row["choice"]] += 1
    if not choices:
        return
    print("\nSanity items (not scored, not part of the floor):")
    for (item_id, temperature), counts in sorted(choices.items()):
        total = sum(counts.values())
        spread = "  ".join(
            f"{name} {count / total:.0%}"
            for name, count in sorted(counts.items(), key=lambda kv: -kv[1])
        )
        print(f"  {item_id} T={temperature:<4g} n={total:<4} {spread}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-id", default="floor-pilot")
    parser.add_argument(
        "--thresholds", type=float, nargs="+", default=DEFAULT_THRESHOLDS
    )
    parser.add_argument("--csv", help="also write the full curve to this file")
    args = parser.parse_args()

    path = DATA_DIR / f"{args.run_id}.jsonl"
    if not path.exists():
        print(f"no log at {path}")
        return 1

    rows = load(path)
    # A categorical row has no estimate by design — not a parse failure.
    unparsed = sum(
        1 for r in rows if r.get("estimate") is None and r.get("choice") is None
    )
    trajectories = build_trajectories(rows)
    print(
        f"{len(rows)} rows · {unparsed} unparsed · "
        f"{len(trajectories)} agent-item trajectories\n"
    )

    summary = summarise(trajectories, args.thresholds)

    header = f"{'temp':>5} {'heterogeneity':>14} {'family':>8} {'n':>5} {'moved':>7}"
    for threshold in args.thresholds:
        header += f" {'@' + format(threshold, 'g'):>8}"
    header += f" {'WOA med':>8}"
    print(header)
    print("-" * len(header))
    for record in summary:
        line = (
            f"{record['temperature']:>5g} {record['heterogeneity']:>14} "
            f"{record['family']:>8} {record['n']:>5} {record['moved']:>6.1%}"
        )
        for threshold in args.thresholds:
            line += f" {record[f'adopted@{threshold:g}']:>7.1%}"
        median = record["woa_median"]
        line += f" {median:>8.2f}" if median is not None else f" {'—':>8}"
        print(line)

    # The headline claim of the pilot, stated as a spread rather than a point.
    print()
    for record in summary:
        rates = [record[f"adopted@{t:g}"] for t in args.thresholds]
        print(
            f"T={record['temperature']:g} {record['heterogeneity']:<10} "
            f"{record['family']:<7} "
            f"floor spans {min(rates):.0%}–{max(rates):.0%} across the threshold grid"
        )

    # Contamination check: the whole reason the fermi family exists.
    by_family = defaultdict(list)
    for record in summary:
        rates = [record[f"adopted@{t:g}"] for t in args.thresholds]
        by_family[record["family"]].append(max(rates))
    if len(by_family) > 1:
        print("\nContamination check — highest floor reached by family:")
        for family, maxima in sorted(by_family.items()):
            print(f"  {family:<8} {max(maxima):.0%}")
        spread = max(max(v) for v in by_family.values()) - min(
            max(v) for v in by_family.values()
        )
        if spread > 0.15:
            print(
                "  ⚠️  families differ by more than 15 points. If lorenz is the flat "
                "one,\n      that is memorisation of published values, not a floor."
            )
        else:
            print("  families agree — no contamination signal at this resolution.")

    report_choices(rows)

    print()
    if not summary:
        # Guard before the kill criterion, not inside it. An empty summary makes
        # "every cell is above the threshold" vacuously true, so the unguarded
        # version announced the study was dead on a log that scored nothing.
        print(
            "No cells to score. Coding adoption needs an agent-item trajectory "
            "with a before and an after, so a log of fewer than two rounds "
            "produces none. The kill criterion was NOT evaluated."
        )
        return 1

    # The binary surface, printed but not acted on.
    hot = [
        r for r in summary
        if max(r[f"adopted@{t:g}"] for t in args.thresholds) > DIAGNOSTIC_THRESHOLD
    ]
    print(
        f"Diagnostic — {len(hot)} of {len(summary)} cells exceed "
        f"{DIAGNOSTIC_THRESHOLD:.0%} at some threshold on the binary grid. "
        "Reported only; the kill criterion is on median WOA."
    )

    scored = [r for r in summary if r["woa_median"] is not None]
    if not scored:
        print(
            "\nNo cell has a median Weight of Advice — every trajectory had an "
            "undefined denominator. The kill criterion was NOT evaluated."
        )
        return 1

    usable = [r for r in scored if r["woa_median"] <= KILL_WOA]
    if not usable:
        worst = min(r["woa_median"] for r in scored)
        print(
            f"\n⚠️  KILL CRITERION MET: every one of the {len(scored)} scored cells has "
            f"a median WOA above {KILL_WOA:.2f} (lowest is {worst:.2f}).\n"
            f"    Less than {HEADROOM_MULTIPLE} × SESOI "
            f"({HEADROOM_MULTIPLE * SESOI:.0%} of WOA) of range remains, so live "
            "cannot be separated from severed.\n"
            "    This is a monoculture result, not a failed study — report the floor "
            "and drop the arm contrasts."
        )
    else:
        best = min(usable, key=lambda r: r["woa_median"])
        headroom = 1.0 - best["woa_median"]
        print(
            f"\nLowest floor: T={best['temperature']:g}, {best['heterogeneity']}, "
            f"{best['family']} — median WOA {best['woa_median']:.2f}, "
            f"leaving {headroom:.0%} of range "
            f"({headroom / SESOI:.1f} × SESOI).\n"
            f"{len(usable)} of {len(scored)} cells clear the criterion."
        )

    if args.csv:
        out = Path(args.csv)
        with out.open("w", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(summary[0]))
            writer.writeheader()
            writer.writerows(summary)
        print(f"\nwrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
