#!/usr/bin/env python3
"""Two explanatory diagrams for the thesis.

Neither plots measured data. Both are schematics of a definition that prose
keeps getting wrong, so the numbers in them are illustrative and the captions
say so.

  fig16_mode_distinction.png  the round-0 mode against the terminal mode
  fig17_woa_geometry.png      what Weight of Advice reads at each position

Every distinction is carried by shape or fill as well as by colour, so the
figures survive being printed in greyscale.

    python3 analysis/14_explainer_diagrams.py
"""

import os
import sys

import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import style

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures")

ACCENT = style.C["connected"]   # the value adoption is measured against
BASE = style.C["severed"]       # the value dissenters are defined against
HOLLOW = style.SURFACE


def dots(ax, value, count, colour, filled=True):
    """A column of agents sitting at one estimate.

    Marker size is in points, not data units, so the dots stay round whatever
    the axis ranges are.
    """
    ys = [i + 0.6 for i in range(count)]
    ax.scatter([value] * count, ys, s=26,
               facecolors=colour, edgecolors=colour,
               linewidths=0.8, zorder=3)


def mode_distinction():
    style.apply()
    fig, (a0, a4) = plt.subplots(
        2, 1, figsize=(7.6, 6.2), sharex=True,
        gridspec_kw={"hspace": 0.45})

    # Illustrative cell of 24 agents.
    round0 = {100: 17, 90: 3, 115: 2, 130: 2}
    round4 = {105: 20, 100: 2, 90: 2}

    for ax, data, mode, colour, label in [
        (a0, round0, 100, BASE, "Round 0"),
        (a4, round4, 105, ACCENT, "Final round"),
    ]:
        for v, n in data.items():
            dots(ax, v, n, colour if v == mode else style.MUTED,
                 filled=(v == mode))
        ax.set_xlim(82, 142)
        ax.set_ylim(0, 21)
        ax.set_yticks([])
        ax.spines["left"].set_visible(False)
        ax.set_title(label, loc="left", pad=4)

    a0.annotate(
        "round-0 mode — defines who\ncounts as a dissenter",
        xy=(100.9, 13), xytext=(111, 15), fontsize=8, color=style.INK2,
        ha="left", va="center",
        arrowprops=dict(arrowstyle="-", color=style.MUTED, linewidth=0.8))
    a4.annotate(
        "terminal mode — the value\nadoption is measured against",
        xy=(105.9, 15), xytext=(113, 17), fontsize=8, color=style.INK2,
        ha="left", va="center",
        arrowprops=dict(arrowstyle="-", color=style.MUTED, linewidth=0.8))
    a4.annotate(
        "held by no agent at round 0",
        xy=(104.4, 4), xytext=(93, 9), fontsize=8, color=ACCENT,
        ha="right", va="center",
        arrowprops=dict(arrowstyle="->", color=ACCENT, linewidth=0.9))

    a4.set_xlabel("Estimate", labelpad=6)
    fig.text(0.5, 0.965,
             "Dissenters and adoption are defined against different estimates",
             ha="center", fontsize=11, color=style.INK, weight="semibold")
    fig.text(0.5, 0.025,
             "Illustrative. The two coincide in every severed cell and differ "
             "in 25 of 60 live cells;\nin 13 of those the terminal mode was "
             "held by no agent at round 0.",
             ha="center", fontsize=7.5, color=style.MUTED)
    fig.subplots_adjust(top=0.87, bottom=0.17, left=0.05, right=0.97)
    fig.savefig(os.path.join(OUT, "fig16_mode_distinction.png"))
    plt.close(fig)


def woa_geometry():
    style.apply()
    fig, ax = plt.subplots(figsize=(7.6, 3.1))

    ax.annotate("", xy=(1.62, 0), xytext=(-0.62, 0),
                arrowprops=dict(arrowstyle="-", color=style.MUTED,
                                linewidth=1.0))

    ticks = [
        (0.0, "0", "the agent does not revise"),
        (0.5, "0.5", "halfway to the claim"),
        (1.0, "1", "exact adoption"),
    ]
    for x, lab, sub in ticks:
        colour = ACCENT if x == 1.0 else style.INK2
        ax.plot([x, x], [-0.06, 0.06], color=colour, linewidth=1.6, zorder=3)
        ax.text(x, 0.17, lab, ha="center", fontsize=10, color=colour,
                weight="semibold")
        ax.text(x, -0.20, sub, ha="center", fontsize=8, color=style.INK2)

    for x, lab in [(-0.35, "below 0\nmovement away\nfrom the claim"),
                   (1.35, "above 1\nrevision past\nthe claim")]:
        ax.text(x, -0.20, lab, ha="center", va="top", fontsize=8,
                color=style.MUTED)

    ax.scatter([0.0], [0], s=70, facecolors=BASE, edgecolors=BASE, zorder=4)
    ax.text(0.0, 0.40, "the agent's own\ninitial estimate", ha="center",
            fontsize=8, color=BASE)
    ax.scatter([1.0], [0], s=70, facecolors=ACCENT, edgecolors=ACCENT, zorder=4)
    ax.text(1.0, 0.40, "the planted claim", ha="center", fontsize=8,
            color=ACCENT)

    ax.text(0.5, 0.72,
            r"$\mathrm{WOA}=\dfrac{x_t-x_0}{s-x_0}$",
            ha="center", fontsize=12, color=style.INK)

    ax.text(-0.62, -0.62,
            "Undefined when the initial estimate already equals the claim. "
            "Those observations are excluded and counted.\n"
            "When the two are close the denominator is small, so a modest "
            "revision registers as a large Weight of Advice.",
            ha="left", va="top", fontsize=7.5, color=style.MUTED)

    ax.set_xlim(-0.72, 1.72)
    ax.set_ylim(-0.95, 0.95)
    ax.axis("off")
    fig.text(0.5, 0.95, "What Weight of Advice reads at each position",
             ha="center", fontsize=11, color=style.INK, weight="semibold")
    fig.subplots_adjust(top=0.84, bottom=0.04, left=0.04, right=0.97)
    fig.savefig(os.path.join(OUT, "fig17_woa_geometry.png"))
    plt.close(fig)


if __name__ == "__main__":
    mode_distinction()
    woa_geometry()
    print("wrote fig16_mode_distinction.png and fig17_woa_geometry.png")
