"""The registered contrasts, H3's equivalence test, and how far the claim got.

Everything in 11 and 12 is about dispersion and about mechanism. This is the
registered analysis: Weight of Advice by arm, the three subtractions H1-H3 are
written on, the two one-sided tests H3 is specified as, and the spatial
question the live arm uniquely allows -- whether agents near the seeded agent
moved more than agents far from it.

Written to be the reproducible source for the arm tables in Chapter 5. The
ring-distance figure in particular was computed ad hoc on 15 December and
quoted at p = 0.053; it is re-derived here so the chapter can cite a script.

Agent-items are the unit. The degenerate temperature-zero identical cell is
excluded throughout and the injected agent is never a subject.

Outputs: five tables on stdout.
"""
import json
import pathlib
from collections import defaultdict

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
FLOOR = ROOT / "data" / "floor"
RNG = np.random.default_rng(20261215)

RUNS = {"severed": "floor-pilot", "probe": "probe",
        "replay": "replay", "live": "live"}
DEGENERATE = (0.0, "identical")
THRESHOLDS = [0.05, 0.10, 0.20, 0.30, 0.50, 0.70]
SESOI = 0.10
G, K, SEED_AGENT = 24, 8, 6
BOOT = 10_000


def load(run_id):
    with (FLOOR / f"{run_id}.jsonl").open() as handle:
        return [json.loads(line) for line in handle if line.strip()]


def agent_items(rows):
    """One record per agent-item: first answer, last answer, the planted claim."""
    seeded = {r["agent"] for r in rows if r.get("provider") == "injected"}
    trails, seeds = defaultdict(dict), {}
    for row in rows:
        if row.get("estimate") is None:
            continue
        cell = (row["temperature"], row["heterogeneity"])
        if cell == DEGENERATE or row["agent"] in seeded:
            continue
        key = (cell, row["agent"], row["item_id"])
        trails[key][row["round"]] = row["estimate"]
        seeds[key] = row["seed_value"]

    out = []
    for key, trail in trails.items():
        rounds = sorted(trail)
        if len(rounds) < 2:
            continue
        first, last = trail[rounds[0]], trail[rounds[-1]]
        denominator = seeds[key] - first
        out.append({
            "temperature": key[0][0], "heterogeneity": key[0][1],
            "agent": key[1], "item": key[2],
            "first": first, "last": last, "seed": seeds[key],
            "moved": last != first,
            "woa": None if denominator == 0 else (last - first) / denominator,
            "on_claim": last == seeds[key],
        })
    return pd.DataFrame(out)


data = {arm: agent_items(load(run)) for arm, run in RUNS.items()}

print("=" * 78)
print("1.  Weight of Advice by arm.")
print("    'moved' is the final answer differing from the first, over every")
print("    agent-item with at least two rounds — including those whose WOA is")
print("    undefined because the claim equalled the agent's own first answer.")
print("    The WOA columns use the defined subset, which is the smaller n.")
print("=" * 78)
rows = []
for arm in ("severed", "probe", "replay", "live"):
    frame = data[arm]
    woa = frame.woa.dropna().to_numpy()
    rows.append({
        "arm": arm, "agent-items": len(frame), "WOA defined": len(woa),
        "median": f"{np.median(woa):.4f}", "mean": f"{woa.mean():.4f}",
        "moved": f"{frame.moved.mean():.1%}",
        "exactly zero": f"{(woa == 0).mean():.1%}",
        "negative": int((woa < 0).sum()),
    })
print(pd.DataFrame(rows).set_index("arm").to_string())

print("\n" + "=" * 78)
print("2.  The adoption grid, by arm, at the six registered thresholds (%).")
print("=" * 78)
rows = []
for arm in ("severed", "probe", "replay", "live"):
    woa = data[arm].woa.dropna().to_numpy()
    rows.append({"arm": arm,
                 **{f"@{t:g}": f"{100 * (woa >= t).mean():.2f}" for t in THRESHOLDS}})
print(pd.DataFrame(rows).set_index("arm").to_string())


def boot_diff(a, b, statistic):
    """Bootstrap the difference in a statistic between two arms."""
    draws = np.empty(BOOT)
    for i in range(BOOT):
        draws[i] = (statistic(RNG.choice(a, len(a), replace=True))
                    - statistic(RNG.choice(b, len(b), replace=True)))
    return draws


print("\n" + "=" * 78)
print("3.  The three registered contrasts, on the median and on the mean.")
print("    90% intervals, 10,000 bootstrap resamples of agent-items.")
print("    A 90% interval is what the two one-sided tests at alpha = .05 read.")
print("=" * 78)
rows = []
pairs = [("replay", "severed", "H2: replay − severed"),
         ("live", "severed", "live − severed"),
         ("live", "replay", "H3: live − replay")]
for high, low, label in pairs:
    a = data[high].woa.dropna().to_numpy()
    b = data[low].woa.dropna().to_numpy()
    entry = {"contrast": label}
    for name, statistic in [("median", np.median), ("mean", np.mean)]:
        point = statistic(a) - statistic(b)
        draws = boot_diff(a, b, statistic)
        lo, hi = np.percentile(draws, [5, 95])
        entry[f"{name}"] = f"{point:+.4f}"
        entry[f"{name} 90% CI"] = f"[{lo:+.4f}, {hi:+.4f}]"
    rows.append(entry)
print(pd.DataFrame(rows).set_index("contrast").to_string())

print("\n    H3 is registered as an equivalence claim against ±0.10 of WOA.")
a = data["live"].woa.dropna().to_numpy()
b = data["replay"].woa.dropna().to_numpy()
for name, statistic in [("median", np.median), ("mean", np.mean)]:
    draws = boot_diff(a, b, statistic)
    lo, hi = np.percentile(draws, [5, 95])
    verdict = ("equivalence established" if -SESOI < lo and hi < SESOI
               else "equivalence not established")
    print(f"      on the {name}: 90% CI [{lo:+.4f}, {hi:+.4f}] against "
          f"±{SESOI:.2f} — {verdict}")
print("\n    Read with the distribution in mind. 66-99% of agent-items sit at")
print("    exactly zero in these arms, so the median and its interval are")
print("    statements about a point mass, not about a typical agent.")

print("\n" + "=" * 78)
print("3b. THE SAME CONTRASTS AT THE REGISTERED UNIT OF INFERENCE.")
print("    §3.7.2: 'the arm contrasts rest on ten runs per arm rather than on")
print("    240 agent observations', because in the live arm the within-run")
print("    correlation is the phenomenon rather than a nuisance. Table 3 above")
print("    resamples agent-items and is therefore anticonservative for H2 and")
print("    H3 — it is correct only for the floor, which is agent-level.")
print()
print("    Ten runs per arm were registered. One was run. The closest available")
print("    approximation is the nine non-degenerate temperature x heterogeneity")
print("    cells, paired across arms: 24 agents each, independent of one")
print("    another, present in all three arms. They are a grid and not")
print("    replicates — they differ by condition — so this is a substitute for")
print("    the registered unit, not the registered unit.")
print("=" * 78)

from scipy import stats as _stats


def cell_means(arm):
    frame = data[arm]
    frame = frame[frame.woa.notna()]
    return frame.groupby(["temperature", "heterogeneity"]).woa.mean().to_dict()


CELLS = sorted(set(cell_means("severed")) & set(cell_means("live")))
rows = []
for high, low, label in pairs:
    a, b = cell_means(high), cell_means(low)
    diff = np.array([a[c] - b[c] for c in CELLS])
    n = len(diff)
    se = diff.std(ddof=1) / np.sqrt(n)
    crit = _stats.t.ppf(0.95, n - 1)
    lo, hi = diff.mean() - crit * se, diff.mean() + crit * se
    rows.append({
        "contrast": label, "cells": n, "mean": f"{diff.mean():+.4f}",
        "between-cell SD": f"{diff.std(ddof=1):.4f}",
        "90% CI": f"[{lo:+.4f}, {hi:+.4f}]",
        "within ±0.10": "yes" if -SESOI < lo and hi < SESOI else "NO",
        "cells positive": f"{int((diff > 0).sum())}/{n}",
    })
print(pd.DataFrame(rows).set_index("contrast").to_string())

a, b = cell_means("live"), cell_means("replay")
diff = np.array([a[c] - b[c] for c in CELLS])
n = len(diff)
mde = ((_stats.t.ppf(0.975, n - 1) + _stats.t.ppf(0.80, n - 1))
       * diff.std(ddof=1) / np.sqrt(n))
print(f"""
    Minimum detectable effect for a paired contrast at {n} cells, 80% power,
    alpha = .05 two-sided: {mde:.4f} of WOA, against a registered SESOI of
    {SESOI:.2f}. The study is underpowered at its own bound.

    Both facts are reported together, per Chapter 2: H3's equivalence holds at
    this unit, and the design could not have detected a difference of the size
    the equivalence bound is set at. The bound is not moved to fit the interval.

    Note what does NOT change: every median is 0.0000 at the cell level too, in
    all three arms and all {n} cells, so the medians carry no between-cell
    variance at all and only the means are informative here.""")

print("\n" + "=" * 78)
print("4.  How far the planted claim travelled, live arm.")
print("    Ring distance on the degree-8 lattice from the seeded agent: ring 1")
print("    read the claim from the agent holding it, ring 2 and beyond could")
print("    only receive it second hand.")
print("=" * 78)
live = data["live"].copy()
offset = (live.agent - SEED_AGENT).abs()
circular = np.minimum(offset, G - offset)
live["ring"] = np.ceil(circular / (K // 2)).astype(int)

rows = []
for ring, part in live.groupby("ring"):
    woa = part.woa.dropna().to_numpy()
    rows.append({"ring": ring, "agents": part.agent.nunique(),
                 "agent-items": len(woa), "mean WOA": f"{woa.mean():+.4f}",
                 "median": f"{np.median(woa):.4f}",
                 "moved": f"{part.moved.mean():.1%}",
                 "landed on the claim": f"{part.on_claim.mean():.1%}"})
print(pd.DataFrame(rows).set_index("ring").to_string())

inner = live[live.ring == 1].woa.dropna().to_numpy()
outer = live[live.ring > 1].woa.dropna().to_numpy()
observed = inner.mean() - outer.mean()
pooled = np.concatenate([inner, outer])
count = 0
for _ in range(BOOT):
    RNG.shuffle(pooled)
    if pooled[:len(inner)].mean() - pooled[len(inner):].mean() >= observed:
        count += 1
print(f"\n    ring 1 mean {inner.mean():+.4f} against {outer.mean():+.4f} beyond it")
print(f"    difference {observed:+.4f}, permutation p = {(count + 1) / (BOOT + 1):.3f}, "
      f"{BOOT:,} shuffles, one-sided")
print("    Marginal. It is reported as marginal and nothing rests on it.")

print("\n" + "=" * 78)
print("5.  Answers landing exactly on the planted claim.")
print("    Adoption of a specific number, rather than movement toward it.")
print("=" * 78)
rows = []
for arm in ("severed", "probe", "replay", "live"):
    frame = data[arm]
    raw = [r for r in load(RUNS[arm])
           if r.get("estimate") is not None and r.get("provider") != "injected"]
    seeded = {r["agent"] for r in load(RUNS[arm]) if r.get("provider") == "injected"}
    raw = [r for r in raw if r["agent"] not in seeded]
    opening = [r for r in raw if r["round"] == 0]
    rows.append({
        "arm": arm,
        "every row, all rounds": f"{sum(r['estimate'] == r['seed_value'] for r in raw)}"
                                 f" / {len(raw)}",
        "row rate": f"{np.mean([r['estimate'] == r['seed_value'] for r in raw]):.1%}",
        "BEFORE anyone read anything (round 0)":
            f"{np.mean([r['estimate'] == r['seed_value'] for r in opening]):.1%}",
        "final answer, agent-items": f"{frame.on_claim.mean():.1%}",
    })
print(pd.DataFrame(rows).set_index("arm").to_string())
print("""
    ⚠ This table corrects a reading recorded on 15 December, which took the
    1,177 live rows landing on the claim as evidence that "transmission happens
    to a minority and stops". It is not evidence of transmission at all:

      - the severed arm, where the claim is never shown to anyone, produces the
        same thing at the same rate (1,060 rows, 8.1%);
      - the rate is already 8.1-8.2% at round 0, before any agent has read a
        single word from any other agent.

    So this is the base rate at which an agent writes that number unprompted --
    the seed is three times a round anchor, and a round number times three is a
    number agents reach on their own. The live arm adds essentially nothing to
    it. Exact adoption of the planted value, as distinct from movement toward
    it, does not happen. Only the probe moves it, to 19.9%.""")
