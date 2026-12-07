"""
The four wiring conditions, drawn.

Same 24 agents in every panel, same circular layout, so the only thing that
changes between panels is which pairs can see each other. Sparse-random and
clustered carry the SAME number of edges and differ only in how redundant the
exposure is — that contrast is what simple-versus-complex contagion predicts on.

Output: figures/fig4_wiring.png, on the deck's black ground.
"""
import pathlib

import matplotlib.pyplot as plt
import networkx as nx
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]

BLACK = "#000000"
BRIGHT = "#FFFFFF"
INK = "#EAE9EA"
MUTED = "#A6A6A6"
EDGE = "#6E6E6E"
HILITE = "#E4B363"

G_SIZE = 24          # agents per group
K = 8                # mean degree for the two density-matched levels
SEED = 11            # fixed so the panel is reproducible


def ring_lattice(n, k):
    """Each node joined to its k/2 nearest neighbours on each side."""
    return nx.watts_strogatz_graph(n, k, p=0.0, seed=SEED)


def sparse_random(n, k):
    """Same degree, rewired at random: matched density, clustering destroyed."""
    return nx.random_regular_graph(k, n, seed=SEED)


panels = [
    ("Severed", nx.empty_graph(G_SIZE), "k = 0", "No edges. The floor.", None),
    ("Sparse random", sparse_random(G_SIZE, K), f"k = {K}",
     "Matched density, low redundancy.", 0),
    ("Clustered", ring_lattice(G_SIZE, K), f"k = {K}",
     "Matched density, high redundancy.", 0),
    ("Dense", nx.complete_graph(G_SIZE), f"k = {G_SIZE - 1}",
     "Everyone sees everyone.", None),
]

# circular layout, shared across panels so the eye compares shape not position
pos = {i: (np.cos(2 * np.pi * i / G_SIZE - np.pi / 2),
           np.sin(2 * np.pi * i / G_SIZE - np.pi / 2)) for i in range(G_SIZE)}

fig, axes = plt.subplots(1, 4, figsize=(13.2, 3.6))
fig.patch.set_facecolor(BLACK)

for ax, (name, g, degree, caption, focal) in zip(axes, panels):
    ax.set_facecolor(BLACK)
    nx.draw_networkx_edges(g, pos, ax=ax, edge_color=EDGE, width=0.7, alpha=0.75)
    if focal is not None:
        # One agent's neighbourhood. The spokes are its exposure; the links
        # BETWEEN its neighbours are redundancy, and that is the whole contrast
        # between sparse-random and clustered at the same degree.
        nbrs = list(g.neighbors(focal))
        spokes = [(focal, v) for v in nbrs]
        among = [(u, v) for u in nbrs for v in nbrs if u < v and g.has_edge(u, v)]
        nx.draw_networkx_edges(g, pos, ax=ax, edgelist=spokes,
                               edge_color=INK, width=1.4, alpha=1.0)
        nx.draw_networkx_edges(g, pos, ax=ax, edgelist=among,
                               edge_color=HILITE, width=2.4, alpha=1.0)
        ax.text(0.5, 1.0, f"{len(among)} link{'' if len(among) == 1 else 's'} "
                          f"among its {len(nbrs)} neighbours",
                transform=ax.transAxes, ha="center", va="bottom",
                color=HILITE, fontsize=9)
    nx.draw_networkx_nodes(g, pos, ax=ax, node_size=58, node_color=BRIGHT,
                           edgecolors=BLACK, linewidths=1.2)
    clustering = nx.average_clustering(g) if g.number_of_edges() else 0.0
    ax.set_title(name, color=BRIGHT, fontsize=15, fontfamily="Georgia", pad=14)
    ax.text(0.5, -0.10, f"{degree}   ·   {g.number_of_edges()} edges   ·   "
                        f"C = {clustering:.2f}",
            transform=ax.transAxes, ha="center", va="top",
            color=MUTED, fontsize=9, fontfamily="monospace")
    ax.text(0.5, -0.21, caption, transform=ax.transAxes, ha="center", va="top",
            color=INK, fontsize=9.5)
    ax.set_xlim(-1.25, 1.25)
    ax.set_ylim(-1.3, 1.25)
    ax.set_aspect("equal")
    ax.axis("off")

fig.subplots_adjust(left=0.01, right=0.99, top=0.82, bottom=0.14, wspace=0.08)
out = ROOT / "figures" / "fig4_wiring.png"
fig.savefig(out, facecolor=BLACK, dpi=200, bbox_inches="tight")

for name, g, *_ in panels:
    c = nx.average_clustering(g) if g.number_of_edges() else 0.0
    print(f"{name:<15} edges={g.number_of_edges():>4}  "
          f"mean degree={2 * g.number_of_edges() / G_SIZE:>5.2f}  C={c:.3f}")
print(f"\nwrote {out}")
