"""Shared plot styling. Light surface, recessive axes, fixed categorical order."""
import matplotlib as mpl

SURFACE = "#fcfcfb"
INK = "#0b0b0b"
INK2 = "#52514e"
MUTED = "#8a8982"

# Two hues: dark green for the conditions without reciprocal exchange, orange
# for the ones with it. Light variants stay inside the same hue so an arm is
# recognisable by colour family alone. Keys are fixed and never cycled.
C = {
    "severed": "#1b5e4b",    # dark green
    "sham": "#74a892",       # light green — the replay arm
    "connected": "#e2721f",  # orange — the live arm
    "contrarian": "#f4b069", # light orange — the exploratory probe
    "human": "#57564f",      # neutral, so the benchmark is not read as an arm
    "truth": "#2f2e2b",      # near-ink, for reference lines and thresholds
}
# The names the thesis uses, pointing at the same slots.
C["replay"] = C["sham"]
C["live"] = C["connected"]
C["probe"] = C["contrarian"]

# One size scale, so the same kind of text is the same size in every figure.
FS = {
    "suptitle": 11,
    "title": 10,
    "label": 9,
    "tick": 8,
    "annot": 8,
    "small": 7.5,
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
