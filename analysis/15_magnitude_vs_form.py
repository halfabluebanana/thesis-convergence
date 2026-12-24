"""Magnitude against form: what the averaging null reproduces and what it does not.

Both pairs are the live arm, persona cells, and both are already printed in the
thesis. The dispersion pair is Table D.1, computed by 11_dispersion_null.py: the
observed arm and the seed-free null both start at 10.7% and the observed arm ends
at 1.0% against the null's 0.9%. The adoption pair is Table 2, computed by
12_capitulation_target.py: 195 of 340 initial dissenters land on the terminal mode
against 35 of 340 under the null.

This figure states the two side by side because the argument depends on holding
them together, which Figure 7 asks the reader to assemble from two of its panels.
"""
import sys
from pathlib import Path

import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).parent))
import style

style.apply()

ROOT = Path(__file__).resolve().parents[1]

ROUND0 = 10.7          # median dispersion at round 0, live persona cells
DISPERSION = (1.0, 0.9)      # observed, seed-free null — Table D.1
ADOPTION = (57.4, 10.3)      # observed, null — Table 2
ADOPTION_N = (195, 35, 340)  # observed count, null count, dissenters

OBSERVED = style.C["live"]
BENCHMARK = style.C["human"]   # the Dara data-track grey, a measure not an arm

fig, (axA, axB) = plt.subplots(1, 2, figsize=(7.6, 3.4))

bars = axA.bar(["observed", "averaging\nbenchmark"], DISPERSION,
               color=[OBSERVED, BENCHMARK], width=0.55)
axA.axhline(ROUND0, color=style.MUTED, lw=1.0, ls=(0, (4, 3)))
axA.text(-0.45, ROUND0 + 0.3, f"round 0: {ROUND0}%", ha="left", va="bottom",
         fontsize=style.FS["small"], color=style.INK2)
axA.set_ylim(0, 12)
axA.set_ylabel("median dispersion at round 4 (%)")
axA.set_title("A.  Magnitude — the benchmark reproduces it")
for b, v in zip(bars, DISPERSION):
    axA.text(b.get_x() + b.get_width() / 2, v + 0.35, f"{v}%", ha="center",
             fontsize=style.FS["annot"], color=style.INK)

bars = axB.bar(["observed", "averaging\nbenchmark"], ADOPTION,
               color=[OBSERVED, BENCHMARK], width=0.55)
axB.set_ylim(0, 70)
axB.set_ylabel("dissenters reaching the terminal mode (%)")
axB.set_title("B.  Form — it does not")
for b, v, n in zip(bars, ADOPTION, ADOPTION_N[:2]):
    axB.text(b.get_x() + b.get_width() / 2, v + 2.0,
             f"{v}%\n{n} of {ADOPTION_N[2]}", ha="center",
             fontsize=style.FS["annot"], color=style.INK)

for ax in (axA, axB):
    ax.grid(axis="y", alpha=0.6)
    ax.tick_params(axis="x", labelsize=style.FS["tick"])

fig.suptitle("The live arm against the averaging benchmark, persona cells",
             y=1.00, fontsize=style.FS["suptitle"], color=style.INK)
fig.tight_layout()
out = ROOT / "figures" / "fig21_magnitude_vs_form.png"
fig.savefig(out, bbox_inches="tight")
print(out)
