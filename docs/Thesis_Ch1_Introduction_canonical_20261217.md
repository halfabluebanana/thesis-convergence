# 1. Introduction

*Draft, 15 December 2026; rewritten 20 December. The May 2026 incident that
opened earlier drafts is removed, which retires the two unresolved quotation
placeholders and the missing citation that went with them. Structure now runs
research question, experimental approach, principal findings, contribution.*

---

When a population of large language model (LLM) agents arrives at a consensus,
what does that consensus tell us? Agreement may be the product of an exchange in
which agents reconsider their judgements in light of information provided by
others. It may also reflect something that preceded the exchange: the fact that
the agents draw on the same underlying model.

This distinction matters because much of the appeal of collective intelligence
rests on the possibility that a population can produce better judgements than its
individual members. In numerical estimation, aggregating individual judgements can
improve accuracy when errors are sufficiently independent. Agreement between
individuals who arrive at an estimate independently may also carry informational
value. Neither property can be taken for granted in a population of
language-model agents.

Twenty-four agents instantiated from the same model constitute twenty-four
computational instances, but not necessarily twenty-four independent sources of
judgement. Their estimates may be correlated before any communication takes place.
Giving the agents different personas or introducing stochastic variation through
sampling may produce differences in their responses, but whether these differences
extend to their numerical judgements is an empirical question.

The difficulty of distinguishing social influence from pre-existing similarity is
well established in the social sciences. Manski (1993) distinguishes between
endogenous effects, contextual effects and correlated effects, each of which can
produce similarities in individual behaviour. Shalizi and Thomas (2011)
demonstrate the difficulty of separating social influence from homophily in
observational network studies. Similarity between connected individuals does not,
by itself, establish that one has influenced the other.

In populations of LLM agents, the problem takes a different form. Agents need not
select one another as peers, share a social environment or possess similar
personal histories to exhibit correlated judgements. They share an underlying
model. Kleinberg and Raghavan's (2021) account of algorithmic monoculture provides
a framework for understanding how the repeated use of a common algorithm can
reduce the benefits ordinarily associated with independent decision-making.

Communication introduces a further possibility. If agents already agree before
they interact, subsequent exchanges may amplify that agreement. A dissenter
receiving the same estimate from several neighbours may revise towards it, even
though those neighbours do not represent independent sources of information. The
literature on social reinforcement and complex contagion (Centola and Macy, 2007;
Centola, 2010) offers a way of thinking about this process, although whether
reinforcement operates in the same way among language-model agents remains an open
question.

The distinction motivating this thesis is therefore between the formation of
agreement and the subsequent amplification of agreement through communication.

## 1.1 Research question

This thesis asks:

> **To what extent does agreement within a population of language-model agents
> arise independently of communication, and how does communication alter
> individual judgements and collective agreement?**

Three related questions follow. First, how much do agents revise their judgements
when given repeated opportunities to reconsider an estimate without receiving
information from their peers? Second, how does exposure to peer estimates alter
this behaviour, and what additional difference is associated with reciprocal
communication? Third, what form does convergence take when it occurs?

The form of convergence matters for interpreting what communication contributes
to a population. A reduction in dispersion may result from individuals combining
their estimates, dissenters adopting an estimate already prevalent within the
population, or agents settling on a new common value. These processes are not
mutually exclusive, but they differ in what individual judgements contribute to
the collective outcome. Each can produce agreement and improve accuracy without
necessarily demonstrating the aggregation of independent information.
Distinguishing between them is particularly important in populations whose
members share an underlying model.

## 1.2 Experimental approach

To examine these questions, I construct three experimental conditions, or *arms*,
that vary the communication environment of a population of LLM agents.

In the severed condition, agents repeatedly reconsider their own estimates without
receiving information from other agents. In the replay condition, agents receive
recorded estimates drawn from the severed condition, corresponding to their
neighbours' positions in the network, but cannot influence the subsequent content
of those recordings. In the live condition, agents participate in reciprocal
communication through a fixed network.

The severed condition establishes a baseline for independent revision. The replay
condition introduces exposure without reciprocal exchange, while the live
condition allows agents' revisions to become inputs into the subsequent judgements
of their neighbours. The live − replay contrast does not isolate responsiveness
alone, since the conditions also differ in the origin of their messages and
exposure to the planted claim. These differences are discussed in Chapter 4.

The task follows the numerical estimation procedure used by Lorenz et al. (2011).
Agents answer twelve estimation questions: six drawn from the Lorenz study, for
which published true values and published human estimates are available, and six
Fermi questions without published answers. The Fermi items serve as a check on
whether agreement between agents reflects retrieval of previously encountered
figures rather than estimation.

Agents produce an initial estimate followed by four rounds of revision. The
experiment crosses five sampling temperatures with two prompt conditions:
identical instructions and distinct personas. All agents are instantiated from
the same underlying model.

I introduce a numerical claim through one agent in the live network. Its value is
specified in advance and is intended to lie away from the expected centre of the
population's estimates. I measure movement towards this claim using Weight of
Advice (WOA), the registered primary outcome. Dispersion provides a
complementary measure of agreement across the population.

I conduct the experiment as a pilot, with one run per arm rather than the ten
independent runs specified in the registration. The resulting analysis
distinguishes the registered predictions from exploratory findings developed in
response to the observed behaviour.

## 1.3 Principal findings

The first notable finding is how little agents revise their estimates
independently of communication. Severed agents revise their initial estimates in
fewer than 2% of agent-items, where an *agent-item* denotes an individual agent's
response trajectory for a given question. Movement towards the planted claim is
considerably below the registered prediction, and median WOA is zero.

The second is how much agreement precedes communication. In the severed arm, under
identical prompts, median initial dispersion is zero at each of the four non-zero
temperatures (0.3, 0.5, 0.7 and 1.0), for which all twenty-four agents were
instantiated. Across the 48 item–temperature combinations, all twenty-four agents
independently returned the same numerical estimate in 36 (75%). Distinct personas
introduce more
variation, but even then roughly three quarters of agents in a cell — one question
at one temperature — already hold the same estimate at round 0.

Communication subsequently reduces dispersion in both connected arms. Median WOA,
however, remains zero. The population becomes more homogeneous without exhibiting
substantial movement towards the planted claim.

To examine whether this convergence requires an explanation beyond numerical
aggregation, I construct a mechanical averaging null using the observed initial
estimates and network structure, in which each simulated agent replaces its
estimate with the mean of the estimates its neighbours show it. Averaging
reproduces much of the observed reduction in dispersion. The magnitude of
convergence alone is therefore insufficient to establish how agents respond to
peer information.

An exploratory analysis of individual revisions reveals a more distinctive
pattern. Initial dissenters (agents whose initial estimate differs from the
initial modal estimate) frequently end on exactly the terminal modal estimate of
their group. This occurs in 57.4% of initial dissenters in the live arm and 42.7%
in replay, compared with 10.3% and 17.1% respectively under the averaging null,
and none in the severed arm. The pattern persists when groups with tied initial
modes are excluded and when the analysis is restricted to groups with a strict
initial majority.

The population thus converges on a common value, rather than on the externally
introduced claim. Some of these revisions amplify agreement already present at
round 0 while others settle on a value no agent held initially.

The two item families differ. Fermi items, which have no published answers, begin
at roughly twice the dispersion of the Lorenz items, and discrete adoption is less
frequent on them: 38.8% in the live arm, against 73.9% on Lorenz items. Adoption on
Fermi items nevertheless exceeds the averaging null in both connected arms, and
dispersion on Lorenz items falls further rather than less, which retrieval alone
does not predict. Because the two families also differ in difficulty, the
comparison narrows the retrieval explanation without excluding it.

Whether this behaviour reflects correction, retrieval or conformity remains
unclear. Collective accuracy improves modestly on items with known true values,
but there is limited evidence that agents preferentially adopt modal estimates
when those estimates are more accurate than their own. The population can
therefore become more accurate through convergence without necessarily becoming
better at distinguishing accurate estimates from inaccurate ones.

A further exploratory condition examines agents' responses when the planted claim
is presented directly, without a competing set of peer estimates. In this
condition, 51.7% of agent-items revise their initial estimates. The stability observed
in the severed arm and the limited transmission of the claim through the live
network should therefore not be interpreted as a general resistance to external
information. Agents' responses appear to depend on the context in which an
estimate is presented.

## 1.4 Contribution

The thesis makes three contributions.

The first concerns the interpretation of agreement in populations drawn from a
shared model. The experiment documents substantial agreement before communication
and its subsequent amplification through peer exposure. This distinction is
important when evaluating multi-agent systems, since an increase in agreement does
not necessarily indicate an increase in the amount of independent information
available to the population.

The second contribution concerns the relationship between individual revision and
collective convergence. Although mechanical averaging reproduces much of the
observed reduction in dispersion, it substantially underestimates the frequency
with which agents adopt terminal modal estimates exactly. This distinction reveals a
limitation of aggregate measures of collective behaviour. Median WOA can remain
zero while dispersion falls substantially, and similar reductions in dispersion
can arise through different forms of individual revision. Examining these
revisions directly reveals a pattern of discrete adoption that would otherwise
remain obscured.

The third concerns the relationship between collective accuracy and collective
intelligence. A population may become more accurate by aggregating independent
information, but it may also become more accurate because dissenters adopt an
already accurate modal estimate. The latter process does not necessarily
demonstrate that the population has acquired new information or become better at
distinguishing accurate estimates from inaccurate ones.

This distinction is particularly consequential in populations drawn from a shared
model. Agreement among several agents may reflect a common computational origin
rather than independent corroboration. Communication can then raise an estimate's
prevalence. It does not imply that the evidence supporting it has become more
independent.

The present experiment cannot establish whether discrete adoption arises from
social reinforcement, informational correction or another process. Its
contribution is to document the behaviour requiring explanation and identify the
experimental conditions under which these mechanisms might be distinguished.

Chapter 2 presents the registered hypotheses. Chapter 3 situates the experiment
within the literature on social influence, collective intelligence and multi-agent
systems. Chapter 4 describes the experimental design and estimation procedures.
Chapter 5 examines the principal findings and their interpretation, while Chapter
6 reports the detailed experimental results. Chapter 7 discusses the implications
of the pilot and the design of a subsequent confirmatory experiment. Chapter 8
concludes, considering the generalisability of the findings, the limits of the
research and the direction of future work.
