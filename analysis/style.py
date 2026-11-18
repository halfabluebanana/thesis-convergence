"""Shared plot styling. Light surface, recessive axes, fixed categorical order."""
import matplotlib as mpl

SURFACE = "#fcfcfb"
INK = "#0b0b0b"
INK2 = "#52514e"
MUTED = "#8a8982"

# categorical slots, assigned in fixed order and never cycled
C = {
    "severed": "#2a78d6",    # 1 blue
    "connected": "#eb6834",  # 2 orange
    "sham": "#1baf7a",       # 3 aqua
    "contrarian": "#eda100", # 4 yellow
    "human": "#4a3aa7",      # 7 violet
    "truth": "#e34948",      # 8 red
}

def apply():
    mpl.rcParams.update({
        "figure.facecolor": SURFACE,
        "axes.facecolor": SURFACE,
        "savefig.facecolor": SURFACE,
        "axes.edgecolor": MUTED,
        "axes.linewidth": 0.8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.labelcolor": INK2,
        "axes.titlecolor": INK,
        "axes.titlesize": 11,
        "axes.titleweight": "semibold",
        "axes.labelsize": 9,
        "xtick.color": INK2,
        "ytick.color": INK2,
        "xtick.labelsize": 8,
        "ytick.labelsize": 8,
        "grid.color": "#e6e5e0",
        "grid.linewidth": 0.7,
        "legend.frameon": False,
        "legend.fontsize": 8,
        "font.family": "sans-serif",
        "font.sans-serif": ["Helvetica Neue", "Helvetica", "Arial"],
        "lines.linewidth": 2.0,
        "figure.dpi": 140,
    })
