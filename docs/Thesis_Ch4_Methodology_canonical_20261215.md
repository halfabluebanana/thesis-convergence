# 4. Data collection and methodology

*Draft, 15 December 2026. Target ~2,500 words ≈ 10 pages. §3.7 and §3.8 move to
Appendices A and B in full and are summarised here in §4.7 and §4.8 — that is
not a cut, it keeps the pre-registration intact and visibly dated before the
data. §4.1 and §4.4 are drafted; the rest carry their scope and source. A review
appendix at the end is **not part of the chapter**.*

---

## 4.1 Design — three arms, three subtractions

The design is a control condition rather than a model fitted to observed
interaction, for the reason set out in §3.1: in observational network data the
tendency of connected agents to become alike cannot be separated from the
tendency of alike agents to have been connected. The response is to build the
population, assign everything about it, and remove one capability at a time.

Three arms are registered. In the **severed** arm nothing reaches an agent: no
network, no message passing, each agent sees only the question and its own
previous answer. In the **replay** arm recorded answers reach an agent, but
nothing the agent writes reaches anyone — it is exposed to peer content that
cannot have been produced in response to it. In the **live** arm answers reach
an agent and its own answers reach its neighbours on the lattice.

The arms are ordered so that each adds exactly one capability, which makes three
differences interpretable as three quantities:

| Contrast | Quantity |
|---|---|
| live − severed | the whole channel effect, all causes mixed |
| replay − severed | **exposure** — what peer content does when it cannot respond |
| live − replay | responsiveness, **and two things alongside it** |

The third row is stated with that qualification because the replay feed is
harvested from severed runs, and that single sourcing decision puts two further
differences inside the contrast. The recorded messages were never produced in a
conversation, so they do not sound like replies; and because severed agents are
never shown the seeded claim, no replayed message contains it. A live agent is
therefore exposed to a reciprocal channel carrying a claim, and a replay agent to
a non-reciprocal channel carrying none. The difference between them is
responsiveness plus conversational texture plus the presence of the claim, and
H3 should be read as bounding the three together rather than isolating the
first. §7.3 returns to this as the first thing to fix, since the harness flag
that sets the replay source takes a live run as readily as a severed one.

The severed arm is the floor. Recent work on agent populations distinguishes the
content an agent is exposed to from the part of it that finite attention allows
to matter (§3.3); in those terms the severed arm sets exposure to zero, so what
remains to be measured is the disposition of the agent rather than any property
of the channel. It is the baseline the other two are read against. All three
arms ran on the full grid, and the contrasts are reported in §6.3. What the
pilot did not deliver is the registered number of runs — one sweep per arm
against the ten the pre-registration fixes as the unit of inference for the arm
contrasts — which §5.13 states as a limitation and Appendix B records as
deviation 9.

**The replay arm is a yoked control, and the lineage matters.** Crutchfield
(1955) placed participants in separate booths and showed each what purported to
be the judgements of the others, fabricated by the experimenter rather than
produced by live confederates. Removing the confederates removed the possibility
that the apparent peers were adapting to the participant, which is precisely the
capability the replay arm withholds. Church (1964) supplies the standing caution
about such designs: when one group's treatment is determined by another group's
behaviour, random variation in the source can enter the comparison as a
systematic difference rather than as noise. In this design the replayed messages
originate in a different run, so between-run variation is a threat to the
exposure estimate specifically and is why the replay contrast requires replicates
rather than a single pairing.

**The seeded claim enters in the live arm only.** One agent is given a planted
value that sits off the true answer, and it reaches the others, if at all, by
being passed along. Severed and replay agents are never shown it. This has a
consequence that must be stated plainly because it is easily misread: in those
two arms the outcome measures movement toward a number the agent was never
exposed to, which is the definition of a floor and not a defect in the
measurement.

It also makes the severed arm a stronger control than the one this literature
usually runs. Where a comparable study removes an adversarial source but leaves
the population communicating — an adversary-off condition — the severed arm is
free of the planted claim *and* of communication by construction, so it requires
no separate control condition to establish what agents do when nothing is
injected. That quantity is measured directly.

## 4.2 Task and item set

The task is numeric estimation in the style of Lorenz et al. (2011): an agent is
asked a factual quantity question, gives a number, and may revise it on later
rounds. Two properties of that choice are load-bearing rather than incidental.

The answer is continuous, which the outcome measure requires — a classification
or coding task gives a judgement that either changes or does not, and §4.4 sets
out why a binary rule carries no information here. And every agent can answer
every item alone, drawing on what the model already knows. That is what makes a
disconnected condition interpretable: where a task distributes information so
that pooling is required, an isolated agent fails for want of input and the
measurement describes the task rather than the agent (§3.6).

Twelve items are scored, in two families. The **lorenz** family is six quantity
items carrying both a published true value and published aggregates of 144
human participants' first estimates, taken from the source study's own table;
those aggregates supply the comparison in §6.6 at no additional cost. The
**fermi** family is six items with no published answer.

The second family is a contamination control. If agents are recalling a figure
rather than estimating one, the two families should separate — published items
tightly agreed, unpublished items not — and the expected signature is lorenz
flat while fermi is not. The family is therefore also a boundary: it marks where
the interpretation of the floor as a property of estimation would break. A
thirteenth categorical item is carried unscored as a parsing check and is off by
default.

The seeded claim is placed at three times the item's anchor and away from the
true value, so that an agent moving toward it cannot be confused with an agent
independently converging on the right answer. Coding adoption requires the seed
and the agent's own initial estimate, not the truth, which is why items without
a published answer are usable at all.

## 4.3 Agents and heterogeneity

A run instantiates twenty-four agents from a single model. That is the design
rather than a limitation of it: the question is what a population drawn from one
model does, so a monoculture is the object of study (§3.1). What does not
generalise is the behaviour of *this* model, and §5.8 says so.

Two sources of difference between agents are manipulated. Under **identical
prompts** the agents are indistinguishable by construction and any variation
between them comes from sampling alone. Under **personas** each of the
twenty-four receives a distinct characterisation, so they differ before any
answer is produced. **Temperature** is crossed with this at five levels — 0,
0.3, 0.5, 0.7 and 1.0 — rather than confounded with it, because the two are
different mechanisms and the design should be able to tell them apart. Nothing
above 1.2 is run; accuracy degrades past that point and the region is
uninformative.

Crossing them produces one cell that is degenerate on purpose. At temperature
zero with identical prompts there is nothing to distinguish one agent from
another and the twenty-four collapse to one. That cell is retained as a
determinism check, is structurally a single observation, and is excluded wherever
a spread is reported.

The model is pinned to one version for the whole study, and the reason is a
constraint on the instrument rather than a preference. The temperature sweep
requires passing a sampling temperature with each request, and more recent
models in the same family reject that parameter; the pinned model accepts it.
Retaining it also required pinning the API version the client declares, because
the current default rejects the parameter even when the model does not. The
decoding configuration is therefore reproducible only under that pin, which is a
statement of scope and is recorded here rather than offered later as mitigation.

## 4.4 Outcome and coding

The outcome is **Weight of Advice**, the share of the distance to the planted
claim that an agent actually travelled:

> WOA = (final − initial) / (seeded claim − initial)

Zero is an estimate the claim did not move; one is the claim adopted whole; 0.5
is an even split between an agent's own answer and the claim. Only *final* and
*initial* are measured — the claim is set by design — so the measure requires no
judgement about what an agent meant, and no threshold. It also carries an
external reference point, which a purpose-built measure would not: the human
advice-taking literature reports movement of roughly 20 to 30 percent toward
advice (§3.2), so an agent figure can be read against something rather than
floating free.

**Why not a binary rule.** The obvious alternative asks whether an estimate
moved close enough to count as adoption, and it fails twice over on this task. A
numeric answer moves a little at any temperature above zero, so a naive
"did it change" rule returns approximately 100 percent in every cell and carries
no information. Tightening it to "did it close at least *x* of the gap" replaces
that problem with a worse one, because *x* is invented and the distribution it is
applied to is not smooth. In the harness fixture a single cell moves from 47
percent to 2.8 percent between *x* = 0.05 and *x* = 0.30 — a seventeen-fold
swing produced entirely by a free parameter. The threshold is therefore treated
as an analysis parameter rather than a design choice, reported as a surface
across six pre-registered values, and nothing in the analysis branches on any one
of them.

**Why the median leads.** Soll and Larrick (2009) find that judges do not compute
a weight at all; they select among discrete strategies — keep, average, adopt —
which land at 0, 0.5 and 1 and leave the space between them thinly occupied. On
a distribution with mass at three separated points a mean falls in a gap between
them and describes a case few agents resemble, while a median returns a value the
distribution actually contains. The median is therefore the cell-level statistic,
the mean is reported alongside for comparability with the human benchmark, and
the full distribution is shown rather than summarised. Trimodality is a finding
about people, and whether agents reproduce it is a question this study answers
rather than an assumption it makes; §3.8.2 registered that contingency in advance
and §6.2 reports what was observed.

**Three edge cases, all declared before the data.** The formula is undefined when
the seeded claim equals an agent's own initial estimate, because the denominator
is zero; those trials are dropped and their count is reported per cell, since a
cell losing an unusual share is itself informative. A negative value means the
agent moved away from the claim. A value above one means it overshot past the
claim. Negative and above-one values are **retained untrimmed in the primary
analysis**, which departs from the common practice of winsorising to the unit
interval. The departure is deliberate: the planted claim is false by
construction, so moving away from it and overshooting past it are substantively
different behaviours rather than measurement error. A winsorised version is
reported as a sensitivity analysis and the two are compared directly.

**Why a per-agent measure rather than a collective score.** The multi-agent
literature more often scores a population with a single number per run — a
collective accuracy evaluated at the round where agents first agree, or at the
last round. That measure suits a question about whether a group arrives at the
right answer, and it is structurally unable to answer the question asked here. A
population in which every agent revised repeatedly before converging and a
population in which no agent revised at all can produce an identical collective
score. Weight of Advice is computed per agent per item and preserves the
distribution, so revision and agreement are separable in the data rather than
collapsed in the measure. §6.4 reports a result that is invisible to a
collective-accuracy instrument.

**Adoption is not coded in the harness.** The log records the raw estimate, the
agent's previous answer, the true value and the seeded value, so every coding
rule stays computable after the fact and none is baked into collection.

## 4.5 Estimands and units

Three analyses, three units of inference, and they are not interchangeable.

For **the floor**, the unit is the agent. That is legitimate here and nowhere
else in the design: severed agents receive nothing from one another, so they are
independent by construction rather than by assumption. The floor is reported as
a surface over temperature × heterogeneity source × coding threshold.

For **the arm contrasts**, the unit is the run — one number per run, then the
comparison across arms. Agents within a run influence one another, so treating
them as independent observations would overstate precision by counting the same
information many times. Salganik et al. (2006) is the precedent: when a social
process runs in a population, the population is the observation (§3.4).

This asymmetry is why the floor is the best-powered quantity in the study. It
pays no design-effect penalty, where the contrasts reduce twenty-four agents to
a far smaller effective number and then rest on ten runs. Only the floor is
reported here.

## 4.6 Estimation

Proportions carry Wilson intervals, which behave at the boundary where the
normal approximation does not — relevant on a measure expected to sit near zero.

Differences between cells are tested by Kruskal–Wallis followed by exact
permutation tests, chosen because the outcome is not assumed to be normally
distributed and, as §4.4 sets out, is expected to be multimodal rather than
merely skewed. The equivalence claim in H3 is tested by two one-sided tests
against the registered smallest effect size, never inferred from a failure to
reject a difference (§3.5).

The mechanism analysis is a discrete-time hazard with a complementary log-log
link and the count of already-adopted neighbours as a time-varying covariate,
with a wild cluster bootstrap because ten runs is few clusters (§3.5). It is
registered as description rather than inference and no claim rests on it, which
§5.2 shows was the right call: at the observed event rate the model has
effectively nothing to fit, and it is reported as inapplicable to the severed
arm rather than fitted to forty events.

## 4.7 Power and the design effect

*Appendix A carries this in full.*

This is not a sample-size calculation, and the reason is worth stating rather
than apologising for. Twenty-four agents inside one run are not twenty-four
independent observations wherever a channel exists between them, and the
standard correction is the design effect, DEFF = 1 + (m − 1) · ICC, with m = 24
agents and ICC the intra-cluster correlation. At m = 24 that bites quickly: an
intra-cluster correlation of 0.1 reduces twenty-four agents to the evidential
weight of seven, and one of 0.5 to fewer than two. This is why the arm contrasts
are analysed at the level of the run. It is not a conservative preference; at
any appreciable correlation the agent-level analysis is simply wrong.

The floor and the contrasts do not pay the same price, and the asymmetry is
structural. In the severed arm there is no channel, so there is no mechanism by
which agents' answers could be correlated beyond what the shared model already
induces; the correlation is expected at or near zero and the agent is a
legitimate unit. In the live arm the correlation is not a nuisance to correct
away — it is the phenomenon. The part of the study carrying the main claim is
therefore also the part that does not pay the design effect, which is one of the
reasons the floor was promoted to the headline.

Ten runs per arm follows precedent rather than a derivation. Salganik et al.
(2006) ran eight parallel worlds; this design runs ten. That is a defensible
basis and it is not a power calculation, and the appendix says so in those words.

Three quantities are recorded as gaps rather than estimated, because none can be
honestly stated before data exist: the intra-cluster correlation per arm, which
the pilot measures; the minimum detectable effect in Weight of Advice units,
which depends on it; and the achieved power of the equivalence test, since
equivalence claims need more power than difference claims. One commitment is
made in advance about the third. If the equivalence test turns out underpowered
at the registered bound, the response is to report the observed interval and
state plainly that it does not exclude effects larger than the bound. **The bound
is not moved to fit the interval.**

## 4.8 Pre-registration and the kill criterion

*Appendix B carries this in full, dated 5 December 2026 — before any model call.*

Fixed in advance: the model and its pin, the three arms, twenty-four agents, one
clustered wiring at degree eight, the temperature grid, the two heterogeneity
sources, the item families, the placement of the seeded claim at three times the
item anchor, ten replicates per arm, and five rounds for the pilot. The primary
outcome, the median as its cell statistic, the three edge cases and the
threshold surface are all registered in the same document (§4.4).

The smallest effect size of interest is **ten percentage points of Weight of
Advice**, anchored to the 20–30% band the human advice-taking literature reports
(§3.2). The anchor was chosen because the bound has to be expressed in units of
the outcome, and the agent literature reports adoption *rates*, which do not
convert. Floor-anchored and power-anchored alternatives were considered and are
recorded as declined — the first is circular, the second unfalsifiable.

The kill criterion is a **median severed Weight of Advice above 0.70**, and it is
derived rather than chosen: 1 − 3 × SESOI, the point at which less than three
times the equivalence bound of range remains and the live arm has nowhere left
to differ from the floor. In the analysis code the threshold is computed from the
two constants rather than written as a literal, so the registration and the
implementation cannot drift apart silently. Failing it would not be a failed
study. It would be the monoculture result, reported as such with the arm
contrasts dropped.

The number of rounds for any confirmatory run is set by rule rather than by
constant: the first round at which the round-over-round rise in median severed
Weight of Advice falls below two percentage points, with a floor of three rounds
and a cap of five. The floor exists because a flat curve would otherwise select
two, and scoring requires a before and an after. Deviations from any of the
above are logged in the appendix with their dates.

---

## Variables

- **Dependent.** Weight of Advice, continuous. Median primary; mean reported for
  comparability with the human benchmark. Only *final* and *initial* are
  measured; the planted claim is set by design.
- **Independent, manipulated.** Arm (severed / replay / live); temperature
  (0, 0.3, 0.5, 0.7, 1.0); heterogeneity source (identical prompts / 24
  personas).
- **Analysis parameter, not manipulated.** The adoption threshold. Applied after
  the fact and free to choose, which is exactly why it is pre-registered and
  reported as a surface.
- **Units.** The agent for the floor; the run for the arm contrasts.

## Data

Generated, not collected. The floor pilot is 13,020 calls: 217 agent slots
across ten cells, twelve items, five rounds. One row per agent-round-item in
`data/floor/<run-id>.jsonl`, recording the raw estimate, the agent's previous
answer, the true value, the seeded value, the raw response text, token counts and
which provider answered.

---

---

# NOT PART OF THE CHAPTER — review appendix

## What is drafted and what is not

**All eight subsections are drafted.**

| § | Words | Pages |
|---|---:|---:|
| 4.1 Design | 721 | 2.9 |
| 4.2 Task and item set | 328 | 1.3 |
| 4.3 Agents and heterogeneity | 302 | 1.2 |
| 4.4 Outcome and coding | 725 | 2.9 |
| 4.5 Estimands and units | 166 | 0.7 |
| 4.6 Estimation | 172 | 0.7 |
| 4.7 Power and the design effect | 383 | 1.5 |
| 4.8 Pre-registration and the kill criterion | 342 | 1.4 |
| Variables and data notes | 143 | 0.6 |
| **total** | **3,282** | **13.1** |

The chapter lands at **13.1 pages against 10**. An earlier version of this table
gave §4.5 and §4.6 as 196 and 236 words; those were estimates I wrote down
without counting, and the real figures are above.

§4.1 and §4.4 are the long ones at 2.9 pages each, and both grew for reasons
that are defensible rather than loose: §4.1 carries the three-way confound in
live − replay that was not previously written down anywhere, and §4.4 carries
the per-agent-against-collective-score argument that is not in §3.8.2. If the
chapter has to come down, the first cut is §4.1's yoked-control lineage, which
can lose Crutchfield's apparatus detail and keep Church's caution, for about
80 words.

## Checks before this is final

1. **Church (1964) is cited from its standing, not from a reading.** §4.1 states
   its caution at the level of "random variation in the source can enter a yoked
   comparison as a systematic difference". Confirm the argument and get the full
   citation. It is on the same footing as Cameron, Gelbach & Miller in §3.5.

2. **Crutchfield (1955).** The booth apparatus and the fabricated-judgements
   detail are stated from the standard account. Verify before submission.

3. **The seed asymmetry — checked against the registered documents, 15 Dec.**
   The fact is registered in three places and §4.1 describes it correctly.
   §3.8.1 fixes the arms as "severed, replay (yoked), live"; §3.8.6's null
   discussion states that "the replay arm is yoked to severed runs, and severed
   agents are never shown the seeded claim, so no replayed message carries it";
   and `Thesis_ArmsAndFloor` already names one consequence outright — "live −
   replay currently contains two things: *needed responsiveness* and *needed
   messages that sound responsive*".

   **What is not drawn anywhere is that it contains a third.** The same sourcing
   decision that makes the feed cold also makes it seedless, so live − replay is
   the difference between a reciprocal channel carrying the claim and a
   non-reciprocal channel carrying none. H3 is registered as "responsiveness
   adds little" and tested by equivalence; on this design it bounds three
   differences at once, and the §3.8.5 smallest effect size is being applied to
   a composite. §4.1 now says so, and §2 should be reworded to match — **the
   hypothesis text, not the analysis**, since nothing was run.

   The fix, for later: a yoked control is conventionally yoked to the
   experimental condition, which is what Crutchfield's apparatus and Church's
   critique both assume. Harvesting the replay feed from a *live* run instead of
   a severed one removes the cold-text wrinkle and the seedless one together,
   at the cost of making the replay arm depend on another run's dynamics —
   exactly the dependence Church warns about. That is a design decision with a
   literature-backed default, and it belongs in §7 rather than in a revision now.

4. **§4.4 forward-references §6.2 and §6.4.** Methodology that cites results
   reads oddly. Both are load-bearing — the trimodality contingency and the
   collective-score argument are both better with the outcome named — but if the
   examiner objects, the fix is to state the contingency and drop the pointer.

## The line you asked for

It is the last paragraph of §4.1, beginning "It also makes the severed arm a
stronger control". It deliberately does not name the comparison paper, because
§3.3 and §3.6 already engage it directly and naming it twice in a methodology
section reads as argument rather than method.
