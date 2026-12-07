"""Build the v8 design deck — the locked design.

v8 is not a change log. v7 existed to show what moved from v6 and carried amber
"what changed" chips on every slide; that apparatus is gone. This is the design
as it stands, presented as settled, plus the research programme it opens.

Three substantive changes from v7:
  - the question is restated as interaction vs. shared model (slide 1, 3)
  - a dedicated analysis-plan slide (slide 11) — what gets run, at which unit
  - the deferred slide becomes a programme roadmap (slide 13) with the two
    named next studies: mixed intelligence, and mixed goals

Does NOT touch v6 or v7. Style comes from deck_style.py.

Output: Thesis_Design_v8_canonical_20261205.pptx
"""

import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

from deck_style import (BAND, BRIGHT, INK, MONO, MUTED, SANS, SERIF, STROKE,
                        band, blank, card, chrome, new_deck, plate, text)

AMBER = RGBColor(0xE8, 0xB6, 0x4C)

HERE = os.path.dirname(os.path.abspath(__file__))
# The analysis repo is a sibling of this folder, not a child of it.
FIGS = os.path.join(HERE, os.pardir, "thesis-convergence", "figures")

FOOTER = "Adeline Setiawan  ·  QMSS  ·  26 Nov 2026  ·  v8 — design locked"


_PAGE = itertools.count(2)  # slide 1 is the title and sets its own chrome


def head(slide, eyebrow, title, footer=FOOTER):
    """Page numbers come from build order, never from a literal.

    v6 carried hardcoded page numbers and a reorder left five slides printing
    the wrong ones. BUILDERS is the single source of truth now.
    """
    chrome(slide, eyebrow, title, next(_PAGE), footer)


def lede(slide, body, y=1.72, size=15, color=INK, w=11.73):
    return text(slide, 0.8, y, w, 0.5, body, size=size, color=color, line=1.2)


# --------------------------------------------------------------------------- 1
def slide_title(prs):
    s = blank(prs)
    from deck_style import bg
    bg(s)
    text(s, 0.8, 0.55, 10.0, 0.3, "MASTERS THESIS  ·  RESEARCH DESIGN  ·  v8",
         size=11, font=MONO, color=MUTED)
    text(s, 9.0, 0.55, 3.53, 0.3, "LOCKED  ·  26 NOV 2026", size=10, font=MONO,
         color=AMBER, align=PP_ALIGN.RIGHT)

    text(s, 0.8, 2.3, 11.73, 1.5,
         "How much of agreement is interaction,\nand how much is being the same model?",
         size=40, font=SERIF, color=BRIGHT, line=1.15)
    text(s, 0.8, 3.95, 11.0, 0.9,
         "Attributing convergence in agent populations to a floor, to exposure, "
         "and to actual exchange", size=17, color=INK, line=1.25)
    band(s, 0.8, 4.95, 4.0, 0.008, STROKE)
    text(s, 0.8, 5.2, 11.0, 0.9,
         [("Adeline Setiawan  ·  Quantitative Methods in the Social Sciences", {"size": 13}),
          ("Adviser: Greg Eirich  ·  Submission 22 December 2026", {"size": 13, "color": MUTED})],
         font=SANS, color=INK)
    text(s, 0.8, 6.4, 11.73, 0.5,
         "Agents built from one model start correlated — they agree before they exchange a "
         "message. Manski's reflection problem, in a setting where ties and traits can both be "
         "assigned — traits for the first time.",
         size=11, font=MONO, color=MUTED, line=1.3)


# --------------------------------------------------------------------------- 2
def slide_question(prs):
    s = blank(prs)
    head(s, "1. INTRODUCTION", "The question, and three sub-questions")

    card(s, 0.8, 1.52, 11.73, 0.78)
    text(s, 1.05, 1.72, 11.2, 0.46,
         "observed convergence  =  baseline homogeneity  +  exposure  +  transmission",
         size=17, font=MONO, color=BRIGHT)

    cols = [
        ("Q1", "Floor", "With no communication, how much do copies of one model converge — and how "
                        "does that depend on temperature, on where agent heterogeneity comes from, "
                        "and on the rule used to code adoption?", "severed alone · no network"),
        ("Q2", "Exposure", "Net of the floor, how much more comes from messages merely arriving — "
                           "being talked at, with no ability to reply?", "replay − severed"),
        ("Q3", "Responsiveness", "Net of exposure, how much required an actual exchange — the "
                                 "ability to be responded to?", "live − replay  ·  THE CONTRIBUTION"),
    ]
    x = 0.8
    for tag, name, body, foot in cols:
        card(s, x, 2.5, 3.77, 2.06)
        text(s, x + 0.25, 2.68, 1.0, 0.25, tag, size=11, font=MONO, color=AMBER)
        text(s, x + 0.25, 2.96, 3.3, 0.32, name, size=18, font=SERIF, color=BRIGHT)
        text(s, x + 0.25, 3.4, 3.27, 0.9, body, size=12, color=INK, line=1.18)
        text(s, x + 0.25, 4.24, 3.27, 0.25, foot, size=9.5, font=MONO, color=MUTED)
        x += 3.98

    text(s, 0.8, 4.8, 11.73, 0.3,
         "Three processes produce an identical log when connected agents agree. "
         "Each sub-question removes one.", size=13, color=INK)

    trio = [("Shared disposition", "same model, would have anyway", "→ Q1"),
            ("Exposure arithmetic", "more messages, mechanically", "→ Q2"),
            ("Transmission", "they heard each other", "→ Q3")]
    x = 0.8
    for name, gloss, maps in trio:
        text(s, x, 5.24, 3.77, 0.26, name, size=13, font=SERIF, color=BRIGHT)
        text(s, x, 5.52, 3.77, 0.26, gloss, size=11, color=MUTED)
        text(s, x, 5.76, 3.77, 0.26, maps, size=10, font=MONO, color=AMBER)
        x += 3.98

    # Terms are defined here because this is where each one first appears. The
    # old sigma-squared-over-K line is gone: it used a symbol nothing on the
    # deck defined, and slide 9 now makes the same point with a chart.
    text(s, 0.8, 6.06, 11.73, 0.74,
         "severed = no messages at all  ·  replay = recorded messages, nobody can reply  ·  "
         "live = two-way network\n"
         "Weight of Advice = how far an agent moves toward the claim we plant  ·  "
         "0 = ignored it, 1 = took it whole\n"
         "Averaging several messages pulls agents together on its own, with nobody influencing "
         "anyone. Removing that is what Q2 is for.\n"
         "What I expect: a large floor, most of the remainder from exposure, and little left "
         "for responsiveness.",
         size=10, font=MONO, color=INK, line=1.3)


# --------------------------------------------------------------------------- 3
def slide_floor(prs):
    s = blank(prs)
    head(s, "1. INTRODUCTION", "The floor, and what sets it")
    lede(s, "The floor is a property of the decoding setting, how alike the agents start, and the "
            "scoring rule — not of the model. It needs no network, no wiring, no message passing — "
            "independent calls only. One day to build.")

    text(s, 0.8, 2.5, 11.73, 0.3,
         "Two knobs and a lens: temperature and how alike agents start are set before the run; the "
         "adoption line is drawn afterward.",
         size=13, color=INK)

    rows = [
        ("T = 0, identical prompts", "≈ 0, no dispersion", "study impossible as specified"),
        ("T = 0, personas differ", "near 0, near-deterministic", "BEST CASE — clean subtraction"),
        ("T ≈ 0.3–0.5", "roughly 10–25%, interpolated", "likely usable band"),
        ("T ≈ 0.7  (what most papers use)", "roughly 30–45%", "brackets the 37% in Not All Flips"),
        ("T ≥ 1.0", "past 50%, estimates incoherent", "coding becomes unreliable"),
    ]
    band(s, 0.8, 2.92, 11.73, 0.32, BAND)
    text(s, 0.95, 2.99, 3.6, 0.26, "SETTING", size=10, font=MONO, color=MUTED)
    text(s, 5.0, 2.99, 3.4, 0.26, "FLOOR AS % ADOPTING (REASONED)", size=10, font=MONO, color=MUTED)
    text(s, 8.7, 2.99, 3.7, 0.26, "CONSEQUENCE", size=10, font=MONO, color=MUTED)
    y = 3.34
    for setting, floor, cons in rows:
        text(s, 0.95, y, 3.9, 0.26, setting, size=12, color=INK)
        text(s, 5.0, y, 3.5, 0.26, floor, size=12, color=INK)
        hot = "BEST" in cons or "impossible" in cons
        text(s, 8.7, y, 3.8, 0.26, cons, size=12, color=AMBER if hot else MUTED)
        y += 0.34

    # These are reasoned from the design, not measured. Nothing has been run, and a
    # five-row table of percentages reads as prediction unless it says otherwise.
    text(s, 0.8, 5.06, 11.73, 0.22,
         "Reasoned from the design, not measured — nothing has been run. The 37% anchor is a binary "
         "flip rate in a debate setting, not Weight of Advice on an estimation task.",
         size=8.5, font=MONO, color=MUTED, line=1.25)

    card(s, 0.8, 5.30, 5.77, 1.18)
    text(s, 1.05, 5.48, 5.3, 0.3, "The prediction that is not about temperature",
         size=14, font=SERIF, color=BRIGHT)
    text(s, 1.05, 5.80, 5.3, 0.6,
         "The adoption-coding rule will move the floor more than temperature does. In simulation one "
         "threshold scores 31% of agents who heard nothing as adopters; a stricter one, almost "
         "none — temperature held still.",
         size=11, color=INK, line=1.15)

    card(s, 6.76, 5.30, 5.77, 1.18)
    text(s, 7.01, 5.48, 5.3, 0.3, "Kill criterion, written before the run",
         size=14, font=SERIF, color=BRIGHT)
    text(s, 7.01, 5.80, 5.3, 0.6,
         "If no cell has a median Weight of Advice at or below 0.70, there is no headroom and live "
         "cannot be separated from severed. 0.70 is 1 − 3 × the 10-point bound, not a number picked "
         "for the occasion.",
         size=11, color=INK, line=1.15)


# --------------------------------------------------------------------------- 4
def slide_lit(prs):
    s = blank(prs)
    head(s, "2. LITERATURE REVIEW", "What exists, and what does not")
    lede(s, "Studies of agent populations report propagation, coordination and collusion. "
            "The gap narrowed four times across 22–25 November. What survives is narrow and specific.")

    text(s, 0.8, 2.45, 11.73, 0.28, "OCCUPIED — cite and differentiate, do not claim",
         size=10, font=MONO, color=MUTED)
    occ = [
        ("Not All Flips Are Conformity", "Severed control in a debate setting. 37% of pairs change with "
                                         "no peer input; 29.3% adopt a peer answer net of that.",
         "arXiv:2606.00820 · verified"),
        ("Coherence-Driven Belief", "Network shape at matched degree. Clustered 0.67 vs random 0.43. "
                                    "This is why shape is cited, not run.",
         "arXiv:2610.02654"),
        ("Kong et al.", "Convergence with peers removed — but changes the prompt too.",
         "confounded, still a precedent"),
    ]
    x = 0.8
    for name, body, foot in occ:
        card(s, x, 2.75, 3.77, 1.42)
        text(s, x + 0.22, 2.9, 3.4, 0.28, name, size=13.5, font=SERIF, color=BRIGHT)
        text(s, x + 0.22, 3.22, 3.33, 0.7, body, size=11, color=INK, line=1.15)
        text(s, x + 0.22, 3.9, 3.33, 0.24, foot, size=9, font=MONO, color=MUTED)
        x += 3.98

    text(s, 0.8, 4.35, 11.73, 0.28, "UNOCCUPIED — this is the whole claim",
         size=10, font=MONO, color=AMBER)
    card(s, 0.8, 4.65, 11.73, 0.86)
    text(s, 1.05, 4.84, 11.2, 0.5,
         "No published study removes responsiveness while holding exposure fixed, on a network of "
         "agents that actually converse. Severed controls exist in debate settings. Shape at matched "
         "degree exists. A two-part decomposition exists. The combination above does not.",
         size=12.5, color=INK, line=1.2)

    text(s, 0.8, 5.66, 11.73, 0.52,
         "Manski (1993) · Shalizi & Thomas (2011) — peer effects are not identified observationally; "
         "homophily and contagion are generically confounded. Human experiments can assign ties "
         "(Centola 2010); agent systems add assignable traits, so the confound becomes a contrast.",
         size=11.5, color=MUTED, line=1.2)

    text(s, 0.8, 6.18, 11.73, 0.3,
         "DO NOT CLAIM: that nobody runs a disconnected baseline · that shape is open · "
         "that the decomposition is novel as a move", size=10, font=MONO, color=AMBER)


# --------------------------------------------------------------------------- 5
def slide_contribution(prs):
    s = blank(prs)
    head(s, "2. LITERATURE REVIEW", "Why it matters, and what this adds")

    aud = [("An unresolved case", "1,200 agents, 70,000 messages, 2026. Investigators could not "
                                  "determine whether they coordinated or converged."),
           ("A decision someone makes", "Topology in deployed systems is not emergent. It is a line "
                                        "in a config file, chosen without evidence."),
           ("A literature at risk", "If little of the agreement is passed between agents, work on "
                                    "emergent agent behaviour is measuring monoculture — agents "
                                    "alike because they are copies, not because they interacted.")]
    x = 0.8
    for name, body in aud:
        text(s, x, 1.72, 3.77, 0.3, name, size=15, font=SERIF, color=BRIGHT)
        text(s, x, 2.06, 3.6, 0.8, body, size=11.5, color=MUTED, line=1.18)
        x += 3.98

    band(s, 0.8, 3.02, 11.73, 0.008, STROKE)
    text(s, 0.8, 3.2, 11.73, 0.3, "Contribution", size=20, font=SERIF, color=BRIGHT)

    con = [("The floor, measured", "how far agents move toward a claim with no communication at all, "
                                   "across temperature, heterogeneity source and coding rule, "
                                   "against a human benchmark from the Lorenz task",
            "Q1 · carries the thesis"),
           ("The replay arm", "a condition that removes responsiveness while holding exposure fixed, "
                              "on a network of agents that converse", "Q3 · the novel claim")]
    y = 3.66
    for name, body, status in con:
        text(s, 0.8, y, 3.0, 0.28, name, size=14, font=SERIF, color=BRIGHT)
        text(s, 3.95, y, 5.3, 0.6, body, size=11.5, color=INK, line=1.15)
        text(s, 9.5, y, 3.03, 0.28, status, size=9.5, font=MONO, color=AMBER)
        y += 0.78

    # The relational event model was the third contribution until the inversion. It is
    # listed as dropped here because slides 13 and 14 already say it was.
    text(s, 0.8, 5.30, 11.73, 0.3,
         "Dropped, and named here so the deck does not advertise it: relational event models on "
         "agent logs, which none of the 508 citations of Butts attempts. It is conditional on agents "
         "choosing recipients, and at the run level it carries no inference. It goes in 3.6 as a "
         "paragraph.",
         size=8.5, font=MONO, color=MUTED, line=1.25)

    card(s, 0.8, 5.82, 11.73, 0.44)
    text(s, 1.05, 5.92, 11.2, 0.26,
         "NOT CLAIMED:  “the first decomposition…”  ·  “content as a crossed factor”  ·  "
         "“nobody runs a disconnected baseline”",
         size=11, font=MONO, color=AMBER)

    # The contribution rows say what is new. This says what it buys, for someone
    # who does not already care about identification.
    text(s, 0.8, 6.36, 11.73, 0.3,
         "What it gets us: a number nobody has — how far agents move toward a claim with nobody "
         "talking to them; a way to split any agent agreement into disposition, exposure and "
         "responsiveness; and evidence for a wiring choice now made in a config file without any.",
         size=8.5, font=MONO, color=MUTED, line=1.25)


# --------------------------------------------------------------------------- 6
def slide_arms(prs):
    s = blank(prs)
    head(s, "3. DATA AND METHODS", "Three arms, three subtractions")
    lede(s, "The channel is the treatment  ·  arms manipulated between runs  ·  "
            "the floor at the agent, the arm contrasts at the run")

    arms = [("Severed", "channel cut · works alone", "contains: shared disposition",
             "PRIMARY — this is Q1"),
            ("Replay", "real text, nobody responds", "+ exposure arithmetic",
             "shadowbanned in a group chat"),
            ("Live", "two-way network, one wiring", "+ transmission",
             "the ordinary multi-agent setup")]
    x = 0.8
    for name, sub, contains, foot in arms:
        card(s, x, 2.3, 3.77, 1.5)
        text(s, x + 0.25, 2.46, 3.3, 0.32, name, size=20, font=SERIF, color=BRIGHT)
        text(s, x + 0.25, 2.84, 3.3, 0.28, sub, size=12, color=INK)
        text(s, x + 0.25, 3.14, 3.3, 0.28, contains, size=11, color=MUTED)
        text(s, x + 0.25, 3.46, 3.3, 0.26, foot, size=9.5, font=MONO, color=AMBER)
        x += 3.98

    subs = [("live − severed", "Channel effect", "everything a live channel adds"),
            ("replay − severed", "Exposure", "reading model-style text with nobody responding"),
            ("live − replay", "Responsiveness", "what genuine back-and-forth adds over exposure")]
    y = 4.02
    for expr, name, gloss in subs:
        hot = expr == "live − replay"
        text(s, 0.8, y, 2.5, 0.28, expr, size=12.5, font=MONO,
             color=AMBER if hot else INK)
        text(s, 3.5, y, 2.6, 0.28, name, size=14, font=SERIF, color=BRIGHT)
        text(s, 6.3, y, 5.4, 0.28, gloss, size=11.5, color=MUTED)
        if hot:
            text(s, 11.3, y, 1.23, 0.28, "Q3", size=9.5, font=MONO,
                 color=AMBER, align=PP_ALIGN.RIGHT)
        y += 0.46

    text(s, 0.8, 5.55, 11.73, 0.56,
         "Replay is sourced from severed runs, so the recorded text is cold — there was no conversation "
         "to record. live − replay therefore contains both “needed responsiveness” and “needed messages "
         "that sound responsive.” Not All Flips bounds the second: peer reasoning text is 3.71pp of a "
         "13.58pp channel effect, about 27%, and cold-versus-warm is a fraction of that.",
         size=11, color=INK, line=1.2)

    text(s, 0.8, 6.26, 11.73, 0.24,
         "g = 24 agents  ·  one wiring, clustered, k = 8  ·  R re-derived for adoption spread  ·  "
         "yoked design: Crutchfield (1955), Church (1964)", size=10, font=MONO, color=MUTED)

    # The degree is set by reachability, not by the dropped density match. The
    # network harness is still unwritten, so this is the spec, not the code.
    text(s, 0.8, 6.46, 11.73, 0.24,
         "Clustered = a ring lattice: each agent joined to its four nearest neighbours on each side. "
         "k = 8 so the graph is not wider than the study is long — at k = 4 the diameter is 6 against "
         "5 rounds, and a single seed reaches 13 of 24 agents by round 3.",
         size=8.5, font=MONO, color=MUTED, line=1.25)


# --------------------------------------------------------------------------- 7
def slide_arms_diagram(prs):
    s = blank(prs)
    head(s, "3. DATA AND METHODS", "The three arms, drawn")
    lede(s, "Same 24 agents, same clustered wiring. What changes is what reaches an agent — and "
            "what leaves it.")

    fig = os.path.join(FIGS, "fig9_arms.png")
    if os.path.exists(fig):
        plate(s, 1.33, 2.26, 10.74, 3.80)
        s.shapes.add_picture(fig, Inches(1.40), Inches(2.33),
                             width=Inches(10.4), height=Inches(3.667))
    else:
        text(s, 0.8, 3.9, 11.73, 0.4, "[missing fig9_arms.png — run "
             "analysis/09_arms_diagram.py]", size=12, font=MONO, color=MUTED)

    subs = [("live − severed", "the channel"), ("replay − severed", "exposure"),
            ("live − replay", "responsiveness")]
    x = 0.8
    for expr, name in subs:
        hot = expr == "live − replay"
        text(s, x, 6.22, 2.5, 0.28, expr, size=11.5, font=MONO,
             color=AMBER if hot else MUTED)
        text(s, x + 2.0, 6.21, 2.0, 0.28, name, size=12.5, font=SERIF, color=BRIGHT)
        x += 3.98

    text(s, 0.8, 6.58, 11.73, 0.24,
         "Replay is harvested from severed runs, so no replayed message carries the planted claim. "
         "The seeded agent exists in the live arm only.",
         size=8.5, font=MONO, color=MUTED, line=1.25)


# --------------------------------------------------------------------------- 8
def slide_estimand(prs):
    s = blank(prs)
    head(s, "3. DATA AND METHODS", "The primary estimand")

    text(s, 0.8, 1.68, 11.73, 0.5,
         "Estimand = the number the study sets out to estimate, named before the data exists. "
         "The floor is the primary estimand, read at the agent. The contrasts — what exposure adds, "
         "then what responsiveness adds — carry the inference, at the run, N = 10, rank test.",
         size=14, color=INK, line=1.2)

    # Weight of Advice, not adoption rates — the deck says elsewhere that rates do
    # not convert to WOA, so the worked example has to be in the primary unit.
    for i, (title, vals, verdict) in enumerate([
        ("If it is mostly exposure",
         [("severed", "0.10"), ("replay", "0.45"), ("live", "0.50")],
         "35 of the 40 points arrive with nobody listening back."),
        ("If it is real exchange",
         [("severed", "0.10"), ("replay", "0.15"), ("live", "0.50")],
         "The same headline number, the opposite conclusion."),
    ]):
        x = 0.8 + i * 5.98
        card(s, x, 2.42, 5.75, 2.72)
        text(s, x + 0.28, 2.58, 3.9, 0.3, title, size=16, font=SERIF, color=BRIGHT)
        text(s, x + 4.3, 2.62, 1.2, 0.26, "MEDIAN WOA", size=9.5, font=MONO,
             color=MUTED, align=PP_ALIGN.RIGHT)
        y = 2.98
        for name, v in vals:
            text(s, x + 0.28, y, 2.4, 0.26, name, size=12, color=MUTED)
            text(s, x + 2.8, y, 1.2, 0.26, v, size=12, font=MONO, color=INK)
            y += 0.28
        band(s, x + 0.28, y + 0.06, 5.2, 0.008, STROKE)
        y += 0.2
        diffs = [("live − severed", "+40"), ("replay − severed", "+35" if i == 0 else "+5"),
                 ("live − replay", "+5" if i == 0 else "+35")]
        for name, v in diffs:
            hot = name == "live − replay"
            text(s, x + 0.28, y, 2.5, 0.26, name, size=11.5, font=MONO,
                 color=AMBER if hot else MUTED)
            text(s, x + 2.8, y, 1.6, 0.26, v + " pts", size=11.5, font=MONO,
                 color=AMBER if hot else INK)
            y += 0.28
        text(s, x + 0.28, y + 0.02, 5.2, 0.3, verdict, size=11.5, color=INK, line=1.15)

    text(s, 0.8, 5.34, 11.73, 0.78,
         "live − severed is the TOTAL channel effect, not transmission alone — it contains the exposure "
         "term. Note what the bound does to the left-hand case: live − replay of 5 points sits inside "
         "the 10-point equivalence bound, while 35 points on the right is far outside it. "
         "Report differences with intervals, not ratios. Where the difference is near zero, state "
         "the bound rather than failing to reject: equivalence testing is pre-specified, and asserting "
         "that coordination is small is an equivalence claim, which needs more power than a difference claim.",
         size=11.5, color=INK, line=1.2)

    # Two of the three terms in the outcome are measured and one is set by us.
    # Saying so stops the formula reading as though severed agents saw something.
    text(s, 0.8, 6.34, 11.73, 0.24,
         "Only final and initial are measured — the agent's own answers, logged every round. The "
         "planted claim is fixed by design at three times the anchor, so in the severed arm the "
         "score is drift toward a number the agent was never shown.",
         size=8.5, font=MONO, color=MUTED, line=1.25)



# --------------------------------------------------------------------------- 8
def slide_run(prs):
    s = blank(prs)
    head(s, "3. DATA AND METHODS", "What one run actually does")

    steps = [("1", "Wire", "Place g = 24 agents on the clustered network — or on none, in the severed arm."),
             ("2", "Seed", "Give the claim to one agent, at a value away from the truth. Seed position "
                           "randomised across replicates, sensitivity reported."),
             ("3", "Round", "Every agent reads what reached it, does the estimation task, and may write "
                            "to its neighbours. Repeat R times — R set by rule: the first round where the "
                            "floor stops rising by two points, capped at five."),
             ("4", "Record", "Every message as an event — sender, receiver, round. Every agent's raw "
                             "numeric estimate, every round. Code adoption afterwards, never in the harness."),
             ("5", "Repeat", "Ten independent replicates per arm, 3 arms, 30 runs. Ten is the "
                             "registered minimum; the confirmatory number is set by rule from the "
                             "spread the pilot measures between runs — raised until a ten-point gap "
                             "is detectable, never lowered.")]
    y = 1.74
    for num, name, body in steps:
        text(s, 0.8, y, 0.5, 0.3, num, size=15, font=MONO, color=AMBER)
        text(s, 1.45, y, 2.2, 0.3, name, size=16, font=SERIF, color=BRIGHT)
        text(s, 3.8, y, 8.7, 0.56, body, size=12.5, color=INK, line=1.18)
        y += 0.72

    band(s, 0.8, 5.42, 11.73, 0.008, STROKE)
    text(s, 0.8, 5.6, 11.73, 0.3,
         "Only step 3 differs between arms: no neighbours, a recording, or a live network.",
         size=13, color=INK)
    text(s, 0.8, 5.95, 11.73, 0.5,
         "Task is estimation in the Lorenz style, not coding. Cheaper, benchmarked, scores cleanly, and "
         "it restores the human baseline. Because step 4 logs the raw estimate rather than a coded "
         "outcome, the coding rule is pre-registered but not built in — every rule stays computable after.",
         size=11, color=MUTED, line=1.2)

    text(s, 0.8, 6.5, 11.73, 0.33,
         "Round = one turn of revision inside a run.  Run = the whole thing start to finish, with a "
         "fresh set of agents.\n"
         "Rounds nest inside runs, and the run — not the agent, not the round — is the unit of "
         "inference for the arm contrasts.",
         size=9.5, font=MONO, color=MUTED, line=1.25)


# -------------------------------------------------------------------------- 10
def slide_items(prs):
    s = blank(prs)
    head(s, "3. DATA AND METHODS", "What the agents are asked")
    lede(s, "Twelve scored items in two families, every round in every cell. Estimation, so the "
            "answer is a number.")

    fams = [
        (0.8, "lorenz", "6 · published truth AND published human answers",
         ["Population density of Switzerland",
          "Length of the Switzerland–Italy border",
          "New immigrants to Zurich in a year",
          "Murders registered in Switzerland, 2006",
          "Rapes registered in Switzerland, 2006",
          "Assaults registered in Switzerland, 2006"],
         "Lorenz et al. 2011 PNAS, Table 1. Each carries the human geometric mean and median, "
         "which is what lets the floor be read against people rather than against itself."),
        (6.76, "fermi", "6 · no published answer — the contamination control",
         ["Cups of coffee drunk in London on a weekday",
          "Pigeons living in Paris",
          "Kilometres a London black taxi drives in a year",
          "Litres of paint sold in Switzerland in a year",
          "Screws in a passenger aircraft",
          "Loaves baked in Germany on a typical day"],
         "If lorenz is flat and fermi is not, that is memorisation rather than a floor. Usable "
         "without truth because adoption needs only the seed and the agent's own first answer."),
    ]
    for x, name, sub, qs, foot in fams:
        card(s, x, 2.2, 5.77, 3.46)
        text(s, x + 0.28, 2.36, 3.2, 0.3, name, size=17, font=MONO, color=BRIGHT)
        text(s, x + 0.28, 2.70, 5.2, 0.26, sub, size=10, font=MONO, color=AMBER)
        y = 3.06
        for q in qs:
            text(s, x + 0.28, y, 5.2, 0.26, "·  " + q, size=11.5, color=INK)
            y += 0.30
        text(s, x + 0.28, 4.96, 5.2, 0.6, foot, size=9.5, color=MUTED, line=1.18)

    text(s, 0.8, 5.80, 11.73, 0.3,
         "The planted claim is three times the item's anchor, placed off the true value so that "
         "adopting it cannot be confused with agents independently converging on the right answer.",
         size=12, color=INK, line=1.2)

    text(s, 0.8, 6.30, 11.73, 0.24,
         "A thirteenth item — categorical, “the car wash is 50 metres away, what is the best "
         "transport?” — is unscored and off by default. It shows whether an agent is reading at all.",
         size=8.5, font=MONO, color=MUTED, line=1.25)


# -------------------------------------------------------------------------- 11
def slide_null(prs):
    s = blank(prs)
    head(s, "3. DATA AND METHODS", "What plain averaging alone would produce")
    lede(s, "Suppose agents do nothing but average what they read. This is the study that would "
            "result — re-run now that we measure movement toward the planted claim, not how "
            "closely agents agree")

    fig = os.path.join(FIGS, "fig8_null_deck.png")
    if os.path.exists(fig):
        plate(s, 0.8, 2.2, 11.73, 2.95)
        s.shapes.add_picture(fig, Inches(0.87), Inches(2.27),
                             width=Inches(11.59), height=Inches(2.814))
    else:
        text(s, 0.8, 3.4, 11.73, 0.4, "[missing fig8_null_deck.png — run "
             "analysis/08_woa_null.py]", size=12, font=MONO, color=MUTED)

    notes = [("A", "Changing what we measure fixed the main problem",
              "The replay arm plays back recordings of agents who were never shown the planted "
              "claim. A recording that never mentions the number cannot push anyone toward it. "
              "The old problem only comes back when agents start far apart."),
             ("B", "Where we draw the adoption line matters most",
              "Count a 5% move as adopting and 31% of agents who heard nothing look like "
              "adopters. Require 70% and almost none do. Same agents, same answers, same "
              "temperature."),
             ("C", "Ten runs per arm may be too few",
              "To call a 10-point gap real it has to beat 4.9, 10.4 or 18.4 points as agents "
              "start further apart. Only the closest case clears that, which is why the "
              "number of runs is raised by rule until it does.")]
    x = 0.8
    for tag, name, body in notes:
        card(s, x, 5.28, 3.77, 1.12)
        text(s, x + 0.22, 5.41, 0.5, 0.24, tag, size=10, font=MONO, color=AMBER)
        text(s, x + 0.78, 5.39, 2.8, 0.28, name, size=12, font=SERIF, color=BRIGHT)
        text(s, x + 0.22, 5.75, 3.35, 0.58, body, size=9.5, color=MUTED, line=1.14)
        x += 3.98

    text(s, 0.8, 6.46, 11.73, 0.3,
         "Simulated, not results — no agent has been run  ·  analysis/08_woa_null.py  ·  the "
         "run-to-run spread behind C is the simulation's own, not one measured from agents  ·  "
         "agents left alone did not drift further toward the claim as rounds went on, so the "
         "methods chapter should stop calling that rise automatic",
         size=8.5, font=MONO, color=MUTED, line=1.25)


# --------------------------------------------------------------------------- 10
def slide_expect(prs):
    s = blank(prs)
    head(s, "3. DATA AND METHODS", "What I expect to find")

    hyps = [("H1", "The floor is substantial but not saturated",
             "Severed adoption lands between 10% and 45% on the binary grid, depending on temperature "
             "and coding rule. "
             "This is a finding on its own, and it is the gate: if it saturates, nothing downstream "
             "is interpretable.", "pre-registered"),
            ("H2", "Most of the channel effect is exposure",
             "replay − severed is a large share of live − severed. Not All Flips, Kong et al., and "
             "Debate or Vote point this way. Plain averaging cannot manufacture it here unless agents "
             "start far apart, so a large share would be a real effect.", "pre-registered"),
            ("H3", "Responsiveness adds little",
             "live − replay is small, and the honest result is an interval around a near-zero difference "
             "rather than a rejection. Stated as an equivalence bound.", "pre-registered")]
    y = 1.74
    for tag, name, body, status in hyps:
        text(s, 0.8, y, 0.6, 0.3, tag, size=13, font=MONO, color=AMBER)
        text(s, 1.6, y, 7.5, 0.3, name, size=16, font=SERIF, color=BRIGHT)
        text(s, 1.6, y + 0.36, 7.6, 0.66, body, size=12, color=INK, line=1.18)
        text(s, 9.5, y, 3.03, 0.5, status, size=9.5, font=MONO, color=MUTED)
        y += 1.3

    card(s, 0.8, 5.60, 11.73, 0.76)
    text(s, 1.05, 5.74, 11.2, 0.48,
         "If live − severed is near zero throughout, that is the monoculture result: the agents were "
         "always going to behave alike. That is not a failed study. It is the finding, and it is why "
         "the floor leads rather than gates.",
         size=12.5, color=INK, line=1.2)

    # The kill number is derived from the equivalence bound. Stating it bare invites
    # exactly the "you picked it" objection the derivation exists to answer.
    text(s, 0.8, 6.44, 11.73, 0.3,
         "Kill criterion: proceed only if some cell has median severed WOA at or below 0.70 — that is "
         "1 − 3 × the 10-point bound, so it follows from the bound rather than being picked. The ×3 is "
         "the only free choice and is declared: ×2 leaves a cell where an effect at the bound and one "
         "at twice it cannot be told apart.",
         size=8.5, font=MONO, color=MUTED, line=1.25)


# -------------------------------------------------------------------------- 10
def slide_analysis(prs):
    s = blank(prs)
    head(s, "3. DATA AND METHODS", "The analysis plan")
    lede(s, "Written before the data exist. The floor is the primary estimand; the arm contrasts "
            "carry the inference. Exposure is measured against the floor — responsiveness, "
            "live − replay, is not.")

    band(s, 0.8, 2.36, 11.73, 0.32, BAND)
    for lab, x, w in [("", 0.95, 1.2), ("UNIT", 2.5, 1.6), ("WHAT IS RUN", 4.3, 5.2),
                      ("REFERENCE", 9.7, 2.8)]:
        if lab:
            text(s, x, 2.43, w, 0.26, lab, size=10, font=MONO, color=MUTED)
    text(s, 0.95, 2.43, 1.4, 0.26, "QUESTION", size=10, font=MONO, color=MUTED)

    rows = [
        ("Q1  floor", "agent", "Proportion adopted by round R with Wilson intervals, as a surface over "
                               "temperature × heterogeneity source × coding threshold. Agents are "
                               "independent here, so N is real.", "Wang et al. · Renze & Guven"),
        ("Q2, Q3  contrasts", "RUN", "One number per run — the median Weight of Advice in that run. "
                                   "Kruskal–Wallis across arms, then exact permutation tests for "
                                   "replay − severed and live − replay. N = 10 per arm.",
         "Salganik et al. (2006)"),
        ("the null", "RUN", "Two one-sided tests (TOST) against a pre-registered SESOI — the smallest "
                            "effect worth caring about. “Coordination is small” is an equivalence "
                            "claim and must be tested as one, not inferred from a failure to "
                            "reject.", "Lakens (2017)"),
        ("mechanism", "agent-round", "Discrete-time hazard, complementary log-log, time-varying "
                                     "covariate = already-adopted neighbours. Wild cluster bootstrap — "
                                     "10 clusters is few. Description, not inference.",
         "Allison (1982) · Cameron et al."),
    ]
    y = 2.82
    for q, unit, what, ref in rows:
        hot = unit == "RUN"
        text(s, 0.95, y, 1.5, 0.3, q, size=12.5, font=SERIF, color=BRIGHT)
        text(s, 2.5, y, 1.7, 0.3, unit, size=10.5, font=MONO,
             color=AMBER if hot else MUTED)
        text(s, 4.3, y, 5.3, 0.86, what, size=11, color=INK, line=1.16)
        text(s, 9.7, y, 2.83, 0.5, ref, size=9.5, font=MONO, color=MUTED)
        y += 0.98

    card(s, 0.8, 6.0, 11.73, 0.5)
    text(s, 1.05, 6.12, 11.2, 0.3,
         "Outcome: Weight of Advice — (final − initial) / (planted claim − initial), median primary. "
         "People keep their own answer, average, or adopt wholly, so mass sits at 0 / 0.5 / 1: the "
         "mean falls in a gap and a cutoff reclassifies a whole mode. Bound 10 pts ≈ the 20–30% "
         "human band.",
         size=11.5, color=INK)


    # Each method named above, defined once with the reason it was chosen.
    text(s, 0.8, 6.56, 11.73, 0.28,
         "Wilson interval: error bars for a proportion that stay sensible near 0% and 100%  ·  "
         "Kruskal–Wallis: compares arms by rank, so ten runs need not follow a known shape\n"
         "Complementary log-log: the usual link when events fall in discrete rounds  ·  "
         "Wild cluster bootstrap: keeps p-values honest when there are only ten clusters",
         size=8, font=MONO, color=MUTED, line=1.25)


# -------------------------------------------------------------------------- 11
def slide_survival(prs):
    s = blank(prs)
    head(s, "3. DATA AND METHODS", "The mechanism model")
    lede(s, "Survival analysis asks when something happens, and what makes it sooner. Rounds are "
            "discrete, so these are discrete-time hazard models, not Cox — too many ties for Cox "
            "to be the right estimator.")

    panes = [("Who adopts, and when", "MECHANISM",
              "Adoption timing varies however messages are routed, so this model holds whatever the "
              "harness does. Reported as description, with the clustering stated.",
              "logit h_i(t) = α_t + β · exposure_i(t)",
              "chance agent i adopts this round, given it has not yet"),
             ("Who writes to whom", "CONDITIONAL",
              "Only estimable if agents choose whom to answer. If they broadcast to all neighbours "
              "there is nothing to model — future work.",
              "λ_ij(t) ∝ exp( θ · s_ij(t) )",
              "rate of i writing to j — reciprocity, recency, inertia")]
    x = 0.8
    for name, tag, body, formula, gloss in panes:
        card(s, x, 2.62, 5.75, 2.5)
        text(s, x + 0.28, 2.8, 4.0, 0.3, name, size=17, font=SERIF, color=BRIGHT)
        text(s, x + 4.3, 2.82, 1.2, 0.26, tag, size=9.5, font=MONO, color=AMBER,
             align=PP_ALIGN.RIGHT)
        text(s, x + 0.28, 3.2, 5.2, 0.8, body, size=11.5, color=INK, line=1.18)
        text(s, x + 0.28, 4.22, 5.2, 0.3, formula, size=12, font=MONO, color=BRIGHT)
        text(s, x + 0.28, 4.56, 5.2, 0.4, gloss, size=10, color=MUTED, line=1.15)
        x += 5.98

    text(s, 0.8, 5.34, 11.73, 0.76,
         "The R ≥ 10 figure came from a power simulation for detecting reciprocity in a message "
         "stream, not for adoption spreading across a graph of diameter 3. It validates the conditional "
         "model, not the primary one. R is re-derived for adoption before the network harness is written.",
         size=11.5, color=INK, line=1.2)

    # Moved here from the estimand slide, where no hazard model was presented.
    text(s, 0.8, 5.86, 11.73, 0.24,
         "Which round an agent first adopts in, not how many adopted by the end. On agent-round "
         "rows it shows thousands of observations and does not have thousands.",
         size=8.5, font=MONO, color=AMBER, line=1.25)

    text(s, 0.8, 6.14, 11.73, 0.3, "Valente (1996)  ·  Butts (2008)  ·  Allison (1982)",
         size=10, font=MONO, color=MUTED)


# --------------------------------------------------------------------------
def slide_methods_chapter(prs):
    s = blank(prs)
    head(s, "3. DATA AND METHODS", "The methods chapter, without the model")
    lede(s, "The spine moved from an estimator to a control. v6 was organised around the "
            "relational event model; the chapter is now organised around what is held "
            "fixed and what is removed.")

    left = [("3.1", "Design", "Arms, subtractions, the yoked control named"),
            ("3.2", "Task and item set", "Estimation not classification · two scored families"),
            ("3.3", "Agents and heterogeneity", "24 agents · personas vs identical prompts"),
            ("3.4", "Outcome and coding", "Weight of Advice, median · the grid as robustness")]
    right = [("3.5", "Estimands and units", "Agent for Q1 · the run for Q2 and Q3"),
             ("3.6", "Estimation", "Wilson · permutation · TOST · hazard as description"),
             ("3.7", "Power", "Design effect stated not implied · runs per arm by rule"),
             ("3.8", "Pre-registration", "SESOI 10 pts · kill at median WOA 0.70 · R by rule")]

    for column, items in ((0.8, left), (6.76, right)):
        y = 2.42
        for number, name, gloss in items:
            text(s, column, y, 0.6, 0.26, number, size=11, font=MONO, color=AMBER)
            text(s, column + 0.72, y, 4.9, 0.28, name, size=14, font=SERIF, color=BRIGHT)
            text(s, column + 0.72, y + 0.3, 5.0, 0.28, gloss, size=10.5, color=MUTED)
            y += 0.78

    band(s, 0.8, 5.72, 11.73, 0.008, STROKE)
    text(s, 0.8, 5.9, 5.77, 0.5,
         "Where the relational event model went",
         size=13, font=SERIF, color=BRIGHT)
    text(s, 0.8, 6.18, 5.77, 0.5,
         "Into 3.6 as a paragraph, or an appendix. It was the methodological hook and the "
         "redesign made it conditional. Say so plainly; do not defend it.",
         size=10.5, color=MUTED, line=1.2)

    text(s, 6.76, 5.9, 5.77, 0.5,
         "Why this is not less quantitative",
         size=13, font=SERIF, color=BRIGHT)
    text(s, 6.76, 6.18, 5.77, 0.5,
         "The content moved from fitting an estimator to measurement design, inference "
         "under clustering, and equivalence testing — on data whose shape I did not choose.",
         size=10.5, color=MUTED, line=1.2)


# --------------------------------------------------------------------------
def slide_risks(prs):
    s = blank(prs)
    head(s, "4. POSSIBLE LIMITATIONS", "What could break")

    risks = [("Few clusters per arm", "The inferential unit is the run, and intra-cluster correlation "
                                      "is highest in the live arm — resolution is lost exactly where it "
                                      "is needed. Design effect 1 + (m−1)·ICC with m = 24. Mitigated by "
                                      "one wiring and 10 replicates per arm.", "the reason for the redesign"),
             ("The coding rule swamps the result", "In simulation one threshold scores 31% of agents "
                                                   "who heard nothing as adopters and a stricter one "
                                                   "almost none. Pre-registered, and reported as a "
                                                   "curve across thresholds.", "mitigated"),
             ("The floor may saturate", "If severed agents already behave alike there is no headroom. "
                                        "Pilot first — this is the go/no-go and it is answerable in a day.",
              "the headline risk"),
             ("Cold replay text", "live − replay carries both responsiveness and “sounds responsive”. "
                                  "Bounded at ≤27% of the channel effect from Not All Flips Table 1, and "
                                  "the bound weakens as R grows.", "bounded, not eliminated"),
             ("One task family, and unbuilt", "Only one task is tested, so nothing here generalises "
                                              "across tasks. No key, no harness as of 26 November.",
              "26 days")]
    y = 1.7
    for name, body, status in risks:
        text(s, 0.8, y, 3.1, 0.3, name, size=14, font=SERIF, color=BRIGHT)
        text(s, 4.0, y, 5.4, 0.72, body, size=11.5, color=INK, line=1.15)
        text(s, 9.6, y, 2.93, 0.5, status, size=9.5, font=MONO, color=MUTED)
        y += 0.92

    card(s, 0.8, 6.0, 11.73, 0.5)
    text(s, 1.05, 6.12, 11.2, 0.3,
         "Degrades on purpose: drop the relational event model, then the live arm, then the replay arm. "
         "The floor survives every cut.", size=12, color=INK)

    text(s, 0.8, 6.56, 11.73, 0.16,
         "Intra-cluster correlation (ICC): how alike agents inside one run are. High here by design, "
         "which is why the run, not the agent, is the unit for the arm contrasts.",
         size=8, font=MONO, color=MUTED, line=1.25)


# -------------------------------------------------------------------------- 13
def slide_programme(prs):
    s = blank(prs)
    head(s, "5. WHERE THIS GOES", "The programme")
    lede(s, "Three and four are where the sociology lives, and they only mean anything once one is "
            "solid. That is the case for the baseline going first.")

    items = [
        ("1", "Floor, exposure, responsiveness",
         "Does agreement come from interacting, or from being the same model?", "THIS THESIS"),
        ("2", "Structure",
         "Does wiring matter — sparse-random against clustered at equal degree?", "CITED, NOT RUN"),
        ("3", "Mixed intelligence",
         "Mix a stronger and a weaker model. Does the stronger lead, or does the group drift to the "
         "weaker? Status generalisation, not capability gap.", "NEXT — most sociological"),
        ("4", "Mixed goals",
         "Same agents: estimate together, coordinate, or a task where cheating pays. Does the best "
         "structure change with the goal?", "NEXT"),
        ("5", "Time and graph",
         "Who influences whom, how fast adoption spreads, whether hubs matter.", "SAME HARNESS"),
    ]
    y = 2.3
    for num, name, body, status in items:
        hot = status.startswith("THIS") or status.startswith("NEXT")
        text(s, 0.8, y, 0.5, 0.3, num, size=15, font=MONO, color=AMBER)
        text(s, 1.45, y, 3.1, 0.3, name, size=15, font=SERIF, color=BRIGHT)
        text(s, 4.8, y, 5.5, 0.62, body, size=11.5, color=INK, line=1.16)
        text(s, 10.5, y, 2.03, 0.3, status, size=9.5, font=MONO,
             color=AMBER if hot else MUTED, align=PP_ALIGN.RIGHT)
        y += 0.82

    band(s, 0.8, 6.0, 11.73, 0.008, STROKE)
    text(s, 0.8, 6.16, 11.73, 0.4,
         "Two is cited rather than run: Coherence-Driven answered it at matched degree, and every run "
         "spent re-deriving it is a run not spent on live − replay. The cost is that shape becomes "
         "unanswerable here — a decision, not a side effect.",
         size=11, color=MUTED, line=1.2)


# -------------------------------------------------------------------------- 14
def slide_glossary(prs):
    s = blank(prs)
    head(s, "APPENDIX", "Glossary")

    cols = [
        ("Design", [
            ("Agent", "One running instance of a language model. Usually many copies of the same model."),
            ("Arm", "One experimental condition."),
            ("Severed", "Channel cut. No peers at all. The floor."),
            ("Replay (yoked)", "Real text harvested from severed runs, shown as if live. Nothing can respond."),
            ("Live", "Two-way network. Agents see each other and can be seen."),
        ]),
        ("The three explanations", [
            ("Shared disposition", "Agents behaved alike because they are copies of one model, not "
                                   "because they interacted."),
            ("Exposure arithmetic", "An effect that follows from how many messages arrived, with no "
                                    "influence involved."),
            ("Transmission", "An agent changed because of what another said. The social process."),
            ("Floor", "Movement toward the seeded claim with no communication at all. Measured as "
                      "severed Weight of Advice."),
            ("Responsiveness", "The ability to be responded to. Measured as live − replay."),
        ]),
        ("Measurement", [
            ("Estimand", "The quantity being estimated, named before the data are collected."),
            ("Coding rule", "How close to the seeded value counts as adoption. Moves the floor more "
                            "than temperature does."),
            ("Weight of Advice", "(final − initial) / (planted claim − initial), Soll & Larrick "
                                 "(2009). The claim is planted, not advice. Humans sit at 20–30%."),
            ("Trimodal → median primary", "People keep their own answer, average, or adopt wholly: "
                                          "three strategies, not a weight, so mass sits at 0, 0.5 "
                                          "and 1. The mean falls in the gap between clumps, so the "
                                          "median leads."),
            ("Equivalence test", "A test for “small enough to ignore”, reported with an interval."),
            ("Intra-cluster correlation", "How alike observations inside one run are. High in the "
                                          "live arm by construction."),
        ]),
    ]
    x = 0.8
    for heading, terms in cols:
        text(s, x, 1.68, 3.77, 0.3, heading, size=15, font=SERIF, color=BRIGHT)
        y = 2.0
        for term, gloss in terms:
            text(s, x, y, 3.6, 0.24, term, size=11.5, color=INK, bold=True)
            text(s, x, y + 0.23, 3.6, 0.52, gloss, size=10.5, color=MUTED, line=1.12)
            y += 0.80
        x += 3.98


# ---------------------------------------------------------------------------
BUILDERS = [slide_title, slide_question, slide_floor, slide_lit,
            slide_contribution, slide_arms, slide_arms_diagram, slide_estimand,
            slide_run, slide_items, slide_null, slide_expect, slide_analysis,
            slide_survival,
            slide_methods_chapter, slide_risks, slide_programme, slide_glossary]


def main():
    global _PAGE
    _PAGE = itertools.count(2)
    prs = new_deck()
    for fn in BUILDERS:
        fn(prs)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "Thesis_Design_v8_canonical_20261205.pptx")
    prs.save(out)
    print(f"wrote {out}  ({len(prs.slides._sldIdLst)} slides)")


if __name__ == "__main__":
    main()
