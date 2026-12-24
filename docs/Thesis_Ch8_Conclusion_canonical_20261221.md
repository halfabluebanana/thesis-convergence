# 8. Conclusion

*Draft, 21 December 2026; rewritten 22 December. The rewrite removes eight
overclaims from the first draft: exact adoption is on the terminal mode and is
not necessarily a value held at round 0; averaging and discrete adoption are not
mutually exclusive, and what the analysis establishes is an excess rate against a
benchmark; initial agreement is measured directly rather than as a correlation;
informational independence is not measured at all; neither outcome measure is
wrong, each answers a different question; H2's ratio was undefined independently
of the replication shortfall; the floor is near zero rather than zero; and
agreement can be informative without constituting independent corroboration.
§8.4 is now a summary that defers to §7.3, which carries the confirmatory design
in full. Nothing here is new: every number comes from Chapters 5 and 6, and
§7.1's argument about the self-reliance parameter is deliberately not repeated.*

---

This thesis asked to what extent agreement within a population of language-model
agents arises independently of communication, and how communication alters
individual judgements and collective agreement. The question matters because part
of the appeal of multi-agent systems rests on the premise that a population can
produce better judgements than its individual members. One basis for that premise
is that those members constitute, in some useful sense, separate sources of
judgement.

## 8.1 Summary of findings

Much of the agreement was present before any agent received information from
another. Under identical prompts, median dispersion is zero at all four non-zero
temperatures, each with all twenty-four agents running.
Distinct personas raise it to approximately 8–18%, but about three quarters of
agents answering a given question already give the same numerical estimate at
round 0. Independent
revision, by contrast, is rare: severed agents retain their initial estimates
throughout the experiment in 98.5% of agent-items, and median Weight of Advice is
zero throughout the severed arm. The registered prediction that 10% to 45% of severed
agents would move towards a claim they never received was not supported, with
observed rates between 0.29% and 0.50% across the registered adoption thresholds.

Communication reduces dispersion substantially in both connected arms while
median Weight of Advice remains zero. Much of that reduction is reproduced by a
mechanical averaging null constructed from the agents' own round-0 estimates and
the experimental network. The magnitude of convergence therefore does not, by
itself, establish how agents respond to peer information.

What the null does not adequately reproduce is the form of the revisions. Among
initial dissenters, 57.4% in the live arm and 42.7% in replay adopt the terminal
modal estimate exactly, against 10.3% and 17.1% respectively under the averaging
null, and in no case at all in the severed arm. Some of these revisions amplify
agreement already present at round 0; others converge on newly generated focal
estimates. Mechanical averaging accounts for much of the magnitude of convergence
but not the frequency of exact adoption.

Why agents adopt remains unresolved. Adoption is no more frequent when the modal
estimate is the more accurate of the two, and the number of neighbours holding
that estimate is not consistently associated with subsequent adoption. Collective
accuracy on the items with published true values improves modestly, but this
improvement does not establish that agents preferentially select more accurate
estimates. A population can become more accurate through convergence without
having become better at distinguishing accurate estimates from inaccurate ones.

A further exploratory condition shows that the stability observed in the severed
arm is not a general reluctance to revise. Presented with the planted claim
directly, as another participant's answer and with no network, 51.7% of
agent-items revised in a single round. How these agents respond appears to depend
on the context in which an estimate reaches them.

## 8.2 Implications for collective judgement

The results bear on what agreement is taken to mean in populations assembled from
one model. Twenty-four instances are twenty-four computational agents but not
necessarily twenty-four independent sources of evidence. This experiment finds
substantial agreement between their estimates before any exchange occurs.
Communication subsequently raises the share of the population holding the modal
estimate from roughly 75% to above 93% in both connected arms. The prevalence of
a judgement increases, but this does not imply that the evidence supporting
it has become more independent. This is an empirical manifestation of the concern
Kleinberg and Raghavan (2021) raise about algorithmic monoculture.

Two practical consequences follow for anyone interpreting collective outcomes
from such a population. An increase in agreement cannot, on its own, be read as
independent corroboration, and the number of agents supporting a judgement is not
necessarily a measure of how much independent evidence stands behind it. A
baseline measuring agreement before interaction is therefore important to
attributing subsequent collective agreement to communication.

The findings also qualify how convergence should be measured. Median Weight of
Advice stayed at zero throughout while dispersion fell substantially. Neither
measure alone adequately describes what occurred: the former obscures revision
among a minority of agents, while the latter does not distinguish between
different forms of revision. The individual trajectories had to be examined
directly before the pattern became visible.

## 8.3 Limitations of the study

The experiment is a pilot. It uses one model, twelve estimation items, a fixed
degree-eight ring lattice and one run per arm rather than the ten registered,
which leaves between-run variance unestimated and the registered run-level tests
unperformed. The ratio specified for H2 was undefined because both median Weight
of Advice contrasts were zero. The observed results for H3 are descriptively
consistent with equivalence, but equivalence has not been established.

Three further limits bear directly on how far the results travel. The
live − replay contrast combines reciprocity, message provenance and exposure to
the planted claim, so it does not isolate any of them. The contamination control
cannot separate recall from item difficulty. And the analyses of discrete
adoption, accuracy and local exposure were all specified after the registered
data had been seen, and are reported as exploratory for that reason.

The findings are accordingly narrow: in this population, on these tasks,
substantial agreement preceded communication, and subsequent communication was
associated with exact convergence more frequently than predicted by mechanical
averaging. Whether either finding holds for other models, other tasks or other
topologies is not established here.

## 8.4 Directions for future research

The pilot motivates a confirmatory experiment with revised estimands and
independent run-level replication, whose design §7.3 sets out in full. Its
purpose would be to establish whether excess discrete adoption is reproducible
and to separate the contribution of reciprocal communication from that of
exposure. Distinguishing informational correction, retrieval and conformity would
require a further experiment manipulating the accuracy and endorsement of
supplied estimates independently. Both remain outside the scope of the present
study.

The larger question, however, is not simply whether communication produces
agreement, but what that agreement represents. A population drawn from a single
model can become more homogeneous, and even more accurate, without necessarily
having aggregated independent information. Producing a collective judgement and
making an existing judgement collective are not necessarily the same achievement.
