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
from matplotlib.patches import Rectangle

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




def stability_vs_reproducibility():
    """What the single-agent cell does and does not establish."""
    style.apply()
    fig, (top, bot) = plt.subplots(2, 1, figsize=(7.6, 5.4),
                                   gridspec_kw={"hspace": 0.08})

    def box(ax, x, label, solid):
        ax.add_patch(Rectangle(
            (x - 0.42, -0.34), 0.84, 0.68,
            facecolor="#eef3ef" if solid else style.SURFACE,
            edgecolor=BASE if solid else style.MUTED,
            linewidth=1.3 if solid else 1.0,
            linestyle="-" if solid else (0, (3, 2)),
            zorder=2))
        ax.text(x, 0, label, ha="center", va="center",
                fontsize=12 if solid else 13,
                color=style.INK if solid else style.MUTED,
                weight="medium" if solid else "normal")

    for i in range(5):
        box(top, i, "100", True)
        if i < 4:
            top.annotate("", xy=(i + 0.58, 0), xytext=(i + 0.44, 0),
                         arrowprops=dict(arrowstyle="-|>", color=style.INK2,
                                         linewidth=1.4, mutation_scale=11))
        top.text(i, 0.62, f"Round {i}", ha="center", fontsize=9,
                 color=style.INK2)

    labels = ["Agent 1", "Agent 2", "Agent 3", "Agent 4", "Agent 24"]
    for i, lab in enumerate(labels):
        box(bot, i, "100" if i == 0 else "?", i == 0)
        bot.text(i, 0.62, lab, ha="center", fontsize=9, color=style.INK2)

    for ax, title, sub in [
        (top, "Within-agent stability — observed",
         "One agent, repeated revision opportunities. It retains its answer "
         "across rounds."),
        (bot, "Between-agent reproducibility — not tested in these cells",
         "Separate agents, identical initial instructions. Whether "
         "independently instantiated\nagents produce the same answer was "
         "never measured, because only one was run."),
    ]:
        ax.set_xlim(-0.75, 4.75)
        ax.set_ylim(-1.05, 0.95)
        ax.axis("off")
        ax.set_aspect("equal", adjustable="box")
        ax.text(-0.75, 0.88, title, ha="left", fontsize=9.5,
                color=style.INK, weight="semibold")
        ax.text(-0.75, -0.52, sub, ha="left", va="top", fontsize=7.5,
                color=style.MUTED)

    fig.subplots_adjust(top=0.97, bottom=0.03, left=0.04, right=0.98)
    fig.savefig(os.path.join(OUT, "fig18_stability_vs_reproducibility.png"))
    plt.close(fig)


def agent_slot_grid():
    """Population size in every cell of the grid, by arm."""
    style.apply()
    fig, (left, right) = plt.subplots(1, 2, figsize=(7.6, 5.2))
    temps = ["1.0", "0.7", "0.5", "0.3", "0.0"]

    def cell(ax, cx, cy, n, highlight):
        ax.add_patch(Rectangle(
            (cx, cy), 1.5, 0.84,
            facecolor="#fdf6e8" if highlight else style.SURFACE,
            edgecolor=ACCENT if highlight else "#dcdbd5",
            linewidth=1.2 if highlight else 0.9, zorder=1))
        colour = ACCENT if highlight else style.MUTED
        if n == 1:
            ax.scatter([cx + 0.75], [cy + 0.42], s=34, color=colour, zorder=3)
        else:
            for r in range(4):
                for c in range(6):
                    ax.scatter([cx + 0.22 + c * 0.22], [cy + 0.17 + r * 0.17],
                               s=11, color=colour, zorder=3)

    for ax, arms, collapses, total in [
        (left, "Severed  /  Replay  /  Probe", True, "217"),
        (right, "Live", False, "240"),
    ]:
        for row, t in enumerate(temps):
            for col, het in enumerate(["Identical", "Personas"]):
                degenerate = (t == "0.0" and het == "Identical")
                n = 1 if (degenerate and collapses) else 24
                cell(ax, col * 1.7, row * 1.0, n, degenerate)
            ax.text(-0.22, row * 1.0 + 0.42, t, ha="right", va="center",
                    fontsize=8.5, color=style.INK2)
        for col, het in enumerate(["Identical", "Personas"]):
            ax.text(col * 1.7 + 0.75, 5.12, het, ha="center", fontsize=9,
                    color=style.INK2)
        ax.text(-0.22, 5.52, arms, ha="left", fontsize=9.5, color=style.INK,
                weight="semibold")
        ax.text(-0.22, -0.55, total, ha="left", fontsize=15, color=style.INK,
                weight="semibold")
        ax.text(-0.22, -0.92, "agent-slots per arm", ha="left", fontsize=8,
                color=style.MUTED)
        ax.set_xlim(-0.75, 3.4)
        ax.set_ylim(-1.15, 5.85)
        ax.axis("off")
        ax.set_aspect("equal", adjustable="box")

    fig.text(0.5, 0.035,
             "Each dot is an instantiated agent. The highlighted cell is the one "
             "condition whose population size differs between arms.\nIn the replay "
             "arm that cell also receives no peer feed, because the source run's "
             "matching cell holds a single agent.",
             ha="center", fontsize=7.5, color=style.MUTED)
    fig.subplots_adjust(top=0.98, bottom=0.14, left=0.04, right=0.98,
                        wspace=0.1)
    fig.savefig(os.path.join(OUT, "fig19_agent_slot_grid.png"))
    plt.close(fig)


def live_minus_replay():
    """What the live - replay contrast actually compares."""
    style.apply()
    fig, ax = plt.subplots(figsize=(7.6, 4.3))

    rows = [
        ("Reciprocity",
         "its answers reach no one", "its answers reach its neighbours"),
        ("Message provenance",
         "recorded from a severed run,\nnever produced in response",
         "produced inside the conversation"),
        ("The planted claim",
         "absent from the feed", "present, injected at round 0"),
    ]

    for i, (prop, rep, liv) in enumerate(rows):
        y = 2 - i
        ax.text(-0.05, y + 0.1, prop, ha="right", va="center", fontsize=9,
                color=style.INK, weight="semibold")
        for x, text, present in [(0.12, rep, False), (1.42, liv, True)]:
            ax.add_patch(Rectangle(
                (x, y - 0.26), 1.18, 0.72,
                facecolor="#fdf1ea" if present else style.SURFACE,
                edgecolor=ACCENT if present else style.MUTED,
                linewidth=1.2 if present else 0.9,
                linestyle="-" if present else (0, (3, 2)), zorder=1))
            ax.text(x + 0.59, y + 0.1, text, ha="center", va="center",
                    fontsize=7.6,
                    color=style.INK if present else style.MUTED)

    for x, lab, colour in [(0.71, "Replay", style.MUTED),
                           (2.01, "Live", ACCENT)]:
        ax.text(x, 2.72, lab, ha="center", fontsize=10.5, color=colour,
                weight="semibold")

    ax.annotate("", xy=(2.68, -0.26), xytext=(2.68, 2.46),
                arrowprops=dict(arrowstyle="-", color=BASE, linewidth=1.3))
    for yy in (-0.26, 2.46):
        ax.annotate("", xy=(2.60, yy), xytext=(2.68, yy),
                    arrowprops=dict(arrowstyle="-", color=BASE,
                                    linewidth=1.3))
    ax.text(2.78, 1.1,
            "H3 bounds all three\ntogether at ±0.10 WOA,\nnot reciprocity "
            "alone",
            ha="left", va="center", fontsize=8, color=BASE)

    ax.set_xlim(-1.08, 4.1)
    ax.set_ylim(-0.75, 3.05)
    ax.axis("off")
    fig.text(0.5, 0.955,
             "The live − replay contrast changes three things at once",
             ha="center", fontsize=11, color=style.INK, weight="semibold")
    fig.text(0.5, 0.035,
             "Because the replay feed is harvested from severed runs, it is "
             "both unresponsive and unseeded. Yoking it to a live run "
             "instead\nwould leave reciprocity as the only difference — "
             "§7.3, decision 1.",
             ha="center", fontsize=7.5, color=style.MUTED)
    fig.subplots_adjust(top=0.88, bottom=0.14, left=0.02, right=0.98)
    fig.savefig(os.path.join(OUT, "fig20_live_minus_replay.png"))
    plt.close(fig)


if __name__ == "__main__":
    mode_distinction()
    woa_geometry()
    stability_vs_reproducibility()
    agent_slot_grid()
    live_minus_replay()
    print("wrote fig16 fig17 fig18 fig19 fig20")
