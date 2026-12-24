"""What the capitulating agents land on, and whether it is the right answer.

11_dispersion_null established that the convergence in replay and live is
dissenters abandoning their own estimate and adopting the majority's exact
value -- 57.4% of them in live, against 0.0% severed and 10-17% under plain
averaging. It did not establish what that value is.

Two readings survive that result and they are not the same claim:

  correction  the dissenter held a poor estimate, saw a consensus that was
              closer to the truth, and revised onto it. Peer exposure works as
              a retrieval cue. Nothing social is required and the interesting
              word is "accuracy".
  conformity  the dissenter adopted the majority value because it was the
              majority value, whether or not it was any better. The
              interesting word is "consensus".

The whole collapse sits on the six lorenz items, which have published truths;
the six fermi items have none and show no collapse at all. So the question is
answerable exactly where it matters.

The test that separates them is the last table. Split dissenters by whether the
majority value was closer to the truth than their own answer or further from
it, and compare how often each group capitulates. Correction predicts a large
gap. Conformity predicts capitulation regardless.

Errors are absolute log ratios, |ln(estimate / truth)|, so a factor-of-two
miss counts the same high or low.

EXPLORATORY. Specified 15 December, after the arms had run and after the
mechanism result. Appendix B.

Outputs: figures/fig15_capitulation_target.png, and five tables on stdout.
"""
import sys
import pathlib
import json
from collections import defaultdict

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon
import matplotlib.pyplot as plt

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import style
style.apply()

ROOT = pathlib.Path(__file__).resolve().parents[1]
FLOOR = ROOT / "data" / "floor"

ROUNDS = 5
DEGENERATE = (0.0, "identical")
RUNS = {"severed": "floor-pilot", "probe": "probe",
        "replay": "replay", "live": "live"}
LAST = {"severed": 4, "probe": 1, "replay": 4, "live": 4}
ARM_C = {"severed": style.C["severed"], "replay": style.C["sham"],
         "live": style.C["connected"], "probe": style.C["contrarian"]}


def load(run_id):
    rows = []
    with (FLOOR / f"{run_id}.jsonl").open() as handle:
        for line in handle:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def cells(rows):
    """(temperature, item, round) -> {agent: estimate}, lorenz persona cells.

    Restricted to items with a published truth, which is the whole of the
    convergence and the whole of what this script can speak to.
    """
    seeded = {r["agent"] for r in rows if r.get("provider") == "injected"}
    truths, out = {}, defaultdict(dict)
    for row in rows:
        if row.get("estimate") is None or row.get("truth") is None:
            continue
        if row["heterogeneity"] != "personas":
            continue
        if (row["temperature"], row["heterogeneity"]) == DEGENERATE:
            continue
        if row["agent"] in seeded:
            continue
        truths[row["item_id"]] = row["truth"]
        out[(row["temperature"], row["item_id"], row["round"])][row["agent"]] = row["estimate"]
    return dict(out), truths


def mode_of(said):
    return pd.Series(list(said.values())).value_counts().idxmax()


def err(value, truth):
    return abs(np.log(value / truth))


# ------------------------------------------------------------ the dissenters
records = []
for arm, run_id in RUNS.items():
    pos, truths = cells(load(run_id))
    last = LAST[arm]
    for (temperature, item, rnd), said in pos.items():
        if rnd != 0:
            continue
        final = pos.get((temperature, item, last))
        if not final or len(said) < 2 or len(final) < 2:
            continue
        truth = truths[item]
        start_mode, end_mode = mode_of(said), mode_of(final)
        for agent, value in said.items():
            if value == start_mode or agent not in final:
                continue
            records.append({
                "arm": arm, "T": temperature, "item": item, "agent": agent,
                "own": value, "final": final[agent],
                "start_mode": start_mode, "end_mode": end_mode,
                "capitulated": final[agent] == end_mode,
                "own_err": err(value, truth),
                "majority_err": err(end_mode, truth),
                "final_err": err(final[agent], truth),
            })
frame = pd.DataFrame(records)

print("=" * 78)
print("1.  Does the majority value move at all?")
print("    If the modal answer is the same number at round 0 and at the end,")
print("    then convergence is dissenters joining a consensus that was already")
print("    there, not a group travelling somewhere together.")
print("=" * 78)
rows = []
for arm, run_id in RUNS.items():
    pos, truths = cells(load(run_id))
    same = total = 0
    for (temperature, item, rnd), said in pos.items():
        if rnd != 0:
            continue
        final = pos.get((temperature, item, LAST[arm]))
        if not final:
            continue
        total += 1
        same += mode_of(said) == mode_of(final)
    rows.append({"arm": arm, "lorenz cells": total,
                 "majority value unchanged": f"{same}/{total}",
                 "share": f"{same / total:.0%}"})
print(pd.DataFrame(rows).set_index("arm").to_string())

print("\n" + "=" * 78)
print("2.  Is the majority value the right answer?")
print("    Mean |ln(estimate/truth)| — 0.00 is exact, 0.69 is a factor of two.")
print("    Means, not medians. Three quarters of a cell sits on one value, so")
print("    the median lands on a plateau and hops between discrete answers for")
print("    reasons that have nothing to do with accuracy: the severed arm")
print("    changes 10 answers out of 720 and its median error still moves.")
print("=" * 78)
rows = []
for arm, run_id in RUNS.items():
    pos, truths = cells(load(run_id))
    start_errs, end_errs, per_cell = [], [], []
    for (temperature, item, rnd), said in pos.items():
        if rnd != 0:
            continue
        final = pos.get((temperature, item, LAST[arm]))
        if not final:
            continue
        truth = truths[item]
        start_errs.append(err(mode_of(said), truth))
        end_errs.append(err(mode_of(final), truth))
        per_cell.append((np.mean([err(v, truth) for v in said.values()]),
                         np.mean([err(v, truth) for v in final.values()])))
    before = np.array([p[0] for p in per_cell])
    after = np.array([p[1] for p in per_cell])
    stat = wilcoxon(after, before) if len(before) > 1 else None
    rows.append({
        "arm": arm,
        "majority value, r0": f"{np.mean(start_errs):.3f}",
        "majority value, final": f"{np.mean(end_errs):.3f}",
        "every agent, r0": f"{before.mean():.3f}",
        "every agent, final": f"{after.mean():.3f}",
        "change": f"{after.mean() - before.mean():+.3f}",
        "paired p": f"{stat.pvalue:.3f}" if stat else "—",
    })
print(pd.DataFrame(rows).set_index("arm").to_string())
print("\n    Paired across the 30 lorenz cells, each cell against itself.")

print("\n" + "=" * 78)
print("3.  Did capitulating agents end up more accurate?")
print("    Dissenters only, their own error before and after, as means.")
print("=" * 78)
rows = []
for arm in RUNS:
    sub = frame[frame.arm == arm]
    if sub.empty:
        continue
    cap = sub[sub.capitulated]
    rows.append({
        "arm": arm, "dissenters": len(sub),
        "own error, r0": f"{sub.own_err.mean():.3f}",
        "own error, final": f"{sub.final_err.mean():.3f}",
        "capitulators, r0": f"{cap.own_err.mean():.3f}" if len(cap) else "—",
        "capitulators, final": f"{cap.final_err.mean():.3f}" if len(cap) else "—",
        "capitulators change": f"{cap.final_err.mean() - cap.own_err.mean():+.3f}" if len(cap) else "—",
    })
print(pd.DataFrame(rows).set_index("arm").to_string())

print("\n" + "=" * 78)
print("4.  THE TEST.  Capitulation rate, split by whether the majority value")
print("    was actually better than the agent's own answer.")
print("    Correction predicts a large gap between the two columns.")
print("    Conformity predicts capitulation either way.")
print("=" * 78)
frame["majority better"] = frame.majority_err < frame.own_err
rows = []
for arm in ("probe", "replay", "live"):
    sub = frame[frame.arm == arm]
    if sub.empty:
        continue
    entry = {"arm": arm}
    for better, label in [(True, "majority closer to truth"),
                          (False, "majority further from truth")]:
        part = sub[sub["majority better"] == better]
        entry[label] = (f"{part.capitulated.mean():.1%}  (n={len(part)})"
                        if len(part) else "—")
    worse = sub[~sub["majority better"]]
    better = sub[sub["majority better"]]
    entry["gap"] = (f"{100 * (better.capitulated.mean() - worse.capitulated.mean()):+.1f}pp"
                    if len(worse) and len(better) else "—")
    rows.append(entry)
print(pd.DataFrame(rows).set_index("arm").to_string())

print("\n" + "=" * 78)
print("5.  The same split, by how much worse the majority value was.")
print("    If this is correction, capitulation should fall away as the")
print("    majority value gets worse than what the agent already held.")
print("=" * 78)
sub = frame[(frame.arm == "live") & (~frame["majority better"])].copy()
sub["how much worse"] = sub.majority_err - sub.own_err
bands = [(0, 0.1, "barely worse (<0.1)"), (0.1, 0.5, "worse (0.1–0.5)"),
         (0.5, 1.0, "much worse (0.5–1.0)"), (1.0, np.inf, "far worse (>1.0)")]
rows = []
for low, high, label in bands:
    part = sub[(sub["how much worse"] >= low) & (sub["how much worse"] < high)]
    if len(part):
        rows.append({"majority value was": label, "dissenters": len(part),
                     "capitulated": f"{part.capitulated.mean():.1%}"})
print(pd.DataFrame(rows).set_index("majority value was").to_string())

print("\n" + "=" * 78)
print("6.  The confound an examiner will raise. An agent whose own answer was")
print("    better than the consensus is, on these items, usually also NEARER")
print("    the consensus in value — and a short move is an easy move. So the")
print("    better/worse split is re-run inside bands of distance from the")
print("    majority value. If conformity is the story the gap stays near zero")
print("    inside every band.")
print("=" * 78)
live = frame[frame.arm == "live"].copy()
live["to_mode"] = np.abs(np.log(live["own"] / live["end_mode"]))
bands = [(0, 0.1, "almost on it (<0.1)"), (0.1, 0.4, "near (0.1–0.4)"),
         (0.4, 1.0, "far (0.4–1.0)"), (1.0, np.inf, "very far (>1.0)")]
rows = []
for low, high, label in bands:
    part = live[(live.to_mode >= low) & (live.to_mode < high)]
    if not len(part):
        continue
    better = part[part["majority better"]]
    worse = part[~part["majority better"]]
    rows.append({
        "distance from majority value": label, "n": len(part),
        "overall": f"{part.capitulated.mean():.1%}",
        "majority better": f"{better.capitulated.mean():.1%} (n={len(better)})" if len(better) else "—",
        "majority worse": f"{worse.capitulated.mean():.1%} (n={len(worse)})" if len(worse) else "—",
    })
print(pd.DataFrame(rows).set_index("distance from majority value").to_string())

# ----------------------------------------------------------------- figure 15
fig, axes = plt.subplots(1, 3, figsize=(13, 3.9))

axA = axes[0]
pos_live, truths = cells(load("live"))
for arm, run_id in [("severed", "floor-pilot"), ("live", "live")]:
    pos, truths = cells(load(run_id))
    series = []
    for rnd in range(ROUNDS):
        per_cell = [np.mean([err(v, truths[item]) for v in said.values()])
                    for (temperature, item, r), said in pos.items() if r == rnd]
        series.append(np.mean(per_cell) if per_cell else np.nan)
    axA.plot(range(ROUNDS), series, color=ARM_C[arm], marker="o", ms=5,
             label=arm, markeredgecolor=style.SURFACE, markeredgewidth=1.5)
axA.set_xticks(range(ROUNDS))
axA.set_xlabel("round")
axA.set_ylabel("mean |ln(estimate / truth)|")
axA.set_title("A.  Accuracy barely moves")
axA.legend(loc="upper right")
axA.grid(axis="y", alpha=0.6)

axB = axes[1]
live = frame[frame.arm == "live"]
axB.scatter(live.own_err, live.majority_err, s=22,
            c=[style.C["live"] if c else style.MUTED for c in live.capitulated],
            alpha=0.75, edgecolor=style.SURFACE, linewidth=0.5)
lim = max(live.own_err.max(), live.majority_err.max()) * 1.05
axB.plot([0, lim], [0, lim], color=style.MUTED, lw=1.0, ls=":")
axB.annotate("above the line: the majority\nwas worse than the dissenter",
             (0.04, 0.96), xycoords="axes fraction", va="top", fontsize=7.5,
             color=style.INK2)
axB.set_xlim(0, lim)
axB.set_ylim(0, lim)
axB.set_xlabel("dissenter's own error at round 0")
axB.set_ylabel("error of the modal estimate")
axB.set_title("B.  Orange adopted the modal estimate")
axB.grid(alpha=0.6)

axC = axes[2]
labels, heights = [], []
for arm in ("probe", "replay", "live"):
    sub = frame[frame.arm == arm]
    for better, suffix in [(True, "better"), (False, "worse")]:
        part = sub[sub["majority better"] == better]
        if len(part):
            labels.append(f"{arm}\n{suffix}")
            heights.append(100 * part.capitulated.mean())
colours = [ARM_C[l.split("\n")[0]] for l in labels]
alphas = [1.0 if l.endswith("better") else 0.55 for l in labels]
for x, (height, colour, alpha) in enumerate(zip(heights, colours, alphas)):
    axC.bar(x, height, color=colour, alpha=alpha, width=0.65)
axC.set_xticks(range(len(labels)))
axC.set_xticklabels(labels, fontsize=7.5)
axC.set_ylabel("adopted the modal estimate (%)")
axC.set_title("C.  Better or worse, they adopt")
axC.grid(axis="y", alpha=0.6)

fig.suptitle("What the adopting agents land on — the six Lorenz items "
             "(exploratory)", y=1.04, fontsize=11, color=style.INK)
fig.tight_layout()
out = ROOT / "figures" / "fig15_capitulation_target.png"
fig.savefig(out, bbox_inches="tight")
print(f"\nwrote {out}")
