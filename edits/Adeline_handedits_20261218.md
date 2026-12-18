# Adeline's hand edits, pulled out of Pages on 18 December 2026

Exported from `~/Documents/Columbia Classes/thesis readings/Thesis_ReadingCopy_20261217.pages`
with Pages still open on it. Full export alongside this file as
`ReadingCopy_handedits_20261218.docx` / `.md`.

## ⚠️ The base is stale

That .pages was made from the reading copy generated on **17 December**, before
two things changed:

- **Before chapters 5 and 6 were swapped.** It still says §6.2a for the probe
  (a section that never existed — it was §6.3a, now §5.3a), §6.6 and §6.7 for
  the mechanism and capitulation target (now §5.6 and §5.7).
- **Before §5.7 was hedged.** It still carries "Distance does not rescue the
  correction reading either", which was withdrawn on 18 December because the
  gradient is consistent with correction too.
- **Before Chapter 1 was drafted.** Chapter 1 in that file is still the
  `OpenQuestions` scoping memo — "This is Q1 restated", "This is the strongest
  claim available and should lead the introduction" — with her own introduction
  pasted in above it.

So most of the 156 differing blocks are the old generated text, not edits.
Three things in it are genuinely hers and are worth keeping.

## 1. Cover page details — not recorded anywhere in the repo

> Attributing convergence in agent populations
> Adeline Setiawan · AS7429
> Columbia QMSS Masters Thesis
> Advisor: Prof Greg Eirich

## 2. Her introduction, as edited in Pages

Marked `[WIP]`. Keeps the May 2026 anecdote with the quotations still as
`xxxxx`, expands the Shalizi/Manski passage more fully than the canonical
draft, corrects "Red hats" to "Red teams", and folds in a monoculture
paragraph. Her inline questions are left in place, in brackets.

---

\[WIP\]

In May 2026, a swarm of OpenAI agents supposedly broke out of their lab, took siege of an open source messaging board. Prominent agents proceeded to lead other agents to hack hugging face. Red teams and researchers at OpenAI and METR analysed the logs, and claimed that "xxxxx". However, even METR conceded that xxxx... It's spurious to attribute this observational behaviour to simply influence or coordination.\
\
When a population of agents end up "coordinating", we can't tell if it was because they the agents started alike because they run on on base model, and their errors are linked before any one "speaks". They may have been exposed to the same thing, or they may have genuinely influenced each other. Observational data alone cannot separate these three.

Social network scientists describe this as the generic confounding of peer contagion and latent homophily (Shalizi and Thomas, 2011). When observing connected nodes behaving similarly in a network, it is difficult to separate *why* their behaviours correlate. In social networks, an edge transmits influence in both directions simultaneously. Meanwhile econometricians state this as the "reflection problem" in "linear-in-means" (Manski, 1993). The group mean is itself a function of the individual behaviour being explained; endogenous and contextual effects are not separately identifiable. A person\'s behaviour is a mirror reflection of their group\'s average behaviour.\
\
Studies in network structure isolate true peer influence by treating indirect connections (friends of friends[^1]) as natural instrumental variables. The unusual perks of studying agents is that we can isolate the channels directly.\
\
This thesis decomposes observed "coordination" into baseline homogeneity, exposure, and transmission, and measures them by subtraction. Three arms are run on one grid, each differing from the next by exactly one capability.\
\
In the severed arm (baseline), no network nor message reaches an agent. The only thing which reaches an agent is the question and its own previous answer. In the replay arm[^2] (exposure), recorded peer answers reach an agent, but nothing it writes reaches another agent. This way it's exposed to content that cannot have been produced in response to it. In the live arm (transmission), answers reach an agent, and its own answers reach other neighbouring agents.\
\
The experiment is conducted on a population is 24 agents on Claude-Opus-4-5[^3]. The agents answer 12 numeric estimation items over 5 rounds. Of these 12 items, half are Lorenz questions with published human first-round aggregates, the other half are Fermi questions with no published answers at all. Sampling temperature is crossed at five levels with the source of difference between agents: identical prompts, under which they vary only by sampling, or twenty-four personas, under which they differ before they answer. We define a claim as planted off the true value, so what is counted is the agents' movement towards something false.\
\
The registered outcome is a measure called Weight of Advice, borrowed from human advice-taking research. In this context, it's defined as the share of the distance to that claim an agent travelled, and detects whether agents average towards one another. The external reference point (the human advice-taking literature) reports movement of roughly 20-30% towards advice.\
\
We also introduced a secondary measure: dispersion, defined as spread between agents. While Weight of Advice measures distance to the planted claim, dispersion measures distances to other agents. Together they say the population converged on itself and ignored the outsider. Both facts describe the same agents, and they are compatible because the two measures point at different targets.\
\
At baseline, the Weight of Advice is zero in every cell of the severed arm, and fewer than 2% revise at all. Agents do not move towards a claim they were not shown. Since there is no correlated-effects term to subtract, any convergence observed in the connected arms is attributable to communication.

Read the other way, the same measurement suggests monoculture. At temperature 0.3 and 0.5 with identical prompts, 24 separately instantiated agents answering alone produce the same number on the same question. Raising the temperature does not break it. Even under personas, three quarters already share one value before any exchange. The monoculture is not only what these agents converge to. It is how little there was to converge from.\
\
Weight of Advice is also null in the connected arms. Yet under heterogenous personas, dispersion collapses within a round or two in replay and live. The spread remained flat in severed.\
\
This suggests that the agents do not average towards one another. Yet we found that the connected arms converge. Averaging leaves a signature. Take the mean of eight neighbours holding different numbers and the result is a ninth number that none of them held. A process that averages therefore scatters agents onto values that did not previously exist, which is what the null does 83 - 90 % of the time. These agents do the opposite. They land on a value that is already in the room, matching the majority\'s answer to the digit. This is conformity.\
\
We noticed the agents capitulate more readily when they were closer to "the truth". On the other hand, error correction predicts that a dissenter abandons its answer more often when the majority is closer to the truth. The measured gap runs the other way. In the live arm 76.9% capitulate when the majority is further from the truth than they are, against 70.8% when it is closer, and the gap is negative in every arm. Agents who were right give way slightly more readily than agents who were wrong.

Distance does not rescue the correction reading either. The dissenters furthest from the consensus, who have most to give up, capitulate most: 84% at 0.4 to 1.0 log units out, and all of them beyond that.

We infer this as conformity in a network instead of error correction. The population's accuracy improves only as a by-product of where the consensus happened to sit. \[what does this mean\]\
\
Two implications follow. Weight of Advice is calibrated on human advice-taking, where movement is partial. Agents however, do not move partially so the measure reads zero on a population that is converging. Counting adopters instead only relocates the problem, because the share coded as adopters falls from 19.2 to 3.2 percent across the six registered thresholds.\
\
The second is about modelling. Agent population models carry a self-reliance term. That is, how far an agent stays anchored to its own prior rather than updating towards what it reads. And fix it by hand, as a property of the agent. It is not one. With nothing to attend to these agents are almost immovable: forty revisions in 2,604 agent-items. Shown the same claim directly in an exploratory condition run after the floor result, 51.7 percent revise at a mean weight of 0.274, inside the human band. One constant cannot produce both, and the values those harnesses assign sit between the two rather than at either.

## \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  Directly answered

### Monoculture

> Every agent runs on the same base model, so their mistakes are linked and they can agree with each other even when they are all wrong.

This is Q1 restated. The severed floor **is** the measurement of correlated error from a shared base model: agents that never communicate, moving or not moving toward a claim none of them received.

Two features make the fit exact rather than approximate. The planted claim is placed **off the true value**, so the outcome variable is movement toward something false --- "agree even when wrong" is what is being counted, not inferred. And the Fermi family has no published answer at all, so a flat lorenz result beside a non-flat fermi result would indicate memorisation rather than a floor.

If the floor comes in high, the worry becomes a number. No published figure exists for dispersion or Weight of Advice across rounds on estimation tasks.

**This is the strongest claim available and should lead the introduction.**

### Emergent behaviour --- the attribution half only

> We cannot yet predict when groups of agents will collude, herd, or create norms nobody designed.

This thesis does not predict when. It supplies the baseline any such claim has to clear: how much of the apparent coordination was present before anyone communicated. That converts emergence from an observation into a quantity with a null attached.

The decomposition --- baseline homogeneity, exposure, transmission --- is the frame. Only the first term will be measured; the second and third are registered and unexecuted.

### Evaluation and benchmarks --- as a methods contribution

> Most tests are small, short and artificial.

Two reusable things come out of this design rather than out of its results.

The **severed / replay / live triad** is a control set any study of agent convergence can adopt, with the yoked arm named from Crutchfield (1955) and Church (1964) rather than invented.

The **pre-registered threshold surface** is a measurement discipline. The demonstration is already in hand: the same simulated data gives 31% of severed agents counted as adopters at a threshold of 0.05 and approximately none at 0.70, with temperature held still. Any benchmark reporting a single adoption rate is reporting an arbitrary choice. **This argument holds even if no pilot ever runs**, because it is about design, not findings.

## Partially informs

**Simulation versus reality.** The lorenz items carry published *human* first-round aggregates, so agent Weight of Advice can be compared to the human 20--30% band **on the same questions**. Narrow, but a real data point on whether AI societies behave like the people they are used to simulate. It costs nothing extra and should survive any cut.

**Scaling.** Adjacent, not answered. The σ₀²/K argument is a scaling result about message count, and the degree analysis --- diameter against the cap on rounds --- is structural. But group size is fixed at 24, so nothing here speaks to whether more agents help or add noise.

**Group-level alignment.** A floor produced by shared disposition is a group-level failure mode that no per-agent audit detects. This design quantifies one component of it. State as an implication, carefully, not as a result.

**Oversight at scale.** One sentence at most: if the monitors share the base model, the floor applies to them too.

## Not touched --- leave out of the introduction

Identity and provenance · prompt injection between agents · reputation across organisations · agent markets, pricing and bid collusion · mechanism design · protocols and their governance (MCP, A2A) · discovery and routing · liability for harm in a chain of agents.

Nothing in this design bears on any of them. Gesturing at them to widen the apparent contribution is the failure this file exists to prevent.

## Where this lands in the deck

Slide 5's "a literature at risk" card is already the monoculture framing --- *"if the transmitted component is small, work on emergent agent behaviour is measuring monoculture."* That is the thread for chapter 1. Slide 5's **Implications** block carries the three payoffs in plain words.
