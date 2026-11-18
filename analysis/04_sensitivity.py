"""
Sensitivity of the DeGroot null to its own free parameters.

02_design_descriptives.py fixes the updating weight at w = 0.25 and the decoding
noise at 0.05, then reports three conclusions:

  1. sham reproduces 81-85% of the connected arm's dispersion reduction
  2. dispersion cannot separate contrarian from sham, but the group mean can
  3. connected - severed is detectable at 5 seeds

All three are conditional on those two numbers, neither of which is measured.
This script sweeps them, plus the number of messages shown (K), and asks which
conclusions survive and which are artefacts of the defaults.

NOTHING HERE IS A RESULT. No agent has been run.

Outputs: figures/fig5_sensitivity.png and a printed table.
"""
import sys
import pathlib

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import norm

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import style
style.apply()

ROOT = pathlib.Path(__file__).resolve().parents[1]
RNG = np.random.default_rng(20261118)

G = 24      # agents per group
R = 3       # rounds of revision
REPS = 600  # independent groups per cell, to characterise the cell

ARMS = ["severed", "connected", "sham", "contrarian"]

W_DEFAULT, EPS_DEFAULT, K_DEFAULT, S0_DEFAULT = 0.25, 0.05, 4, 0.35
W_GRID = np.array([0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.40, 0.50])
EPS_GRID = np.array([0.0, 0.025, 0.05, 0.10, 0.20])
K_GRID = np.array([1, 2, 4, 8])
S0_GRID = np.array([0.15, 0.35, 0.80])


def simulate(arm, sigma0, w, eps, k, reps, rng):
    """Vectorised over reps. Returns (C per rep, mean shift per rep)."""
    x = rng.normal(0.0, sigma0, (reps, G))
    sigma_start = x.std(axis=1, ddof=1)
    mean_start = x.mean(axis=1)

    if arm == "sham":
        feed = rng.normal(0.0, sigma0, (reps, G, k)).mean(axis=2)
    elif arm == "contrarian":
        u = rng.uniform(0.90, 1.0, (reps, G, k))
        feed = (norm.ppf(u) * sigma0).mean(axis=2)
    else:
        feed = None

    for _ in range(R):
        if arm == "severed":
            shown, pull = x, 0.0
        elif arm == "connected":
            shown = (x.sum(axis=1, keepdims=True) - x) / (G - 1)
            pull = w
        else:
            shown, pull = feed, w
        x = (1 - pull) * x + pull * shown + rng.normal(0, eps, (reps, G))

    return sigma_start - x.std(axis=1, ddof=1), x.mean(axis=1) - mean_start


def cell(sigma0=S0_DEFAULT, w=W_DEFAULT, eps=EPS_DEFAULT, k=K_DEFAULT,
         reps=REPS, rng=RNG):
    """All four arms at one parameter setting."""
    out = {}
    for arm in ARMS:
        c, d = simulate(arm, sigma0, w, eps, k, reps, rng)
        out[arm] = dict(C=c.mean(), C_sd=c.std(ddof=1), shift=d.mean())
    conn = out["connected"]["C"] - out["severed"]["C"]
    sham = out["sham"]["C"] - out["severed"]["C"]
    sd = max(out["connected"]["C_sd"], out["severed"]["C_sd"])
    return dict(
        transmitted=conn,
        sham_excess=sham,
        sham_pct=100 * sham / conn if abs(conn) > 1e-9 else np.nan,
        shift_contrarian=out["contrarian"]["shift"],
        shift_sham=out["sham"]["shift"],
        mde5=2.80 * sd * np.sqrt(2 / 5),
    )


# ------------------------------------------------------------------ sweeps
rows = []
for s0 in S0_GRID:
    for w in W_GRID:
        rows.append(dict(sweep="w", sigma0=s0, w=w, eps=EPS_DEFAULT,
                         k=K_DEFAULT, **cell(sigma0=s0, w=w)))
for s0 in S0_GRID:
    for eps in EPS_GRID:
        rows.append(dict(sweep="eps", sigma0=s0, w=W_DEFAULT, eps=eps,
                         k=K_DEFAULT, **cell(sigma0=s0, eps=eps)))
for k in K_GRID:
    for w in W_GRID:
        rows.append(dict(sweep="k", sigma0=S0_DEFAULT, w=w, eps=EPS_DEFAULT,
                         k=k, **cell(w=w, k=k)))
sens = pd.DataFrame(rows)
sens.to_csv(ROOT / "data" / "sensitivity_grid.csv", index=False)

w_sweep = sens[sens.sweep == "w"]
eps_sweep = sens[sens.sweep == "eps"]
k_sweep = sens[sens.sweep == "k"]

pd.set_option("display.width", 170)
print("\n" + "=" * 78)
print("1. Does 'sham reproduces most of connected' survive the updating weight?")
print("=" * 78)
print(w_sweep.pivot(index="w", columns="sigma0", values="sham_pct")
      .round(1).to_string())
print(f"\n   range across the whole w x sigma0 grid: "
      f"{w_sweep.sham_pct.min():.1f}% to {w_sweep.sham_pct.max():.1f}%")

print("\n" + "=" * 78)
print("2. Does it survive the decoding noise?")
print("=" * 78)
print(eps_sweep.pivot(index="eps", columns="sigma0", values="sham_pct")
      .round(1).to_string())

print("\n" + "=" * 78)
print("3. Does it survive the number of messages shown?  (K was never varied)")
print("=" * 78)
print(k_sweep.pivot(index="w", columns="k", values="sham_pct")
      .round(1).to_string())

print("\n" + "=" * 78)
print("4. Does the contrarian/sham separation on the MEAN survive?  (this is H3)")
print("=" * 78)
sep = w_sweep[w_sweep.sigma0 == S0_DEFAULT][
    ["w", "shift_contrarian", "shift_sham"]].copy()
sep["gap"] = sep.shift_contrarian - sep.shift_sham
print(sep.round(3).to_string(index=False))

print("\n" + "=" * 78)
print("5. Is connected - severed still detectable at 5 seeds?")
print("=" * 78)
det = w_sweep[["sigma0", "w", "transmitted", "mde5"]].copy()
det["detectable"] = np.where(det.transmitted > det.mde5, "yes", "NO")
print(det.pivot(index="w", columns="sigma0", values="detectable").to_string())

# ------------------------------------------------------------------- figure
fig, axes = plt.subplots(1, 4, figsize=(15.5, 3.9))

axA = axes[0]
for s0 in S0_GRID:
    d = w_sweep[w_sweep.sigma0 == s0]
    axA.plot(d.w, d.sham_pct, marker="o", ms=4, label=f"σ₀ = {s0}")
axA.axvline(W_DEFAULT, color=style.MUTED, lw=1.1, ls=":")
axA.annotate("default\nw = 0.25", (W_DEFAULT, 20), xytext=(5, 0),
             textcoords="offset points", fontsize=7.5, color=style.INK2)
axA.set_xlabel("updating weight  w")
axA.set_ylabel("sham as % of connected")
axA.set_title("A.  Stable in w")
axA.set_ylim(0, 105)
axA.legend(fontsize=7.5)
axA.grid(alpha=0.6)

axB = axes[1]
for s0 in S0_GRID:
    d = eps_sweep[eps_sweep.sigma0 == s0]
    axB.plot(d.eps, d.sham_pct, marker="o", ms=4, label=f"σ₀ = {s0}")
axB.axvline(EPS_DEFAULT, color=style.MUTED, lw=1.1, ls=":")
axB.set_xlabel("decoding noise  ε")
axB.set_ylabel("sham as % of connected")
axB.set_title("B.  Stable in ε")
axB.set_ylim(0, 105)
axB.grid(alpha=0.6)

axC = axes[2]
for k in K_GRID:
    d = k_sweep[k_sweep.k == k]
    axC.plot(d.w, d.sham_pct, marker="o", ms=4, label=f"K = {k}")
axC.set_xlabel("updating weight  w")
axC.set_ylabel("sham as % of connected")
axC.set_title("C.  NOT stable in K")
axC.set_ylim(0, 105)
axC.legend(fontsize=7.5, title="messages shown", title_fontsize=7.5)
axC.grid(alpha=0.6)

axD = axes[3]
d = w_sweep[w_sweep.sigma0 == S0_DEFAULT]
axD.plot(d.w, d.shift_contrarian, marker="o", ms=4,
         color=style.C["contrarian"], label="contrarian")
axD.plot(d.w, d.shift_sham, marker="o", ms=4, color=style.C["sham"],
         label="sham")
axD.axhline(0, color=style.MUTED, lw=1.0)
axD.set_xlabel("updating weight  w")
axD.set_ylabel("group mean shift (log units)")
axD.set_title("D.  H3 separates at every w")
axD.legend(fontsize=7.5)
axD.grid(alpha=0.6)

fig.suptitle("Sensitivity of the DeGroot null to its free parameters "
             "(simulated — not results)", y=1.04, fontsize=11.5, color=style.INK)
fig.tight_layout()
out = ROOT / "figures" / "fig5_sensitivity.png"
fig.savefig(out, bbox_inches="tight")
print(f"\nwrote {out}")
print(f"wrote {ROOT / 'data' / 'sensitivity_grid.csv'}")
