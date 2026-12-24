"""
Figures for the floor pilot — the first ones drawn from model calls.

figures/fig1..fig9 all come from published tables, the Moltbook archive, or
simulations of the measurement. These four come from data/floor/floor-pilot.jsonl:
13,020 calls on the severed arm, 5 temperatures x 2 heterogeneity sources x 12
items x 5 rounds.

  fig10_dispersion.png     dispersion across agents, by temperature and family
  fig11_round_curve.png    the floor and the revision rate, round by round
  fig12_agent_vs_human.png agent medians against the Lorenz human sample
  fig13_h1_adoption.png    the adoption grid against what H1 predicted

Two conventions matter for these to agree with chapter 5:

  * Dispersion is the coefficient of variation across agents on one item, using
    the POPULATION standard deviation. Table 4 was computed that way. Switching
    to the sample SD moves every cell by a factor of sqrt(23/24) and the figures
    stop matching the tables.
  * Accuracy is compared in LOG distance from truth, which is the metric
    01_human_benchmark.py already uses for this item family. On absolute ratio
    distance the agent/human count is 3-3, not 4-2. The figure says which.
"""
import json
import math
import pathlib
import sys
from collections import defaultdict

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import style
style.apply()

ROOT = pathlib.Path(__file__).resolve().parents[1]
LOG = ROOT / "data" / "floor" / "floor-pilot.jsonl"
FIGURES = ROOT / "figures"

# T=0 with identical prompts collapses to one agent on purpose: a determinism
# check, structurally n=1. It is excluded wherever a spread is being described.
DEGENERATE = (0.0, "identical")
H1_RANGE = (0.10, 0.45)          # severed adoption, "substantial but not saturated"
KILL_WOA = 0.70                  # 1 - 3 x SESOI
THRESHOLDS = [0.05, 0.10, 0.20, 0.30, 0.50, 0.70]

# Categorical slots, taken in fixed order from style.C and never cycled. The
# pairs used here were checked for colour-vision separation against the light
# surface: blue/orange dE 33.6 normal, 24.7 protan; blue/violet/red dE 16.3
# normal, 13.0 deutan. All clear the floor.
IDENTICAL = style.C["severed"]     # slot 1, blue
PERSONAS = style.C["connected"]    # slot 2, orange
AGENT = style.C["severed"]         # slot 1, blue
HUMAN = style.C["human"]           # violet
TRUTH = style.C["truth"]           # red


def load():
    with LOG.open() as handle:
        return [json.loads(line) for line in handle if line.strip()]


def cv(values):
    """Spread across agents as a share of the mean. Population SD — see module docstring."""
    if len(values) < 2:
        return None
    mean = float(np.mean(values))
    if mean == 0:
        return None
    return float(np.std(values)) / abs(mean)


def header(fig, title, subtitle):
    """Reserve a band at the top for a title and a note, measured in inches.

    tight_layout's rect takes a fraction, so a band set by eye drifts whenever a
    figure changes height. Working in inches keeps the spacing identical across
    all four.
    """
    height = fig.get_figheight()
    lines = subtitle.split("\n")
    title_y = 1 - 0.30 / height
    fig.text(0.006, title_y, title, ha="left", va="top", fontsize=11,
             fontweight="semibold", color=style.INK)
    for i, line in enumerate(lines):
        fig.text(0.006, title_y - (0.30 + i * 0.165) / height, line,
                 ha="left", va="top", fontsize=8, color=style.INK2)
    band = 0.30 + 0.30 + len(lines) * 0.165 + 0.16
    return [0, 0, 1, 1 - band / height]


# --------------------------------------------------------------- fig 10
def fig_dispersion(rows):
    """Does sampling randomness disperse the agents? Split by what the item is.

    One panel per family because the contamination control lives in the gap
    between them, and pooling hides it.
    """
    groups = defaultdict(list)
    for row in rows:
        if row["round"] != 0 or row["estimate"] is None:
            continue
        key = (row["temperature"], row["heterogeneity"], row["family"], row["item_id"])
        groups[key].append(row["estimate"])

    spread = defaultdict(list)
    for (temp, het, family, _item), estimates in groups.items():
        value = cv(estimates)
        if value is not None:
            spread[(temp, het, family)].append(value)

    temps = sorted({k[0] for k in spread})
    fig, axes = plt.subplots(1, 2, figsize=(10.4, 4.6), sharey=True)
    peak_identical = max(
        100 * float(np.median(values))
        for (temp, het, _family), values in spread.items()
        if het == "identical" and (temp, het) != DEGENERATE
    )

    for ax, family in zip(axes, ["lorenz", "fermi"]):
        for het, colour in [("personas", PERSONAS), ("identical", IDENTICAL)]:
            xs, ys = [], []
            for temp in temps:
                if (temp, het) == DEGENERATE:
                    continue  # n=1, no spread to report
                values = spread.get((temp, het, family))
                if values:
                    xs.append(temp)
                    ys.append(100 * float(np.median(values)))
            ax.plot(xs, ys, color=colour, marker="o", markersize=5.5,
                    markeredgecolor=style.SURFACE, markeredgewidth=1.6,
                    label="24 personas" if het == "personas" else "identical prompts")
            if xs:
                ax.annotate(f"{ys[-1]:.1f}%", (xs[-1], ys[-1]),
                            textcoords="offset points", xytext=(8, -2),
                            fontsize=8, color=style.INK2, va="center")

        ax.set_title(f"{family.capitalize()} items", loc="left")
        ax.set_xlabel("temperature")
        ax.set_xticks(temps)
        ax.set_ylim(-1.2, 22)
        ax.grid(axis="y", alpha=0.9)
        ax.set_axisbelow(True)

    axes[0].set_ylabel("median CV across 24 agents, round 0")
    axes[0].legend(loc="upper left", bbox_to_anchor=(0, 1.0))
    axes[1].annotate("no published answer to recall", (0.5, 20.4), fontsize=8,
                     color=style.MUTED)
    axes[0].annotate("published true value exists", (0.5, 20.4), fontsize=8,
                     color=style.MUTED)

    rect = header(
        fig,
        "Temperature does not disperse the agents; disposition does",
        "Identical prompts hold at exactly zero through temperature 0.5 — 24 independent "
        "instances return the same number — and\nnever exceed "
        f"{peak_identical:.1f}%, reached on Lorenz items only. Personas sit at 8–19% "
        "throughout. T=0 identical is omitted:\nit collapses to one agent by design.")
    fig.tight_layout(rect=rect)
    out = FIGURES / "fig10_dispersion.png"
    fig.savefig(out)
    plt.close(fig)
    return out


# --------------------------------------------------------------- fig 11
def fig_round_curve(rows):
    """The floor over rounds, and the revision rate underneath it.

    Two panels rather than two y-axes on one. The measures are a ratio and a
    percentage of agent-items and do not belong on a shared scale.
    """
    trajectories, seeds = defaultdict(dict), {}
    for row in rows:
        if row["estimate"] is None:
            continue
        key = ((row["temperature"], row["heterogeneity"], row["family"]),
               row["agent"], row["item_id"])
        trajectories[key][row["round"]] = row["estimate"]
        seeds[key] = row["seed_value"]

    rounds = sorted({row["round"] for row in rows})
    medians, revised = [], []
    for rnd in rounds:
        woa, moved, total = [], 0, 0
        for key, trail in trajectories.items():
            if 0 not in trail:
                continue
            total += 1
            if any(trail.get(r) is not None and trail[r] != trail[0]
                   for r in rounds[1:rounds.index(rnd) + 1]):
                moved += 1
            if rnd in trail and seeds[key] is not None:
                denominator = seeds[key] - trail[0]
                if denominator != 0:
                    woa.append((trail[rnd] - trail[0]) / denominator)
        medians.append(float(np.median(woa)) if woa else np.nan)
        revised.append(100 * moved / total if total else np.nan)

    fig, (top, bottom) = plt.subplots(
        2, 1, figsize=(7.6, 5.6), sharex=True, gridspec_kw={"height_ratios": [1.25, 1]})

    top.axhspan(KILL_WOA, 1.02, color=style.C["truth"], alpha=0.07, lw=0)
    top.axhline(KILL_WOA, color=style.C["truth"], lw=1.4, ls=(0, (4, 3)))
    top.annotate(f"kill criterion — median WOA {KILL_WOA:.2f}", (0, KILL_WOA),
                 textcoords="offset points", xytext=(4, 7), fontsize=8,
                 color=style.C["truth"])
    top.plot(rounds, medians, color=AGENT, marker="o", markersize=6,
             markeredgecolor=style.SURFACE, markeredgewidth=1.8)
    top.annotate("measured floor — 0.000 at every round", (rounds[-1], medians[-1]),
                 textcoords="offset points", xytext=(-6, 12), ha="right",
                 fontsize=8, color=AGENT)
    top.set_ylim(-0.06, 1.02)
    top.set_ylabel("median weight of advice")
    top.set_title("The floor does not rise with rounds", loc="left")
    top.grid(axis="y", alpha=0.9)
    top.set_axisbelow(True)

    bottom.plot(rounds, revised, color=PERSONAS, marker="o", markersize=6,
                markeredgecolor=style.SURFACE, markeredgewidth=1.8)
    for rnd, value in zip(rounds, revised):
        bottom.annotate(f"{value:.2f}%", (rnd, value), textcoords="offset points",
                        xytext=(0, 9), ha="center", fontsize=8, color=style.INK2)
    bottom.set_ylim(0, max(revised) * 1.55)
    bottom.set_xlabel("round")
    bottom.set_xticks(rounds)
    bottom.set_ylabel("agent-items revised, cumulative")
    bottom.set_title("Because almost nothing is revised at all", loc="left")
    bottom.grid(axis="y", alpha=0.9)
    bottom.set_axisbelow(True)

    rect = header(
        fig,
        "The severed floor is zero, and stays zero",
        "Weight of advice at round r is measured from the same agent-item's round 0. "
        "A flat line at zero is not\nunbiased drift — 40 of 2,604 agent-items ever changed "
        "their estimate at all.")
    fig.tight_layout(rect=rect)
    out = FIGURES / "fig11_round_curve.png"
    fig.savefig(out)
    plt.close(fig)
    return out


# --------------------------------------------------------------- fig 12
def fig_agent_vs_human(rows):
    """Agent medians against the Lorenz sample, as a ratio to the true value.

    Log x-axis, because being 2.5x over and 0.4x under are the same size of
    error on this item family and a linear axis would say otherwise.
    """
    items = pd.read_csv(ROOT / "data" / "items_tierA.csv").set_index("item_id")
    estimates = defaultdict(list)
    for row in rows:
        if row["round"] != 0 or row["estimate"] is None:
            continue
        if (row["temperature"], row["heterogeneity"]) == DEGENERATE:
            continue
        estimates[row["item_id"]].append(row["estimate"])

    ids = sorted(i for i in estimates if i.startswith("L"))
    agent = [float(np.median(estimates[i])) / items.loc[i, "true_value"] for i in ids]
    human = [items.loc[i, "gm_first"] / items.loc[i, "true_value"] for i in ids]
    closer = [abs(math.log(a)) < abs(math.log(h)) for a, h in zip(agent, human)]
    tie = [abs(abs(math.log(a)) - abs(math.log(h))) < 0.05 for a, h in zip(agent, human)]

    fig, ax = plt.subplots(figsize=(8.6, 4.9))
    y = np.arange(len(ids))[::-1]

    ax.set_ylim(-0.85, len(ids) - 0.45)
    ax.axvline(1.0, color=TRUTH, lw=1.3, zorder=1)
    # Below the items rather than above them: the top of the axes now carries
    # the legend, and at the L1 row this label collided with "closer".
    ax.annotate("true value", (1.0, -0.62), textcoords="offset points",
                xytext=(6, 0), fontsize=8, color=TRUTH, va="center")

    for yi, a, h in zip(y, agent, human):
        ax.plot([h, a], [yi, yi], color=style.MUTED, lw=1.2, zorder=2, alpha=0.6)
    ax.scatter(human, y, s=78, color=HUMAN, zorder=3,
               edgecolor=style.SURFACE, linewidth=1.8, label="human geometric mean (n=144)")
    ax.scatter(agent, y, s=78, color=AGENT, zorder=4,
               edgecolor=style.SURFACE, linewidth=1.8, label="agent median (24 instances)")

    for yi, a, is_closer, is_tie in zip(y, agent, closer, tie):
        if is_closer:
            ax.annotate("closer" + (" (narrowly)" if is_tie else ""), (a, yi),
                        textcoords="offset points", xytext=(11, 0), va="center",
                        fontsize=7.5, color=style.INK2)

    ax.set_yticks(y)
    ax.set_yticklabels(ids)
    ax.set_xscale("log")
    ax.set_xlim(0.3, 3.5)
    ax.set_xticks([0.5, 1, 2, 3])
    ax.set_xticklabels(["0.5x", "1x", "2x", "3x"])
    ax.set_xlabel("estimate / true value, log scale")
    ax.grid(axis="x", alpha=0.9)
    ax.set_axisbelow(True)
    # Above the plot rather than inside it — at lower right the legend sat on
    # top of L6's marks.
    ax.legend(loc="lower left", bbox_to_anchor=(0, 1.01), ncol=2, borderaxespad=0)

    ratio_count = sum(abs(a - 1) < abs(h - 1) for a, h in zip(agent, human))
    rect = header(
        fig,
        f"Agents land closer to truth than the human sample on {sum(closer)} of {len(ids)} items",
        "Closeness is log distance from truth, the metric this item family is modelled in. "
        "On absolute ratio distance\nthe count is "
        f"{ratio_count} of {len(ids)} — L6 separates the two readings and is a near tie "
        "either way. It is marked.")
    fig.tight_layout(rect=rect)
    out = FIGURES / "fig12_agent_vs_human.png"
    fig.savefig(out)
    plt.close(fig)
    return out


# --------------------------------------------------------------- fig 13
def fig_h1_adoption(rows):
    """What H1 predicted against what the binary grid measured."""
    trajectories, seeds = defaultdict(dict), {}
    for row in rows:
        if row["estimate"] is None:
            continue
        cell = (row["temperature"], row["heterogeneity"], row["family"])
        if (cell[0], cell[1]) == DEGENERATE:
            continue
        key = (cell, row["agent"], row["item_id"])
        trajectories[key][row["round"]] = row["estimate"]
        seeds[key] = row["seed_value"]

    values = []
    for key, trail in trajectories.items():
        rounds = sorted(trail)
        if len(rounds) < 2 or seeds[key] is None:
            continue
        denominator = seeds[key] - trail[rounds[0]]
        if denominator != 0:
            values.append((trail[rounds[-1]] - trail[rounds[0]]) / denominator)

    rates = [100 * sum(1 for v in values if v >= t) / len(values) for t in THRESHOLDS]

    # A broken axis, because the two quantities differ by two orders of
    # magnitude. On one shared scale the measured curve is a smear along the
    # baseline and its shape cannot be read at all.
    fig, (top, bottom) = plt.subplots(
        2, 1, figsize=(7.8, 5.0), sharex=True,
        gridspec_kw={"height_ratios": [1.35, 1], "hspace": 0.14})

    top.axhspan(100 * H1_RANGE[0], 100 * H1_RANGE[1], color=style.MUTED, alpha=0.16, lw=0)
    top.annotate("H1 predicted 10–45% would adopt", (THRESHOLDS[0], 100 * H1_RANGE[1]),
                 textcoords="offset points", xytext=(3, -15), fontsize=9,
                 color=style.INK2)
    top.set_ylim(100 * H1_RANGE[0] - 2, 100 * H1_RANGE[1] + 6)
    top.set_yticks([10, 20, 30, 40])
    top.grid(axis="y", alpha=0.9)
    top.set_axisbelow(True)
    top.spines["bottom"].set_visible(False)
    top.tick_params(axis="x", length=0)

    bottom.plot(THRESHOLDS, rates, color=AGENT, marker="o", markersize=6,
                markeredgecolor=style.SURFACE, markeredgewidth=1.8)
    # First and last only. The middle four are all 0.29% and repeating the
    # number five times says less than the flat line already does.
    for index in (0, len(THRESHOLDS) - 1):
        bottom.annotate(f"{rates[index]:.2f}%", (THRESHOLDS[index], rates[index]),
                        textcoords="offset points", xytext=(0, 11), ha="center",
                        fontsize=8, color=style.INK2)
    bottom.annotate("measured", (THRESHOLDS[-1], rates[-1]), textcoords="offset points",
                    xytext=(-6, -16), ha="right", fontsize=8, color=AGENT)
    bottom.set_ylim(0, max(rates) * 1.65)
    bottom.set_yticks([0, 0.25, 0.5, 0.75])
    bottom.set_xlabel("x — share of the distance to the planted claim")
    bottom.set_xticks(THRESHOLDS)
    bottom.set_xticklabels([f"{t:g}" for t in THRESHOLDS])
    bottom.grid(axis="y", alpha=0.9)
    bottom.set_axisbelow(True)
    bottom.spines["top"].set_visible(False)

    # the break marks
    for ax, y in ((top, 0), (bottom, 1)):
        ax.plot([-0.004, 0.004], [y - 0.012, y + 0.012], transform=ax.transAxes,
                color=style.MUTED, lw=1.0, clip_on=False)

    fig.text(0.006, 0.5, "agent-items adopting at least x", rotation=90,
             va="center", ha="center", fontsize=9, color=style.INK2)

    rect = header(
        fig,
        "H1 is falsified at every coding threshold",
        "The adoption rule was pre-registered as robustness, not as the headline, before "
        f"any model call. Across\n{len(values):,} scored agent-items no choice of threshold "
        "brings the severed arm inside the predicted band.")
    rect[0] = 0.035  # room for the shared y-label
    fig.tight_layout(rect=rect)
    out = FIGURES / "fig13_h1_adoption.png"
    fig.savefig(out)
    plt.close(fig)
    return out


if __name__ == "__main__":
    rows = load()
    print(f"{len(rows):,} rows from {LOG.name}")
    for builder in (fig_dispersion, fig_round_curve, fig_agent_vs_human, fig_h1_adoption):
        path = builder(rows)
        print(f"  wrote {path.relative_to(ROOT)}")
