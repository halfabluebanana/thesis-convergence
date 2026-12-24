"""Shared plot styling. Light surface, recessive axes, fixed categorical order."""
import matplotlib as mpl

SURFACE = "#fdfdfc"   # Dara light base
INK = "#042112"       # Dara ink, a near-black green
INK2 = "#52514e"
MUTED = "#8a8982"

# Dara's own tokens, from packages/dara_ui/lib/src/foundations/dara_colors.dart
# on origin/main. The arms take Dara's four-colour chart sequence in its given
# order: brand green, teal, accent orange, ochre. Greens are the conditions
# without reciprocal exchange, orange the one with it. Every value clears the
# 3:1 graphics floor on this surface. Keys are fixed and never cycled.
C = {
    "severed": "#1B422F",    # Dara brand green, 11.05:1
    "sham": "#3A6B5E",       # Dara teal, 5.98:1 — the replay arm
    "connected": "#CB5C34",  # Dara accent / call-to-action — the live arm
    "contrarian": "#7A5A1E", # Dara ochre, 6.23:1 — the exploratory probe
    "human": "#7B8C85",      # Dara data-track grey, so the benchmark is not an arm
    "truth": "#042112",      # Dara ink, for reference lines and thresholds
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
