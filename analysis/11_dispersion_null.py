"""The averaging null, in dispersion units, against the arms that ran.

THIS ONE IS A RESULT. Unlike 02 and 08 it reads the logs. The three arms have
run, and dispersion is the outcome the collapse appears on, so the null that
retired dispersion on 6 December has to be answered in the units it was stated
in before any of that collapse can be written up.

The history, because it decides what counts as passing. Dispersion was the
first outcome. It was dropped because the October null showed that mechanical
averaging alone reproduced most of a connected arm's dispersion reduction --
81-85% then, 62-95% in the December port -- so "the connected arm converged"
was a claim arithmetic satisfies on its own. Weight of Advice replaced it. WOA
then came back null in all three arms while dispersion collapsed from 11% to
1%, which puts the discarded outcome back on the table and the discarded
objection with it.

So the test is not "did dispersion fall". It is: does the observed fall exceed
what the same agents' own first answers, pushed through plain averaging over
the same wiring, would have produced anyway?

Three things make this version sharper than a simulation:

  1. It starts from the real round-0 answers. Every cell is its own control --
     no sigma0 scenario, no fitted starting distribution. The null's round-0
     dispersion is the observed round-0 dispersion, exactly.
  2. The feed is reconstructed, not modelled. harness/peers.ring_lattice is
     deterministic, so the eight neighbours each agent actually read are known;
     the replay feed is re-harvested from the severed log it was yoked to. The
     null shows each simulated agent the same numbers its real counterpart saw.
  3. It is run at the weight that makes it hardest to beat. w = 1 with no
     decoding noise is total deference -- every agent discards its own answer
     and posts the mean of its eight neighbours. No averaging account can
     converge faster than that, so it is the ceiling, not a guess.

The metric is the dashboard's and Table 4's: population CV across agents within
a (temperature, heterogeneity, item, round) cell, median over cells. Persona
cells only -- identical-prompt cells sit at 0.0% by construction and pooling
the two lands on a boundary between two modes (handover, 15 Dec). The live
arm's seeded agent is excluded from the CV and kept in the feed, since it is
the injection and not a subject.

Outputs: figures/fig14_dispersion_null.png, and six tables on stdout.
"""
import sys
import pathlib
import json
from collections import defaultdict

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon, binomtest
import matplotlib.pyplot as plt

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import style
style.apply()

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "harness"))
import peers

FLOOR = ROOT / "data" / "floor"
RNG = np.random.default_rng(20261215)

G = 24               # agents per cell
K = 8                # ring lattice degree, and messages shown per agent
ROUNDS = 5           # round 0 plus four revisions
DEGENERATE = (0.0, "identical")
LATTICE = peers.ring_lattice(G, K)

# The null is run at several weights. w = 1.0 is the ceiling and the one the
# verdict is read off; the others say how far down the result survives.
WEIGHTS = [0.25, 0.50, 0.75, 1.00]
CEILING_W = 1.00
S_JITTER = 0.05      # the registered decoding noise, in log units (08_woa_null)

ARM_C = {"severed": style.C["severed"], "replay": style.C["sham"],
         "live": style.C["connected"], "probe": style.C["contrarian"]}


# ----------------------------------------------------------------- loading
def load(run_id):
    rows = []
    with (FLOOR / f"{run_id}.jsonl").open() as handle:
        for line in handle:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def positions(rows):
    """(temperature, heterogeneity, item, round) -> {agent: estimate}."""
    out = defaultdict(dict)
    for row in rows:
        if row.get("estimate") is None:
            continue
        key = (row["temperature"], row["heterogeneity"], row["item_id"], row["round"])
        out[key][row["agent"]] = row["estimate"]
    return dict(out)


def seeded_agents(rows):
    return {row["agent"] for row in rows if row.get("provider") == "injected"}


def cv(values):
    """Population SD over the mean, as the dashboard and Table 4 compute it."""
    values = np.asarray(values, dtype=float)
    if values.size < 2:
        return np.nan
    mean = values.mean()
    if mean == 0:
        return np.nan
    return values.std(ddof=0) / abs(mean)


# ------------------------------------------------------------- the observed
def observed_cv(rows, run_id, family=None):
    """(temperature, item) -> array of CV by round, persona cells only.

    family splits lorenz from fermi. §5.5 reports the two separately and never
    pools them: they sit either side of a gap, so a pooled median lands between
    two modes at a value neither family exhibits. The probe is the cautionary
    case — pooled it reads 11.6% to 11.7%, apparently immovable, while both
    families underneath it fall.
    """
    pos, seeds = positions(rows), seeded_agents(rows)
    families = {row["item_id"]: row["family"] for row in rows}
    table = {}
    for (temperature, het, item, rnd), said in pos.items():
        if het != "personas" or (temperature, het) == DEGENERATE:
            continue
        if family is not None and families.get(item) != family:
            continue
        values = [v for agent, v in said.items() if agent not in seeds]
        table.setdefault((temperature, item), np.full(ROUNDS, np.nan))[rnd] = cv(values)
    return table


# ----------------------------------------------------------------- the null
def simulate(x0, feed_of, weight, jitter, log_space, rng):
    """Push one cell's real round-0 answers through plain averaging.

    feed_of(t, agent, state) returns the numbers that agent reads going into
    round t+1. Returns an (ROUNDS, G) array of positions.
    """
    state = np.array(x0, dtype=float)
    trail = [state.copy()]
    for t in range(ROUNDS - 1):
        shown = np.full(G, np.nan)
        for agent in range(G):
            values = feed_of(t, agent, state)
            if values:
                values = np.asarray(values, dtype=float)
                shown[agent] = (np.exp(np.log(values).mean()) if log_space
                                else values.mean())
        pull = np.where(np.isnan(shown), 0.0, weight)
        target = np.where(np.isnan(shown), state, shown)
        if log_space:
            nxt = np.exp((1 - pull) * np.log(state) + pull * np.log(target))
        else:
            nxt = (1 - pull) * state + pull * target
        if jitter:
            nxt = nxt * np.exp(rng.normal(0, jitter, G))
        state = nxt
        trail.append(state.copy())
    return np.array(trail)


def null_cv(run_id, arm, weight, jitter=0.0, log_space=False, rng=None,
            drop_seed_from_feed=False, want="cv"):
    """Same keys as observed_cv, holding the null's predicted CV by round.

    drop_seed_from_feed takes the injected agent out of the live feed as well
    as out of the CV, which answers a different question: what averaging among
    the 23 subjects alone would do, with no outlier to propagate.
    """
    rng = rng or np.random.default_rng(20261215)
    rows = load(run_id)
    pos, seeds = positions(rows), seeded_agents(rows)
    source = positions(load("floor-pilot")) if arm == "replay" else None
    muted = seeds if drop_seed_from_feed else set()

    table = {}
    for (temperature, het, item, rnd), said in pos.items():
        if rnd != 0 or het != "personas" or (temperature, het) == DEGENERATE:
            continue
        if len(said) < G:
            continue
        x0 = [said[a] for a in range(G)]

        if arm == "live":
            def feed_of(t, agent, state):
                return [state[j] for j in LATTICE[agent] if j not in muted]
        else:
            def feed_of(t, agent, state, _t=temperature, _h=het, _i=item):
                # What replay agents read: neighbours' answers from the severed
                # run at the round before this one.
                said_then = source.get((_t, _h, _i, t), {})
                return [said_then[j] for j in LATTICE[agent] if j in said_then]

        trail = simulate(x0, feed_of, weight, jitter, log_space, rng)
        keep = [a for a in range(G) if a not in seeds]
        if want == "cv":
            table[(temperature, item)] = np.array([cv(row[keep]) for row in trail])
        elif want == "top":
            table[(temperature, item)] = np.array(
                [top_share(row[keep]) for row in trail])
        else:
            table[(temperature, item)] = trail[:, keep]
    return table


def dissenter_fates(start_by_cell, end_by_cell):
    """What the agents who disagreed at round 0 had done by the final round."""
    exact = partial = total = 0
    for key, start in start_by_cell.items():
        end = end_by_cell.get(key)
        if end is None or len(start) < 2:
            continue
        mode_start = pd.Series(list(start.values())).value_counts().idxmax()
        mode_end = pd.Series(list(end.values())).value_counts().idxmax()
        for agent, value in start.items():
            if value == mode_start or agent not in end:
                continue
            total += 1
            if end[agent] == mode_end:
                exact += 1
            elif end[agent] != value:
                partial += 1
    return exact, partial, total


def top_share(values):
    """Share of agents sitting on the single most common value."""
    counts = pd.Series(np.asarray(values, dtype=float)).value_counts()
    return counts.max() / len(values)


def median_by_round(table):
    stacked = np.vstack(list(table.values()))
    return np.nanmedian(stacked, axis=0)


def pct(series):
    return ["—" if np.isnan(v) else f"{100 * v:.1f}%" for v in series]


# ============================================================ 1. the observed
RUNS = {"severed": "floor-pilot", "probe": "probe",
        "replay": "replay", "live": "live"}
observed = {arm: observed_cv(load(run), run) for arm, run in RUNS.items()}

print("=" * 78)
print("1.  Observed median CV across agents, persona cells only")
print("    Reproduced here from the logs to check this script against Table 4.")
print("=" * 78)
rows = []
for arm in ("severed", "probe", "replay", "live"):
    med = median_by_round(observed[arm])
    rows.append({"arm": arm, "cells": len(observed[arm]),
                 **{f"r{r}": pct([med[r]])[0] for r in range(ROUNDS)},
                 "change pp": "—" if np.isnan(med[-1]) else
                 f"{100 * (np.nanmin(np.where(np.isnan(med), np.inf, med)) - med[0]):+.1f}"})
print(pd.DataFrame(rows).set_index("arm").to_string())

# ===================================================== 2. the null at ceiling
print("\n" + "=" * 78)
print("2.  Observed against the averaging null, at w = 1.00 and no decoding noise")
print("    Total deference: every agent posts the mean of its eight neighbours.")
print("    No averaging account converges faster, so this is the ceiling.")
print("=" * 78)

nulls = {arm: null_cv(RUNS[arm], arm, CEILING_W) for arm in ("replay", "live")}
rows = []
for arm in ("replay", "live"):
    obs, nul = median_by_round(observed[arm]), median_by_round(nulls[arm])
    rows.append({"arm": arm, "series": "observed", **dict(zip(
        [f"r{r}" for r in range(ROUNDS)], pct(obs)))})
    rows.append({"arm": arm, "series": "null (w=1)", **dict(zip(
        [f"r{r}" for r in range(ROUNDS)], pct(nul)))})
    rows.append({"arm": arm, "series": "observed − null", **dict(zip(
        [f"r{r}" for r in range(ROUNDS)],
        [f"{100 * (o - n):+.1f}pp" for o, n in zip(obs, nul)]))})
print(pd.DataFrame(rows).set_index(["arm", "series"]).to_string())

print("\n    Share of the observed collapse that plain averaging already explains")
print("    (the dispersion-unit analogue of October's 81-85% and December's 62-95%):")
for arm in ("replay", "live"):
    obs, nul = median_by_round(observed[arm]), median_by_round(nulls[arm])
    fell_obs, fell_nul = obs[0] - obs[-1], nul[0] - nul[-1]
    share = 100 * fell_nul / fell_obs if fell_obs else np.nan
    print(f"      {arm:8s} observed −{100 * fell_obs:.1f}pp   "
          f"null −{100 * fell_nul:.1f}pp   explained {share:.0f}%")

# ================================================= 3. per cell, not per median
print("\n    Same comparison on a ratio scale, since CV is a ratio and a fall")
print("    from 11% to 2.7% and one to 1.0% are not two thirds of the same thing:")
for arm in ("replay", "live"):
    obs, nul = median_by_round(observed[arm]), median_by_round(nulls[arm])
    share = 100 * np.log(nul[0] / nul[-1]) / np.log(obs[0] / obs[-1])
    print(f"      {arm:8s} observed {obs[0] / obs[-1]:.1f}× tighter   "
          f"null {nul[0] / nul[-1]:.1f}× tighter   explained {share:.0f}%")

# =============================================== 2b. the live null without the seed
print("\n" + "=" * 78)
print("2b. The live null is contaminated by the seed, and this removes it.")
print("    At w = 1 the planted 552 is an outlier that neighbourhood means")
print("    spread to eight agents, so the null's dispersion RISES in round 1.")
print("    That flatters the observed result. Here the injected agent is taken")
print("    out of the feed as well as out of the CV: plain averaging among the")
print("    23 subjects, no outlier to propagate.")
print("=" * 78)
live_noseed = null_cv(RUNS["live"], "live", CEILING_W, drop_seed_from_feed=True)
obs = median_by_round(observed["live"])
nul = median_by_round(nulls["live"])
nos = median_by_round(live_noseed)
print(pd.DataFrame([
    {"series": "observed", **dict(zip([f"r{r}" for r in range(ROUNDS)], pct(obs)))},
    {"series": "null, seed in feed", **dict(zip([f"r{r}" for r in range(ROUNDS)], pct(nul)))},
    {"series": "null, seed removed", **dict(zip([f"r{r}" for r in range(ROUNDS)], pct(nos)))},
]).set_index("series").to_string())
print(f"\n    Against the seed-free null, observed is {nos[1] / obs[1]:.1f}× tighter"
      f" at round 1 and {nos[-1] / obs[-1]:.1f}× at round 4 — that is, plain")
print("    averaging among the 23 subjects reaches the same place, one to two")
print("    rounds later. The live arm's advantage is speed, not depth.")

print("\n" + "=" * 78)
print("3.  Per cell, not off a median.  Each (temperature, item) cell against")
print("    its own null.  One-sided: observed CV below the null's.")
print("=" * 78)
rows = []
for arm in ("replay", "live"):
    for rnd in (1, ROUNDS - 1):
        pairs = [(observed[arm][k][rnd], nulls[arm][k][rnd])
                 for k in sorted(nulls[arm]) if k in observed[arm]]
        obs = np.array([p[0] for p in pairs])
        nul = np.array([p[1] for p in pairs])
        good = ~(np.isnan(obs) | np.isnan(nul))
        obs, nul = obs[good], nul[good]
        below = int((obs < nul).sum())
        stat = wilcoxon(obs, nul, alternative="less")
        sign = binomtest(below, len(obs), 0.5, alternative="greater")
        rows.append({
            "arm": arm, "round": rnd, "cells": len(obs),
            "median observed": f"{100 * np.median(obs):.1f}%",
            "median null": f"{100 * np.median(nul):.1f}%",
            "cells below null": f"{below}/{len(obs)}",
            "sign test p": f"{sign.pvalue:.2e}",
            "wilcoxon p": f"{stat.pvalue:.2e}",
        })
print(pd.DataFrame(rows).set_index(["arm", "round"]).to_string())
print("\n    Cells share a temperature and the twelve items are answered by the")
print("    same agents, so these are not 60 independent draws. Read them as a")
print("    statement about consistency across cells, not as a second test.")

print("\n    3b. Why the median and the cell count disagree. The observed cells")
print("    are not one population: most collapse to near zero and a minority")
print("    stay wide, while the null lands every cell in the same narrow band.")
print("    Share of cells at or below 1% CV, against the null's share:")
rows = []
for arm in ("replay", "live"):
    obs = np.array([observed[arm][k][ROUNDS - 1] for k in sorted(nulls[arm])])
    nul = np.array([nulls[arm][k][ROUNDS - 1] for k in sorted(nulls[arm])])
    rows.append({
        "arm": arm,
        "observed ≤1%": f"{(obs <= 0.01).mean():.0%}",
        "null ≤1%": f"{(nul <= 0.01).mean():.0%}",
        "observed >5%": f"{(obs > 0.05).mean():.0%}",
        "null >5%": f"{(nul > 0.05).mean():.0%}",
        "observed IQR": f"{100 * np.percentile(obs, 25):.1f}–{100 * np.percentile(obs, 75):.1f}%",
        "null IQR": f"{100 * np.percentile(nul, 25):.1f}–{100 * np.percentile(nul, 75):.1f}%",
    })
print(pd.DataFrame(rows).set_index("arm").to_string())

print("\n    3c. The same cells split by temperature and item family, final round.")
rows = []
for arm in ("replay", "live"):
    for key in sorted(nulls[arm]):
        temperature, item = key
        rows.append({"arm": arm, "T": temperature,
                     "family": "lorenz" if item.startswith("L") else "fermi",
                     "observed": observed[arm][key][ROUNDS - 1],
                     "null": nulls[arm][key][ROUNDS - 1]})
frame = pd.DataFrame(rows)
summary = frame.groupby(["arm", "family", "T"]).agg(
    observed=("observed", "median"), null=("null", "median"),
    below=("observed", "size"))
summary["below null"] = frame.groupby(["arm", "family", "T"]).apply(
    lambda g: f"{int((g.observed < g['null']).sum())}/{len(g)}",
    include_groups=False)
summary["observed"] = (100 * summary["observed"]).round(1).astype(str) + "%"
summary["null"] = (100 * summary["null"]).round(1).astype(str) + "%"
print(summary.drop(columns="below").to_string())

# ================================================ 4. how far down it survives
print("\n" + "=" * 78)
print("4.  Sensitivity: the weight agents put on what they read, and whether")
print("    averaging happens on the number or on its logarithm.")
print("=" * 78)
rows = []
for arm in ("replay", "live"):
    obs = median_by_round(observed[arm])
    for weight in WEIGHTS:
        for log_space in (False, True):
            for jitter in (0.0, S_JITTER):
                nul = median_by_round(null_cv(RUNS[arm], arm, weight, jitter,
                                              log_space, np.random.default_rng(7)))
                rows.append({
                    "arm": arm, "w": weight,
                    "averaging": "log" if log_space else "linear",
                    "noise": f"{jitter:g}",
                    "null final": f"{100 * nul[-1]:.1f}%",
                    "observed final": f"{100 * obs[-1]:.1f}%",
                    "beaten by": f"{nul[-1] / obs[-1]:.1f}×" if obs[-1] else "—",
                })
print(pd.DataFrame(rows).set_index(["arm", "w", "averaging", "noise"]).to_string())

# ===================================================== 5. the speed contrast
print("\n" + "=" * 78)
print("5.  live − replay.  Both arms average eight neighbours; only live can be")
print("    answered. Averaging predicts the two almost identically, so a")
print("    difference in how fast they fall is responsiveness, not arithmetic.")
print("=" * 78)
rows = []
for arm in ("replay", "live"):
    obs, nul = median_by_round(observed[arm]), median_by_round(nulls[arm])
    rows.append({"arm": arm,
                 "observed r1": pct([obs[1]])[0], "observed r2": pct([obs[2]])[0],
                 "null r1": pct([nul[1]])[0], "null r2": pct([nul[2]])[0]})
print(pd.DataFrame(rows).set_index("arm").to_string())
o_live, o_rep = median_by_round(observed["live"]), median_by_round(observed["replay"])
n_live, n_rep = median_by_round(nulls["live"]), median_by_round(nulls["replay"])
print(f"\n    observed  live − replay at round 1: {100 * (o_live[1] - o_rep[1]):+.1f}pp")
print(f"    null      live − replay at round 1: {100 * (n_live[1] - n_rep[1]):+.1f}pp")

# ================================================== 6. what averaging cannot do
print("\n" + "=" * 78)
print("6.  Exact duplicate answers, per round, persona cells.")
print("    Averaging over eight distinct numbers lands on a distinct number")
print("    almost surely. Agreeing on one value is copying, and copying is the")
print("    one convergence mechanism arithmetic cannot imitate.")
print("=" * 78)
rows = []
for arm, run_id in RUNS.items():
    rows_in = load(run_id)
    pos, seeds = positions(rows_in), seeded_agents(rows_in)
    shares = []
    for rnd in range(ROUNDS):
        per_cell = []
        for (temperature, het, item, r), said in pos.items():
            if r != rnd or het != "personas" or (temperature, het) == DEGENERATE:
                continue
            values = [v for agent, v in said.items() if agent not in seeds]
            if len(values) < 2:
                continue
            counts = pd.Series(values).value_counts()
            per_cell.append(counts.max() / len(values))
        shares.append(np.median(per_cell) if per_cell else np.nan)
    rows.append({"arm": arm, **dict(zip([f"r{r}" for r in range(ROUNDS)],
                                        pct(shares)))})
for arm in ("replay", "live"):
    nul = median_by_round(null_cv(RUNS[arm], arm, CEILING_W, want="top"))
    rows.append({"arm": f"{arm} — null (w=1)",
                 **dict(zip([f"r{r}" for r in range(ROUNDS)], pct(nul)))})
print(pd.DataFrame(rows).set_index("arm").to_string())
print("\n    Read as: the share of agents in a cell sitting on the single most")
print("    common value. Severed already sits high — these are mostly")
print("    low-temperature cells and the model repeats itself — so the number")
print("    to read is the rise from severed, and the null's row beneath it.")

# ================================================== 7. how the collapse happens
print("\n" + "=" * 78)
print("7.  The mechanism, which is where observed and null part company.")
print("    Three quarters of agents already share one value at round 0 while")
print("    the CV sits at 11%, so the spread is carried by a dissenting")
print("    minority. This asks what those dissenters do: land exactly on the")
print("    majority value, or move partway toward it as averaging requires.")
print("=" * 78)
rows = []
for arm, run_id in RUNS.items():
    rows_in = load(run_id)
    pos, seeds = positions(rows_in), seeded_agents(rows_in)
    last = 1 if arm == "probe" else ROUNDS - 1
    exact, partial, total = 0, 0, 0
    for (temperature, het, item, rnd), said in pos.items():
        if rnd != 0 or het != "personas" or (temperature, het) == DEGENERATE:
            continue
        final = pos.get((temperature, het, item, last), {})
        if not final:
            continue
        start = {a: v for a, v in said.items() if a not in seeds}
        end = {a: v for a, v in final.items() if a not in seeds}
        if len(start) < 2 or len(end) < 2:
            continue
        mode_start = pd.Series(list(start.values())).value_counts().idxmax()
        mode_end = pd.Series(list(end.values())).value_counts().idxmax()
        for agent, value in start.items():
            if value == mode_start or agent not in end:
                continue
            total += 1
            if end[agent] == mode_end:
                exact += 1
            elif end[agent] != value:
                partial += 1
    if total:
        rows.append({"arm": arm, "dissenters at r0": total,
                     "landed exactly on the majority value": f"{exact / total:.1%}",
                     "moved, but not onto it": f"{partial / total:.1%}",
                     "did not move": f"{(total - exact - partial) / total:.1%}"})
for arm in ("replay", "live"):
    trails = null_cv(RUNS[arm], arm, CEILING_W, want="trail")
    start = {k: dict(enumerate(v[0])) for k, v in trails.items()}
    end = {k: dict(enumerate(v[-1])) for k, v in trails.items()}
    exact, partial, total = dissenter_fates(start, end)
    rows.append({"arm": f"{arm} — null (w=1)", "dissenters at r0": total,
                 "landed exactly on the majority value": f"{exact / total:.1%}",
                 "moved, but not onto it": f"{partial / total:.1%}",
                 "did not move": f"{(total - exact - partial) / total:.1%}"})
print(pd.DataFrame(rows).set_index("arm").to_string())
print("\n    This is the finding, and the null's own rate is why it has to be")
print("    stated carefully. Averaging does land a dissenter exactly on the")
print("    majority value sometimes — when all eight of its neighbours already")
print("    hold that value the mean is that value — and that is the 10–17%")
print("    above. It is not zero. But agents do it at 57.4%, five times the")
print("    rate, and they skip the middle column that averaging has to pass")
print("    through. The severed arm, shown nothing, does it never.")

# ----------------------------------------------------------------- figure 14
fig, axes = plt.subplots(2, 2, figsize=(11, 7.6))
axes = axes.ravel()
rounds = np.arange(ROUNDS)

by_family = {fam: {arm: observed_cv(load(run), run, fam)
                   for arm, run in RUNS.items()}
             for fam in ("lorenz", "fermi")}

for panel, (fam, letter, note) in enumerate([
        ("lorenz", "A", "published answers"),
        ("fermi", "B", "no published answer")]):
    ax = axes[panel]
    for arm in ("severed", "replay", "live", "probe"):
        med = median_by_round(by_family[fam][arm])
        ax.plot(rounds, 100 * med, color=ARM_C[arm], marker="o", ms=5, label=arm,
                markeredgecolor=style.SURFACE, markeredgewidth=1.5)
    ax.set_xticks(rounds)
    ax.set_ylim(0, 20 if fam == "fermi" else 18)
    ax.set_yticks(range(0, 21, 2))
    ax.set_xlabel("round")
    ax.set_ylabel("median CV across agents (%)")
    ax.set_title(f"{letter}.  The six {fam.capitalize()} items — {note}")
    ax.legend(loc="upper right", framealpha=0.9, frameon=True,
              facecolor=style.SURFACE, edgecolor="none")
    ax.grid(axis="y", alpha=0.6)

axB = axes[2]
# The live null is shown seed-free. With the planted 552 in the feed the null
# rises in round 1 and the observed result looks better than it is.
null_shown = {"replay": nulls["replay"], "live": live_noseed}
for arm in ("replay", "live"):
    obs, nul = median_by_round(observed[arm]), median_by_round(null_shown[arm])
    axB.plot(rounds, 100 * obs, color=ARM_C[arm], marker="o", ms=5,
             label=f"{arm}, observed",
             markeredgecolor=style.SURFACE, markeredgewidth=1.5)
    axB.plot(rounds, 100 * nul, color=ARM_C[arm], ls="--", lw=1.5,
             label=f"{arm}, averaging null")
axB.annotate("the null gets there too,\na round or two later",
             (0.42, 0.52), xycoords="axes fraction", fontsize=7.5,
             color=style.INK2)
axB.set_xticks(rounds)
axB.set_xlabel("round")
axB.set_ylabel("median CV across agents (%)")
axB.set_title("C.  Against total deference (w = 1)")
axB.legend(loc="upper right")
axB.grid(axis="y", alpha=0.6)

# C. the mechanism — what the dissenting minority does, which is where the
# observed arms and the null genuinely differ.
axC = axes[3]
fates = pd.DataFrame(rows).set_index("arm")
order = ["severed", "replay", "live", "replay — null (w=1)", "live — null (w=1)"]
order = [o for o in order if o in fates.index]
labels = [o.replace(" — null (w=1)", "\nnull") for o in order]
cols = ["landed exactly on the majority value", "moved, but not onto it",
        "did not move"]
colours = [style.C["live"], style.C["replay"], style.MUTED]
bottom = np.zeros(len(order))
for col, colour in zip(cols, colours):
    heights = np.array([float(fates.loc[o, col].rstrip("%")) for o in order])
    axC.bar(labels, heights, bottom=bottom, color=colour, width=0.6,
            label=col if col != cols[0] else "landed exactly on it")
    bottom += heights
axC.set_ylabel("dissenting agents at round 0 (%)")
axC.set_title("D.  What the minority does")
axC.legend(loc="lower left", fontsize=7.5, frameon=True, framealpha=0.9,
           facecolor=style.SURFACE, edgecolor="none")
axC.grid(axis="y", alpha=0.6)
axC.tick_params(axis="x", labelsize=7)

fig.suptitle("The averaging null in dispersion units — observed against plain "
             "averaging over the same wiring", y=1.00, fontsize=11,
             color=style.INK)
fig.tight_layout()
out = ROOT / "figures" / "fig14_dispersion_null.png"
fig.savefig(out, bbox_inches="tight")
print(f"\nwrote {out}")
