# 1. Introduction and research question

*Draft, 17 December 2026; rewritten 18 December for legibility — the mechanism
and implications paragraphs, the heterogeneity factor, and the contrast between
the two outcome measures. Target 2 pages ≈ 500 words; **this runs to 1,066, so
it is now more than twice its budget** and the cut is no longer optional. See
the review appendix. Written from
`Thesis_Ch1_OpenQuestions_canonical_20261211.md` (scoping only), §3.1, §4.1,
§4.4, §5.1–5.2, §6.1–6.4 and §7.1. A review appendix at the end is **not part of
the chapter**.*

---

When a population of AI agents ends up agreeing, the agreement cannot tell you
why. Three different histories produce the same picture. The agents may have
started alike, because they run on one base model and their errors are linked
before anyone speaks. They may have been exposed to the same thing. Or they may
genuinely have moved one another. Observational data cannot separate the three:
connected units that grow similar are indistinguishable from similar units that
were connected, which Shalizi and Thomas (2011) state as the generic
confounding of homophily and contagion, and which Manski (1993) states for the
linear-in-means case as the reflection problem — the group mean is itself a
function of the individual behaviour being explained, so endogenous and
contextual effects are not separately identified. Network studies recover peer
influence under assumptions, using the structure of indirect ties as
instruments (Bramoullé, Djebbari and Fortin, 2009).

Agent populations permit something the human case does not. The channel is not
a nuisance to be modelled; it is a line in a configuration file. It can be cut.

This thesis therefore decomposes apparent coordination into three terms —
baseline homogeneity, exposure, and transmission — and measures them by
subtraction rather than by adjustment. Three arms are run on one grid, each
differing from the next by exactly one capability. In the **severed** arm
nothing reaches an agent: no network, no message passing, only the question and
its own previous answer. In the **replay** arm recorded peer answers reach an
agent but nothing it writes reaches anyone, so it is exposed to content that
cannot have been produced in response to it. In the **live** arm answers reach
an agent and its own answers reach its neighbours. The replay arm is a yoked
control in the sense of Crutchfield (1955), and Church (1964) supplies the
standing caution about yoking that §4.1 carries forward.

The population is 24 agents on `claude-opus-4-5`, pinned because later models
reject the `temperature` parameter, answering twelve numeric estimation items
over five rounds. Six items have published human first-round aggregates; six
are Fermi questions with no published answer at all. Two things are crossed
over that population: sampling temperature at five levels, and the source of
difference between the agents — either identical prompts, under which they vary
only by sampling, or twenty-four distinct personas, under which they differ
before they answer anything. A claim is planted off the
true value, so what is counted is movement toward something false. The
registered outcome is Weight of Advice — the share of the distance to the
planted claim an agent actually travelled — which requires no threshold and
carries an external reference point, since the human advice-taking literature
reports movement of roughly 20 to 30 percent toward advice.

The baseline contributes nothing. Alone, agents do not move toward a claim they
were never shown: Weight of Advice is zero in every cell of the severed arm,
above a revision rate that never reaches two percent. The consequence is
favourable and unusual. There is no correlated-effects term to subtract, so any
convergence the connected arms show is attributable to communication. The
identification problem that motivates the design is resolved here by
measurement rather than by a model.

What follows is the finding this thesis is built around. Weight of Advice is
null in every arm, including live. The registered contrasts come back at
exactly zero. And yet the connected arms converge: under personas the spread
across agents collapses within a round or two in replay and live while staying
flat in severed. Both facts describe the same agents, and they are compatible
because the two measures point at different targets. Weight of Advice measures
distance to the planted claim; dispersion measures distance to the other
agents. Together they say the population converged on itself and ignored the
outsider.

They are reconciled by a mechanism the measure was not built to see. These
agents do not average toward one another, which is the behaviour Weight of
Advice detects. They capitulate. Averaging eight distinct neighbours produces a
ninth, distinct number; these agents instead land on one that already exists.
57.4 percent of dissenters in the live arm end on the majority's exact value,
against 10 percent under a null that already grants total deference, and never
in the severed arm. They do so slightly more readily when they were the one
closer to the truth. This is conformity, not error correction, and the
population's accuracy improves only as a by-product of where the consensus
happened to sit.

Two implications follow. The first is about measurement. Weight of Advice is
calibrated on human advice-taking, where movement is partial and the fraction
moved is the quantity of interest. These agents do not move partially. The
measure therefore reads zero on a population that is converging almost
completely, and the obvious alternative — counting how many agents moved far
enough to call it adoption — only relocates the problem, because "far enough"
is a free parameter. The share of live agent-items coded as adopters falls from
19.2 percent to 3.2 percent across the six registered thresholds. The ordering
of the arms survives that choice and the level does not, so a single reported
adoption rate is a parameter choice wearing the clothes of an observation.

The second is about modelling. Agent population models carry a self-reliance
term — how far an agent stays anchored to its own prior rather than updating
toward what it reads — and fix it by hand, as a property of the agent. It is
not one. With nothing to attend to these agents are almost immovable: forty
revisions in 2,604 agent-items. Shown the same claim directly in an exploratory
condition run after the floor result, 51.7 percent revise at a mean weight of
0.274, inside the human band. One constant cannot produce both, and the values
those harnesses assign sit between the two rather than at either.

The scope is narrow and bounds every claim above: one model, one task family,
24 agents, five rounds, and one wiring — replay yoked to live — that was
registered and not run. The pre-registration also fixes ten runs per arm as the
unit of inference for the arm contrasts, and one sweep per arm exists. What is
reported here is therefore the pilot, and Appendix B records that as a
deviation rather than a detail.

---

# NOT PART OF THE CHAPTER — review appendix

**The opening.** The draft you wrote opens on a May 2026 incident involving
OpenAI agents, a messaging board and Hugging Face, with the quotations left as
placeholders. It is not in this draft, for two reasons, and the decision is
yours.

1. It needs an exact citation — report, authors, date — before it can be used
   at all. It is currently unverified.
2. Even verified, it is about agents coordinating an attack, and this thesis
   measures 24 agents estimating numbers. The reader arrives at §4 expecting
   security work. The quieter framing above is also the more defensible one.

If you keep it, it belongs as a single sentence before the first paragraph, and
the paragraph then needs "for instance" rather than a fresh start.

**Numbers used, and where they come from.** WOA zero and revision under 2% —
§6.2, §6.5. 57.4% / 10–17% — §5.7. Adoption 19.19 → 3.16 — Table 7, §6.4. Probe
51.7% and mean 0.274 — §7.1. Ten-runs deviation — Appendix B, deviation 9.

**The dispersion sentence is deliberately qualified.** "Under heterogeneous
personas" is load-bearing: identical-prompt cells sit at 0.0% in every arm at
every round, so the whole dispersion result rests on the persona cells. The
collapse is also stated without a pooled figure, because pooling lorenz and
fermi lands on a bimodal boundary — §6.6 reports the pooled version as a figure
that should not be quoted.

**Citations to verify.** Shalizi and Thomas (2011), Manski (1993), Bramoullé,
Djebbari and Fortin (2009), Crutchfield (1955), Church (1964). The last two are
on the cited-from-standing list in Chapter 3's appendix; the first three are
new here and are not yet on it.

**Where to cut the 566 surplus words.** Three rounds of clarification have each
added words, and the chapter is now more than twice its budget. The cut should
be made in this order.

*Safe to lose, roughly 180 words.* The Bramoullé sentence — instruments are a
road not taken here and §3.1 covers them. The Church clause, which §4.1 states
properly. The item-family sentence, which §4.2 owns. The second half of the
modelling implication, which repeats §7.1 almost whole.

*Then compress, roughly 200.* The identification paragraph can lose its second
half once Chapter 3 is doing that work. The two implications can return to one
paragraph now that each has a clear first sentence.

*Protect these four.* The averaging-signature sentence, without which
capitulation is an assertion the reader cannot follow. The sentence contrasting
what the two measures point at, which is the thing readers reconstruct for
themselves otherwise. The clause introducing personas, since the dispersion
result is stated in terms of them. The scope paragraph.

If the remaining 180 cannot be found without touching those, the honest move is
to run long. There is no hard page limit, and an introduction a page over
budget costs less than one a reader cannot follow.

**Still to settle.** Person — this draft is impersonal throughout, matching
Chapters 4 and 7. Your draft moved between "this thesis", "I" and "we"; "we"
should go regardless, since the thesis has one author.
