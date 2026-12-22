# 8. Conclusion

*Draft, 21 December 2026. Chapter 8 was dropped on 20 December and is reinstated
here because the course guidance asks for a conclusion as its own section, with
content the discussion does not cover: generalisability, the limits of the
research, and the future direction of the work. Nothing here is new. Every number
is taken from Chapters 5 and 6, and §8.4 points at the confirmatory design rather
than restating it. §7.1's argument about the self-reliance parameter is
deliberately not repeated.*

---

This thesis asked to what extent agreement within a population of language-model
agents arises independently of communication, and how communication alters
individual judgements and collective agreement. The question matters because the
appeal of multi-agent systems rests substantially on the premise that a
population produces better judgements than its individual members, and that
premise assumes those members are, in some useful sense, separate sources of
judgement.

## 8.1 What the experiment found

Most of the agreement was present before any agent read anything. Under identical
prompts, median dispersion is zero at every temperature. Distinct personas raise
it to approximately 8–18%, but about three quarters of agents in a cell already
give the same numerical estimate at round 0. Independent revision, by contrast,
is rare: severed agents retain their initial estimates in 98.5% of agent-items,
and median Weight of Advice is zero in every severed cell. The registered
prediction that 10% to 45% of severed agents would move towards a claim they
never received was not supported, with observed rates between 0.29% and 0.50%.

Communication reduces dispersion substantially in both connected arms while
median Weight of Advice remains zero. Much of that reduction is reproduced by a
mechanical averaging null constructed from the agents' own round-0 estimates and
the experimental network. The magnitude of convergence therefore does not, by
itself, establish how agents respond to peer information.

What the null does not reproduce is the form the revisions take. Rather than
producing intermediate estimates, initial dissenters adopt an existing modal
estimate exactly: in 57.4% of cases in the live arm and 42.7% in replay, against
10.3% and 17.1% respectively under the averaging null, and in no case at all in
the severed arm. The population converges on a common value rather than averaging
towards one.

Why it does so remains unresolved. Adoption is no more frequent when the modal
estimate is the more accurate of the two, and the number of neighbours holding
that estimate is not consistently associated with adopting it. Collective
accuracy on the items with published true values improves modestly, but the modal
estimate was already relatively accurate before communication, so the population
can become more accurate without having become better at telling accurate
estimates from inaccurate ones.

A further exploratory condition shows that this stability is not a general
reluctance to revise. Presented with the planted claim directly, as another
participant's answer and with no network, 51.7% of agent-items revised in a
single round. How these agents respond depends on the context in which an
estimate reaches them.

## 8.2 The larger issue

The results bear on what agreement is taken to mean in populations assembled from
one model. Twenty-four instances are twenty-four computational agents but not
necessarily twenty-four sources of evidence, and this experiment finds their
estimates substantially correlated before any exchange occurs. Communication then
raises the share of the population holding the prevailing estimate from roughly
75% to above 93% in both connected arms, which increases the prevalence of a
judgement without increasing the independence of the evidence supporting it.
This is the concern Kleinberg and Raghavan (2021) raise about algorithmic
monoculture, observed here as a measurement rather than assumed.

Two practical consequences follow for anyone reading collective outcomes from
such a population. An increase in agreement cannot be read as corroboration, and
the number of agents supporting a judgement is not a measure of how much
independent evidence stands behind it. Both are visible only against a baseline
that measures agreement before interaction, which is the condition most studies
in this area do not run.

The findings also qualify how convergence should be measured. Median Weight of
Advice stayed at zero throughout while dispersion fell substantially, so a study
reporting either measure alone would have described this population wrongly —
as unmoved, or as deliberating. The individual revisions had to be examined
directly before the pattern became visible at all.

## 8.3 The limits of this study

The experiment is a pilot. It uses one model, twelve estimation items, a fixed
degree-eight ring lattice and one run per arm rather than the ten registered,
which leaves between-run variance unestimated and the registered run-level tests
unperformed. H2 could not be evaluated, and H3 is descriptively consistent with
equivalence rather than established as equivalent.

Three further limits bear directly on how far the results travel. The live −
replay contrast combines reciprocity, message provenance and exposure to the
planted claim, so it does not isolate any of them. The contamination control
cannot separate recall from item difficulty. And the analyses of discrete
adoption, accuracy and local exposure were all specified after the registered
data had been seen, and are reported as exploratory for that reason.

What the study establishes is accordingly narrow: that in this population, on
this task, agreement largely preceded communication, and that communication
propagated an existing value rather than aggregating towards a new one. Whether
either finding holds for other models, other tasks or other topologies is not
established here.

## 8.4 Future direction

The pilot's clearest contribution is to specify the experiment that should follow
it. Its registered hypotheses were written against a floor it did not find, and
its control arm turned out to differ from the live arm in three ways rather than
one. Both are correctable, and the corrections are known: §7.3 sets them out, together
with the re-specification of H2 that a floor of zero makes necessary.

The question that design would answer is the one this pilot can pose but not
settle. These agents adopt a prevailing estimate outright rather than weighing
it, and they do so without preferring the more accurate estimate when one is
available. If that behaviour holds under a properly matched control, then
agreement in a population drawn from a single model is not evidence about the
world, and the collective-intelligence premise does not transfer to such
populations without being tested in each case.
