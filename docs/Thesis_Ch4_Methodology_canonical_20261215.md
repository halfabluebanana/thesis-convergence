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
first. §7 returns to this as the first thing to fix before the arms are built.

The severed arm is the floor. Recent work on agent populations distinguishes the
content an agent is exposed to from the part of it that finite attention allows
to matter (§3.3); in those terms the severed arm sets exposure to zero, so what
remains to be measured is the disposition of the agent rather than any property
of the channel. It is the baseline the other two are read against, and it is the
only arm the pilot executed; §6.8 states this as a limitation and no contrast is
reported anywhere in this thesis.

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

*To draft. Two scored families, twelve items; why estimation rather than a
coding or classification task; why a second family with no published answer
exists as a contamination control and a boundary. Source: deck 10, Lorenz et al.
(2011), item table in Appendix C.*

## 4.3 Agents and heterogeneity

*To draft. Twenty-four agents; identical prompts against twenty-four distinct
personas as the heterogeneity manipulation; five temperatures as a registered
factor, reported in §5.5 as flat. The API-version pin required to retain the
temperature parameter belongs here as a scope statement, not in limitations as
an excuse. Source: deck 3, §3.3.*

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
and §5.2 reports what was observed.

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
collapsed in the measure. §5.4 reports a result that is invisible to a
collective-accuracy instrument.

**Adoption is not coded in the harness.** The log records the raw estimate, the
agent's previous answer, the true value and the seeded value, so every coding
rule stays computable after the fact and none is baked into collection.

## 4.5 Estimands and units

*To draft. The agent is the unit for the floor, because severed agents are
independent by construction; the run is the unit for the arm contrasts, because
agents within a run are not. Source: deck 13, Salganik et al. (2006), §3.4.*

## 4.6 Estimation

*To draft. Wilson intervals for proportions; Kruskal–Wallis and permutation
tests for cell differences; TOST against the registered smallest effect size for
H3; discrete-time hazard reported as description. Source: deck 13–14, §3.5.*

## 4.7 Power and the design effect

*Two-page summary of Appendix A. States the design-effect formula, records that
the intra-class correlation is measured by the pilot rather than assumed, and
says plainly that ten runs per arm follows precedent rather than a power
derivation.*

## 4.8 Pre-registration and the kill criterion

*Two-page summary of Appendix B. The registered constants, the derivation of the
kill criterion from the equivalence bound rather than by choice, and the rounds
selection rule.*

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

§4.1 and §4.4 are written. §4.2, §4.3, §4.5 and §4.6 carry their scope and
source only. §4.7 and §4.8 are summaries of appendices that already exist in
full, so they are transcription rather than composition.

Drafted prose is **1,407 words ≈ 5.6 pages** — §4.1 at 2.2 and §4.4 at 2.9 —
plus 143 words of variables and data notes. Against a 2,500-word chapter that
leaves about **950 words for §4.2, §4.3, §4.5, §4.6 and the two appendix
summaries**. Tight, but right: none of those six is contested, and §4.7 and §4.8
are transcription from documents that already exist.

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

4. **§4.4 forward-references §5.2 and §5.4.** Methodology that cites results
   reads oddly. Both are load-bearing — the trimodality contingency and the
   collective-score argument are both better with the outcome named — but if the
   examiner objects, the fix is to state the contingency and drop the pointer.

## The line you asked for

It is the last paragraph of §4.1, beginning "It also makes the severed arm a
stronger control". It deliberately does not name the comparison paper, because
§3.3 and §3.6 already engage it directly and naming it twice in a methodology
section reads as argument rather than method.
