# 3. Literature review

*Draft v1, 13 December 2026. Written against the outline in
`Thesis_Draft_v0_canonical_20261211.md` §3. Target 3,750 words ≈ 15 pages at
250 words per double-spaced page. Prose pass 18 December: the five style rules
applied throughout, the §3.6 task-structure summary cut and its one necessary
clause folded into the middle-arm paragraph, Crutchfield's yoked control named
in §3.6, and the §3.4 opener corrected from two borrowed decisions to three.
19 December: the yoked-control attribution
split between Church (1964) and Crutchfield (1955), §3.5's hazard outcome tied
to Weight of Advice, the shape-deferral reason stated in §3.3, the
surface-wording orphan cut, SNLA introduced at first use, and "warm" spelled
out. Also 19 December: Valente's agent-level sense renamed **susceptibility**
(four lines, §3.3 and §3.4), so "responsiveness" now means only the registered
H3 channel property everywhere in the thesis. The citation checklist that used to sit at the end of this file has moved to
`Thesis_CitationChecklist_working_20261220.md`, which is a working document and
not part of the thesis.*

---

## 3.1 Social influence, reinforcement and algorithmic monoculture

Agreement within a population does not necessarily indicate that influence has
passed between its members. This identification problem is well established in
economics, statistics and sociology, and motivates the experimental design of
this thesis. Rather than fitting a model to observed interactions, I construct the
population and assign the conditions under which its members communicate.

Manski (1993) distinguishes three reasons members of a group may behave
similarly. Endogenous effects arise when individual behaviour depends on the
behaviour of the group; contextual effects arise when it depends on the group's
exogenous characteristics; and correlated effects arise when individuals share
characteristics or face a common environment. Of these, the endogenous effect
corresponds most closely to what is ordinarily understood as social influence.
Manski's reflection problem concerns the difficulty of identifying endogenous and
contextual effects separately in a linear-in-means model, where the group
behaviour used to explain individual behaviour is itself composed of individual
behaviours.

The third category, correlated effects, is of particular interest here. In studies
concerned primarily with estimating endogenous effects, prior similarities between
individuals are often treated as a source of confounding. The researcher observes
a population whose members have already acquired particular characteristics and
dispositions, and must account for these when estimating the contribution of
interaction.

A related identification problem arises in observational network data. Shalizi and
Thomas (2011) show that homophily and contagion are generically confounded:
individuals who are similar are more likely to form ties, while individuals who
share ties may become more similar through interaction. Without additional
identifying assumptions, observational data cannot reliably distinguish these
processes. Increasing the number of observations does not, by itself, resolve the
problem.

Experimental network research addresses this difficulty by assigning ties. An
important development in this literature is the distinction Centola and Macy
(2007) draw between simple and complex contagion. Their analysis qualifies
Granovetter's (1973) argument concerning the strength of weak ties. While
connections between socially distant individuals facilitate the transmission of
information, they need not facilitate the adoption of behaviours that require
social reinforcement.

In simple contagion, transmission can occur through contact with a single source.
In complex contagion, adoption depends on confirmation from several sources.
Redundancy between contacts, which offers relatively little additional value for
the transmission of information, can therefore become important for behavioural
diffusion. As adoption thresholds increase, the long ties that ordinarily
accelerate diffusion may impede it by reducing opportunities for reinforcement.

Centola (2010) examines this proposition experimentally in artificial online
health communities, assigning participants to clustered-lattice or random networks
of comparable degree. Participants were more likely to adopt the behaviour
following reinforcement from multiple neighbours, and the behaviour spread further
and faster in the clustered condition. The experiment demonstrates how the
contribution of network structure can be examined independently of participants'
selection of ties.

The distinction between exposure and reinforcement raises a further question in
populations of language-model agents. Where agents share an underlying model,
agreement between several sources need not reflect independently acquired
information. An agent may encounter the same judgement from several neighbours
because those neighbours share learned parameters, rather than because the
judgement has spread between them.

Populations of language-model agents consequently offer an additional experimental
opportunity. Alongside assigning ties, an experimenter can hold the underlying
model constant while varying the inputs agents receive. In the present design, twenty-four agents can be instantiated with
identical instructions or with twenty-four distinct personas, without changing the
underlying model.

This differs from assigning human participants to experimental groups. Random
assignment can balance individual characteristics across conditions, but it does
not make the characteristics themselves assignable. Although human participants'
beliefs can be influenced experimentally, the researcher cannot construct a
population whose members share an identical history of acquiring information.
Instances of a single language model share, at minimum, the same learned
parameters.

The manipulation does not directly identify Manski's correlated-effects parameter.
Rather, it provides a means of examining the prior agreement associated with a
shared model and the extent to which this agreement can be altered through
differentiated inputs. The severed condition allows this agreement to be measured
without the additional contribution of communication.

Kleinberg and Raghavan (2021) provide a substantive reason to examine such
similarity. Their analysis of algorithmic monoculture considers what happens when
multiple decision-makers rely on the same underlying algorithm. They show that
reliance on a shared algorithm can reduce collective welfare through correlated
decisions, even when the algorithm is individually more accurate than the
alternatives it replaces.

The concern is particularly relevant to multi-agent systems in which the apparent
plurality of decision-makers is produced by repeatedly instantiating one model.
Increasing the number of agents need not produce a corresponding increase in the
diversity of information or judgement available to the population.

There are two consequences for the study of social influence in these populations.
First, agreement following communication may partly reflect agreement that existed
before communication began. Second, the distribution of initial estimates
determines the information to which agents are subsequently exposed. A judgement
already held by several agents may receive reinforcement through the network
without having undergone any prior process of diffusion.

The extent of independent agreement is therefore a substantive outcome of
interest. Whether the communication that follows amplifies this agreement,
introduces competing estimates or produces meaningful aggregation is the question
addressed by the experimental conditions developed in Chapter 4.

## 3.2 Wisdom of crowds and advice-taking

The estimation task and outcome measures used in this thesis draw on two related
bodies of experimental research: the wisdom of crowds and individual
advice-taking. The former examines the relationship between individual estimates
and collective judgement; the latter examines how individuals revise their
estimates after receiving information from others.

Lorenz et al. (2011) conducted repeated numerical estimation with 144 participants
answering six factual questions under three information conditions: no information
about other participants, access to aggregate estimates, and access to individual
estimates. Social influence reduced the diversity of estimates without improving
collective accuracy and increased participants' confidence in their answers.

Their findings illustrate why agreement and accuracy need to be measured
separately. A population may become increasingly homogeneous without its
collective estimate moving closer to the truth. Reducing the diversity of
individual estimates may also undermine the informational value of the population,
even if the accuracy of its aggregate remains unchanged.

The experiment motivates the distinction between convergence and accuracy examined
here. It also supplies six estimation items, their true values and published
aggregates of participants' initial estimates, providing a human benchmark for
§6.8.

The individual revision measure comes from the Judge-Advisor System. In Harvey and
Fischer (1997), a judge makes an initial estimate, receives an advisor's estimate
and subsequently revises their answer. Weight of Advice (WOA) measures the
revision made relative to the revision required to adopt the advice entirely. The
experimental harness used here follows this sequence, with the planted claim
providing the reference against which revision is measured.

Soll and Larrick (2009) find that advice-taking frequently takes the form of
discrete strategies: retaining one's initial estimate, averaging it with the
advice, or adopting the advice outright. These strategies produce concentrations
of WOA near 0, 0.5 and 1. Their findings suggest that an observed distribution of
WOA may reflect a mixture of revision strategies rather than variation in the
amount of weight individuals assign to advice through a common process.

This distinction has consequences for interpreting aggregate measures. A
population in which every individual moves a quarter of the way towards an
external estimate and a population in which one quarter of individuals adopt that
estimate outright can have identical mean WOA. Their subsequent distributions of
estimates, however, may differ considerably. The former produces intermediate
values, while the latter increases the number of individuals holding an existing
value.

Yaniv (2004) attributes the tendency to discount advice partly to the asymmetry
between access to one's own reasoning and access to another person's judgement.
Individuals have more information about how they arrived at their own estimates
than about how an advisor arrived at theirs. Retaining an initial estimate is
consequently a common response to advice.

These findings inform the choice of outcome measure. A binary indicator of revision
cannot distinguish minor numerical changes from substantial movement towards an
external estimate. A threshold-based measure addresses this limitation but
introduces a cutoff whose location may considerably affect the resulting adoption
rate.

WOA retains the magnitude of individual revisions while allowing different
strategies to be examined through its empirical distribution. The median is
registered as the primary statistic, with the mean and full distribution reported
alongside it. One advantage of the median is its robustness to extreme WOA values,
which can arise when the difference between the initial estimate and the planted
claim is small but nonzero. It may, however, be insensitive to changes confined to
a minority of individuals. Whether the distribution of agent revisions resembles
that observed in human advice-taking is an empirical question.

Bonaccio and Dalal's (2006) review reports that individuals typically assign
advice a weight of approximately 20–30%. This range provides the external
reference for the smallest effect size of interest (SESOI) used in the present
design. Adoption rates reported in the multi-agent literature cannot be directly
converted into WOA units: the proportion of individuals who adopt an answer does
not establish the average magnitude of revision across the population.

The relationship between convergence and collective accuracy also depends on
network structure. Becker, Brackbill and Centola (2017) find that social influence
can improve the accuracy of collective estimates in decentralised networks,
qualifying the findings of Lorenz et al. (2011). The distribution of influence
within a population affects whether interaction improves collective judgement or
concentrates attention on particular estimates.

There is a distinction here between the conditions that facilitate the adoption of
an estimate and the conditions that make its adoption beneficial. The
reinforcement mechanisms described by Centola and Macy (2007) concern the former.
Whether the resulting agreement improves collective accuracy depends on the
informational properties of the estimates being reinforced.

This distinction is particularly relevant to algorithmic monoculture. Agreement
between several agents may appear to provide corroboration even when their
estimates are correlated. The number of agents supporting a judgement is not
necessarily a measure of the amount of independent evidence supporting it.

The present experiment holds topology fixed to examine the contribution of
communication and prior agreement before introducing additional structural
variation. Network structure remains relevant to the interpretation of its
findings, particularly when considering the relationship between individual
revision, collective convergence and accuracy.

## 3.3 Social influence in multi-agent LLM populations

Recent research on multi-agent language models has examined independent revision,
peer influence, network structure and the loss of diversity through interaction.
Several components of the present design already appear in this literature. The
relevant distinction is not whether these studies measure social influence, but
what their experimental conditions and outcomes allow them to identify.

### Independent revision and peer influence

*Not All Flips Are Conformity* (arXiv:2606.00820) implements a disconnected
control in a multi-agent debate setting. It reports that 37% of answers change
without peer input, with a further 29.3 percentage points of adoption attributable
to peer exposure under its decomposition. Independent revision consequently
accounts for a substantial proportion of the answer-changing observed in its
setting. The finding bears on studies that read a change of answer following debate
as conformity: an agent may answer differently when asked to reconsider even if it
receives nothing from another agent, and without a matched condition in which
reconsideration occurs independently the two cannot be separated.

The study also distinguishes exposure to a peer's conclusion from exposure to its
reasoning. Self-reflection, exposure to a peer's stance, and exposure to its full
reasoning produce adoption rates of 36.98%, 46.85% and 50.56%, respectively, so
the addition of reasoning accounts for 3.71 of the 13.58 percentage points between
the first and last conditions.

This informs the construction of the replay arm. If much of the effect of peer
exposure is attributable to the answer rather than the reasoning accompanying it,
independently generated estimates may provide a useful non-reciprocal comparison.
The evidence is limited to a two-round setting, and differences between
independently generated messages and responses produced during an ongoing
conversation may become more consequential over successive exchanges.

*Debate or Vote* (arXiv:2508.17536) examines aggregate decisions before debate.
Measuring what a population produces before its members communicate is therefore
already established in the literature.

A more directly comparable control appears in *Who Convinced Whom*
(arXiv:2610.35930), which examines three agents instantiated from the same model
over three rounds, with a longer analysis extending to twelve. Multi-agent debate
is compared with a matched reflection condition in which agents complete the same
number of rounds on the same questions without receiving one another's responses.
Debate increases the proportion of unanimous incorrect answers by 3.1–7.4
percentage points relative to reflection, depending on the model. The severed
condition used here is therefore not novel in itself: this study already
establishes a disconnected baseline sustained across rounds rather than a single
pre-interaction measurement.

Two differences remain. A comparison between debate and independent reflection
changes both whether agents receive peer information and whether their responses
enter a reciprocal exchange, so it cannot separate exposure to independently
generated content from participation in a conversation. And on a multiple-choice
question, convergence necessarily means selecting the same option, which cannot
distinguish adopting another agent's estimate from producing an intermediate
judgement. Numerical estimation permits that distinction, which §3.2 identifies as
central to the advice-taking strategies at issue.

### Exposure and realised influence

Liu et al.'s (2026) *Social Networks of LLM Agents* (arXiv:2607.03695), hereafter
SNLA, is the closest structural comparison. Its concern is the distinction between the information
available to an agent and the information that contributes to its judgement.

Classical opinion-dynamics models, including DeGroot (1974) and Friedkin and
Johnsen (1990), formalise the evolution of opinions through weighted aggregation,
and Golub and Jackson (2010) examine the conditions under which such processes
produce accurate collective beliefs. SNLA extends this by distinguishing an
exposure graph, representing the information available through the network, from a
realised-influence graph, representing the connections through which influence
operates. The distinction is motivated by limited attention: a network may connect
an agent to many sources without each contributing equally to its judgement, so
increasing connectivity need not increase the independent information incorporated
into an estimate.

SNLA formalises this with an attention operator in which a parameter β controls
the concentration of attention across sources, weighted by exposure and centrality.
As β approaches zero, attention concentrates on the most salient source; as it
increases, attention becomes less selective. The authors report a transition
between two regimes: under narrow attention, agents repeatedly draw on a limited
set of influential sources, producing herding and bounding the population's
effective sample size even as its nominal size grows; under wider attention,
wisdom-of-crowds behaviour can emerge, subject to structural conditions including
an undirected, degree-regular exposure graph.

This is relevant to algorithmic monoculture because both accounts identify
circumstances in which more agents do not proportionally increase a population's
informational resources. In SNLA the limitation arises through attention during
interaction; here the initial concern is the similarity of estimates produced
independently by agents sharing a model. The attention mechanism is implemented
through prompt construction, so its parameter controls the information supplied to
the model rather than an observed process within it.

Three features distinguish SNLA from the present experiment.

First, its tasks require information to be distributed across agents: hidden-profile
tasks assign different clues, the controlled estimation environment supplies a
private noisy signal, and other environments involve coordination or social
deduction. Communication is therefore part of the information required to solve the
task, which matters for interpreting a disconnected condition. An agent that cannot
recover the answer because relevant information was assigned to others is not
thereby less capable of independent judgement. The present experiment uses
questions each agent can answer alone, so removing communication leaves the
estimation task intact. SNLA's pre-interaction baseline is a measurement of initial
distributed beliefs rather than a sustained disconnected condition, and its
narrow-attention regime does not supply one either, since concentrating attention
on one source differs from receiving nothing.

Second, SNLA differentiates agents through personas, private information and
network position. This suits the aggregation of distributed information, but the
design does not establish how much variation would arise among agents receiving
identical prompts. The present experiment includes that condition explicitly.

Third, its principal outcome is collective accuracy. That suits its question, but a
final population-level score cannot distinguish extensive individual revision from
agreement already present before interaction. Measuring individual revisions
alongside dispersion separates the two, and allows populations reaching similar
agreement by different routes to be compared.

SNLA reports that its structural findings persist under both greedy decoding and
sampling at temperature 0.7, so its effects are not attributable to sampling
randomness alone. The present experiment examines a related question at the level
of independently generated estimates by crossing temperature with prompt
heterogeneity.

### Network structure and diversity

Network topology has already been examined in these populations.
*Coherence-Driven Belief* (arXiv:2610.02654) compares network structures at matched
degree and reports greater convergence in clustered networks than in random ones,
so the effects of network shape are not an unexamined question. Greater clustered
convergence does not itself establish complex contagion, however: different
revision mechanisms may produce similar aggregate patterns of agreement.

Other studies address diversity loss directly. Kong et al. (2026) examine semantic
collapse in agent populations and evaluate interventions intended to preserve
diversity; Chen et al. (2026) examine the contribution of network topology and
agent identity labels to collapse.

These studies raise a question that precedes interaction: how much substantive
diversity exists between independently instantiated agents in the first place?
Diversity loss is ordinarily measured as a reduction from some initial level of
variation, so if that level is already low a population may exhibit substantial
agreement without the interaction mechanisms ordinarily associated with collapse.
Conversely, a population may contain considerable linguistic variation while
producing similar substantive judgements. Assigning distinct personas may
differentiate inputs without producing correspondingly different estimates, and the
numerical task used here offers a relatively direct way to examine that: agents may
reason differently or write differently while arriving at the same number. The
outcome is narrower than semantic diversity, since agreement on an estimate does not
establish identical representations, but it is agreement on the quantity the
collective estimation task turns on.

Research on sampling temperature offers a related perspective. Wang et al. (2023)
and Renze and Guven (2024) examine the relationship between temperature and task
accuracy, which does not establish how much independent instances of a model differ
from one another; a population may retain the same aggregate accuracy across
temperatures while exhibiting different dispersion. The two manipulations also work
through different mechanisms, temperature altering the sampling distribution and
persona assignment altering the inputs on which generation is conditioned. Neither
guarantees diversity in the substantive content of the answers. The present study
examines them separately by crossing the two and measuring agreement before and
after communication.

## 3.4 Network exposure, adoption and the unit of inference

Valente (1996) introduces network exposure as a time-varying measure of the
proportion of an individual's neighbours who have already adopted a behaviour.
Individuals may differ in the level of exposure required for adoption, allowing
exposure to be distinguished conceptually from susceptibility.

This framework provides an empirical counterpart to the distinction between simple
and complex contagion. Rather than assuming that contact with an adopter is
sufficient to induce adoption, the relationship between an individual's exposure
and subsequent behaviour can be examined over time.

The distinction is useful because a population can exhibit heterogeneous responses
even when its members receive comparable information. Some individuals may adopt
following limited exposure, while others require reinforcement from several
sources. The number of adopting neighbours and the individual's propensity to
respond are therefore separate quantities.

Valente's framework informs the registered mechanism analysis, which examines
whether an agent's probability of adoption varies with the number of neighbours who
have previously adopted the planted claim. Since neighbour adoption is not
independently assigned, the model estimates an exposure–adoption association rather
than identifying a causal effect of reinforcement.

The severed condition establishes a different quantity. By removing peer exposure
altogether, it measures independent revision rather than an adoption threshold. An
agent's propensity to change its answer without peer information need not
correspond to its susceptibility to advice when such information is supplied.

Susceptibility must also be distinguished from responsiveness as used in H3.
Susceptibility concerns an individual's response to information, whereas
responsiveness in the experimental design concerns whether information is generated
within a reciprocal communication channel.

The replay condition introduces peer content without reciprocal exchange, while the
live condition permits both. As discussed in §4.1, the latter two conditions also
differ in message content and exposure to the planted claim.

A further consideration is the distinction between the number of sources supporting
an estimate and the process through which that support arose. In a conventional
diffusion model, the number of adopting neighbours increases as a behaviour spreads
through the population. In a numerical estimation task, several agents may
independently produce the same estimate before any communication occurs. Subsequent
exposure to that estimate may therefore reflect prior agreement rather than
previous transmission.

The registered hazard analysis concerns adoption of the planted claim specifically.
It does not model the adoption of other estimates that may already be prevalent
within the population. Establishing whether these estimates acquire influence
through reinforcement would require a separate analysis of their prevalence and
subsequent adoption.

Salganik, Dodds and Watts (2006) provide the precedent for the unit of inference.
Their artificial cultural market contained eight parallel worlds in which the same
songs could achieve substantially different levels of success. Intrinsic quality
was only a partial predictor of success, and the outcomes varied considerably
across otherwise comparable populations.

Two implications follow for the present design. First, where individuals influence
one another, observations within a population cannot be treated as independent
replicates of the experimental condition. The present experiment therefore uses the
run as the unit of inference for arm contrasts.

Second, variation between populations is itself relevant to the precision with
which an interaction effect can be estimated. Increasing the number of agents
within a single run cannot substitute for independent repetitions when estimating
between-run variation. A large population may provide a detailed account of one
realised trajectory without establishing how representative that trajectory is of
the condition.

The registered ten runs per arm follow the precedent of Salganik et al. rather than
a formal power calculation (§4.7). The severed arm removes communication-induced
dependence, permitting individual revision to be examined without the same
network-related constraints. Repeated observations within agents and other
potential sources of dependence remain relevant to inference.

Network topology is held fixed in this pilot to limit the number of experimental
conditions requiring independent replication. The design already crosses
communication condition, sampling temperature and prompt heterogeneity. Introducing
additional topologies would expand the number of comparisons before the magnitude
and variability of the principal arm contrasts have been established.

The fixed degree-eight ring lattice provides a common communication structure for
the connected conditions. Its overlapping neighbourhoods allow agents to receive
estimates from multiple sources, although the design does not independently
manipulate the degree of reinforcement or compare its effects across network
topologies.

Methods for modelling endogenous network formation are not required for the fixed
lattice used here. Butts (2008) models relational events, while Steglich, Snijders
and Pearson (2010) examine the co-evolution of behaviour and network ties through
stochastic actor-oriented models. Stadtfeld and Block (2017) address related
questions concerning the dynamics of social relations. Krackhardt (1988) provides
permutation-based approaches to inference involving dependent relational
observations.

These methods become relevant to an extension in which agents select their
communication partners. Allowing agents to choose whom they consult would introduce
the possibility that agents preferentially seek peers with similar estimates. The
distinction between selection and influence discussed in §3.1 would then need to be
addressed within the model or experimental design.

## 3.5 Estimation and statistical inference

The estimation strategy follows from three characteristics of the experiment: the
discrete timing of revisions, the equivalence hypothesis and the limited number of
independent populations.

Allison (1982) describes discrete-time event-history methods in which observations
are organised into periods during which an individual remains at risk of an event.
This formulation accommodates events occurring within the same observation period
and time-varying covariates such as network exposure.

The distinction between continuous and discrete time is relevant here because
revisions are observed only at the four revision rounds, which follow the initial
independent estimate at round 0. The data do not establish a
finer ordering of events within a round. A continuous-time model would consequently
need to account for numerous tied event times without the benefit of additional
temporal information.

The registered mechanism analysis instead specifies a discrete-time hazard model
with a complementary log-log link. Its outcome concerns the timing of adoption
rather than the magnitude of revision measured by WOA. Agents contribute
observations for the rounds during which they remain at risk of first adoption,
with exposure represented by the number of neighbours who have previously adopted.
The model is not fitted in any arm of the pilot; Appendix D.1.1 gives the reasons.

This analysis is supplementary to the registered arm contrasts. It examines the
temporal relationship between network exposure and adoption rather than whether the
overall magnitude of revision differs between experimental conditions. The model is
not fitted in the pilot for the reasons discussed in §4.6.

The third hypothesis concerns whether the live − replay contrast is sufficiently
small to be considered practically equivalent. Lakens (2017) distinguishes
equivalence testing from conventional tests of difference. Failure to reject a
difference does not establish that an effect is negligible, since an underpowered
study may also produce a non-significant result.

The two-one-sided-tests procedure instead evaluates whether an effect lies within a
pre-specified equivalence interval. Both tests must reject effects outside their
respective bounds before equivalence can be established.

H3 adopts this approach, with bounds of ±0.10 WOA units derived from the human
advice-taking literature (§3.2). Specifying the bound independently of the observed
results prevents the definition of a negligible effect from being adjusted to
accommodate the precision achieved by the experiment.

Finally, inference with few independent clusters requires particular care. Cameron,
Gelbach and Miller (2008) show that conventional cluster-robust tests in linear
regression can reject the null too frequently when there are few clusters, and
demonstrate improvements using cluster bootstrap-t procedures, particularly the
wild cluster bootstrap. The problem is relevant to multi-agent experiments because
the nominal number of observations can be large relative to the number of
independent populations. Their results motivate the use of bootstrap-based
inference but do not establish its validity for the particular hazard specification
registered here, nor do they compensate for the absence of independent
replications.
**This source is cited from its standing in the literature rather than from a
reading of it, and must be read before the power appendix is final.**

The registered mechanism analysis uses a wild cluster bootstrap at the run level.
The arm contrasts use run-level permutation and equivalence tests, as specified in
§4.6. Since the pilot contains only one run per arm, the registered inferential
procedures cannot be implemented. The descriptive comparisons reported in Chapter 6
should be interpreted in light of this distinction.

## 3.6 Contribution relative to existing literature

The literature reviewed above establishes precedents for each component of this
design taken separately: a disconnected baseline sustained across matched rounds,
network shape at matched degree, the separation of exposure from realised
influence, and an established measure of individual revision. The contribution of
this thesis does not rest on introducing any of them. It brings together three
features that address related limitations in that work.

The first is the measurement of independent agreement and revision in populations
instantiated from a single model. Manipulating prompt heterogeneity and sampling
temperature allows the extent of prior similarity to be examined before
communication takes place.

The motivation comes from the relationship between Manski's correlated effects and
algorithmic monoculture. Whereas studies of social influence generally seek to
account for prior similarity when estimating the contribution of interaction, prior
similarity is itself of substantive interest in a population whose members share
learned model parameters.

Measuring agreement at round zero establishes the initial distribution of
estimates. Sustaining the disconnected condition over subsequent rounds establishes
whether that distribution changes through independent revision. The two
measurements distinguish initial agreement from the stability of that agreement in
the absence of communication.

The second feature is the inclusion of an intermediate communication condition.
Whereas the debate studies reviewed here compare reciprocal interaction with
independent reflection, the replay arm exposes agents to peer estimates without
allowing their responses to affect the source of those estimates. The design draws
on the experimental tradition of simulated group feedback (Crutchfield, 1955) and
yoked controls (Church, 1964).

This is a different separation from SNLA's. Theirs concerns which sources
contribute to a judgement under constrained attention; this one concerns whether
the information an agent reads could have been produced in response to it. The two
are independent properties of a communication system: an agent may read many
sources while being unable to reply to any, or attend to a single source with which
it exchanges freely.

The replay condition is nevertheless an imperfect control for reciprocity. Because
its recordings originate in severed runs, the live − replay contrast also
incorporates differences in message content and exposure to the planted claim. The
pilot examines these jointly rather than identifying a pure reciprocity effect. A
more closely matched replay condition would be required to isolate that effect.

The third feature is the use of continuous numerical estimates on tasks that agents
can complete independently (§3.3). Communication supplies additional estimates
rather than information withheld from individual agents, so the same task remains
available in every condition. The continuous outcome also separates individual
revision from collective agreement: the distinction between retaining, averaging
and adopting an estimate is established in human advice-taking research but cannot
be observed through changes between multiple-choice answers.

Taken together, these features allow the experiment to examine how much agreement
exists independently of communication, how revision changes when peer information
is introduced, and how individual revisions contribute to collective convergence.

The literature on complex contagion gives a further reason to examine the initial
distribution of estimates. If adoption depends partly on reinforcement, the
prevalence of a judgement before communication may affect its subsequent influence.
In a population drawn from one model, that prevalence may reflect a shared source of
judgement rather than an earlier process of social transmission.

The present design does not independently manipulate reinforcement and therefore
cannot establish whether complex contagion governs agent revision. It does, however,
establish the conditions under which such a question becomes meaningful: the extent
of agreement before communication, the stability of independently produced
estimates and the changes that occur when those estimates become available to other
agents.

These are the quantities examined through the experimental comparisons developed in
Chapter 4.

