"""Build the two companion documents to the v8 locked design.

  Thesis_Design_LOCKED_canonical_20261205.docx   — the design, settled, with an amendment log
  Thesis_Reading_Plan_canonical_20261205.docx    — nine papers in order, each closing a decision

Both inherit house style by cloning Thesis_ArmsAndFloor_canonical_20261205.docx as a
template and clearing its body, so headings and tables match the other thesis
documents. Nothing is read from or written to that file.

Re-runnable. Overwrites its own output only.
"""

import copy
import os

from docx import Document

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, "Thesis_ArmsAndFloor_canonical_20261205.docx")


def fresh():
    """A document carrying the house styles, with no content."""
    doc = Document(TEMPLATE)
    body = doc.element.body
    for child in list(body):
        if child.tag.endswith("}sectPr"):
            continue
        body.remove(child)
    return doc


def _style(doc, name):
    """Resolve a style by display name.

    python-docx indexes styles by style_id, not by name, and this template comes
    from pandoc — so doc.styles["Heading 1"] raises KeyError while the style is
    sitting right there as "Heading1". Look it up both ways.
    """
    for s in doc.styles:
        if s.name == name:
            return s
    for s in doc.styles:
        if s.style_id == name.replace(" ", ""):
            return s
    return None


def para(doc, text="", style=None):
    p = doc.add_paragraph(text)
    if style:
        s = _style(doc, style)
        if s is not None:
            p.style = s
    return p


def h1(doc, t):
    return para(doc, t, "Heading 1")


def h2(doc, t):
    return para(doc, t, "Heading 2")


def body(doc, t):
    return para(doc, t, "Body Text")


def bullets(doc, items):
    """The template has no List Bullet style — pandoc tracks lists through
    numbering definitions this document does not carry. Dash-prefixed Compact
    paragraphs are what the other thesis documents already look like."""
    style = _style(doc, "Compact") or _style(doc, "Body Text")
    for it in items:
        p = doc.add_paragraph("— " + it)
        if style is not None:
            p.style = style
    return doc


def table(doc, headers, rows):
    t = doc.add_table(rows=1, cols=len(headers))
    s = _style(doc, "Table")
    if s is not None:
        t.style = s
    for cell, head in zip(t.rows[0].cells, headers):
        cell.text = head
        for r in cell.paragraphs[0].runs:
            r.bold = True
    for row in rows:
        cells = t.add_row().cells
        for cell, val in zip(cells, row):
            cell.text = val
    doc.add_paragraph()
    return t


# =========================================================== design lock ====
def build_design_lock():
    doc = fresh()

    h1(doc, "The locked design")
    body(doc, "Date: 26 November 2026 · Thesis due: 22 December 2026 — 26 days · "
              "Deck: Thesis_Design_v8_canonical_20261205.pptx · Adviser: Greg Eirich")
    body(doc, "Locked means the design below is the one being built against. It is not frozen "
              "against evidence — the floor pilot can still kill it — but it is frozen against "
              "preference. Any change gets a dated line in the amendment log at the end, naming "
              "what moved and what evidence moved it. Four narrowings happened between 22 and 26 "
              "November, each defensible on its own, and together they cost most of a week. This "
              "document exists to stop the fifth.")

    h2(doc, "The question")
    body(doc, "How much of the agreement observed in agent populations comes from interacting, "
              "and how much from being the same model?")
    body(doc, "Formally: observed convergence = baseline homogeneity + exposure + transmission. "
              "Every published measurement of multi-agent consensus reports the sum and interprets "
              "the last term. Agents built from one model with one prompt start correlated — they "
              "agree before they exchange a message. This is Manski's reflection problem, and in "
              "observational network data it is not identified. Human network experiments already "
              "assign ties — Centola (2010) randomised participants into clustered and random "
              "structures. What agent systems add is assignable traits: temperature and persona are "
              "set rather than sampled. With both assignable in one design, the confound becomes an "
              "experimental contrast rather than an impossibility result.")

    h2(doc, "The three sub-questions")
    table(doc,
          ["", "Question", "Contrast"],
          [["Q1 — Floor",
            "With no communication, how much do copies of one model converge, as a function of "
            "temperature, heterogeneity source, and the adoption-coding rule?",
            "severed alone"],
           ["Q2 — Exposure",
            "Net of the floor, how much more comes from messages merely arriving, with no ability "
            "to reply?",
            "replay − severed"],
           ["Q3 — Responsiveness",
            "Net of exposure, how much required an actual exchange — the ability to be responded to?",
            "live − replay"]])
    body(doc, "Q1 carries the thesis. Q3 is the novel claim. If the harness never comes together, "
              "Q1 alone is still a thesis, which is the entire reason the floor leads.")

    h2(doc, "The arms")
    body(doc, "Everything shares one setup: 24 agents, one pinned model, one estimation task in the "
              "Lorenz style. One agent is seeded holding a particular value. The run proceeds in "
              "rounds; every round, every agent states its current answer. The arms differ only in "
              "what an agent can see and what it can affect.")
    table(doc,
          ["Arm", "What the agent sees", "Can it be responded to"],
          [["Severed", "Nothing. Its own previous answer only.", "No — there is nobody"],
           ["Replay", "Real text harvested from severed runs, delivered from the same network "
                      "positions on the same schedule.", "No — its replies go nowhere"],
           ["Live", "What its four neighbours said last round.", "Yes"]])
    body(doc, "Replay is the shadowban condition. An agent gets all of the exposure and none of the "
              "influence: same volume of text, same content, same timing, and the recording plays "
              "out identically whether the agent is there or not. Exposure is held fixed; "
              "responsiveness is removed. That is the only difference between replay and live.")

    h2(doc, "The task and the item set")
    body(doc, "The task is estimation in the Lorenz style: quantity questions with a "
              "numeric answer, revised over rounds. Numbers rather than multiple choice "
              "is what makes Weight of Advice computable at all and what supplies a human "
              "benchmark; a categorical task would collapse the outcome to a flip and "
              "remove the threshold curve along with it.")
    table(doc,
          ["Family", "Items", "Truth", "Role"],
          [["lorenz", "6",
            "Published, from Lorenz et al. (2011) Table 1, together with the human "
            "first-round geometric mean and median per item",
            "The primary items. The human aggregates are what let the agent floor be "
            "reported against people rather than only against other models."],
           ["fermi", "6", "None — no published value exists",
            "Contamination control. Swiss crime statistics from 2006 are lookupable, so a "
            "model that has memorised them produces near-zero dispersion, which would read "
            "as a clean null and mean nothing. Fermi items cannot be memorised."],
           ["sanity", "1", "Not applicable",
            "Not scored and off by default. One categorical trick question, kept because "
            "it shows shared disposition at its most extreme."]])
    body(doc, "The contamination check is the point of the second family. If the Lorenz "
              "items come back flat at every temperature and the Fermi items do not, that "
              "is memorisation of published values rather than a floor, and the result "
              "would otherwise have been reported as a null. If the two families agree, "
              "contamination is not biting and the Lorenz result stands with its benchmark "
              "attached. The analysis prints the comparison and flags a gap of more than "
              "fifteen points.")
    body(doc, "Items without a ground truth are usable because the adoption-coding rule "
              "needs the seeded value and the agent's own initial estimate, not the truth. "
              "Truth is required only for the accuracy and wisdom-of-crowds side. Each "
              "Fermi item therefore carries a seed anchor — a plausible central value used "
              "only to place the seeded claim — which is not a truth claim and against "
              "which no accuracy is computed.")
    body(doc, "The canonical Fermi problems are deliberately excluded. Piano tuners in "
              "Chicago and its relatives are famous enough that a model may have memorised "
              "the standard answer, which reintroduces exactly the contamination this "
              "family exists to rule out.")

    h2(doc, "Design parameters")
    table(doc,
          ["Parameter", "Locked value", "Why"],
          [["Agents", "24", "Carried from the original design; sets m for the design effect"],
           ["Arms", "Severed · Replay · Live", "Three, not four — sham was renamed replay, "
                                               "connected was renamed live"],
           ["Wiring", "One — clustered, k = 8", "Coherence-Driven answered shape at matched degree. "
                                                "Every run spent on a second wiring is a run not "
                                                "spent on live − replay."],
           ["Runs", "3 arms × 10 replicates = 30", "Not 4 cells × 5. The run is the unit, so five "
                                                   "replicates was N=5 against N=5."],
           ["Primary unit", "The run", "Agents inside a run are not independent — that is the "
                                       "phenomenon, not a nuisance"],
           ["Task", "Estimation, Lorenz style", "Cheaper than coding, scores cleanly, and restores "
                                                "a human benchmark"],
           ["Seed", "One agent, value away from the truth, position randomised",
            "If the seed is correct, adoption is confounded with independently being right"],
           ["Rounds R", "To be re-derived for adoption spread", "The R ≥ 10 figure was powered for "
                                                                "reciprocity in a message stream"],
           ["Replay source", "Severed runs, claim bounded", "Cold text is bounded at ≤27% of the "
                                                            "channel effect; see below"],
           ["Outcome", "Raw numeric estimate, logged every agent-round",
            "Coding happens in analysis, never in the harness"]])

    h2(doc, "The analysis")
    table(doc,
          ["Question", "Unit", "What is run", "Reference"],
          [["Q1 floor", "agent",
            "Proportion adopted by round R with Wilson intervals, as a surface over temperature × "
            "heterogeneity source × coding threshold. Reported as a curve across thresholds, never "
            "a single number. Agents are independent here, so N is real.",
            "Wang et al. (2023) · Renze & Guven (2024)"],
           ["Q2, Q3 primary", "run",
            "One number per run — final adoption share, or time to 50%. Kruskal–Wallis across arms, "
            "then exact permutation tests for replay − severed and live − replay. N = 10 per arm.",
            "Salganik, Dodds & Watts (2006)"],
           ["The null", "run",
            "TOST equivalence against a pre-registered SESOI. “Coordination is small” is an "
            "equivalence claim and is tested as one, not inferred from a failure to reject.",
            "Lakens (2017)"],
           ["Mechanism", "agent-round",
            "Discrete-time hazard, complementary log-log, time-varying covariate = count of "
            "already-adopted neighbours. Wild cluster bootstrap — ten clusters is few. Reported as "
            "description; it does not carry the inference.",
            "Allison (1982) · Cameron, Gelbach & Miller (2008)"]])
    body(doc, "The design effect — 1 + (m−1)·ICC with m = 24 — goes in the write-up rather than "
              "being left implicit. A hazard model on agent-round rows displays thousands of "
              "observations and does not have thousands of observations.")

    h2(doc, "Pre-registered before any data are seen")
    bullets(doc, [
        "The adoption-coding rule — Weight of Advice, median primary — and the threshold grid the "
        "floor is reported across as robustness.",
        "The SESOI for the equivalence test on live − replay: ten percentage points of Weight of "
        "Advice, the approximate width of the 20–30% band people show when taking advice.",
        "The kill criterion: the arm contrasts proceed only if at least one cell has a median "
        "Weight of Advice at or below 0.70. The number is derived from the SESOI rather than "
        "chosen — three times the bound is thirty points of range, which puts the ceiling on the "
        "median at 0.70.",
        "Seed position randomised across replicates, with sensitivity reported.",
        "H1 the floor is substantial but not saturated; H2 most of the channel effect is exposure; "
        "H3 responsiveness adds little, reported as an equivalence bound. A fourth hypothesis about "
        "wording converging ahead of conclusions is open and deliberately not carried — see below.",
        "The floor-as-headline framing itself — registered before network results exist, or it "
        "reads as salvage.",
    ])

    h2(doc, "The outcome decision, settled — and the one hypothesis still open")
    body(doc, "Binary adoption or Weight of Advice, settled on 1 December in favour of Weight of "
              "Advice as primary, with the binary grid reported alongside as robustness. The "
              "reasoning is kept here because it is also the justification for the measure. On an "
              "estimation task a naive “did the answer "
              "change” rule returns near 100% at any temperature above zero, so the rule needs a "
              "threshold — and two defensible thresholds could plausibly give 15% and 60% at the "
              "same temperature. Soll & Larrick (2009) give Weight of Advice, (final − initial) / "
              "(planted claim − initial), continuous, with a 20–30% human benchmark. The name comes "
              "from the advice-taking literature, where the advice is another person's estimate; "
              "here the claim is planted and the severed arm never receives it. WOA is trimodal with "
              "modes at 0, 0.5 and 1.0, so any binary cutoff lands on a cliff between modes.")
    body(doc, "This was previously treated as a harness blocker. It is not. The harness logs the raw "
              "parsed estimate for every agent-round, together with the seeded value and the ground "
              "truth, so every coding rule stays computable afterwards. The decision has to be "
              "pre-registered before the data are looked at; it does not have to be built. It is a "
              "one-page commitment in the analysis plan, not a dependency of the code.")

    body(doc, "What remains open is a hypothesis, not a measure. A fourth prediction — that wording "
              "converges ahead of conclusions — appears in the reading list as a live decision and "
              "on neither the deck nor in this document. Kong et al. (arXiv:2605.17193) report the "
              "opposite, substance converging underneath surface variety, so the reading could "
              "support keeping it, reversing it, or dropping it.")
    body(doc, "One constraint narrows that choice before the reading does. Every pre-registered "
              "measure here is numeric — Weight of Advice on estimates, and the binary grid. "
              "Nothing measures similarity of wording. The harness does log each reply's raw text, "
              "so the data would exist, but a measure introduced after the pilot runs is not "
              "pre-registered. As the design stands the fourth hypothesis cannot be tested, which "
              "argues for dropping it or carrying it as a reading-informed limitation rather than "
              "adding it to the three above.")

    h2(doc, "Deliberately out, and what it costs")
    table(doc,
          ["Dropped", "Cost", "Judgement"],
          [["The second wiring (sparse-random)",
            "Shape becomes unanswerable here, not merely demoted — you cannot compare clustered "
            "against sparse if you only run clustered.",
            "Accepted. Coherence-Driven answered it at matched degree: clustered 0.67 vs random "
            "0.43 on Qwen, 0.83 vs 0.65 on Mistral. Cited, not run."],
           ["The true/false content split",
            "Nothing the design was still delivering — it existed to ask a shape question.",
            "Accepted."],
           ["Defection / reward hacking",
            "The most newsworthy framing goes away.",
            "Stretch goal, gated on a pilot showing solo exploits."],
           ["The relational event model as a primary",
            "Who-writes-to-whom becomes conditional on agents choosing recipients.",
            "Kept as conditional. If agents broadcast, there is nothing to model."]])

    h2(doc, "The programme")
    body(doc, "Studies three and four are where the sociology lives, and they only mean anything "
              "once one is solid. That is the case for the baseline going first.")
    table(doc,
          ["", "Study", "Status"],
          [["1", "Floor, exposure, responsiveness — does agreement come from interacting or from "
                 "being the same model?", "This thesis"],
           ["2", "Structure — does wiring matter, sparse-random against clustered at equal degree?",
            "Cited, not run"],
           ["3", "Mixed intelligence — mix a stronger and a weaker model. Does the stronger lead, "
                 "or does the group drift to the weaker? Framed as status generalisation, not "
                 "capability gap.", "Next, and the most sociological"],
           ["4", "Mixed goals — estimate together, coordinate, or a task where cheating pays. Does "
                 "the best structure change with the goal?", "Next"],
           ["5", "Time and graph — who influences whom, how fast adoption spreads, whether hubs "
                 "matter.", "Same harness"]])
    body(doc, "Framing study three as status generalisation rather than capability gap matters. The "
              "capability-gap framing is occupied and reads as model benchmarking. Expectation "
              "states theory asks whether influence tracks a visible status marker beyond what "
              "actual competence warrants, which is a sociological question, and agents make label "
              "and capability separable in a way people do not.")

    h2(doc, "Do not claim")
    bullets(doc, [
        "That nobody runs a disconnected baseline. Kong et al. and Not All Flips both do.",
        "That the network-shape question is open. Coherence-Driven closed it at matched degree.",
        "That the decomposition is novel as a move. Not All Flips does a two-part version.",
        "Anything from arXiv:2611.11714 — withdrawn by its authors a day after submission.",
        "That HRV-style circularity has been ruled out by anything other than design — the cold "
        "replay confound is bounded, not eliminated.",
    ])

    h2(doc, "How the methods chapter is structured")
    body(doc, "The spine moved from an estimator to a control. The earlier design was "
              "organised around the relational event model — a social-science method "
              "applied to a new object, which was the methodological hook. That cannot "
              "carry the chapter now, because the model is conditional on a design "
              "decision that is still open and it no longer carries any inference. What "
              "replaces it is older and better precedented: the yoked control. Church "
              "(1964) named the design; the contribution is applying it where exposure can "
              "be held fixed while responsiveness is removed.")
    table(doc,
          ["", "Section", "Contains"],
          [["3.1", "Design",
            "Randomised experiment, the channel as treatment, the three arms and the "
            "three subtractions. Where the yoked control is named and Church cited."],
           ["3.2", "The task and the item set",
            "Estimation rather than classification and why numeric is load-bearing; the "
            "two scored families and the contamination control."],
           ["3.3", "Agents and sources of heterogeneity",
            "Twenty-four agents, one pinned model, personas against identical prompts as "
            "the second axis. The temperature-availability constraint belongs here, "
            "because it determines which model can be pinned at all."],
           ["3.4", "Outcome and coding",
            "The longest section. Binary adoption against Weight of Advice, the "
            "trimodality, why a single threshold is a researcher degree of freedom, and "
            "the decision to report a curve."],
           ["3.5", "Estimands and units of analysis",
            "Agent level for Q1 because severed agents are independent; run level for Q2 "
            "and Q3 because agents inside a run are not, and that non-independence is the "
            "phenomenon rather than a nuisance."],
           ["3.6", "Estimation",
            "Short and technical. Wilson intervals over the floor surface; Kruskal–Wallis "
            "and exact permutation at run level; TOST for the equivalence claim; "
            "discrete-time hazard as description with a wild cluster bootstrap."],
           ["3.7", "Power and the design effect",
            "1 + (m−1)·ICC with m = 24, stated rather than implied."],
           ["3.8", "Pre-registration and the kill criterion",
            "Coding rule, SESOI, the sixty per cent floor stop, and the floor-as-headline "
            "framing registered before any network result exists."]])
    body(doc, "Two placement decisions. The relational event model goes into 3.6 as a "
              "paragraph, or into an appendix, described as estimable only if agents "
              "choose recipients and reported as future work otherwise — not deleted, and "
              "not defended. And the temperature constraint does not go in limitations, "
              "where it reads as an excuse; in 3.3 it is a design fact that bounds what "
              "the result generalises to.")
    body(doc, "The chapter is not less quantitative for losing the model. The content "
              "moved from fitting an estimator to measurement design, inference under "
              "clustering, and equivalence testing — on data whose shape was not chosen "
              "by the analyst.")
    body(doc, "Section-by-section drafting notes, including what is written, what is "
              "blocked on the pilot, and the citation per section, are in "
              "Thesis_Methods_Outline_canonical_20261205.docx.")

    h2(doc, "Amendment log")
    table(doc,
          ["Date", "What moved", "What moved it"],
          [["26 Nov 2026", "Design locked at: three arms, one clustered wiring, 3 × 10 runs, "
                           "run-level primary, floor as headline, programme ordering 1 → 3 → 4.",
            "Power analysis at run level; agreement with Instinct on ordering; Coherence-Driven "
            "closing the shape question."]])

    out = os.path.join(HERE, "Thesis_Design_LOCKED_canonical_20261205.docx")
    doc.save(out)
    return out


# ============================================================ reading plan ==
def build_reading_plan():
    doc = fresh()

    h1(doc, "The reading plan")
    body(doc, "Date: 26 November 2026 · Thesis due: 22 December 2026 — 26 days · "
              "Companion to Thesis_Design_LOCKED_canonical_20261205.docx")
    body(doc, "This is not the reading list. Thesis_Reading_List_v4_canonical_20261205.docx is the "
              "catalogue and stays canonical — five tiers, everything surfaced, verification status "
              "on each item. This is the short ordered version: what to read, in what order, and "
              "which decision each one closes. Sixteen papers, four of which actually gate the "
              "harness. Everything not listed here is write-up reading and blocks nothing.")

    h2(doc, "Tier 0 — the four that close open decisions")
    body(doc, "None of these is about agent networks, which is the point. The decisions still open "
              "are measurement decisions, and the measurement literature already settled them.")
    table(doc,
          ["Paper", "What it closes", "Status"],
          [["Soll & Larrick (2009), “Strategies for Revising Judgment,” JEP:LMC 35(3), 780–805",
            "The adoption-coding rule, and probably the outcome variable. Gives Weight of Advice — "
            "continuous, no invented threshold, trimodal at 0 / 0.5 / 1.0, with a 20–30% human "
            "benchmark. The most consequential read on this list.",
            "Verified 26 Nov · unread"],
           ["Salganik, Dodds & Watts (2006), “Inequality and Unpredictability in an Artificial "
            "Cultural Market,” Science 311, 854–856",
            "The unit of analysis. Eight independent worlds analysed at world level, decomposing "
            "outcomes into social influence versus intrinsic quality. This is the citation that "
            "makes “N = 10 runs per arm, rank test” read as standard practice rather than retreat.",
            "Unread"],
           ["Wang et al. (2023), “Self-Consistency Improves Chain of Thought Reasoning,” ICLR · "
            "arXiv:2203.11171",
            "The floor under another name. Sampling K independent completions at temperature T and "
            "measuring agreement is σ₀². Published dispersion figures to calibrate against before "
            "spending an API call.",
            "Unread"],
           ["Renze & Guven (2024), “The Effect of Sampling Temperature on Problem Solving,” "
            "Findings of EMNLP · arXiv:2402.05201",
            "The bounds of the temperature sweep. Accuracy is flat 0.0–1.0 and degrades past 1.2, "
            "so there is no point piloting above about 1.2. Read for the band, not the answer — "
            "they measure accuracy, the floor needs dispersion.",
            "Verified 26 Nov"]])

    h2(doc, "Tier 1 — the sociological spine")
    body(doc, "Three papers, one afternoon. These are what make the restated question — interaction "
              "versus being the same model — legible as social science rather than as an LLM "
              "benchmark. All three are already in section 9 of the Obsidian reading list.")
    bullets(doc, [
        "Manski (1993), “Identification of Endogenous Social Effects: The Reflection Problem,” "
        "Review of Economic Studies 60(3). Why peer effects are not identified observationally: "
        "endogenous, contextual and correlated effects are entangled. The thesis is this problem "
        "with the correlated-effects term made directly observable.",
        "Shalizi & Thomas (2011), “Homophily and Contagion Are Generically Confounded in "
        "Observational Social Network Studies,” Sociological Methods & Research 40(2). The "
        "impossibility result the design routes around. Ties can be assigned in human experiments "
        "too; what agent systems add is that traits are assignable alongside them.",
        "Kleinberg & Raghavan (2021), “Algorithmic monoculture and social welfare,” PNAS 118(22). "
        "The substantive reading of the baseline-homogeneity term. If most apparent collective "
        "behaviour is disposition rather than interaction, that is a monoculture finding.",
    ])

    h2(doc, "Tier 2 — before the analysis section is written")
    bullets(doc, [
        "Allison (1982), “Discrete-Time Methods for the Analysis of Event Histories,” Sociological "
        "Methodology 13, 61–98. The canonical reference for the estimator already committed to — "
        "discrete-time hazard rather than Cox, because rounds are discrete and ties are dense.",
        "Lakens (2017), “Equivalence Tests: A Practical Primer,” SPPS 8(4), 355–362. How to run "
        "TOST and report a bound. Load-bearing, because the likely headline is an equivalence claim.",
        "Cameron, Gelbach & Miller (2008), “Bootstrap-Based Improvements for Inference with "
        "Clustered Errors,” REStat 90(3), 414–427. Wild cluster bootstrap for few clusters — the "
        "same wall hit on the Time Series fixed-effects lab in November.",
        "Church (1964), “Systematic effect of random error in the yoked control design,” "
        "Psychological Bulletin 62(2), 122–131. The cold-message problem under its original name. "
        "Decision 4 is currently resolved from a bound rather than from the literature that named "
        "the failure mode.",
    ])

    h2(doc, "Tier 3 — cite and differentiate, do not claim")
    body(doc, "These occupy the adjacent ground. The novelty claim narrowed four times across "
              "22–25 November because of them, and the write-up has to engage each one directly.")
    bullets(doc, [
        "Not All Flips Are Conformity, arXiv:2606.00820 — verified. Severed control in a debate "
        "setting plus a two-part decomposition. 37% of agent-question pairs change with no peer "
        "input. Table 1 is also the source of the cold-replay bound: self-reflection 36.98, "
        "stance-only 46.85, full reasoning 50.56, so peer reasoning text is 3.71pp of a 13.58pp "
        "channel effect, about 27%.",
        "Coherence-Driven Belief Formation, arXiv:2610.02654 — read, resolved. Network shape at "
        "matched degree. This is why shape is cited rather than run.",
        "Who Convinced Whom, arXiv:2610.35930 — second floor precedent. Flagged 22 November, still "
        "unread. This is the oldest outstanding verification on the list.",
        "Kong et al. (2026), arXiv:2605.17193 — nearest competitor; their N=1 condition confounds "
        "prompt with channel.",
        "Debate or Vote, NeurIPS 2025, arXiv:2508.17536 — the severed baseline under another name.",
        "At Equal Inference Cost, Multi-Agent Structure Does Not Beat a Single Frozen Agent, "
        "arXiv:2609.04217 — the strongest statement of the null; pre-empts any performance framing.",
    ])

    h2(doc, "Tier 4 — for the next study, not this one")
    body(doc, "Study three mixes a stronger and a weaker model. Framed as capability gap it is "
              "occupied and reads as benchmarking; framed as status generalisation it is sociology. "
              "These are new to the reading list as of 26 November, added as section 17.")
    bullets(doc, [
        "Berger, Cohen & Zelditch (1972), “Status Characteristics and Social Interaction,” ASR "
        "37(3), 241–255. Expectation states theory: influence in task groups follows expected "
        "competence, and expectations form from status markers whether or not those markers "
        "predict competence.",
        "Correll & Ridgeway (2003), “Expectation States Theory,” in Handbook of Social Psychology. "
        "The review to cite instead of reconstructing the programme from primary sources.",
        "Becker, Brackbill & Centola (2017), “Network dynamics of social influence in the wisdom of "
        "crowds,” PNAS 114(26). Already on the list at section 10 — this question run on people.",
        "Yaniv (2004), “Receiving Other People's Advice,” OBHDP 93, 1–13. Egocentric discounting "
        "predicts under-weighting the stronger model; status generalisation predicts over-weighting "
        "the labelled one. Competing predictions make study three testable.",
    ])

    h2(doc, "Order")
    table(doc,
          ["Day", "Read", "Then"],
          [["26 Nov", "Soll & Larrick · Renze & Guven",
            "Pre-register the coding rule and fix the sweep at 0.0–1.2"],
           ["27 Nov", "Wang et al. · Salganik et al.",
            "Build and run the floor harness; the unit of analysis is settled"],
           ["28 Nov", "Manski · Shalizi & Thomas · Kleinberg & Raghavan",
            "Write the framing section — this is the sociology"],
           ["29 Nov", "Allison · Lakens",
            "Write the analysis plan before seeing data"],
           ["30 Nov", "Church · Who Convinced Whom",
            "Close the replay-source decision properly; run the floor curve"],
           ["1–2 Dec", "Cameron et al., if the null looks live",
            "Adviser meeting with the floor curve in hand"],
           ["Later", "Tier 3 in full · Tier 4",
            "Write-up and the next-study section. Blocks nothing."]])

    h2(doc, "What must not be cited")
    bullets(doc, [
        "arXiv:2611.11714, Information Networks — withdrawn by its authors a day after submission. "
        "Already removed from the deck.",
        "The eight papers surfaced on 24 November that remain unverified — one search pass, not read.",
        "The claim that a single initialisation sentence moved collective payoff more than three "
        "times the topology range. Search asserted it; direct fetch did not confirm it.",
        "Any dispersion-across-temperature figure for estimation tasks. None exists in the "
        "literature — that gap sits inside the pilot and is a small methodological contribution "
        "in its own right.",
    ])

    out = os.path.join(HERE, "Thesis_Reading_Plan_canonical_20261205.docx")
    doc.save(out)
    return out


# ========================================================= methods outline ==
def build_methods_outline():
    doc = fresh()

    h1(doc, "Methods chapter — drafting outline")
    body(doc, "Date: 27 November 2026 · Thesis due: 22 December 2026 — 25 days · "
              "Companion to Thesis_Design_LOCKED_canonical_20261205.docx")
    body(doc, "The locked design says what the study is. This says how chapter three gets "
              "written: what goes in each section, which citation carries it, what can be "
              "drafted today, and what is blocked on the floor pilot. Roughly 3,500 words "
              "for the chapter, which is why the per-section budgets below are tight.")

    h2(doc, "The spine")
    body(doc, "The chapter is organised around a control, not an estimator. The earlier "
              "version was built on the relational event model — none of the 508 citations "
              "of Butts applies one to agent logs, which was the methodological hook. That "
              "hook is gone: the model is conditional on whether agents choose recipients, "
              "a decision still open, and under the inversion it carries no inference at "
              "all. The replacement is the yoked control, named by Church (1964), applied "
              "where exposure is held fixed and only responsiveness is removed.")
    body(doc, "Practically this means the chapter answers two questions in order — what is "
              "held constant, and what is removed — and only then explains how the "
              "resulting numbers are estimated. Estimation is a short section near the end "
              "rather than the organising principle.")

    h2(doc, "Sections")
    table(doc,
          ["", "Section", "Carries it", "Status"],
          [["3.1", "Design — arms, subtractions, the yoked control",
            "Church (1964); Crutchfield (1955)",
            "Draftable now. Nothing here depends on data."],
           ["3.2", "The task and the item set",
            "Lorenz et al. (2011) for the task; the Fermi family needs no citation, only "
            "an argument",
            "Draftable now."],
           ["3.3", "Agents and sources of heterogeneity",
            "No external citation; the temperature-availability constraint is a fact about "
            "current model APIs and is stated as scope",
            "Draftable now."],
           ["3.4", "Outcome and coding",
            "Soll & Larrick (2009) throughout; Yaniv (2004) for the human benchmark",
            "Draftable now, and should be drafted first — it is the longest section and "
            "the one a methods committee reads hardest."],
           ["3.5", "Estimands and units of analysis",
            "Salganik, Dodds & Watts (2006) for run-as-unit; Manski (1993) and Shalizi & "
            "Thomas (2011) for why the control must be built rather than adjusted for",
            "Draftable now."],
           ["3.6", "Estimation",
            "Allison (1982) for the hazard model; Lakens (2017) for TOST; Cameron, Gelbach "
            "& Miller (2008) for few-cluster inference",
            "Draftable now. Keep it short and technical."],
           ["3.7", "Power and the design effect",
            "Design effect 1 + (m−1)·ICC",
            "Blocked — the ICC is measured, not assumed. Write the formula and the "
            "argument now, leave the number as a gap."],
           ["3.8", "Pre-registration and the kill criterion",
            "No citation needed",
            "Must be written BEFORE the pilot runs, not after. If it is written afterwards "
            "it is not a pre-registration."]])

    h2(doc, "Order of drafting")
    bullets(doc, [
        "3.8 first, today, because it stops being a pre-registration the moment the pilot "
        "runs. It is the shortest section in the chapter and the only one with a deadline "
        "attached to an event rather than to a date.",
        "3.4 second. It is the longest, the most contested, and the one that determines "
        "what the results chapter can say.",
        "3.1, 3.2, 3.3, 3.5, 3.6 in any order — all draftable without data.",
        "3.7 last, with the ICC left as a gap until the pilot fills it.",
    ])

    h2(doc, "Where the relational event model goes")
    body(doc, "Into 3.6 as a paragraph, or into an appendix. The honest framing is that it "
              "was the methodological hook and the redesign made it contingent: estimable "
              "only if agents choose recipients, reported as future work otherwise. Do not "
              "delete it — it is the reason several reading-list entries exist and it "
              "remains the natural next instrument. Do not defend it either. A sentence "
              "saying what it would have shown and what would make it estimable is enough.")

    h2(doc, "Two things that will be asked, and the answers")
    table(doc,
          ["Question", "Answer"],
          [["Is this still a quantitative methods thesis without the model?",
            "The quantitative content moved rather than disappeared: from fitting an "
            "estimator to measurement design, inference under clustering, and equivalence "
            "testing. It is the harder version, and it runs on data whose shape was not "
            "chosen by the analyst — which the relational event model, fitted to logs from "
            "a harness of my own design, would not have been."],
           ["Why is the headline a null?",
            "It is not, under the inversion. The headline is the floor, which is a positive "
            "measurement with a human benchmark attached. The null — that responsiveness "
            "adds little — is the extension, and it is reported as an equivalence bound "
            "rather than as a failure to reject."]])

    h2(doc, "Not in this chapter")
    bullets(doc, [
        "The network results. Chapter three is methods; the floor surface, the arm "
        "contrasts and the contamination comparison are results.",
        "The programme — mixed intelligence, mixed goals — which belongs in the discussion "
        "as future work, not in methods as scope.",
        "Any defence of the shape question. It is closed, cited and not run.",
    ])

    out = os.path.join(HERE, "Thesis_Methods_Outline_canonical_20261205.docx")
    doc.save(out)
    return out


if __name__ == "__main__":
    for path in (build_design_lock(), build_reading_plan(), build_methods_outline()):
        print(f"wrote {path}")
