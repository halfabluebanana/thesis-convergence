"""
Human benchmark descriptives, Tier A items.

Real data: Lorenz, Rauhut, Schweitzer & Helbing (2011, PNAS) Table 1 reports,
for each of six numeric-estimation items, the true value and three aggregates of
the pooled FIRST estimates of 144 participants: arithmetic mean, geometric mean,
and median.

A lognormal is pinned by two of those. With X lognormal(mu, sigma^2):
    geometric mean = exp(mu)
    arithmetic mean = exp(mu + sigma^2 / 2)
so  mu = ln(GM)  and  sigma^2 = 2 * (ln(AM) - ln(GM)).

The median is then a held-out check: for a lognormal it should equal the
geometric mean. How far it misses measures how much the real distribution
departs from lognormal, which is what the outlier policy has to absorb.

Outputs: figures/fig1_human_benchmark.png and a printed table.
"""
import sys, pathlib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import style
style.apply()

ROOT = pathlib.Path(__file__).resolve().parents[1]
items = pd.read_csv(ROOT / "data" / "items_tierA.csv")

items["mu"] = np.log(items.gm_first)
items["sigma"] = np.sqrt(2 * (np.log(items.am_first) - np.log(items.gm_first)))
# truth expressed in the same log units: how many sigma is truth from the crowd centre
items["log_bias"] = np.log(items.true_value) - items["mu"]
items["bias_sd"] = items["log_bias"] / items["sigma"]
# held-out check on the lognormal assumption
items["median_resid_log"] = np.log(items.median_first) - items["mu"]

pd.set_option("display.width", 160)
print("\nFitted round-1 human estimate distributions (natural-log scale)\n")
print(items[["item_id", "true_value", "gm_first", "am_first", "median_first",
             "sigma", "log_bias", "bias_sd", "median_resid_log"]]
      .round(3).to_string(index=False))
print(f"\nsigma_log  range {items.sigma.min():.2f} – {items.sigma.max():.2f}, "
      f"mean {items.sigma.mean():.2f}")
print(f"|log bias| mean {items.log_bias.abs().mean():.2f} "
      f"(= factor {np.exp(items.log_bias.abs().mean()):.2f} off truth)")
print(f"median-vs-GM residual: mean {items.median_resid_log.mean():.3f}, "
      f"max |resid| {items.median_resid_log.abs().max():.3f}")

# ---------------------------------------------------------------- figure
fig, (axA, axB) = plt.subplots(
    1, 2, figsize=(11, 4.1), gridspec_kw={"width_ratios": [1.45, 1]})

# Panel A: every item on a common axis of log10(estimate / true value)
grid = np.linspace(-3.5, 4.0, 700)
for i, r in items.iterrows():
    # density of log10(X/truth); X lognormal -> log10(X) normal
    m10 = (r.mu - np.log(r.true_value)) / np.log(10)
    s10 = r.sigma / np.log(10)
    dens = np.exp(-0.5 * ((grid - m10) / s10) ** 2) / (s10 * np.sqrt(2 * np.pi))
    axA.plot(grid, dens, color=style.C["human"], alpha=0.75, lw=1.8)
    axA.annotate(r.item_id, (m10, dens.max()), textcoords="offset points",
                 xytext=(-14 if i % 2 else 14, 2), ha="center", fontsize=7.5,
                 color=style.INK2)

axA.axvline(0, color=style.C["truth"], lw=1.6, zorder=0)
axA.annotate("true value", (0, axA.get_ylim()[1] * 0.06), xytext=(6, 0),
             textcoords="offset points", fontsize=8, color=style.C["truth"])
axA.set_xlabel("log₁₀ (estimate / true value)   —  0 = correct, +1 = 10× too high")
axA.set_ylabel("density")
axA.set_title("A.  Round-1 human estimates are wide, skewed and biased low")
axA.set_yticks([])
axA.grid(axis="x", alpha=0.6)
axA.set_xlim(-3.5, 4.0)

# Panel B: dispersion per item, against the floor the agent run has to clear
y = np.arange(len(items))[::-1]
axB.hlines(y, 0, items.sigma, color="#d8d7d1", lw=2)
axB.plot(items.sigma, y, "o", ms=8, color=style.C["human"],
         markeredgecolor=style.SURFACE, markeredgewidth=2, label="human (Lorenz 2011)")
for yy, (sig, lab) in zip(y, zip(items.sigma, items.item_id)):
    axB.annotate(f"{sig:.2f}", (sig, yy), xytext=(8, 0), textcoords="offset points",
                 fontsize=8, va="center", color=style.INK2)
axB.set_yticks(y)
axB.set_yticklabels(items.item_id)
axB.axvspan(0, 0.35, color=style.C["severed"], alpha=0.12, zorder=0)
axB.set_ylim(-1.5, len(items) - 0.4)
axB.annotate("severed-agent floor\nis expected to land\nsomewhere in here —\nstage 1 measures it",
             (0.42, -0.95), ha="left", va="center", fontsize=7.5,
             color=style.C["severed"])
axB.set_xlim(0, 3.0)
axB.set_xlabel("$\\sigma_{\\log}$  of round-1 estimates")
axB.set_title("B.  How much headroom the human study had")
axB.grid(axis="x", alpha=0.6)
axB.legend(loc="upper right")

fig.suptitle("Tier A items — human round-1 benchmark reconstructed from "
             "Lorenz et al. (2011) Table 1", y=1.02, fontsize=11.5,
             color=style.INK, ha="center")
fig.tight_layout()
out = ROOT / "figures" / "fig1_human_benchmark.png"
fig.savefig(out, bbox_inches="tight")
print(f"\nwrote {out}")

items.to_csv(ROOT / "data" / "items_tierA_fitted.csv", index=False)
