"""The three arms, drawn.

Replaces fig4_wiring for the deck. That figure showed four WIRINGS — severed,
sparse-random, clustered, dense — and three of them are not run. The contrast
the design actually makes is between three ARMS on one wiring, and nothing
drew that.

Same 24 agents, same clustered ring lattice at degree eight, same circular
layout in every panel, so the only thing that changes is what reaches an agent:

    severed   nothing reaches it
    replay    recorded answers reach it; nothing it writes reaches anyone
    live      answers reach it and its own answers reach its neighbours

One agent is focal in each panel. Drawing all 96 edges makes the arrowheads
illegible at deck size, and the asymmetry between replay and live is only
visible on a single agent's links anyway.

Output: figures/fig9_arms.png, on the deck's black ground.
"""
import pathlib

import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
from matplotlib.patches import FancyArrowPatch

ROOT = pathlib.Path(__file__).resolve().parents[1]

# The deck's palette, not style.py's light surface.
BLACK = "#000000"
BRIGHT = "#FFFFFF"
INK = "#EAE9EA"
MUTED = "#A6A6A6"
EDGE = "#4A4A4A"
HILITE = "#E4B363"

G_SIZE = 24      # agents per run, as registered
K = 8            # graph degree, as registered (3.8.1)
FOCAL = 0        # the agent whose links are drawn
SEED = 6         # the agent given the planted claim, in the live arm only

GRAPH = nx.watts_strogatz_graph(G_SIZE, K, p=0.0, seed=11)
POS = {i: (np.cos(2 * np.pi * i / G_SIZE - np.pi / 2),
           np.sin(2 * np.pi * i / G_SIZE - np.pi / 2)) for i in range(G_SIZE)}

NEIGHBOURS = sorted(GRAPH.neighbors(FOCAL))


def arrow(ax, src, dst, colour, style="-", width=1.3, shrink=7):
    """One directed link, drawn short of both nodes so the heads stay readable."""
    ax.add_patch(FancyArrowPatch(
        POS[src], POS[dst], arrowstyle="-|>", mutation_scale=9,
        color=colour, linewidth=width, linestyle=style,
        shrinkA=shrink, shrinkB=shrink, zorder=2))


def panel(ax, title, caption, mode):
    ax.set_facecolor(BLACK)

    # The wiring itself, present in every arm. In severed it is drawn as what
    # the arm removes rather than omitted, so the three panels stay comparable.
    if mode == "severed":
        nx.draw_networkx_edges(GRAPH, POS, ax=ax, edge_color="#1E1E1E",
                               width=0.6, style="dotted")
    else:
        nx.draw_networkx_edges(GRAPH, POS, ax=ax, edge_color=EDGE,
                               width=0.5, alpha=0.5)

    if mode == "replay":
        # Recorded answers arrive. Nothing the focal agent writes leaves it.
        for v in NEIGHBOURS:
            arrow(ax, v, FOCAL, INK, style=(0, (3, 2)))
    elif mode == "live":
        for v in NEIGHBOURS:
            arrow(ax, v, FOCAL, INK)
            arrow(ax, FOCAL, v, HILITE)

    sizes = [58] * G_SIZE
    colours = [BRIGHT] * G_SIZE
    sizes[FOCAL] = 150
    if mode == "live":
        colours[SEED] = HILITE
        sizes[SEED] = 110
    nx.draw_networkx_nodes(GRAPH, POS, ax=ax, node_size=sizes,
                           node_color=colours, edgecolors=BLACK, linewidths=1.2)

    ax.set_title(title, color=BRIGHT, fontsize=15, fontfamily="Georgia", pad=16)
    ax.text(0.5, -0.04, caption, transform=ax.transAxes, ha="center", va="top",
            color=INK, fontsize=9.5, linespacing=1.5)
    ax.set_xlim(-1.3, 1.3)
    ax.set_ylim(-1.35, 1.3)
    ax.set_aspect("equal")
    ax.axis("off")


fig, axes = plt.subplots(1, 3, figsize=(11.6, 4.1))
fig.patch.set_facecolor(BLACK)

panel(axes[0], "Severed", "No messages at all.\nWhatever agreement appears here "
                          "is the floor.", "severed")
panel(axes[1], "Replay", "Recorded answers arrive; nothing it writes\nreaches "
                         "anyone. Adds exposure.", "replay")
panel(axes[2], "Live", "Answers arrive and its own answers leave.\nAdds "
                       "responsiveness.", "live")

fig.text(0.5, 0.045,
         "one agent's links shown  ·  white in = what reaches it  ·  "
         "amber out = what leaves it  ·  amber node = the seeded agent",
         ha="center", color=MUTED, fontsize=8.5, fontfamily="monospace")

# No bbox_inches="tight" here: it recomputes the bounding box and overrides
# these margins, which stacks the captions and the legend on top of each other.
fig.subplots_adjust(left=0.01, right=0.99, top=0.88, bottom=0.26, wspace=0.06)
out = ROOT / "figures" / "fig9_arms.png"
fig.savefig(out, facecolor=BLACK, dpi=200)

print(f"focal agent {FOCAL}, degree {GRAPH.degree(FOCAL)}, "
      f"neighbours {NEIGHBOURS}")
print(f"seeded agent {SEED} is {nx.shortest_path_length(GRAPH, SEED, FOCAL)} "
      f"hop(s) from the focal agent")
print(f"graph: {GRAPH.number_of_edges()} edges, diameter "
      f"{nx.diameter(GRAPH)}, C = {nx.average_clustering(GRAPH):.3f}")
print(f"wrote {out}")
