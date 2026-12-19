# 3. Literature review

*Draft v1, 13 December 2026. Written against the outline in
`Thesis_Draft_v0_canonical_20261211.md` §3. Target 3,750 words ≈ 15 pages at
250 words per double-spaced page. A review appendix at the end lists every
citation that still needs checking against its source — it is **not part of the
chapter** and comes out before submission.*

---

## 3.1 Why influence cannot be read off observation

A population of agents that ends up agreeing has not thereby demonstrated that
anything passed between its members. This is the problem the present design
exists to solve, and it is old enough to have a canonical statement in
economics, a canonical impossibility result in statistics, and a canonical
experimental response in sociology. Taking those three in order explains why
this thesis is built as a control condition rather than as a model fitted to
observed interaction.

Manski (1993) separates three reasons the members of a group resemble one
another. **Endogenous effects** occur when an individual's behaviour varies with
the behaviour of the group. **Contextual effects** occur when it varies with the
group's exogenous characteristics. **Correlated effects** occur when individuals
behave similarly because they are similar to begin with, or because they face a
common environment. Only the first is influence in the ordinary sense. Manski's
reflection problem is that the first two cannot be told apart from observation
of a linear-in-means model, because the group mean that is supposed to explain
individual behaviour is itself composed of that behaviour. The name is exact:
the analyst is watching a mirror and trying to work out which way the causation
runs.

The third term is the one that matters here. In human populations, correlated
effects are a nuisance to be adjusted away, because the shared prior disposition
of a group is not usually observable. In a population of agents instantiated
from a single model, the correlated term is not a nuisance at all. It is a
design parameter, and it can be set, varied, and measured directly. That
inversion is the opportunity this thesis takes.

Shalizi and Thomas (2011) sharpen the problem from a difficulty into an
impossibility. They show that homophily and contagion are generically confounded
in observational network data: when individuals who are alike are also more
likely to be connected, no amount of covariate adjustment separates the
tendency of connected people to become alike from the tendency of alike people
to become connected. The confound is not a small-sample artefact and does not
dissolve with more data. It is a property of the observational design. Their
result is the reason the literature on social influence in networks has moved
toward experiments that assign ties rather than observe them.

Those experiments are the third strand. Centola and Macy (2007) distinguish
simple contagion, which requires one exposure, from complex contagion, which
requires reinforcement from several independent sources — and show that the
long ties that accelerate simple contagion can impede the complex kind. Centola
(2010) tests this by building artificial online health communities and assigning
participants to either a clustered-lattice or a random network of identical
average degree, so that structure varies while degree does not. Health behaviour
spread further and faster in the clustered condition. The design logic is the
one adopted here: hold the quantity of exposure fixed, vary its arrangement, and
attribute the difference to the arrangement.

It is worth being precise about what this thesis inherits from that tradition
and what it does not. Centola's contribution was to make network *ties*
assignable, which observational work could not do. That move is not available to
be made twice, and this thesis does not claim it. What is newly assignable in a
population of language-model agents is the *disposition* of the individuals —
their prior similarity, the correlated-effects term — alongside the ties. An
experimenter can instantiate twenty-four agents that are identical by
construction, or twenty-four that differ in a specified way, and can do so while
holding everything else constant. In human subjects that term is given, not set.

Kleinberg and Raghavan (2021) supply the substantive reason to care. Their
analysis of algorithmic monoculture considers what happens when many
decision-makers rely on the same underlying algorithm, and shows that the
resulting correlation in outcomes can reduce welfare even when the shared
algorithm is individually more accurate than the alternatives it replaces. The
important move is that correlation across agents is treated as the object of
study rather than as a statistical inconvenience. A population of agents drawn
from one model is a monoculture in exactly their sense, and the question of how
much such a population agrees *before* any communication occurs is the question
of how large the correlated-effects term is. This thesis measures it.

## 3.2 Wisdom of crowds, and where the outcome measure comes from

The task, the items, and the outcome variable all come from an existing
experimental literature on numeric estimation under social influence. Borrowing
them rather than inventing them is deliberate: it makes the agent results
directly comparable to human results on the same questions.

Lorenz, Rauhut, Schweitzer and Helbing (2011) ran repeated numeric estimation
with 144 participants on six factual questions about Switzerland, under three
information conditions: no information about others, the aggregate of others'
estimates, or the full set of individual estimates. Social influence narrowed
the group's range of estimates without improving its accuracy, and increased
participants' confidence in answers that had not become more correct. Their
result names the mechanism this thesis is built to decompose — convergence
without accuracy gain — and their published table supplies the six items, the
true values, and the aggregates of participants' first estimates that appear in
the comparison reported in §6.8.

The outcome variable comes from the advice-taking literature, which has
developed an instrument for exactly the quantity at issue. Harvey and Fischer
(1997) established the Judge-Advisor System paradigm: a judge makes an initial
estimate, receives an advisor's estimate, and revises. The structure the present
harness implements — initial answer, exposure, revised answer — is that
paradigm, with the advisor replaced by a planted claim.

Soll and Larrick (2009) formalise the measurement as Weight of Advice, the ratio
of the revision a judge actually made to the revision that would have been
required to adopt the advice entirely. Their more consequential finding is
behavioural rather than arithmetic. Judges do not compute a weight. They select
among a small number of discrete strategies — keep the initial estimate, average
the two, or adopt the advice — with the result that the distribution of Weight
of Advice is trimodal, with mass concentrated near 0, 0.5 and 1. This is the
reason the present analysis takes the median as primary and reports the mean
only for comparability: a mean over a trimodal distribution describes a value
that few individual judgments take, and any binary cutoff applied to such a
distribution falls on a cliff rather than on a slope.

Yaniv (2004) explains which mode is largest. Judges discount advice
egocentrically, weighting their own estimate more heavily than an advisor's
because they have access to the reasoning behind their own and only the output
of the other. The practical consequence is that the mode at zero dominates, and
that a floor measurement is measuring the tail of a distribution whose bulk sits
at no revision at all.

Taken together these three results settle a methodological question that would
otherwise have to be decided arbitrarily. A numeric estimate always moves a
little; a rule that asks only whether an answer changed therefore returns close
to a hundred percent on an estimation task and measures nothing. A continuous
measure of *how far* an answer moved, relative to how far it would have had to
move to adopt the claim entirely, is the quantity the advice-taking literature
has already converged on, and it carries a human benchmark in the same units.
The cost is that the continuous measure is trimodal rather than smooth, and the
literature is explicit about why: the modes correspond to strategies, not to
degrees of persuasion. An analysis that reports a mean without reporting the
shape misdescribes what the agents did, which is why the present design
registers the median as primary and reports the full distribution alongside it.

Bonaccio and Dalal (2006) review the advice-taking literature and report that
advisees typically place a weight in the region of 20 to 30 percent on advice
received. That band is the anchor for the smallest effect size of interest used
in this design, and it was chosen for a specific reason: the bound has to be
stated in units of Weight of Advice, and the agent literature reports adoption
*rates*, which do not convert. The human band is very nearly the only available
anchor in the right units.

Becker, Brackbill and Centola (2017) qualify the Lorenz result in a way that
matters for interpreting any null. They find that social influence in
*decentralised* communication networks improved the accuracy of group
estimates, where influence in centralised networks did not. Convergence is
therefore not uniformly harmful, and the structure through which influence
travels determines its sign. This is the strongest existing evidence that
network shape matters for estimation tasks specifically, and it is part of the
reason shape is cited in this thesis rather than manipulated in it.

## 3.3 What has been measured in multi-agent LLM populations

This is the occupied ground. The purpose of this section is to establish what
has already been shown, so that the contribution claimed in §3.6 is bounded by
it rather than asserted over it.

Several studies already run some form of disconnected or pre-interaction
condition, and the existence of these is the single most important fact in this
section. *Not All Flips Are Conformity* (arXiv:2606.00820) implements a severed
control in a multi-agent debate setting and reports that 37 percent of answers
change with no peer input at all, against 29.3 percent that adopt a peer's
answer net of that baseline. The headline implication is that well over half the
observed answer-changing in such a setting is not attributable to peers. The
same paper reports a decomposition of what the peer channel carries: conditions
supplying self-reflection, a peer's stance only, and a peer's full reasoning
produce adoption of 36.98, 46.85 and 50.56 percent respectively, which places
the entire contribution of the *text of the reasoning* at 3.71 points of a
13.58-point channel effect. That bound is used in §4 to justify replaying
severed-sourced messages rather than generating warm ones, with the caveat that
their design runs two rounds and the bound weakens as rounds increase.

*Debate or Vote* (arXiv:2508.17536, NeurIPS 2025) measures the pre-debate
aggregate in a decision-rule setting. The quantity is a severed baseline under
another name, which is worth stating plainly: the idea of measuring what agents
produce before they interact is not new, and this thesis does not present it as
new.

*Who Convinced Whom* (arXiv:2610.35930) runs the strongest disconnected control
in this literature. Three agents, all copies of one model, answer across three
rounds, and twelve in a long-horizon analysis. Every debate effect is reported
as a difference from a matched reflection condition in which "each agent
receives the same round message with the other agents' responses removed, for
the same number of rounds on the same questions". That is a severed baseline
sustained across rounds rather than a pre-interaction measurement, and it
settles whether such a control is new. It is not. The paper reports that debate
raises the rate of unanimous wrong answers by 3.1 to 7.4 points over reflection
depending on the model, and that peer influence is often fixed before the
reading agent writes any reasoning of its own. Its questions are
multiple-choice, so what it measures is whether an answer changed; on a forced
choice the question of whether agents converge by averaging or by adoption does
not arise.

*Social Networks of LLM Agents* (arXiv:2607.03695) is the closest structural
comparator and warrants engagement at length, because the separation it performs
sounds like the one performed here and is not.

Its subject is the gap between what an agent is shown and what an agent uses.
Classical opinion dynamics — DeGroot (1974), Friedkin and Johnsen (1990), and
the wisdom condition Golub and Jackson (2010) derive for them — treats the
communication graph and the influence graph as identical, on the reasonable
assumption that a reader who attends to a neighbour aggregates that neighbour.
A finite context window breaks the assumption. The paper therefore carries two
graphs: an exposure graph recording who has been shown whose messages, and a
realized-influence graph recording who actually moves whom, with the second
contained in the first. The operator mapping one to the other is a softmax of
width β over exposure weighted by source centrality, so that β → 0 concentrates
a reader's whole budget on its single most-exposed source and β → ∞ spreads it
uniformly. The classical model is the special case where attention is
unselective and social power uniform.

Their result is a transition: narrow attention produces herding, with the
effective sample size of the population bounded however large the population
grows, while wide attention recovers wisdom-of-crowds behaviour, and then only
when the exposure graph is undirected and degree-regular. The mechanism is
implemented in prompt construction rather than in the model — β decides which
peers' messages enter a reader's context at all, and the backbone never sees it.

Three features of that design separate it from the present one, and the first is
the most consequential. **Every environment the paper uses requires
communication by construction.** Its hidden-profile tasks distribute "unshared
clues round-robin across the n agents so that no agent can answer alone and only
pooling recovers the correct option"; its social-deduction and graph-colouring
environments have the same property, and even its controlled estimation testbed
distributes a private noisy signal per agent so that followers "pool the
distributed noisy signals". An agent cut off from its peers in any of these
fails for want of information rather than for want of responsiveness. A floor
is therefore not measurable in them, and the paper does not attempt one: its
baseline is explicitly "the round-0 majority over the distributed beliefs", a
single pre-discussion measurement rather than a disconnected condition sustained
across rounds. Nor does its attention parameter supply one at its lower limit,
since the narrow setting concentrates a reader on one source rather than on
none.

Second, its agents differ by construction — by "persona, private information,
and position" — so the condition in which a population is homogeneous by design
does not arise, and the dispersion of identically prompted instances is not a
quantity the paper can report. Third, its outcome is collective accuracy
evaluated at the point of agreement, a single scalar per run. That measure is
well matched to its question and structurally unable to answer the one asked
here: a group-level score at the final round cannot distinguish a population
that revised extensively toward a common answer from one that never revised at
all.

The convergence worth recording is that the paper finds its transition is not an
artifact of deterministic decoding, contrasting greedy generation against
sampling at 0.7. Its mechanism is structural and the one reported in §5.8 is
dispositional, and both conclude that sampling randomness is not where the
variation comes from.

*Coherence-Driven Belief* (arXiv:2610.02654) compares network shapes at matched
degree and reports clustered networks at 0.67 against random at 0.43. Shape
effects at matched degree therefore exist in this literature already, and the
present design does not claim the question is open. Shape is deferred here for a
reason of statistical power rather than novelty, as §3.4 explains.

Two recent studies address diversity loss directly and are the nearest
competitors to the framing of this thesis. Kong, Lai, Piao and Evans (2026)
report on semantic collapse in agent populations, testing thirteen interventions
and finding none that restores semantic diversity. Chen et al. (2026), in
Findings of ACL, attribute diversity collapse to network topology rather than to
the identity labels given to agents. Both point away from the idea that surface
wording diversifies before conclusions do, and both should be engaged rather
than cited past: a finding that no intervention restores diversity is consistent
with the monoculture result reported in §5.9, and strengthens rather than
threatens it.

Finally, the temperature literature. Wang et al. (2023) and Renze and Guven
(2024) examine the relationship between sampling temperature and task accuracy.
Their relevance here is narrower than it first appears and the limit should be
stated: they measure accuracy, not dispersion across independent instances. A
flat accuracy profile across the temperature range bounds what a temperature
sweep can be expected to do to correctness; it says nothing about whether
raising temperature causes separately instantiated agents to give different
answers. The present study measures that second quantity directly, and §5.8
reports that it does not.

One paper that would otherwise belong in this section is excluded. An
information-networks preprint (arXiv:2611.11714) was withdrawn by its authors
one day after submission and is not cited anywhere in this thesis.

## 3.4 Structure, diffusion and the unit of inference

Two decisions in the design — treating the run rather than the agent as the unit
of analysis for the arm contrasts, and running ten replicates per arm — are
borrowed, and the sources should be named.

Valente (1996) introduces network exposure as a time-varying covariate: an
individual's exposure at a given time is the proportion of their network
neighbours who have already adopted. Two things follow that this design uses.
The first is that exposure becomes a quantity that can be computed for each
individual at each point in time, rather than a property of the network as a
whole, which is what makes it something that can be held constant across
conditions. The second is Valente's substantive finding that individuals differ
in the exposure level at which they adopt — the threshold — so that a population
is heterogeneous in responsiveness even when it is homogeneous in exposure.
Exposure and responsiveness are therefore separable in principle, and the
replay arm separates them in practice: it supplies the same content to the same
agents at the same points in time while removing the possibility that any of it
was produced in response to them. What the replay arm removes is a property of
the channel rather than of the agent. Valente's responsiveness is the agent's
own threshold, and it is the severed arm that measures that directly, with
exposure set to zero.

Salganik, Dodds and Watts (2006) is the precedent for the unit of analysis.
Their artificial cultural market ran eight parallel independent worlds, each
seeded identically, and found that the same song could become a hit in one world
and fail in another: intrinsic quality predicted success only weakly, and the
remaining variance was generated by the social process itself. Two consequences
are taken from this. The first is methodological and is the one usually cited:
when a social process runs in a population, the population is the observation
and not the individuals within it, because individuals within a world are not
independent of one another. The second is about power and is the reason the
replicate count matters. If between-world variance is a substantial share of
total variance, then a single run of a condition estimates that condition poorly
however many agents it contains, and the only remedy is more worlds. The present
design follows this for the arm contrasts and departs from it for the floor,
where severed agents are independent by construction and the agent is the
appropriate unit — which is also why the floor is the best-powered quantity in
the study. The count of ten replicates per arm follows their precedent of eight
worlds; it is not a power derivation, and §4.7 says so explicitly.

A larger toolkit for network dynamics exists and is deliberately not used. Butts
(2008) models relational events as a continuous-time process; Stadtfeld and
Block (2017) model the co-evolution of ties and behaviour; Steglich, Snijders
and Pearson (2010) separate selection from influence in stochastic
actor-oriented models; Krackhardt (1988) provides permutation-based inference
for dyadic data. Each of these addresses the case where the recipients of
communication are chosen by the actors. In the present design communication is
broadcast to fixed neighbours on a fixed lattice, so tie formation is not a
random variable and none of these models has anything to estimate. They become
relevant immediately if recipient choice is introduced, which is the most
natural extension of this work.

## 3.5 Estimating under the constraints this design creates

Three features of the design determine the estimation strategy, and each has a
standard reference.

The outcome is a time to event with few distinct times. Allison (1982) sets out
discrete-time methods for event-history analysis, in which the observation is
restructured into one record per individual per period at risk and the hazard is
modelled by logistic regression on those records. The reason to prefer this to a
continuous-time proportional-hazards model is specific to designs like this one.
Proportional-hazards estimation assumes events occur at distinct instants and
handles simultaneous events as a nuisance requiring approximation; when the
observation schedule is five discrete rounds, events are not occasionally tied
but massively tied, because every event in a round shares a time. The
discrete-time formulation treats the period as the unit and so represents ties
exactly rather than approximately, and it accommodates time-varying covariates —
exposure, in Valente's sense — without further machinery. The present study
registers a discrete-time hazard for these reasons. §5.3 reports that the
pilot's event rate leaves it with almost nothing to model, which is a finding
about the agents rather than a defect in the choice of estimator.

One hypothesis asserts that a difference is small. Lakens (2017) gives the
practical argument for equivalence testing and the reason it cannot be replaced
by a non-significant test of difference: failing to reject a null is evidence of
nothing in particular, since it is produced equally by a true null and by an
underpowered study. Establishing that an effect lies inside a bound instead
requires the bound to be named in advance and tested directly, which the
two-one-sided-tests procedure does by running two tests against the upper and
lower edges of the interval and rejecting the hypothesis of a meaningful effect
only when both reject. The asymmetry that matters for this design is that
asserting smallness needs more power than asserting difference, so the arm
contrasts carry a heavier burden than the floor does. H3 is therefore written as
an equivalence test against a pre-specified smallest effect size of interest,
and never as an inference from a failed significance test.

The arm contrasts have few clusters. Cameron, Gelbach and Miller (2008) develop
bootstrap-based improvements for inference with clustered errors, including the
wild cluster bootstrap. The problem they address is that the cluster-robust
variance estimator is justified asymptotically in the number of clusters, so
with a small number of them it understates variance and the resulting tests
reject true nulls far more often than their nominal rate. With ten runs per arm
this design sits well inside the range where that failure is expected, and the
bootstrap procedure is specified in the power appendix for the arm contrasts
accordingly. **This source is recorded as still unread, and the specification
rests on its standing in the literature rather than on a reading of it.** It must
be read before the appendix is final.

## 3.6 The gap

The three components of this design exist separately in the literature reviewed
above.

Severed and pre-interaction controls exist, in debate and decision-rule settings
(arXiv:2606.00820; arXiv:2508.17536). Network shape effects at matched degree
exist, with clustered networks producing more convergence than random ones at
the same average degree (arXiv:2610.02654). Decomposing an observed effect into
a baseline component and a channel component is a standard move and not a
novelty.

The nearest approach to the combination is SNLA (arXiv:2607.03695), which
separates exposure from realized influence. That separation is not this one, and
the difference is worth stating precisely because the vocabulary is shared. Theirs
is a property of the receiver: an agent is shown many sources and attends to few,
so influence is the part of exposure that a finite context admits. The separation
here is a property of the sender: content reaches an agent either from a peer who
can hear it in return or from a recording that cannot, so exposure is held
identical and reciprocity is removed. A population can be at wide attention and
still be unable to respond to anyone, and the two manipulations are therefore
orthogonal rather than competing.

What the reviewed work does not contain is the middle arm. *Who Convinced Whom*
(arXiv:2610.35930) already runs a disconnected baseline sustained across
matched rounds, so the floor condition is theirs rather than new here. What its
two conditions cannot separate is exposure from reciprocity: an agent either
reads its peers and is read by them, or neither. The replay arm holds exposure
to the content fixed and removes only the possibility that what is read was
produced in response to the reader, which takes a third condition and a feed
harvested from a prior run. Measuring on a continuous estimate rather than a
forced choice then makes a further question askable — whether a population
converges by averaging toward a centre or by adopting a value already held —
which a multiple-choice outcome cannot distinguish.

The clause about the task is load-bearing. On the hidden-profile,
social-deduction and coordination environments this literature has standardised
on, a disconnected agent fails for want of information, so disconnecting it
measures the difficulty of the task rather than the disposition of the agent.
Estimation from an agent's own knowledge removes that confound, and is the
reason a floor is measurable here at all. That separates this design from the
hidden-profile literature rather than from the nearest work, whose questions
are answerable alone too.

Four things are therefore not claimed. It is not claimed that no one runs a
disconnected baseline; several studies do, and they are cited above. It is not
claimed that a sustained, round-matched disconnected baseline is new;
arXiv:2610.35930 runs one and reports every effect against it. It is not
claimed that the effect of network shape is an open question; it is not. It is
not claimed that a two-part decomposition is methodologically new. The claim is
narrower, and is stated in §1 and tested in §5: that the baseline component in a
population of agents instantiated from a single model is large enough to carry
the explanation of observed convergence on its own, and that measuring it
changes what the connected conditions are evidence of.

---

---

# NOT PART OF THE CHAPTER — review appendix

Remove before submission. This records what the draft rests on that has not been
checked, so that nothing here reaches the examiner unverified.

## A. Citations that must be checked against the source before submission

**Tier 0 — a claim in the chapter depends on it.**

1. ~~**arXiv:2607.03695, *Social Networks of LLM Agents*.**~~ **RESOLVED
   2026-12-15 — decision 12 closed.** Read §12.4 and §13.1 directly. The
   baseline is "the round-0 majority over the distributed beliefs", single-shot
   and pre-discussion, with no sustained disconnected condition anywhere in the
   paper, and the narrow end of the attention grid concentrates a reader on one
   source rather than none. The gap survives, and now rests on four distinctions
   rather than on the round count alone — the task-structure one is the
   strongest and is the one §3.6 leads with. Quotes used in §3.3 and §3.6 are
   verbatim from §12.4 and §13.1; **check them against the PDF once more before
   submission**, since they were transcribed from a reading rather than copied
   from the file.

2. ~~**arXiv:2610.35930, *Who Convinced Whom*.**~~ **READ 2026-12-18.** Batra,
   Khandelwal, Khemani, Thukral, Gumber, Lim, Kumar & Tan, submitted 18 October
   2026. It is a floor precedent and is now cited in §3.3 and §3.6. Its matched
   reflection condition — "each agent receives the same round message with the
   other agents' responses removed, for the same number of rounds on the same
   questions" — is a sustained round-matched severed baseline, so §3.6 no longer
   claims one as new. Three agents, copies of one model, three rounds and twelve
   in the long-horizon analysis. **No yoked, replay or non-reciprocal condition
   appears anywhere in the paper**, so the middle arm survives as the gap.
   Its questions are multiple-choice, which also keeps §5.6 out of its reach.
   The quoted control sentence and the 3.1–7.4 point unanimity figures were
   taken from the PDF text; **check them against the published version before
   submission**, and get the full reference.

3. **Cameron, Gelbach & Miller (2008).** §3.5 states plainly that it is unread.
   The procedure is correctly described at the level of its reputation. Confirm
   the small-cluster recommendation and the threshold at which the wild cluster
   bootstrap is advised before the power appendix is final.

**Tier 1 — specifics quoted from the outline rather than from the paper.**

4. **arXiv:2606.00820** — 37%, 29.3%, and the 36.98 / 46.85 / 50.56 condition
   figures, and the 3.71-of-13.58-point derivation. The outline marks the first
   two **verified**. The three condition figures come from the handover record
   and the derivation from it; re-check both against Table 1.

5. **arXiv:2610.02654** — clustered 0.67 against random 0.43. Confirm what the
   quantity is. The draft deliberately does not name it, because the outline
   does not, and a wrong noun here would be worse than a vague one.

6. **Kong, Lai, Piao & Evans (2026); Chen et al. (2026).** Thirteen
   interventions; topology-not-identity. Both taken from the outline. Chen is
   cited as Findings of ACL — confirm the venue and year, and get full author
   lists for both. "et al." in a reference list is not acceptable.

7. **Wang et al. (2023); Renze & Guven (2024).** The draft asserts only that
   they measure accuracy rather than dispersion, which is the outline's own
   caution. Confirm, and get full citations.

**Checked against the outline and internally consistent, but still needing page
numbers and full references:** Manski (1993); Shalizi & Thomas (2011); Centola
(2010); Centola & Macy (2007); Kleinberg & Raghavan (2021); Lorenz et al.
(2011); Soll & Larrick (2009); Yaniv (2004); Bonaccio & Dalal (2006); Harvey &
Fischer (1997); Becker, Brackbill & Centola (2017); Valente (1996); Salganik,
Dodds & Watts (2006); Butts (2008); Stadtfeld & Block (2017); Steglich, Snijders
& Pearson (2010); Krackhardt (1988); Allison (1982); Lakens (2017).

## B. Where the draft departs from the outline, and why

- **§3.2 gained Becker, Brackbill & Centola (2017) as a qualifier on Lorenz**
  rather than as a free-standing citation. The outline lists it as "decentralised
  beat centralised". Written as a qualification it does useful work — it stops
  §3.6 implying that convergence is uniformly bad — and it supplies a second
  reason shape is cited rather than run.
- **§3.3 engages Kong and Chen rather than distinguishing from them.** The
  outline calls Kong "the nearest competitor" pointing "the opposite way". On
  the pilot result the two are consistent, so the draft says so. If you would
  rather hold them at arm's length, this is the paragraph to change.
- **§3.1 spends a paragraph on what is *not* inherited from Centola.** The
  outline flags this as a warning; the draft makes it an argument, because the
  traits-alongside-ties distinction is the cleanest statement of what is actually
  new here and it is better made early than defended late.
- **arXiv:2611.11714 is named as excluded** rather than silently omitted. One
  sentence, and it forecloses a reviewer asking why it is missing.

## C. Budget

Body is **4,079 words ≈ 16.3 pages** against a 3,750-word, 15-page target —
**1.3 pages over**, after the 15 December revision.

| § | Words | Pages | Target | Gap |
|---|---:|---:|---:|---:|
| 3.1 Identification | 725 | 2.9 | 750 | −25 |
| 3.2 Wisdom of crowds | 760 | 3.0 | 750 | +10 |
| 3.3 Multi-agent LLM work | 1,131 | 4.5 | 1,000 | +131 |
| 3.4 Structure and unit | 539 | 2.2 | 500 | +39 |
| 3.5 Estimation | 489 | 2.0 | 500 | −11 |
| 3.6 The gap | 435 | 1.7 | 250 | **+185** |

It was 1.4 pages short on 13 December and the entire shortfall was §3.3,
pending the SNLA read. That read is done and both sections grew. The overage is
argued content rather than padding, so trimming it means cutting an argument —
which is a decision to take in the final pass, not now.

If it has to come down, §3.6 is where. It carries two things the 13 December
version did not: the exposure/responsiveness against exposure/realized-influence
distinction, which cannot be cut, and the task-structure qualification, which is
already stated concretely in §3.3 and is repeated in §3.6 only in summary. Cut
the summary and the section returns to roughly 1.2 pages.

## D. Two things to decide

1. ~~**Whether §3.3 should state the pilot result.**~~ **Decided 18 December:
   §3.3 states the pilot and keeps the forward references.** The numbers were
   repointed the same day, and four of the five were wrong independently of the
   chapter swap, so the swap rule alone would not have fixed them. Resolved by
   what each target section actually reports:
   - §6.6 → **§6.8**, the human-benchmark comparison, which is where Lorenz's
     published aggregates appear (Table 12).
   - §6.5 → **§5.8** for the dispositional mechanism, twice — once against the
     structural-transition paper, once on whether temperature separates
     instances.
   - §6.5 → **§5.9** for the monoculture result.
   - §5.2 → **§5.3**, which states "the hazard model has almost nothing to
     model" nearly verbatim.
2. **Still open. Whether the H3 equivalence argument belongs in §3.5 or §2.** The outline
   says to write the smallest effect size of interest into §2 as well. It is in
   §3.5 here, stated as a method. Do not let it appear twice with different
   numbers.
