"""
The averaging null, ported to the registered arms and the registered outcome.

NOTHING HERE IS A RESULT. No agent has been run. This is 02_design_descriptives
rewritten after two design changes that left it stranded:

  arms     severed / connected / sham / contrarian  ->  severed / replay / live
  outcome  dispersion across agents                 ->  Weight of Advice toward
                                                        a seeded claim

Those are not cosmetic. The October finding — that mechanical averaging alone
reproduced 81-85% of the connected arm's dispersion reduction — is a statement
about dispersion, and dispersion is no longer the primary outcome. This script
asks the same question in the units the study actually registers.

The generative model is unchanged, because the point of a null is to be the
weakest account of "agent reads peers and revises" that anyone could propose:

    x_i(t+1) = (1-w) x_i(t) + w * mean(shown to i at t) + eps,  eps ~ N(0, s^2)

What differs between arms is only what "shown to i" is:

    severed   nothing. The agent sees its own previous answer and no more, which
              is what the built harness does (harness/tasks.py, build_user).
    replay    the mean of K positions harvested from a severed run at the same
              round. Yoked, and COLD: severed agents are never shown the seeded
              claim, so no replayed message carries it.
    live      the mean of the agent's graph neighbours' current positions. One
              agent holds the seeded claim (build_v8_deck.py, "Seed: give the
              claim to one agent").

The cold replay feed is the whole reason this port was worth running. Under a
dispersion outcome, averaging K messages tightens the target as sigma0^2 / K and
manufactures convergence with no influence. Under Weight of Advice the same feed
pulls agents toward the cold centre, which is not where the seed is -- so the
mechanical confound that wrecked the dispersion design may not transfer. This
script measures whether it does.

Outputs: figures/fig7_woa_null.png, and four tables on stdout.
"""
import sys, pathlib
import numpy as np
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import style
style.apply()

ROOT = pathlib.Path(__file__).resolve().parents[1]
RNG = np.random.default_rng(20261205)

G = 24           # agents per run, as registered
K = 8            # messages shown per agent, and the graph degree
R = 5            # pilot rounds: one initial answer and four revisions
W = 0.25         # weight an agent puts on what it was shown
S_JITTER = 0.05  # decoding noise on a revision, in log units
SEED_LOG = np.log(3.0)   # seeded claim: three times the anchor (3.8, line 28)

RUNS = 10        # replicates per arm, as registered
CHAR = 400       # runs used to characterise a quantity rather than to test it

# The six binary coding rules the pre-registration carries as robustness.
THRESHOLDS = [0.05, 0.10, 0.20, 0.30, 0.50, 0.70]
KILL_WOA = 0.70  # study is dead above this in the severed arm (3.8.6)
SESOI = 0.10     # 10 points of WOA (3.8.5)

ARMS = ["severed", "replay", "live"]
# style.C has no key for the current arm names. Reuse the fixed palette slots so
# this figure sits beside fig2 and fig4 without a new colour appearing.
ARM_C = {"severed": style.C["severed"],
         "replay": style.C["sham"],
         "live": style.C["connected"]}

GRAPH = nx.watts_strogatz_graph(G, K, p=0.0, seed=11)   # clustered, as fig4
NBRS = [list(GRAPH.neighbors(i)) for i in range(G)]


def severed_trajectory(sigma0, rng):
    """A severed run, kept in full because replay is yoked to it round by round."""
    x = rng.normal(0.0, sigma0, G)
    traj = [x.copy()]
    for _ in range(R):
        x = x + rng.normal(0, S_JITTER, G)   # no pull: jitter is the only motion
        traj.append(x.copy())
    return np.array(traj)                     # (R+1, G)


def run_arm(arm, sigma0, rng, seed_holds=True):
    """One run. Returns per-agent WOA at every round, excluding the seeded agent."""
    x = rng.normal(0.0, sigma0, G)
    initial = x.copy()
    if arm == "live":
        x[0] = SEED_LOG                       # the planted claim
    recording = severed_trajectory(sigma0, rng) if arm == "replay" else None

    per_round = [x.copy()]
    for t in range(R):
        if arm == "severed":
            shown, pull = x, 0.0
        elif arm == "replay":
            # K positions drawn from the severed recording at this round. Cold:
            # nothing in here has ever been shown the seeded claim.
            picks = rng.integers(0, G, (G, K))
            shown = recording[t + 1][picks].mean(axis=1)
            pull = W
        else:
            shown = np.array([x[NBRS[i]].mean() for i in range(G)])
            pull = W
        x = (1 - pull) * x + pull * shown + rng.normal(0, S_JITTER, G)
        if arm == "live" and seed_holds:
            x[0] = SEED_LOG                   # a committed source, not a convert
        per_round.append(x.copy())

    per_round = np.array(per_round)
    denom = SEED_LOG - initial
    # Undefined when the seeded claim is where the agent already was (3.8, 105).
    usable = np.abs(denom) > 1e-6
    if arm == "live":
        usable[0] = False                     # the seeded agent is not a subject
    woa = (per_round - initial) / denom
    return woa[:, usable]                     # (R+1, n_usable)


def median_woa(arm, sigma0, runs, rng, seed_holds=True, at_round=R):
    return np.array([np.median(run_arm(arm, sigma0, rng, seed_holds)[at_round])
                     for _ in range(runs)])


SCEN = {"tight floor  (σ₀ = 0.15)": 0.15,
        "mid floor    (σ₀ = 0.35)": 0.35,
        "loose floor  (σ₀ = 0.80)": 0.80}

print(__doc__.split("Outputs:")[0].strip()[:0] or "", end="")
print("\n" + "=" * 78)
print("1.  Median Weight of Advice by arm, at round %d, %d characterising runs" % (R, CHAR))
print("=" * 78)

rows = []
for name, s0 in SCEN.items():
    for arm in ARMS:
        m = median_woa(arm, s0, CHAR, RNG)
        rows.append(dict(scenario=name, arm=arm, woa=m.mean(), sd=m.std(ddof=1)))
tab1 = pd.DataFrame(rows).pivot(index="scenario", columns="arm", values="woa")[ARMS]
print(tab1.round(4).to_string())

print("\n" + "=" * 78)
print("2.  The three subtractions, in percentage points of WOA")
print("    Exposure share is the WOA analogue of October's 81-85%% dispersion figure.")
print("=" * 78)

rows = []
for name, s0 in SCEN.items():
    for holds, lab in [(True, "seed holds"), (False, "seed may convert")]:
        sev = median_woa("severed", s0, CHAR, RNG, holds).mean()
        rep = median_woa("replay", s0, CHAR, RNG, holds).mean()
        liv = median_woa("live", s0, CHAR, RNG, holds).mean()
        channel = liv - sev
        rows.append({
            "scenario": name, "seeded agent": lab,
            "replay−severed": 100 * (rep - sev),
            "live−replay": 100 * (liv - rep),
            "live−severed": 100 * channel,
            "exposure share %": 100 * (rep - sev) / channel if abs(channel) > 1e-9 else np.nan,
        })
tab2 = pd.DataFrame(rows).set_index(["scenario", "seeded agent"])
print(tab2.round(2).to_string())

print("\n" + "=" * 78)
print("3.  Does each contrast clear the 10pp SESOI at the registered %d runs per arm?" % RUNS)
print("=" * 78)

rows = []
for name, s0 in SCEN.items():
    sev = median_woa("severed", s0, CHAR, RNG)
    rep = median_woa("replay", s0, CHAR, RNG)
    liv = median_woa("live", s0, CHAR, RNG)
    for lab, a, b in [("replay−severed", rep, sev), ("live−replay", liv, rep)]:
        effect = 100 * (a.mean() - b.mean())
        sd = 100 * max(a.std(ddof=1), b.std(ddof=1))
        mde = 2.80 * sd * np.sqrt(2 / RUNS)
        rows.append({"scenario": name, "contrast": lab,
                     "effect pp": effect, "between-run SD pp": sd,
                     "MDE at %d runs" % RUNS: mde,
                     "detectable?": "yes" if abs(effect) > mde else "NO",
                     "vs SESOI": "above" if abs(effect) > 100 * SESOI else "below"})
tab3 = pd.DataFrame(rows)
print(tab3.set_index(["scenario", "contrast"]).round(2).to_string())

print("\n" + "=" * 78)
print("4.  Adoption share by coding threshold — severed arm, round %d" % R)
print("    The floor is not one number. This is why the threshold is registered.")
print("=" * 78)

rows = []
for name, s0 in SCEN.items():
    woas = np.concatenate([run_arm("severed", s0, RNG)[R] for _ in range(CHAR)])
    rows.append({"scenario": name, "median WOA": np.median(woas),
                 **{f"@{t:g}": (woas >= t).mean() for t in THRESHOLDS}})
tab4 = pd.DataFrame(rows)
print(tab4.set_index("scenario").round(3).to_string())

# ------------------------------------------------------------------ figure 7
fig, axes = plt.subplots(1, 3, figsize=(13, 3.9))

# A. the three arms over rounds, at the mid floor
axA = axes[0]
for arm in ARMS:
    t = np.array([[np.median(run_arm(arm, 0.35, RNG)[r]) for r in range(R + 1)]
                  for _ in range(200)])
    m, (lo, hi) = t.mean(axis=0), np.percentile(t, [10, 90], axis=0)
    axA.plot(range(R + 1), m, color=ARM_C[arm], label=arm, marker="o", ms=5,
             markeredgecolor=style.SURFACE, markeredgewidth=1.5)
    axA.fill_between(range(R + 1), lo, hi, color=ARM_C[arm], alpha=0.12, lw=0)
# The kill line is at 0.70 and every arm sits near zero. Drawing it here would
# flatten the panel to nothing, so it is stated instead and shown in C.
axA.annotate("all three arms sit far below the 0.70 kill line",
             (0.03, 0.04), xycoords="axes fraction", fontsize=7.5,
             color=style.INK2)
axA.set_xticks(range(R + 1)); axA.set_xlabel("round")
axA.set_ylabel("median Weight of Advice")
axA.set_title("A.  The arms, at σ₀ = 0.35")
axA.legend(loc="upper left"); axA.grid(axis="y", alpha=0.6)

# B. exposure share: what October's 81-85% becomes in WOA units
axB = axes[1]
shares, labels = [], []
for name, s0 in SCEN.items():
    sev = median_woa("severed", s0, CHAR, RNG).mean()
    rep = median_woa("replay", s0, CHAR, RNG).mean()
    liv = median_woa("live", s0, CHAR, RNG).mean()
    shares.append(100 * (rep - sev) / (liv - sev))
    labels.append(name.split("(")[0].strip())
axB.bar(labels, shares, color=ARM_C["replay"], width=0.55)
axB.axhspan(81, 85, color=style.C["contrarian"], alpha=0.20, lw=0)
axB.annotate("October, on dispersion: 81–85%", (0.97, 83), xycoords=("axes fraction", "data"),
             ha="right", va="center", fontsize=7.5, color=style.INK2)
axB.set_ylabel("replay−severed as % of live−severed")
axB.set_title("B.  Exposure share, dispersion vs WOA")
axB.grid(axis="y", alpha=0.6)

# C. the floor against rounds, with the kill line
axC = axes[2]
for (name, s0), ls in zip(SCEN.items(), ["-", "--", ":"]):
    f = [median_woa("severed", s0, 150, RNG, at_round=r).mean() for r in range(R + 1)]
    axC.plot(range(R + 1), f, label=name.split("(")[0].strip(),
             color=ARM_C["severed"], ls=ls)
axC.axhline(KILL_WOA, color=style.C["truth"], lw=1.3, ls="--")
axC.annotate("kill at 0.70", (R, KILL_WOA), ha="right", va="bottom",
             fontsize=7.5, color=style.C["truth"])
# The answer is no, and that matters: §3.8.1a calls the rise "mechanical", but
# averaging with symmetric noise does not produce one. A rising floor needs
# systematic drift, which this null does not contain and the pilot must measure.
axC.annotate("flat — symmetric averaging alone\nproduces no rising floor",
             (0.03, 0.30), xycoords="axes fraction", fontsize=7.5,
             color=style.INK2)
axC.set_xticks(range(R + 1)); axC.set_xlabel("round")
axC.set_ylabel("median severed WOA")
axC.set_title("C.  Does the floor rise with rounds?")
axC.legend(loc="upper left"); axC.grid(axis="y", alpha=0.6)

fig.suptitle("The averaging null in registered units — severed / replay / live, "
             "Weight of Advice (simulated — not results)",
             y=1.04, fontsize=11.5, color=style.INK)
fig.tight_layout()
fig.savefig(ROOT / "figures" / "fig7_woa_null.png", bbox_inches="tight")
print(f"\nwrote {ROOT/'figures'/'fig7_woa_null.png'}")

# ----------------------------------------------------- figure 8: the deck cut
# Three panels chosen for the design deck rather than the appendix: what the
# outcome switch bought (A), what the coding rule costs (B), and whether ten
# runs can see the contrast the thesis rests on (C).
# Plain labels for the deck. "tight/mid/loose floor" is shorthand for how far
# apart agents' first answers are before anyone has read anything.
SHORT = ["close together", "in between", "far apart"]

fig8, (bA, bB, bC) = plt.subplots(1, 3, figsize=(13, 2.95))

# A. exposure share, against the dispersion-era figure it replaces
shares = [tab2.loc[(n, "seed holds"), "exposure share %"] for n in SCEN]
bars = bA.bar(SHORT, shares, color=ARM_C["replay"], width=0.55)
bA.axhspan(81, 85, color=style.C["contrarian"], alpha=0.22, lw=0)
bA.annotate("old measure, October: 81–85%", (0.97, 83),
            xycoords=("axes fraction", "data"), ha="right", va="center",
            fontsize=7.5, color=style.INK2)
bA.axhline(0, color=style.MUTED, lw=0.9)
for rect, v in zip(bars, shares):
    bA.annotate(f"{v:.0f}%", (rect.get_x() + rect.get_width() / 2, v),
                ha="center", va="bottom" if v >= 0 else "top",
                fontsize=8, color=style.INK)
bA.set_ylim(-20, 92)
bA.set_ylabel("share of the gap that is not influence (%)")
bA.set_title("A.  Fake movement almost disappears")
bA.grid(axis="y", alpha=0.6)

# B. the coding rule, with temperature held still
for (name, _), ls, short in zip(SCEN.items(), ["-", "--", ":"], SHORT):
    ys = [tab4.loc[tab4.scenario == name, f"@{t:g}"].iloc[0] * 100 for t in THRESHOLDS]
    bB.plot(THRESHOLDS, ys, marker="o", ms=4, ls=ls, color=ARM_C["severed"],
            label=short, markeredgecolor=style.SURFACE, markeredgewidth=1.0)
bB.set_xlabel("how much movement counts as adoption")
bB.set_ylabel("agents who heard nothing, scored\nas adopters (%)")
bB.set_title("B.  Where you draw the line sets the floor")
bB.legend(loc="upper right")
bB.grid(alpha=0.6)

# C. can ten runs see live − replay?
eff = [tab3[(tab3.scenario == n) & (tab3.contrast == "live−replay")]["effect pp"].iloc[0]
       for n in SCEN]
mde = [tab3[(tab3.scenario == n) & (tab3.contrast == "live−replay")][f"MDE at {RUNS} runs"].iloc[0]
       for n in SCEN]
pos = np.arange(len(SHORT))
bC.bar(pos - 0.19, eff, width=0.36, color=ARM_C["live"],
       label="gap from averaging alone")
bC.bar(pos + 0.19, mde, width=0.36, color=style.MUTED, alpha=0.55,
       label=f"smallest gap {RUNS} runs can detect")
bC.axhline(100 * SESOI, color=style.C["truth"], lw=1.3, ls="--")
bC.annotate("the 10-point gap we care about", (0.02, 100 * SESOI),
            xycoords=("axes fraction", "data"), ha="left", va="bottom",
            fontsize=7.5, color=style.C["truth"])
bC.set_xticks(pos); bC.set_xticklabels(SHORT)
bC.set_xlabel("how far apart agents start")
bC.set_ylabel("points of movement toward the claim")
bC.set_title("C.  Ten runs may be too few to see it")
bC.legend(loc="upper left")
bC.grid(axis="y", alpha=0.6)

fig8.suptitle("What plain averaging alone would produce (simulated — not results)",
              y=1.05, fontsize=11.5, color=style.INK)
fig8.tight_layout()
fig8.savefig(ROOT / "figures" / "fig8_null_deck.png", bbox_inches="tight")
print(f"wrote {ROOT/'figures'/'fig8_null_deck.png'}")
