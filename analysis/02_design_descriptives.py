"""
Design-stage descriptives for the agent experiment.

NOTHING HERE IS A RESULT. No agent has been run. This is a generative model of
the measurement, used to answer three questions before any money is spent:

  1. What does the outcome variable look like, and what transform does it need?
  2. How big does the transmitted effect have to be before 5 seeds can see it?
  3. Does the sham arm move for a reason that has nothing to do with influence?

The generative model is DeGroot updating on log estimates — the weakest possible
model of "agent reads peers and revises". Each agent keeps weight (1-w) on its
own last position and puts w on the mean of what it was shown, plus decoding
noise. If the real agents do nothing more interesting than averaging, this is
what the logs will look like. That makes it a null to beat, not a prediction.

    x_i(t+1) = (1-w) x_i(t) + w * mean(shown to i at t) + eps,  eps ~ N(0, s_j^2)

Arms differ only in what "shown to i" is:
    severed     nothing (no term)
    connected   the other agents' current positions
    sham        k fixed draws from the round-0 distribution, which never update
    contrarian  k fixed draws from the upper tail of the round-0 distribution

Outputs: figures/fig2_outcome_variable.png, figures/fig3_power.png
"""
import sys, pathlib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import style
style.apply()

ROOT = pathlib.Path(__file__).resolve().parents[1]
RNG = np.random.default_rng(20261018)

G = 24          # agents per group
R = 3           # rounds of revision after the initial answer
K = 4           # messages shown per agent in the injection arms
S_JITTER = 0.05 # decoding noise on a revision, in log units

ARMS = ["severed", "connected", "sham", "contrarian"]


def run_group(arm, sigma0, w, rng):
    """One group of G agents over R rounds. Returns sigma_log per round."""
    x = rng.normal(0.0, sigma0, G)
    traj = [x.std(ddof=1)]
    start_mean = x.mean()

    if arm == "sham":
        feed = rng.normal(0.0, sigma0, (G, K)).mean(axis=1)
    elif arm == "contrarian":
        # upper decile of the same round-0 distribution, drawn by inverse CDF
        from scipy.stats import norm
        u = rng.uniform(0.90, 1.0, (G, K))
        feed = (norm.ppf(u) * sigma0).mean(axis=1)
    else:
        feed = None

    for _ in range(R):
        if arm == "severed":
            shown = x                               # no pull, jitter only
            pull = 0.0
        elif arm == "connected":
            shown = (x.sum() - x) / (G - 1)         # leave-one-out mean
            pull = w
        else:
            shown = feed
            pull = w
        x = (1 - pull) * x + pull * shown + rng.normal(0, S_JITTER, G)
        traj.append(x.std(ddof=1))
    return np.array(traj), x.mean() - start_mean


def cell(arm, sigma0, w, seeds, rng, what="C"):
    """Per seed: C = sigma(round 0) - sigma(final), or the group mean shift."""
    out = []
    for _ in range(seeds):
        t, dmean = run_group(arm, sigma0, w, rng)
        out.append(t[0] - t[-1] if what == "C" else dmean)
    return np.array(out)


# --------------------------------------------------------------- scenarios
SCEN = {
    "tight floor  (σ₀ = 0.15)": 0.15,
    "mid floor    (σ₀ = 0.35)": 0.35,
    "loose floor  (σ₀ = 0.80)": 0.80,
}
W = 0.25
SEEDS = 5

rows = []
for name, s0 in SCEN.items():
    for arm in ARMS:
        c = cell(arm, s0, W, 400, RNG)   # 400 seeds to characterise, not 5
        d = cell(arm, s0, W, 400, RNG, what="mean")
        rows.append(dict(scenario=name, sigma0=s0, arm=arm,
                         C_mean=c.mean(), C_sd=c.std(ddof=1),
                         mean_shift=d.mean()))
summ = pd.DataFrame(rows)

piv = summ.pivot(index="scenario", columns="arm", values="C_mean")
piv = piv[ARMS]
piv["connected−severed"] = piv.connected - piv.severed
piv["sham−severed"] = piv["sham"] - piv.severed
piv["sham as % of connected"] = 100 * piv["sham−severed"] / piv["connected−severed"]

print("\nConvergence C = σ(round 0) − σ(round 3), in log units, w = 0.25")
print("(mechanical DeGroot averaging only — no social process of any kind)\n")
print(piv.round(3).to_string())

shift = summ.pivot(index="scenario", columns="arm", values="mean_shift")[ARMS]
print("\nGroup mean shift over 3 rounds, same runs, in log units.")
print("Dispersion cannot tell the contrarian arm from the sham arm; "
      "the mean can.\n")
print(shift.round(3).to_string())

# between-seed noise and the minimum detectable effect at 5 seeds
sd_seed = summ[summ.arm.isin(["severed", "connected"])].groupby("scenario").C_sd.max()
mde = 2.80 * sd_seed * np.sqrt(2 / SEEDS)
print("\nBetween-seed SD of C, and the MDE for connected−severed at "
      f"{SEEDS} seeds (80% power, α=.05, per item):\n")
print(pd.DataFrame({"between-seed SD": sd_seed.round(3),
                    "MDE at 5 seeds": mde.round(3),
                    "true effect": piv["connected−severed"].round(3),
                    "detectable?": np.where(piv["connected−severed"] > mde,
                                            "yes", "NO")}).to_string())

# ---------------------------------------------------- fig 2: the variable
fig, axes = plt.subplots(1, 3, figsize=(13, 3.9))

# A. raw vs log, one item, round 0, using the human-fitted parameters for L1
mu, sig = np.log(132), 2.448
draws = RNG.lognormal(mu, sig, 5000)
axA = axes[0]
axA.hist(np.log10(draws), bins=60, color=style.C["human"], alpha=0.85,
         edgecolor=style.SURFACE, linewidth=0.4)
axA.axvline(np.log10(184), color=style.C["truth"], lw=1.6)
axA.annotate("true value 184", (np.log10(184), axA.get_ylim()[1] * 0.92),
             xytext=(6, 0), textcoords="offset points", fontsize=8,
             color=style.C["truth"])
q = np.percentile(draws, [50, 99])
axA.set_title("A.  Why the analysis is on log(estimate)")
axA.set_xlabel("log₁₀ estimate, item L1")
axA.set_ylabel("count")
axA.annotate(f"median {q[0]:,.0f}\n99th pct {q[1]:,.0f}\n"
             f"ratio {q[1]/q[0]:,.0f}×",
             (0.03, 0.97), xycoords="axes fraction", va="top", fontsize=8,
             color=style.INK2)
axA.grid(axis="y", alpha=0.6)

# B & C. dispersion trajectories at two floors
for ax, (name, s0) in zip(axes[1:], [("mid floor  σ₀ = 0.35", 0.35),
                                     ("tight floor  σ₀ = 0.15", 0.15)]):
    for arm in ARMS:
        trajs = np.array([run_group(arm, s0, W, RNG)[0] for _ in range(200)])
        m = trajs.mean(axis=0)
        lo, hi = np.percentile(trajs, [10, 90], axis=0)
        r = np.arange(R + 1)
        ax.plot(r, m, color=style.C[arm], label=arm, marker="o", ms=5,
                markeredgecolor=style.SURFACE, markeredgewidth=1.5)
        ax.fill_between(r, lo, hi, color=style.C[arm], alpha=0.12, lw=0)
    ax.set_xticks(range(R + 1))
    ax.set_xlabel("round")
    ax.set_ylabel("$\\sigma_{\\log}$ across agents")
    ax.set_ylim(0, s0 * 1.25)
    ax.grid(axis="y", alpha=0.6)
    ax.set_title(("B." if s0 == 0.35 else "C.") + "  " + name)
axes[1].legend(loc="lower left", ncol=2)

fig.suptitle("The outcome variable, under pure averaging with no social process "
             "(simulated — not results)", y=1.04, fontsize=11.5, color=style.INK)
fig.tight_layout()
fig.savefig(ROOT / "figures" / "fig2_outcome_variable.png", bbox_inches="tight")

# ---------------------------------------------------- fig 3: power / MDE
fig3, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.0))

# A. sampling distribution of the estimand at 5 seeds vs 20 seeds
for s0, col, lab in [(0.35, style.C["connected"], "σ₀ = 0.35"),
                     (0.15, style.C["severed"], "σ₀ = 0.15")]:
    for nseed, ls in [(SEEDS, "-"), (20, "--")]:
        est = [cell("connected", s0, W, nseed, RNG).mean()
               - cell("severed", s0, W, nseed, RNG).mean() for _ in range(1500)]
        ax1.hist(est, bins=50, histtype="step", lw=1.8, linestyle=ls,
                 color=col, label=f"{lab}, {nseed} seeds")
ax1.axvline(0, color=style.MUTED, lw=1.2)
ax1.set_xlabel("estimated  connected − severed  (log units)")
ax1.set_ylabel("frequency")
ax1.set_yticks([])
ax1.set_title("A.  Where the estimate lands, run to run")
ax1.legend(loc="upper right")
ax1.grid(axis="x", alpha=0.6)

# B. MDE vs seeds, against the true effect at each floor
seeds = np.arange(3, 31)
for s0, col in [(0.80, style.C["contrarian"]), (0.35, style.C["connected"]),
                (0.15, style.C["severed"])]:
    sd = max(cell("connected", s0, W, 400, RNG).std(ddof=1),
             cell("severed", s0, W, 400, RNG).std(ddof=1))
    ax2.plot(seeds, 2.80 * sd * np.sqrt(2 / seeds), color=col,
             label=f"MDE, σ₀ = {s0}")
    true = (cell("connected", s0, W, 400, RNG).mean()
            - cell("severed", s0, W, 400, RNG).mean())
    ax2.axhline(true, color=col, ls=":", lw=1.4)
    ax2.annotate(f"true effect at σ₀={s0}", (29, true), ha="right",
                 va="bottom", fontsize=7.5, color=col)
ax2.axvline(SEEDS, color=style.MUTED, lw=1.2)
ax2.annotate("planned\n5 seeds", (SEEDS, ax2.get_ylim()[1] * 0.82),
             xytext=(6, 0), textcoords="offset points", fontsize=8,
             color=style.INK2)
ax2.set_xlabel("seeds per cell")
ax2.set_ylabel("minimum detectable effect (log units)")
ax2.set_title("B.  Seeds needed, one item at a time")
ax2.legend(loc="upper right")
ax2.grid(alpha=0.6)

fig3.suptitle("Design sensitivity for the primary estimand "
              "(simulated — not results)", y=1.03, fontsize=11.5, color=style.INK)
fig3.tight_layout()
fig3.savefig(ROOT / "figures" / "fig3_power.png", bbox_inches="tight")
print(f"\nwrote figures to {ROOT/'figures'}")
