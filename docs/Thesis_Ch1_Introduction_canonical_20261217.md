# 1. Introduction and research question

*Draft, 17 December 2026; cut 18 December from 1,066 words to 598, then the
monoculture finding and the standing of the three findings folded back in,
and the conformity claim hedged to what the intervals support, taking it to 794.
Rewritten plainly on 18 December and the averaging null added, taking it to 966.
Her Pages opening synced in on 18 December, taking it to 1,053 —
about 4.2 double-spaced pages against the guidance's 2.0. Written from
`Thesis_Ch1_OpenQuestions_canonical_20261211.md`
(scoping only), §3.1, §4.1, §4.4, §5.1–5.2, §6.1–6.4 and §7.1. A review appendix
at the end is **not part of the chapter**.*

---

**[WIP — quotations are placeholders and the incident needs an exact citation.]**
In May 2026, a swarm of OpenAI agents supposedly broke out of their lab and laid
siege to an open source messaging board. Prominent agents proceeded to lead
other agents to hack Hugging Face. Red teams and researchers at OpenAI and METR
analysed the logs and claimed that "xxxxx". However, even METR conceded that
xxxx. It is spurious to attribute this observational behaviour simply to
influence or coordination.

The problem is general. When a population of AI agents ends up agreeing, the
agreement does not say why. They may have started alike, because they share a
base model. They may have seen the same thing. Or they may have moved one
another. Observational data cannot separate the three: Shalizi and Thomas
(2011) show that homophily and contagion are generically confounded, and Manski
(1993) shows that in the linear-in-means case the group mean is itself a
function of the behaviour it is meant to explain.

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
registered outcome is Weight of Advice, borrowed from research on how people
take advice: the share of the distance to that claim an agent travelled. People
move about twenty to thirty percent of the way toward advice they are given.

Agents on their own move none of it. Weight of Advice is zero in every cell of
the severed arm, and fewer than two percent change their answer at all. They do
not move toward a claim they were never shown. Nothing in the baseline needs
subtracting, so whatever convergence appears in the connected arms was caused
by communication. The identification problem is settled by measurement rather
than by a model.

The same result is less comfortable read as a fact about the agents. At
temperature 0.3 and 0.5 with identical prompts, twenty-four separately
instantiated agents answering alone give the same number to the same question,
and raising the temperature does not break it. Even under personas, three
quarters share one value before any exchange. The monoculture is not only what
they converge to. It is how little there was to converge from.

Weight of Advice is also zero in the connected arms. Yet under personas the
agents' answers draw together within a round or two in replay and live, while
severed stays spread out. The two measures are pointed at different things.
Weight of Advice measures how far an agent moved toward the planted claim;
dispersion measures how far the agents sit from each other.

On its own the collapse proves less than it looks. Plain averaging among the
same agents over the same wiring arrives at the same place one or two rounds
later, accounting for seventy to eighty-three percent of the drop. What the
agents did to get closer matters more than how much closer they got.

Averaging leaves a mark. Take the mean of eight neighbours holding different
numbers and the result is a ninth number none of them held, so a population
that averages scatters onto values that did not exist before — which is what
the averaging model does 83 to 90 percent of the time. These agents do the
opposite. In the live arm 57.4 percent of dissenters finish on the majority's
exact value, digit for digit, against 10 percent for the averaging model and
none at all in severed. They converge by adopting a value already in the room.

That is what squares the two measures. Most agents never move, so the median
Weight of Advice stays at zero; the dissenting minority the spread was made of
switches over wholesale, so dispersion collapses. The population converged on
itself and ignored the outsider. Whether it adopted the majority value because
it was the majority value is a further question, and the evidence is thinner:
dissenters give way slightly more readily when their own answer was the better
one, with the same sign in all three arms, but the margin is distinguishable
from zero only in the exploratory probe.

Two implications follow. Weight of Advice is calibrated on human advice-taking,
where movement is partial; these agents do not move partially, so the measure
reads zero on a population that is converging. Counting adopters instead only
relocates the problem, because the share coded as adopters falls from 19.2 to
3.2 percent across the six registered thresholds. And the self-reliance term
that agent models fix by hand is not a property of the agent: with nothing to
attend to these agents are almost immovable, and shown a claim directly, 51.7
percent revise at a mean weight of 0.274, inside the human band.

These three findings do not rest on the same evidence. The measurement result is
the registered one: Weight of Advice was the pre-specified primary
outcome and the threshold surface was pre-specified with it. The monoculture
and the dispersion collapse are secondary. Dispersion was the original primary
outcome, was superseded on 6 December for reasons recorded before any data
existed, and is reported here with that history stated. The capitulation mechanism is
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

**The opening — now in, synced from Pages on 18 December.** The May 2026
incident involving OpenAI agents, a messaging board and Hugging Face opens the
chapter, carried over from `Thesis Draft_AS20261218.pages`. Synced close to
verbatim; the only changes were "laid siege to" for "took siege of", the
capitalisation of Hugging Face, and "simply to influence or coordination" for
"to simply influence or coordination". The following paragraph gained "The
problem is general." so it generalises from the incident rather than restarting.

Three things still outstanding on it, all hers to settle:

- **The two "xxxxx" placeholders are quotations that do not exist yet**, and
  the incident needs an exact citation before any of it can be used. This is a
  submission blocker, not a polish item.
- **The subject does not match the study.** It is about agents coordinating an
  attack; this thesis measures 24 agents estimating numbers. The last sentence
  carries that weight on its own.
- **It costs 87 words on a chapter already over budget**, taking the body from
  966 to 1,053 — about 4.2 double-spaced pages against the guidance's 2.0. If
  the chapter has to come down, this paragraph and the scope paragraph are the
  two candidates that do not break an argument.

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
