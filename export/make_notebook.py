"""
Build the Colab-ready notebook for the descriptive-statistics assignment.

The notebook is deliberately self-contained: item data and plot styling are
written into cells rather than read from this repo, so it runs in Colab with
no uploads and no setup. Run this script to regenerate it after changing the
analysis scripts.

Output: export/Descriptive_Statistics_Convergence_Attribution.ipynb
"""
import pathlib
import nbformat as nbf

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "export" / "Descriptive_Statistics_Convergence_Attribution.ipynb"

nb = nbf.v4.new_notebook()
cells = []
md = lambda s: cells.append(nbf.v4.new_markdown_cell(s.strip()))
code = lambda s: cells.append(nbf.v4.new_code_cell(s.strip()))


md(r"""
# Descriptive statistics — Convergence Attribution in Agent Networks

**Adeline Setiawan (AS7429) · QMSS thesis · Adviser: Greg Eirich · 2026-10-26**

---

### The question

**When a group of LLM agents converges on the same answer, how much of that convergence is transmitted through their interactions, and how much is shared disposition inherited from a common base model?**

Studies of multi-agent LLM systems routinely report consensus, coordination and diversity collapse. Each of those reports measures

$$\text{observed convergence} = \text{baseline homogeneity} + \text{transmitted convergence}$$

and interprets the second term. Agents built from one model with one prompt begin correlated — they would produce similar answers having never exchanged a message. No published study in this area runs a disconnected baseline, so nobody has separated the two.

The design separates them experimentally: agents answer numeric estimation questions over three rounds of revision under four arms — **severed** (channel cut, the floor), **connected** (mutual visibility), **sham** (real messages from independent severed runs, nobody responding), **contrarian** (messages from the tail of that same severed corpus). The primary estimand is `connected − severed`.

### What this notebook contains, and what it does not

**No agent has been run yet.** Stage 1 (the severed arm) is a hard prerequisite for everything networked and is blocked on API access. So there are two parts here:

1. **The human benchmark** — real external data, from Lorenz et al. (2011) Table 1.
2. **A generative model of the outcome variable** — simulated, used to size the design and to check that the hypotheses are falsifiable *before* spending money. Nothing in Part 2 is a result.

Part 2 is where this week's actual finding came from.
""")

code(r"""
import numpy as np
import pandas as pd
import matplotlib as mpl
import matplotlib.pyplot as plt
from scipy.stats import norm

# Plot styling: light surface, recessive axes, fixed categorical order so a
# given arm keeps the same colour in every figure.
SURFACE, INK, INK2, MUTED = "#fcfcfb", "#0b0b0b", "#52514e", "#8a8982"
C = {
    "severed":    "#2a78d6",
    "connected":  "#eb6834",
    "sham":       "#1baf7a",
    "contrarian": "#eda100",
    "human":      "#4a3aa7",
    "truth":      "#e34948",
}

mpl.rcParams.update({
    "figure.facecolor": SURFACE, "axes.facecolor": SURFACE,
    "savefig.facecolor": SURFACE, "axes.edgecolor": MUTED,
    "axes.linewidth": 0.8, "axes.spines.top": False, "axes.spines.right": False,
    "axes.labelcolor": INK2, "axes.titlecolor": INK, "axes.titlesize": 11,
    "axes.titleweight": "semibold", "axes.labelsize": 9,
    "xtick.color": INK2, "ytick.color": INK2,
    "xtick.labelsize": 8, "ytick.labelsize": 8,
    "grid.color": "#e6e5e0", "grid.linewidth": 0.7,
    "legend.frameon": False, "legend.fontsize": 8,
    "font.family": "sans-serif",
    "font.sans-serif": ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"],
    "lines.linewidth": 2.0, "figure.dpi": 140,
})

pd.set_option("display.width", 160)
print("ready")
""")

md(r"""
---

## Part 1 — The human benchmark (real data)

Lorenz, Rauhut, Schweitzer & Helbing (2011, PNAS) had 144 participants estimate six factual quantities about Switzerland under varying amounts of social information. Table 1 of that paper reports, for each item, the true value and three aggregates of the pooled **first** estimates: arithmetic mean, geometric mean, and median.

Three aggregates is enough to recover the whole distribution and then check the recovery. For $X \sim \text{Lognormal}(\mu, \sigma^2)$:

$$\text{GM} = e^{\mu}, \qquad \text{AM} = e^{\mu + \sigma^2/2}$$

so

$$\mu = \ln(\text{GM}), \qquad \sigma = \sqrt{2\,(\ln \text{AM} - \ln \text{GM})}$$

That uses two of the three aggregates. **The median is then a held-out check** — for a lognormal it should equal the geometric mean exactly, so how far it misses measures how badly the real distribution departs from the assumption. That residual is what an outlier policy has to absorb.

These items were transcribed by hand from the published table. They are deliberately *not* model-generated: an LLM writing estimation items draws from the same distribution being measured, produces questions it already knows the answers to, and the severed floor saturates.
""")

code(r"""
# Lorenz et al. (2011) PNAS, Table 1. Pooled first estimates, n = 144.
items = pd.DataFrame([
    ("L1", "Population density of Switzerland", "people per km2",   184,   2644,  132,   130),
    ("L2", "Border length Switzerland/Italy",   "km",               734,   1959,  338,   300),
    ("L3", "New immigrants to Zurich",          "people",         10067,  26773, 8178, 10000),
    ("L4", "Murders in Switzerland 2006",       "count",            198,    838,  174,   170),
    ("L5", "Rapes in Switzerland 2006",         "count",            639,   1017,  285,   250),
    ("L6", "Assaults in Switzerland 2006",      "count",           9272, 135051, 6039,  4000),
], columns=["item_id", "question", "unit", "true_value",
            "am_first", "gm_first", "median_first"])

items["mu"]    = np.log(items.gm_first)
items["sigma"] = np.sqrt(2 * (np.log(items.am_first) - np.log(items.gm_first)))

# How far truth sits from the crowd's centre, in log units and in SDs
items["log_bias"] = np.log(items.true_value) - items["mu"]
items["bias_sd"]  = items["log_bias"] / items["sigma"]

# Held-out check: for a lognormal the median equals the geometric mean
items["median_resid_log"] = np.log(items.median_first) - items["mu"]

print("Fitted round-1 human estimate distributions (natural-log scale)\n")
print(items[["item_id", "true_value", "gm_first", "am_first", "median_first",
             "sigma", "log_bias", "bias_sd", "median_resid_log"]]
      .round(3).to_string(index=False))

print(f"\nsigma_log  range {items.sigma.min():.2f} - {items.sigma.max():.2f}, "
      f"mean {items.sigma.mean():.2f}")
print(f"|log bias| mean {items.log_bias.abs().mean():.2f} "
      f"(= factor {np.exp(items.log_bias.abs().mean()):.2f} off truth)")
print(f"median-vs-GM residual: mean {items.median_resid_log.mean():.3f}, "
      f"max |resid| {items.median_resid_log.abs().max():.3f}")
print(f"\nAM/GM ratio per item: "
      + ", ".join(f"{r.item_id} {r.am_first/r.gm_first:.0f}x" for _, r in items.iterrows()))
""")

md(r"""
### What to notice in that table

**Distributions are severely right-skewed, close to lognormal.** $\sigma_{\log}$ averages 1.95, so a one-SD estimate is roughly a factor of seven off centre. These are not tight distributions.

**The AM/GM gap is the outlier signature.** On L6 the arithmetic mean is 135,051 against a geometric mean of 6,039 — **22× apart**, from a true value of 9,272. One or two participants wrote a very large number and dragged the mean past every other observation.

This is the argument for the log transform, and it is not a stylistic preference. On raw estimates the sample mean is not a measure of the crowd; it is a measure of its most extreme member. So: analysis on logs, central tendency reported as geometric mean or median, and a trimming rule pre-registered rather than chosen after seeing agent data.

**The held-out check mostly passes, with one exception.** Median-vs-GM residuals average −0.083, which is small — the lognormal fit is reasonable. But **L6 is −0.41**: its median (4,000) sits well below its geometric mean (6,039). L6 is simultaneously the widest item ($\sigma$ = 2.49), the one with the most extreme arithmetic mean, and the worst lognormal fit. Three independent indicators point at the same item, and it should be expected to misbehave in the agent runs too.

**All six items are biased low.** `log_bias` is positive on every one — the crowd's centre sits below the truth in all six cases, by a factor of 1.56 on average. This is not a wisdom-of-crowds setting; the crowd is wrong in a consistent direction. It also sets up an unplanned comparison: if the agents are *not* biased low on the same items, that divergence is reportable in itself.

**Missing values.** None in the item table — six items, complete. The real missingness risk is downstream in the agent runs: refusals, malformed output, non-numeric answers. Structured outputs force each turn to `{"position": number, "message": string}`, which converts most of that from a parsing failure into an explicit missing value. The policy for handling it belongs in the pre-registration.
""")

code(r"""
fig, (axA, axB) = plt.subplots(1, 2, figsize=(11, 4.1),
                               gridspec_kw={"width_ratios": [1.45, 1]})

# Panel A: every item on one axis of log10(estimate / true value)
grid = np.linspace(-3.5, 4.0, 700)
for i, r in items.iterrows():
    m10 = (r.mu - np.log(r.true_value)) / np.log(10)
    s10 = r.sigma / np.log(10)
    dens = np.exp(-0.5 * ((grid - m10) / s10) ** 2) / (s10 * np.sqrt(2 * np.pi))
    axA.plot(grid, dens, color=C["human"], alpha=0.75, lw=1.8)
    axA.annotate(r.item_id, (m10, dens.max()), textcoords="offset points",
                 xytext=(-14 if i % 2 else 14, 2), ha="center",
                 fontsize=7.5, color=INK2)

axA.axvline(0, color=C["truth"], lw=1.6, zorder=0)
axA.annotate("true value", (0, axA.get_ylim()[1] * 0.06), xytext=(6, 0),
             textcoords="offset points", fontsize=8, color=C["truth"])
axA.set_xlabel("log10 (estimate / true value)   -  0 = correct, +1 = 10x too high")
axA.set_ylabel("density")
axA.set_title("A.  Round-1 human estimates are wide, skewed and biased low")
axA.set_yticks([]); axA.grid(axis="x", alpha=0.6); axA.set_xlim(-3.5, 4.0)

# Panel B: dispersion per item, against the floor the agent run has to clear
y = np.arange(len(items))[::-1]
axB.hlines(y, 0, items.sigma, color="#d8d7d1", lw=2)
axB.plot(items.sigma, y, "o", ms=8, color=C["human"],
         markeredgecolor=SURFACE, markeredgewidth=2, label="human (Lorenz 2011)")
for yy, sig in zip(y, items.sigma):
    axB.annotate(f"{sig:.2f}", (sig, yy), xytext=(8, 0),
                 textcoords="offset points", fontsize=8, va="center", color=INK2)
axB.set_yticks(y); axB.set_yticklabels(items.item_id)
axB.axvspan(0, 0.35, color=C["severed"], alpha=0.12, zorder=0)
axB.set_ylim(-1.5, len(items) - 0.4)
axB.annotate("severed-agent floor\nis expected to land\nsomewhere in here -\nstage 1 measures it",
             (0.42, -0.95), ha="left", va="center", fontsize=7.5, color=C["severed"])
axB.set_xlim(0, 3.0)
axB.set_xlabel("$\\sigma_{\\log}$  of round-1 estimates")
axB.set_title("B.  How much headroom the human study had")
axB.grid(axis="x", alpha=0.6); axB.legend(loc="upper right")

fig.suptitle("Tier A items - human round-1 benchmark reconstructed from "
             "Lorenz et al. (2011) Table 1", y=1.02, fontsize=11.5, color=INK)
fig.tight_layout()
plt.show()
""")

md(r"""
### The headroom gap — the design's main vulnerability

Panel B is the plot the thesis turns on, and right now half of it is a guess.

Humans had $\sigma_{\log} \approx 1.95$ on these items. Agents from one model at a fixed temperature will have far less. The shaded band below 0.35 is where the severed floor is *expected* to land — but that is an expectation, not a measurement.

If the floor is near zero, there is no headroom and the whole design fails for a measurement reason rather than a substantive one. Stage 1 exists to measure exactly this, and it has not run.
""")

md(r"""
---

## Part 2 — What the outcome variable looks like under a null

### The variables, and why these

**Primary outcome: $\sigma_{\log}$, the SD of log estimates across agents, computed per round.** Convergence is its reduction, $C = \sigma(\text{round }0) - \sigma(\text{round }3)$.

- **Log, not raw.** Estimates are ratio-scale and span orders of magnitude. Being 10× too high and 10× too low are symmetric errors; on a raw scale they are not. Part 1 makes this concrete.
- **Dispersion, not agreement.** A dispersion statistic has a defined value at every round, so it yields a trajectory rather than a single endpoint.
- **A difference, not a fraction.** The transmitted *fraction* was the obvious choice and is wrong: it blows up as connected convergence approaches zero, and goes negative whenever seed noise puts severed above connected — an ordinary outcome, not an error.

**Design variables:** arm (4), wiring (4), round (0–3), seed (5 per cell), item (6). Items are a replication factor, not sample size.

### The null

Since no agent data exists, here is a generative model of the measurement. It is DeGroot updating on log estimates — the weakest possible account of "agent reads peers and revises":

$$x_i(t+1) = (1-w)\,x_i(t) + w \cdot \overline{\text{shown to } i}(t) + \varepsilon, \qquad \varepsilon \sim N(0, s^2)$$

No social process of any kind. Pure arithmetic. **This is a null to beat, not a prediction.** If the real agents do nothing more interesting than averaging, this is what the logs will look like.
""")

code(r'''
RNG = np.random.default_rng(20261018)

G = 24          # agents per group
R = 3           # rounds of revision after the initial answer
K = 4           # messages shown per agent in the injection arms
S_JITTER = 0.05 # decoding noise on a revision, in log units
W = 0.25        # weight an agent puts on what it was shown
SEEDS = 5

ARMS = ["severed", "connected", "sham", "contrarian"]


def run_group(arm, sigma0, w, rng):
    """One group of G agents over R rounds. Returns sigma_log per round."""
    x = rng.normal(0.0, sigma0, G)
    traj = [x.std(ddof=1)]
    start_mean = x.mean()

    # The injection arms see a fixed feed drawn from round 0. It never updates,
    # which is what makes them yoked controls rather than participants.
    if arm == "sham":
        feed = rng.normal(0.0, sigma0, (G, K)).mean(axis=1)
    elif arm == "contrarian":
        # upper decile of the same round-0 distribution, drawn by inverse CDF
        u = rng.uniform(0.90, 1.0, (G, K))
        feed = (norm.ppf(u) * sigma0).mean(axis=1)
    else:
        feed = None

    for _ in range(R):
        if arm == "severed":
            shown, pull = x, 0.0            # no pull, jitter only
        elif arm == "connected":
            shown, pull = (x.sum() - x) / (G - 1), w   # leave-one-out mean
        else:
            shown, pull = feed, w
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


SCEN = {
    "tight floor  (s0 = 0.15)": 0.15,
    "mid floor    (s0 = 0.35)": 0.35,
    "loose floor  (s0 = 0.80)": 0.80,
}
print("defined")
''')

code(r"""
rows = []
for name, s0 in SCEN.items():
    for arm in ARMS:
        # 400 seeds to characterise the cell, not the 5 the study will run
        c = cell(arm, s0, W, 400, RNG)
        d = cell(arm, s0, W, 400, RNG, what="mean")
        rows.append(dict(scenario=name, sigma0=s0, arm=arm,
                         C_mean=c.mean(), C_sd=c.std(ddof=1), mean_shift=d.mean()))
summ = pd.DataFrame(rows)

piv = summ.pivot(index="scenario", columns="arm", values="C_mean")[ARMS]
piv["connected-severed"]      = piv.connected - piv.severed
piv["sham-severed"]           = piv["sham"] - piv.severed
piv["sham as % of connected"] = 100 * piv["sham-severed"] / piv["connected-severed"]

print("Convergence C = sigma(round 0) - sigma(round 3), in log units, w = 0.25")
print("(mechanical DeGroot averaging only - no social process of any kind)\n")
print(piv.round(3).to_string())
""")

md(r"""
### This is the week's finding

**Under plain averaging, with no social process whatsoever, the sham arm reproduces 81–85% of the connected arm's dispersion reduction.** The contrarian arm compresses dispersion about as much as sham does.

Two of my hypotheses were written as:

> **H2.** Much of the apparent influence is echo — the sham arm converges nearly as much as the connected arm.
>
> **H3.** Influence is confirmatory, not persuasive — agents move toward modal-region messages but barely toward contrarian ones.

Neither is a falsifiable test of what I care about. "Sham converges nearly as much as connected" is a prediction that **arithmetic satisfies on its own**. I would have confirmed it, written it up as evidence of echo, and been reporting the mechanics of averaging. Dispersion does not identify the mechanism.

Better to find this in a simulation than after the runs. Two fixes follow.
""")

code(r"""
shift = summ.pivot(index="scenario", columns="arm", values="mean_shift")[ARMS]
print("Group mean shift over 3 rounds, same runs, in log units.")
print("Dispersion cannot tell the contrarian arm from the sham arm; the mean can.\n")
print(shift.round(3).to_string())

sd_seed = summ[summ.arm.isin(["severed", "connected"])].groupby("scenario").C_sd.max()
mde = 2.80 * sd_seed * np.sqrt(2 / SEEDS)
print(f"\n\nBetween-seed SD of C, and the MDE for connected-severed at "
      f"{SEEDS} seeds (80% power, alpha=.05, per item):\n")
print(pd.DataFrame({"between-seed SD": sd_seed.round(3),
                    "MDE at 5 seeds": mde.round(3),
                    "true effect": piv["connected-severed"].round(3),
                    "detectable?": np.where(piv["connected-severed"] > mde,
                                            "yes", "NO")}).to_string())
""")

md(r"""
### The two fixes, both adopted

**1. Pre-register the averaging-implied value as the null, and test the excess over it.** The comparison is not sham-vs-severed; it is sham-vs-what-averaging-alone-predicts, with the predicted value computed from each cell's own round-0 dispersion. Transmission has to beat arithmetic, not beat zero.

**2. Move the contrarian test onto the group mean.** Dispersion cannot separate contrarian from sham, but the mean separates them decisively — at $\sigma_0 = 0.35$ the contrarian arm shifts the group mean by **0.353 log units** against **−0.002** for sham. The signature of pushing against a prior is a centre that moves, not a spread that narrows. This makes the group mean shift a second outcome variable, which it was not a week ago.

**And one thing that is reassuring: power is not the binding constraint.** At the mid floor the between-seed SD of $C$ is 0.035, giving an MDE of 0.061 at 5 seeds against a true effect of 0.201. Detectable at every floor simulated. The constraint is *where the floor sits*, not how many seeds get bought.
""")

code(r"""
fig, axes = plt.subplots(1, 3, figsize=(13, 3.9))

# A. why the analysis is on logs, using the human-fitted parameters for L1
mu, sig = np.log(132), 2.448
draws = RNG.lognormal(mu, sig, 5000)
axA = axes[0]
axA.hist(np.log10(draws), bins=60, color=C["human"], alpha=0.85,
         edgecolor=SURFACE, linewidth=0.4)
axA.axvline(np.log10(184), color=C["truth"], lw=1.6)
axA.annotate("true value 184", (np.log10(184), axA.get_ylim()[1] * 0.92),
             xytext=(6, 0), textcoords="offset points", fontsize=8, color=C["truth"])
q = np.percentile(draws, [50, 99])
axA.set_title("A.  Why the analysis is on log(estimate)")
axA.set_xlabel("log10 estimate, item L1"); axA.set_ylabel("count")
axA.annotate(f"median {q[0]:,.0f}\n99th pct {q[1]:,.0f}\nratio {q[1]/q[0]:,.0f}x",
             (0.03, 0.97), xycoords="axes fraction", va="top",
             fontsize=8, color=INK2)
axA.grid(axis="y", alpha=0.6)

# B & C. dispersion trajectories at two floors
for ax, (name, s0) in zip(axes[1:], [("mid floor  s0 = 0.35", 0.35),
                                     ("tight floor  s0 = 0.15", 0.15)]):
    for arm in ARMS:
        trajs = np.array([run_group(arm, s0, W, RNG)[0] for _ in range(200)])
        m = trajs.mean(axis=0)
        lo, hi = np.percentile(trajs, [10, 90], axis=0)
        r = np.arange(R + 1)
        ax.plot(r, m, color=C[arm], label=arm, marker="o", ms=5,
                markeredgecolor=SURFACE, markeredgewidth=1.5)
        ax.fill_between(r, lo, hi, color=C[arm], alpha=0.12, lw=0)
    ax.set_xticks(range(R + 1)); ax.set_xlabel("round")
    ax.set_ylabel("$\\sigma_{\\log}$ across agents")
    ax.set_ylim(0, s0 * 1.25); ax.grid(axis="y", alpha=0.6)
    ax.set_title(("B." if s0 == 0.35 else "C.") + "  " + name)
axes[1].legend(loc="lower left", ncol=2)

fig.suptitle("The outcome variable, under pure averaging with no social process "
             "(simulated - not results)", y=1.04, fontsize=11.5, color=INK)
fig.tight_layout()
plt.show()
""")

code(r"""
fig3, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.0))

# A. sampling distribution of the estimand at 5 seeds vs 20 seeds
for s0, col, lab in [(0.35, C["connected"], "s0 = 0.35"),
                     (0.15, C["severed"],   "s0 = 0.15")]:
    for nseed, ls in [(SEEDS, "-"), (20, "--")]:
        est = [cell("connected", s0, W, nseed, RNG).mean()
               - cell("severed", s0, W, nseed, RNG).mean() for _ in range(1500)]
        ax1.hist(est, bins=50, histtype="step", lw=1.8, linestyle=ls,
                 color=col, label=f"{lab}, {nseed} seeds")
ax1.axvline(0, color=MUTED, lw=1.2)
ax1.set_xlabel("estimated  connected - severed  (log units)")
ax1.set_ylabel("frequency"); ax1.set_yticks([])
ax1.set_title("A.  Where the estimate lands, run to run")
ax1.legend(loc="upper right"); ax1.grid(axis="x", alpha=0.6)

# B. MDE vs seeds, against the true effect at each floor
seeds = np.arange(3, 31)
for s0, col in [(0.80, C["contrarian"]), (0.35, C["connected"]), (0.15, C["severed"])]:
    sd = max(cell("connected", s0, W, 400, RNG).std(ddof=1),
             cell("severed", s0, W, 400, RNG).std(ddof=1))
    ax2.plot(seeds, 2.80 * sd * np.sqrt(2 / seeds), color=col, label=f"MDE, s0 = {s0}")
    true = (cell("connected", s0, W, 400, RNG).mean()
            - cell("severed", s0, W, 400, RNG).mean())
    ax2.axhline(true, color=col, ls=":", lw=1.4)
    ax2.annotate(f"true effect at s0={s0}", (29, true), ha="right", va="bottom",
                 fontsize=7.5, color=col)
ax2.axvline(SEEDS, color=MUTED, lw=1.2)
ax2.annotate("planned\n5 seeds", (SEEDS, ax2.get_ylim()[1] * 0.82),
             xytext=(6, 0), textcoords="offset points", fontsize=8, color=INK2)
ax2.set_xlabel("seeds per cell"); ax2.set_ylabel("minimum detectable effect (log units)")
ax2.set_title("B.  Seeds needed, one item at a time")
ax2.legend(loc="upper right"); ax2.grid(alpha=0.6)

fig3.suptitle("Design sensitivity for the primary estimand (simulated - not results)",
              y=1.03, fontsize=11.5, color=INK)
fig3.tight_layout()
plt.show()
""")

md(r"""
---

## Other issues, and what is next

### Potential issues

- **The null is weak, and real agents may not average.** An agent may anchor on a round number, or adopt a peer's exact value outright. Discrete copying would show up as mass at exact duplicate positions, which averaging never produces — so the proportion of exact-duplicate positions per round goes in as a planned check, not just dispersion.
- **The MDE is optimistic.** Power was computed under the null's own variance. Real between-seed variance in LLM output could be considerably larger, and the planned 5 seeds should be treated as a floor pending Stage 1's measured value.
- **Contamination.** The model may know these published values. If every severed agent answers 184, $\sigma_0$ collapses and there is no headroom. The screening criterion is therefore not *does the model know this* but *does the severed arm leave usable dispersion* — items that fail get dropped, and the number dropped gets reported.
- **Six items is thin** as a replication factor. Enough to show a result holds in several settings, not enough for item-level moderation claims.
- **A correction carried forward:** the true value for Swiss population density is **184**, not 219. The 219 figure is wrong in the 5 Oct presentation and the 13 Oct write-up; both need fixing.

### Next step

1. **Gating read — one day, no compute.** Do *Diversity Collapse* (ACL 2026) or GUARDIAN (NeurIPS 2025) already run a disconnected baseline? A central claim of the literature review depends on the answer, and so does the design.
2. **Get API access and run Stage 1 severed.** Sweep temperature, measure where the floor actually lands, screen items on realised dispersion, and check whether the tail has enough spread to supply a contrarian arm at all. Everything networked is blocked behind this.
3. **Redraw Part 1 panel B with the measured severed floor on it.** Human dispersion against agent dispersion on the same items is the comparison the thesis turns on, and the agent half is currently a shaded guess.
4. **Pre-register,** dated and committed, before anything networked runs: working temperature, the averaging-implied null, the mean-shift specification for the contrarian test, sampling rules, missingness policy, trimming rule, primary measure and multiplicity correction.

---

### References

Becker, J., Brackbill, D., & Centola, D. (2017). Network dynamics of social influence in the wisdom of crowds. *PNAS*, 114(26).

Lorenz, J., Rauhut, H., Schweitzer, F., & Helbing, D. (2011). How social influence can undermine the wisdom of crowd effect. *PNAS*, 108(22), 9020–9025.

Manski, C. F. (1993). Identification of endogenous social effects: the reflection problem. *Review of Economic Studies*, 60(3).

Shalizi, C. R., & Thomas, A. C. (2011). Homophily and contagion are generically confounded in observational social network studies. *Sociological Methods & Research*, 40(2).
""")

nb["cells"] = cells
nb["metadata"] = {
    "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
    "language_info": {"name": "python"},
    "colab": {"provenance": [], "toc_visible": True},
}

OUT.parent.mkdir(exist_ok=True)
nbf.write(nb, OUT)
print(f"wrote {OUT}  ({len(cells)} cells)")
