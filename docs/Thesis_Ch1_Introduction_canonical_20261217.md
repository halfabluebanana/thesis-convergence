# 1. Introduction and research question

*Draft, 17 December 2026; cut 18 December from 1,066 words to 598, then the
monoculture finding and the standing of the three findings folded back in,
and the conformity claim hedged to what the intervals support, taking it to 794 — about 3.2 double-spaced pages against the guidance's 2.0. Written from
`Thesis_Ch1_OpenQuestions_canonical_20261211.md`
(scoping only), §3.1, §4.1, §4.4, §5.1–5.2, §6.1–6.4 and §7.1. A review appendix
at the end is **not part of the chapter**.*

---

When a population of AI agents ends up agreeing, the agreement does not say
why. They may have started alike, because they share a base model. They may
have seen the same thing. Or they may have moved one another. Observational
data cannot separate the three: Shalizi and Thomas (2011) show that homophily
and contagion are generically confounded, and Manski (1993) shows that in the
linear-in-means case the group mean is itself a function of the behaviour it is
meant to explain.

Agent populations allow what the human case does not. The channel is not a
nuisance to be modelled. It can be switched off.

This thesis decomposes apparent coordination into baseline homogeneity,
exposure and transmission, and measures the terms by subtraction. Three arms
run on one grid, each adding one capability. In the severed arm nothing reaches
an agent. In the replay arm recorded peer answers reach it, but nothing it
writes reaches anyone. In the live arm its answers reach its neighbours. The
replay arm is a yoked control, after Crutchfield (1955).

The population is 24 agents on `claude-opus-4-5`, answering twelve numeric
estimation items over five rounds. Sampling temperature is crossed at five
levels with the source of difference between agents: identical prompts, under
which they vary only by sampling, or twenty-four personas, under which they
differ before they answer. A claim is planted off the true value. The
registered outcome is Weight of Advice, the share of the distance to that claim
an agent travelled.

The baseline contributes nothing. Alone, agents do not move toward a claim they
were never shown: Weight of Advice is zero in every cell of the severed arm,
and fewer than two percent revise at all. There is no correlated-effects term
to subtract, so any convergence in the connected arms is caused by
communication. The identification problem is settled by measurement rather than
by a model.

Read the other way, the same measurement is less comfortable. At temperature
0.3 and 0.5 with identical prompts, twenty-four separately instantiated agents
answering alone produce the same number on the same question; raising the
temperature does not break it. Even under personas, three quarters already
share one value before any exchange. The monoculture is not only what these
agents converge to. It is how little there was to converge from.

Weight of Advice is also null in the connected arms. Yet under personas the
spread between agents collapses within a round or two in replay and live, and
stays flat in severed. The two measures point at different targets. Weight of
Advice measures distance to the planted claim; dispersion measures distance to
the other agents. The population converged on itself and ignored the outsider.

It converged by discrete adoption rather than by averaging. Averaging eight
distinct neighbours produces a ninth distinct number; these agents land on one
that already exists. In the live arm 57.4 percent of dissenters end on the
majority's exact value, against 10 percent under a null that grants total
deference, and none in severed. Whether that adoption is conformity or error
correction is a separate question and the evidence is thinner: dissenters give
way slightly more readily when their own answer was the better one, with the
same sign in all three arms, but the margin is distinguishable from zero only
in the exploratory probe.

Two implications follow. Weight of Advice is calibrated on human advice-taking,
where movement is partial; these agents do not move partially, so the measure
reads zero on a population that is converging. Counting adopters instead only
relocates the problem, because the share coded as adopters falls from 19.2 to
3.2 percent across the six registered thresholds. And the self-reliance term
that agent models fix by hand is not a property of the agent: with nothing to
attend to these agents are almost immovable, and shown a claim directly, 51.7
percent revise at a mean weight of 0.274, inside the human band.

These three findings do not carry equal weight. The measurement result is
the registered one: Weight of Advice was the pre-specified primary
outcome and the threshold surface was pre-specified with it. The monoculture
and the dispersion collapse are secondary. Dispersion was the original primary
outcome, was superseded on 6 December for reasons recorded before any data
existed, and returns here carrying that history. The capitulation mechanism is
exploratory, specified on 15 December after the arms had run. The most striking
of the three therefore rests on the least registered evidence, and Appendix B
records the sequence.

One model, one task family, 24 agents, five rounds. The pre-registration fixes
ten runs per arm as the unit of inference and one sweep per arm exists, so what
is reported here is the pilot. Appendix B records that as a deviation.

---

# NOT PART OF THE CHAPTER — review appendix

**What the cut removed**, from 1,066 words to 598. The Bramoullé sentence on
instruments, which §3.1 covers. The Church clause, which §4.1 states properly.
The item-family sentence, which §4.2 owns. The sentence introducing the
mechanism paragraph and the one closing the implications, both of which
announced what the next sentence was about to say. Most of the em-dash asides.
Two metaphors, including "a parameter choice wearing the clothes of an
observation", which was doing a job a plain clause does better.

**What the cut protected**, deliberately: the averaging-signature sentence,
without which capitulation is an assertion the reader cannot follow; the
sentence contrasting what the two measures point at; the clause introducing
personas, since the dispersion result is stated in terms of them; and the scope
paragraph.

**The opening.** The draft you wrote opens on a May 2026 incident involving
OpenAI agents, a messaging board and Hugging Face, with the quotations left as
placeholders. It is not here, for two reasons, and the decision is yours. It
needs an exact citation before it can be used at all. And it is about agents
coordinating an attack, where this thesis measures 24 agents estimating
numbers. If you keep it, it is one sentence at the front, and the first
paragraph then needs "for instance" rather than a fresh start. At 794 words
the chapter is already over budget, so it would have to replace something.

**Numbers used, and where they come from.** WOA zero and revision under 2% —
§6.2, §6.5. 57.4% / 10% — §5.7. Adoption 19.2 → 3.2 — Table 7, §6.4. Probe
51.7% and mean 0.274 — §7.1. Ten-runs deviation — Appendix B, deviation 9.

**Qualifiers that must not be dropped in a later edit.** "Under personas" is
load-bearing: identical-prompt cells sit at 0.0% dispersion in every arm at
every round, so the whole dispersion result rests on the persona cells. The
probe is exploratory, specified after the floor result, and must never read as
registered.

**Citations to verify.** Shalizi and Thomas (2011) and Manski (1993) are new
here and are not yet on Chapter 3's cited-from-standing list. Crutchfield
(1955) is already on it.
