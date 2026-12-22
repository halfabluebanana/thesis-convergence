# Appendix E — Acronyms and terms

*Draft, 21 December 2026. Every acronym is also expanded at first use in the
chapters; this key is the single place to look them up. The terms section records
the vocabulary this thesis uses in a narrowed sense, where the ordinary reading
would be wrong. Deliberately written without tables, so that the build does not
relocate it to the exhibits section.*

---

## E.1 Acronyms

**API** — Application programming interface. §4.9 pins
`anthropic-version: 2023-06-01`, because the current default version rejects the
sampling-temperature parameter.

**CI** — Confidence interval. Tables 6 and 6a report 90% intervals, the level
corresponding to two one-sided tests at α = .05.

**CV** — Coefficient of variation. The dispersion measure: σ/μ across agents
within each temperature × heterogeneity × item × round cell, using the population
standard deviation (§4.4).

**DEFF** — Design effect. 1 + (*m* − 1)ρ, the factor by which dependence within a
run reduces the information a population carries (§4.7).

**ICC** — Intra-cluster correlation. ρ in the design effect. With twenty-four
agents, an ICC of 0.1 leaves roughly seven independent observations and an ICC of
0.5 leaves fewer than two (§4.7).

**LLM** — Large language model (§1).

**SD** — Standard deviation. Table 6a reports the between-cell standard deviation
of each contrast.

**SESOI** — Smallest effect size of interest. Fixed at 0.10 WOA units before data
collection, and anchored externally to the 20–30% mean weight that the human
advice-taking literature reports (Bonaccio & Dalal, 2006; §3.2). It sets the H3
equivalence bounds at ±0.10 and the kill criterion at 1 − 3 × SESOI = 0.70
(§4.8). The purpose of an external anchor is that the definition of a negligible
effect cannot then be adjusted afterwards to fit whatever precision the
experiment achieved.

**SNLA** — *Social Networks of LLM Agents*, the shorthand §3.3 uses for Liu et
al. (2026), the closest structural comparison to this design.

**TOST** — Two one-sided tests. The equivalence procedure registered for H3. Both
tests must reject before equivalence is established; a non-significant difference
does not establish it (§2.2; Lakens, 2017).

**WOA** — Weight of Advice. The registered primary outcome: the proportion of the
distance between an agent's initial estimate and the planted claim that its
revision covers (§4.4).

## E.2 Terms used in a narrowed sense

**Agent-item** — One agent's answers on one of the twelve items. Most tables
count agent-items rather than agents, because each agent is observed twelve times
(§4.5).

**Anchor** — The value the planted claim is set at three times. For Lorenz items
this is the published true value; for Fermi items a plausible central value fixed
in the task file before any run. The anchor is used only to place the claim
(§4.2).

**Arms** — *Severed*: no network and no peer input. *Replay*: recorded peer
estimates without reciprocity. *Live*: reciprocal exchange on the ring lattice
(§4.1). The *probe* is an exploratory fourth condition rather than an arm — a
single direct exposure to the planted claim, with no network (§5.3a).

**Degenerate cell** — The temperature-zero identical-prompt cell, run with one
agent rather than twenty-four in the severed, probe and replay arms. Excluded
from most tables; Table 11 is the exception (§4.3, §6.1).

**Discrete adoption** — A dissenter's revision landing exactly on the modal
estimate. Named so as not to attribute a motive to the revision. It replaces
"capitulation", which survives only in Appendix B as the dated record (§5.6).

**Dissenter** — An agent whose round-0 estimate differs from the round-0 mode of
its cell (§5.6).

**Exposure graph** and **realised-influence graph** — SNLA's distinction between
the information a network makes available to an agent and the connections through
which influence actually operates (§3.3).

**Fermi items** — Six estimation items with no published answers, serving as the
contamination control against retrieval (§4.2).

**Grid** — The five sampling temperatures crossed with the two prompt conditions,
giving ten cells. Not to be confused with the threshold surface (§4.3).

**Lorenz items** — Six items with published true values and published aggregates
of 144 human participants' initial estimates, which supply the human benchmark
(§4.2; Lorenz et al., 2011).

**Mode**, **modal estimate** — The most frequent estimate in a cell, with ties
broken by agent order rather than by value. §5.6 defines dissenters against the
**round-0** mode and adoption against the **terminal** mode; the two differ in 25
of 60 live cells.

**Monoculture** — Kleinberg and Raghavan's (2021) sense: the reduction in
collective welfare that follows when many decision-makers rely on one underlying
algorithm (§3.1).

**Null** — In this thesis, the **mechanical averaging simulation** built from
round-0 estimates and the network structure, not a null hypothesis. A measured
zero is called zero. Null hypotheses are named as such, in Chapter 2.

**Planted claim**, **seed** — The externally specified value injected into one
live agent at round 0, set at three times the item's anchor. Agents in the
severed and replay arms are never shown it (§4.1, §4.2).

**Responsiveness** — Only the H3 channel property: whether the information an
agent receives was generated inside a reciprocal channel. It is not a property of
an agent (§3.4).

**Ring lattice** — The fixed communication network: twenty-four agents at degree
eight, constructed deterministically so that neighbourhoods can be reconstructed
for the averaging null (§4.9).

**Susceptibility** — Valente's (1996) agent-level sense: an individual's
propensity to respond to information it receives. Deliberately kept distinct from
responsiveness (§3.4).

**Threshold surface** — The six registered adoption thresholds, 0.05 to 0.70,
across which adoption is reported rather than at a single cutoff. Not to be
confused with the grid (§4.4).

**Yoked control** — A control whose inputs cannot adapt to the participant's
responses. The replay arm's lineage, after Crutchfield (1955). Church (1964)
identifies the cost: variation in the source group enters the comparison as a
systematic difference (§4.1).
