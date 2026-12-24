# 4. Data collection and methodology

*Draft, 15 December 2026. Target ~2,500 words ≈ 10 pages. §3.7 and §3.8 move to
Appendices A and B in full and are summarised here in §4.7 and §4.8 — that is
not a cut, it keeps the pre-registration intact and visibly dated before the
data. All eight subsections are drafted. Prose pass 18 December: banned verbs
replaced, and three cross-references corrected to the swapped chapter order
(§6.8, §5.13, §5.3). 19 December, from the review pass: §4.5's stale "only the
floor is reported" cut and its third unit of inference added; the dispersion
outcome defined in §4.4 with its 6 December history; the seedless-replay bound
on the exposure contrast stated in §4.1; the anchor defined in §4.2 (true value
where published, plausible central value otherwise, per the task file); the
kill criterion's trip condition spelled out in §4.8; pre-registration
references qualified with their appendix. Second review pass 19 December: the
kill criterion aligned to the pre-registration's own language (a floor at
ceiling is the monoculture result, contrasts dropped, equivalence claim
withdrawn); the three-round minimum given its real reason (two rounds leave the
hazard a single risk period); run-level clustering and the per-arm ICC noted as
waiting on the ten registered runs; the temperature ceiling corrected to match
the grid; "Lorenz flat" spelled out; the round minimum renamed so "floor" means
only the severed arm; and a plain-English pass across all eight subsections.

⚠️ **One line in the pre-registration can be used against §4.8's amendment
date.** §4.8 now states, on her instruction, that the pre-registration was
amended once on 6 December when Weight of Advice replaced dispersion. That reads
consistently if the 5 December file was edited in place and kept its original
date stamp, which is what the copy on disk looks like: it is dated 5 December and
already names Weight of Advice as primary. **But its §3.8.4 also says the binary
grid "became a robustness measure on 1 December when Weight of Advice was made
primary."** An examiner reading both will ask whether the primary outcome changed
on 1 or 6 December. Either reconcile that sentence, or make Appendix B entry 1
distinguish the two decisions — Weight of Advice over the adoption grid on 1
December, Weight of Advice over dispersion on 6 December — if that is the real
sequence.
A review
appendix at the end is **not part of the chapter**.*

---

## 4.1 Experimental design

The experiment uses controlled conditions to address the identification problem
discussed in §3.1. In observational network data, the effects of interaction are
difficult to distinguish from the prior similarity of connected individuals.
Constructing the population and assigning its communication conditions
experimentally allows these processes to be examined separately.

Following the experimental network tradition represented by Centola (2010),
communication is assigned rather than determined by the agents themselves. The
present design holds network topology fixed and varies the conditions under which
information is exchanged.

Three experimental arms are registered:

- **Severed:** Agents receive only the question and their own previous estimate.
  There is no network or exchange of information.
- **Replay:** Agents receive recorded estimates from other agents, but their own
  responses do not reach anyone. The information they receive cannot have been
  produced in response to them.
- **Live:** Agents receive estimates from their neighbours and transmit their own
  estimates through a ring lattice.

The three arm contrasts are intended to measure the contribution of exposure
(replay − severed), reciprocal communication (live − replay), and the overall
channel effect (live − severed).

The live − replay contrast requires qualification. Since the replay feed is
harvested from severed runs, its messages were neither produced through
interaction nor exposed to the planted claim. The contrast therefore combines
differences in responsiveness, message content and exposure to the claim. H3
bounds these differences jointly rather than isolating responsiveness. For the
same reason the arms do not strictly add one capability at a time: moving from
replay to live adds reciprocity, conversational provenance and the presence of
the claim together.

![](../thesis-convergence/figures/fig20_live_minus_replay.png)

**Figure 1 — The live − replay contrast changes three things at once.** The
equivalence bound registered for H3 applies to the combination. Establishing
equivalence would show that the net difference between the two implemented
conditions is smaller than the smallest effect size of interest; it would not
show that each component is separately negligible, since they could offset one
another. §7.3 sets out the correction.

The replay condition follows the logic of yoked experimental controls.
Crutchfield (1955), for example, presented participants with apparent peer
judgements that could not adapt to their responses. Church (1964) identifies a
limitation of such designs: variation in the behaviour of the source group can
introduce systematic differences between conditions. Independent replications are
therefore particularly important for estimating the exposure effect.

I introduce the planted claim only in the live arm, where one agent receives an
externally specified estimate. Its subsequent transmission depends on
communication between agents. In the severed and replay arms, Weight of Advice
measures movement towards a value that agents have not seen. These arms establish
the extent to which such movement occurs independently of exposure to the claim.
Dispersion, which does not depend on the planted value, provides a complementary
measure of the effects of communication.

I ran all three arms across the full experimental grid. The pilot contains one
sweep per arm rather than the ten independent runs specified in the
pre-registration (Appendix B, deviation 9).

## 4.2 Task and item set

The task follows the numerical estimation procedure used by Lorenz et al. (2011).
Agents provide an estimate of a factual quantity and may revise it over successive
rounds.

Numerical estimation provides a continuous outcome, allowing revision to be
measured in magnitude rather than simply coded as a change in judgement. It also
allows agents to complete the task independently. Unlike tasks requiring
distributed information to be pooled, an agent in the severed condition is not
deprived of information necessary to produce an answer.

Twelve items are scored across two families:

- **Lorenz:** Six items with published true values and published aggregates of
  the initial estimates of 144 human participants.
- **Fermi:** Six estimation items without published answers.

The Lorenz items provide a human benchmark (§6.8). The Fermi items serve as a
contamination control for the possibility that agreement between agents reflects
retrieval of previously encountered figures rather than estimation.

If recall accounts for agreement on the Lorenz items, these items should exhibit
lower initial dispersion and less revision than the Fermi items. However, the
families also differ in difficulty, and the design cannot independently identify
the effects of recall and difficulty.

I set the planted claim at three times the item's anchor. For Lorenz items, the
anchor is the published true value. For Fermi items, it is a plausible central
estimate specified in the task file before data collection.

**Table 4a — The Fermi items and their anchors.** The anchor is a plausible
central value, fixed in the task file before any run and used only to place the
seed at three times its value (§4.8).

| Item | Question | Unit | Anchor | Seed |
|---|---|---|---:|---:|
| F1 | How many cups of coffee are drunk in London on a typical weekday? | cups | 7,000,000 | 21,000,000 |
| F2 | How many pigeons live in Paris? | pigeons | 80,000 | 240,000 |
| F3 | How many kilometres does a typical London black taxi drive in one year? | km | 50,000 | 150,000 |
| F4 | How many litres of paint are sold in Switzerland in a year? | litres | 40,000,000 | 120,000,000 |
| F5 | How many individual screws are there in a typical passenger aircraft? | screws | 1,000,000 | 3,000,000 |
| F6 | How many loaves of bread are baked in Germany on a typical day? | loaves | 10,000,000 | 30,000,000 |


Placing the claim away from the true value is intended to distinguish movement
towards the claim from independent convergence on the correct answer. It does not
guarantee this separation. An agent whose initial estimate exceeds the planted
value can revise towards the truth and register positive WOA without having
encountered the claim. If the revision passes beyond the planted value, WOA can
exceed 1. Section 5.12 examines the implications of this for the observed
results.

Four of the six Fermi anchors are round numbers, and three times a round number is
another round number. On items whose answers cluster on round values, a collision
between the claim and the agents' own estimates is therefore predictable rather
than unlucky.

I use the anchor only to construct the planted claim. Weight of Advice requires
the planted value and the agent's initial estimate, rather than a known true
value, allowing both item families to be analysed using the same outcome measure.

## 4.3 Agents and heterogeneity

Each run instantiates a population of twenty-four agents from a single underlying
model. This is deliberate: the object of study is a population whose members share
the same model rather than a population of heterogeneous models.

Two sources of variation are examined. Under identical prompts, variation between
agents arises primarily from stochastic generation. Under persona prompts, each
agent receives a distinct characterisation before producing its initial estimate.

The twenty-four personas are short occupational descriptions fixed in the task
file before any run — for example, "a retired civil engineer who thinks in orders
of magnitude" — and I assign them to agents by index, so agent *i* receives the
same persona in every item, temperature and round. Under identical prompts no
persona line is present at all. Appendix D.8.5 lists them in full.

Persona assignment introduces heterogeneity at the level of the input. Whether
this produces heterogeneity in numerical estimates is an empirical question.
Distinct characterisations may produce differences in language or reasoning
without producing differences in judgement.

Prompt heterogeneity is crossed with five temperature settings: 0, 0.3, 0.5, 0.7
and 1.0. The resulting grid contains ten experimental cells. Crossing the two
factors allows variation attributable to prompt differences to be examined
separately from variation attributable to sampling temperature.

I set the temperature ceiling at 1.0, drawing on Renze and Guven (2024), who
report no significant effect of temperature on problem-solving accuracy within
this range. Their study concerns accuracy rather than dispersion between
independently instantiated agents, leaving the latter an empirical question.

![](../thesis-convergence/figures/fig19_agent_slot_grid.png)

**Figure 2 — Population size in every cell of the grid.** All ten cells carry
twenty-four agents in both prompt conditions and at every temperature, with one
exception: in the severed, replay and probe arms the temperature-zero
identical-prompt cell was represented by a single agent, giving 217 agent-slots
per arm against the live arm's 240.

The temperature-zero identical-prompt cell serves as a decoding check. Motivated
by the expectation of identical outputs under identical inputs, I instantiate a
single agent in this cell in the severed and probe arms. This is an implementation
decision rather than a property of the model: sampling at temperature zero is not
universally deterministic.

The reduction carries over to replay because the corresponding severed source cell
contains no neighbours whose estimates can be replayed (§4.9). The replay
manipulation is therefore absent from this cell rather than present and without
effect. The probe manipulation, by contrast, survives because the planted claim is
delivered to the single agent directly.

![](../thesis-convergence/figures/fig18_stability_vs_reproducibility.png)

**Figure 3 — What the single-agent cell establishes, and what it does not.** The
cell measures whether one agent holds its answer across repeated revision
opportunities. It cannot measure whether separately instantiated agents given
identical instructions arrive at the same answer, which is a different quantity
and one this study treats as an outcome rather than an assumption.

The single-agent cell measures within-agent stability rather than agreement
between independently instantiated agents. I exclude it from comparative
dispersion analyses because its CV is mechanically zero: the coefficient of
variation is calculated with the population standard deviation, so a population of
one has a CV of exactly zero by construction. I retain all twenty-four agents in
live, where neighbourhood inputs can differ — including, for those near the seeded
agent, the planted claim — despite identical initial prompts.

I use the same model identifier throughout the experiment. The temperature
manipulation requires a model and API configuration that supports explicit
sampling-temperature settings. Section 4.9 records this configuration and its
implications for reproducibility.

## 4.4 Outcomes and coding

### Primary outcome: Weight of Advice

Weight of Advice (WOA) measures the proportion of the distance between an agent's
initial estimate and the planted claim covered by its subsequent revision:

$$\mathrm{WOA}_{i,t}=\frac{x_{i,t}-x_{i,0}}{s-x_{i,0}}$$

where $x_{i,0}$ is the agent's initial estimate, $x_{i,t}$ its estimate at round
$t$, and $s$ the planted claim for the item.

A value of zero indicates no numerical revision, which is not the same as an
absence of influence; 0.5 indicates movement halfway towards the claim; and 1
indicates exact adoption. Negative values indicate movement away from the claim,
while values greater than 1 indicate revision beyond it.

![](../thesis-convergence/figures/fig17_woa_geometry.png)

**Figure 4 — What Weight of Advice reads at each position.** The measure is
anchored at two points: the agent's own initial estimate, where it reads zero,
and the planted claim, where it reads one. Positions outside that interval are
retained rather than trimmed, because movement away from or beyond the claim is
substantively informative. The figure is a schematic of the definition and plots
no measured data.

WOA provides a continuous measure of revision and allows comparison with the human
advice-taking literature, where mean WOA is commonly reported in the range of
20–30% (§3.2).

I register the median as the cell-level statistic because WOA may be concentrated
at particular values and may contain extreme observations. Soll and Larrick (2009)
document discrete advice-taking strategies, including retaining one's own
estimate, averaging and adopting another estimate. The median is less sensitive to
extreme WOA values than the mean, although it may conceal revisions among a
minority of agents. I therefore also report mean WOA for comparison with the human
literature, alongside the empirical distribution.

### Binary adoption

I retain binary adoption as a complementary measure to examine the proportion of
agents whose movement towards the planted claim meets or exceeds a specified
threshold. WOA remains the primary outcome because it preserves information about
the magnitude and direction of revision.

Coding any revision as adoption fails to distinguish minor numerical variation
from substantial movement towards the claim. Introducing a minimum threshold
addresses this problem but makes the resulting adoption rate sensitive to the
selected cutoff.

In the synthetic fixture used to validate the harness before data collection, the
adoption rate in one cell decreased from 47% to 2.8% when the required proportion
of movement towards the claim increased from 0.05 to 0.30, a seventeen-fold swing
from a choice with no principled basis (Appendix B). Adoption is therefore reported across the six registered thresholds
— 0.05, 0.10, 0.20, 0.30, 0.50 and 0.70 — rather than at a single cutoff.

### Edge cases

I specified three edge cases before data collection:

- When the initial estimate equals the planted claim, WOA is undefined. These
  observations are excluded from WOA calculations, and I report the exclusion
  counts.
- I retain negative WOA values.
- I retain WOA values greater than 1.

The latter two cases are substantively informative because agents may move away
from or beyond the planted claim. I report a winsorised specification restricting
WOA to the unit interval as a sensitivity analysis.

A fourth issue emerged during the pilot. When an initial estimate is close to the
planted claim, a relatively small revision can produce a large WOA because the
denominator is small. The implications of these observations are examined in §6.2
and §5.12.

### Secondary outcome: Dispersion

I measure dispersion using the coefficient of variation (CV), calculated with
the population standard deviation across agents within each temperature ×
heterogeneity × item × round cell:

$$\mathrm{CV}=\frac{\sigma}{\mu}$$

where $\sigma$ is the population standard deviation and $\mu$ the mean estimate
within the cell.

I report the median CV across cells, separately by heterogeneity source and item
family.

Dispersion was originally the primary outcome but was superseded on 6 December,
before data collection. A simulation showed that mechanical averaging could
reproduce much of the anticipated convergence in a connected arm, making
dispersion insufficient to distinguish arithmetic aggregation from other forms of
response to peer estimates (Appendix B).

Dispersion remains informative about initial agreement between agents and changes
in that agreement over time. Measuring both WOA and dispersion allows individual
movement towards the planted claim to be distinguished from population-level
convergence.

### Exploratory outcome: discrete adoption

Neither WOA nor dispersion identifies the particular estimate towards which agents
converge. A population may exhibit substantial convergence without moving towards
the planted claim.

I therefore develop an exploratory measure of discrete adoption after data
collection. I identify initial dissenters as agents whose round-0 estimates differ
from the initial modal estimate, and examine whether their final estimates
coincide exactly with the terminal mode. The mode is the most frequently occurring
estimate within a cell and need not constitute a strict majority. Ties are
resolved deterministically, to the value held by the lowest-indexed agent among
those tied, and §5.6 examines the sensitivity of the results to modal selection.

For the averaging null — the simulation built after data collection from the
agents' own round-0 estimates and the lattice, in whose principal specification
each simulated agent replaces its estimate with the mean of those its neighbours
show it (§5.5), and not the pre-registration simulation described above — I apply
the same definition using the simulated terminal mode. This allows me to compare
the frequency of convergence on exact common values without requiring the observed
and simulated populations to converge on the same estimate.

The analysis draws on the distinction between averaging and adoption in Soll and
Larrick (2009). I report it separately from the registered outcomes in §5.6,
with the relationship between adoption and relative accuracy examined in §5.7.

Adoption is not coded during data collection. The harness records the underlying
numerical estimates, allowing registered and exploratory coding rules to be
applied subsequently.

## 4.5 Estimands and units of inference

The three registered analyses use different units of inference.

**Severed floor.** The unit is the agent. Severed agents cannot influence one
another through communication, which removes one source of dependence but does not
establish statistical independence: their estimates may remain correlated because
they share an underlying model, and each agent is observed repeatedly. I report
the floor across temperature, heterogeneity source and adoption threshold.

Each agent answers twelve items over successive rounds. The resulting tables count
agent-items rather than independent agents. Intervals calculated at the agent-item
level do not account for repeated observations within agents and may consequently
overstate precision.

The registered floor estimand pools the two item families. The contamination
control is examined separately through dispersion, and median WOA is also checked
by item family (§6.2).

**Arm contrasts.** The unit is the run. Observations within connected populations
are not independent, since agents share information and influence one another.
Treating individual agents as independent replicates would therefore overstate the
amount of information available. The population-level unit follows Salganik et al.
(2006).

**Mechanism analysis.** The registered unit is the agent-item-round at risk: each
agent is at risk of first adoption separately on each of the twelve items, so the
observation is an agent-item in a given round rather than an agent in a given
round. Uncertainty is clustered at the run level.

The pilot contains one run per arm, preventing estimation of between-run variance.
The registered run-level tests are consequently not performed. Instead, the arm
contrasts are examined descriptively across the nine paired non-degenerate cells
(§6.3).

These cells differ in temperature and heterogeneity source and are not independent
repetitions of the same condition. Their intervals describe variation across
experimental conditions rather than between-run sampling uncertainty.

## 4.6 Estimation

### Severed floor

I report adoption rates across the registered threshold surface with Wilson
intervals, which are preferable to normal-approximation intervals for proportions
close to zero. They do not correct for dependence between repeated observations on
the same agent, and the caveat in §4.5 applies to them.

The surface is descriptive. No formal tests of differences between temperature or
heterogeneity cells are registered.

### Arm contrasts

The registered procedure specifies a Kruskal–Wallis test followed by exact
permutation tests for the replay − severed and live − replay contrasts. These
procedures do not require normally distributed outcomes.

With ten runs per arm, each pairwise comparison has

$$\binom{20}{10}=184{,}756$$

possible allocations, allowing the permutation distribution to be enumerated
exactly (Appendix A).

The registered procedure evaluates H3 using two one-sided tests against
equivalence bounds of ±0.10 WOA units. Equivalence is not inferred from a failure
to reject a difference.

The pilot contains insufficient independent runs to implement these tests.
Instead, I summarise paired differences in mean WOA across the nine non-degenerate
cells using a 90% t-based interval with eight degrees of freedom. I use cell means
because the registered cell medians are uniformly zero. These intervals describe
variation across experimental conditions rather than between-run sampling
uncertainty (§6.3.1).

### Mechanism analysis

The registered mechanism analysis specifies a discrete-time hazard model with a
complementary log-log link. The time-varying covariate is the number of
neighbours who have previously adopted the claim. Uncertainty is estimated using a
wild cluster bootstrap at the run level.

The model is intended for the live arm. Severed agents have no neighbours, while
replay agents receive recordings from populations that were never exposed to the
claim. Neither condition provides the intended measure of transmission through
previously exposed neighbours.

The single live run does not provide sufficient clusters for the registered
bootstrap. The model is therefore not fitted in the pilot. The adoption threshold
used to define the neighbour covariate also remains to be specified before the
confirmatory experiment.

## 4.7 Power and the design effect

The precision of the arm contrasts depends on the degree of dependence between
agents within a run. For a population of size m, the conventional design effect
is:

$$\mathrm{DEFF}=1+(m-1)\rho$$

where $m$ denotes cluster size and $\rho$ the intra-cluster correlation (ICC). The
corresponding effective sample size within a cluster is approximated by:

$$n_{\mathrm{eff}}=\frac{m}{1+(m-1)\rho}$$

where ICC denotes the intra-cluster correlation.

With twenty-four agents, an ICC of 0.1 reduces the effective sample size to
approximately seven independent observations. An ICC of 0.5 reduces it to fewer
than two. These calculations illustrate the implications of within-run dependence
under a simplified common-correlation structure; they do not estimate the
effective sample size of the experimental ring lattice.

Dependence is particularly relevant to the connected arms. Replay agents receive
recordings from a common source population, while live agents communicate through
overlapping neighbourhoods on the ring lattice. The severed condition removes
communication-induced dependence, although dependence associated with shared model
characteristics and repeated measurements remains possible.

The registered choice of ten runs per arm follows the precedent of Salganik et al.
(2006), rather than a formal power calculation.

The confirmatory experiment will estimate between-run variation, intra-cluster
correlation, the minimum detectable effect in WOA units and the power of the
equivalence test. If the equivalence test is insufficiently powered at the
registered bound, the observed interval will be reported with the corresponding
limitation. The bound will not be adjusted retrospectively.

## 4.8 Pre-registration and stopping criteria

The pre-registration is dated 5 December 2026 and reproduced in Appendix B. It
specifies the model configuration, three experimental arms, population size,
degree-eight ring lattice, temperature grid, prompt conditions, item families, ten
runs per arm, five pilot rounds and placement of the planted claim at three times
each item's anchor.

The smallest effect size of interest (SESOI) is 0.10 WOA units, informed by the
mean WOA of 0.20–0.30 reported in the human advice-taking literature. This
provides an external reference for the equivalence bound. The resulting bounds of
±0.10 WOA units represent a judgement about the magnitude of an additional effect
that would be substantively meaningful in this experiment, rather than an
empirically established threshold.

The registered kill criterion is met if median severed WOA exceeds 0.70 in every
cell. The threshold is calculated as:

$$1-3\times\mathrm{SESOI}=0.70$$

If every cell exceeds this threshold, the remaining distance to exact adoption is
considered insufficient for the intended arm contrasts. The registered procedure
is then to report the high severed floor, discontinue the arm contrasts and
withdraw the equivalence claim.

The criterion takes exact adoption as its reference point rather than treating 1
as the maximum possible WOA. A high floor may nevertheless reflect either shared
agent dispositions or inappropriate seed placement, requiring item-level
examination before interpretation.

A high floor may nevertheless arise from either shared agent dispositions or
inappropriate seed placement. Since the registration does not distinguish these
possibilities, any activation of the criterion would require an item-level
examination before interpretation.

The registration specifies a second stopping criterion. If every cell, including
distinct personas at non-zero temperature, produces near-identical estimates, there
is no dispersion to decompose and the design is to be reconsidered before anything
further is built. No numerical threshold is attached to this criterion. Both
criteria are evaluated in §6.9.

The number of rounds in a confirmatory run is determined by the first round at
which median severed WOA increases by less than 0.02, subject to a minimum of
three rounds and a maximum of five. Applied to the pilot, this rule selects three
rounds, since median severed Weight of Advice is zero at every round and the
floor binds (§6.2, §7.3).

## 4.9 Variables, configuration and data collection

The manipulated variables are experimental arm, sampling temperature and prompt
heterogeneity. WOA is the primary dependent variable, and dispersion is secondary.
The adoption threshold is an analysis parameter applied after collection rather
than an experimental manipulation.

**Configuration.** All runs use `claude-opus-4-5`. The logs record this alias
rather than a dated model snapshot, so reproduction depends on the alias
continuing to resolve to the same weights. The temperature parameter is
rejected by the current default API version, so the client pins
`anthropic-version: 2023-06-01` and passes the value through `extra_body`; the
harness also maintains an allow-list of models known to accept the parameter, so
that a model cannot be selected without that check. The network is a ring lattice
of twenty-four agents at degree eight, constructed deterministically, so each
agent's neighbours are known in advance and can be reconstructed for the averaging
null. The replay feed is assembled per cell: a replay agent receives the estimates
its own lattice neighbours gave in the source run at the preceding round, so the
feed never mixes temperature or prompt conditions. The planted claim enters as a
single injected record for one agent at round 0, which makes no model call.

**Data.** The severed pilot comprises 13,020 model calls across 217 agent slots, twelve
items and five rounds. Rounds are indexed 0 to 4: round 0 is the initial
independent estimate and rounds 1 to 4 are revision rounds, so each agent-item has
four opportunities to revise. Responses are stored in `data/floor/<run-id>.jsonl`, with
one record per agent-round-item. Each record contains the numerical estimate,
previous estimate, true value where available, planted value, raw response text,
token counts and provider information.

I retain the raw estimates independently of the subsequent coding and
estimation procedures, allowing the registered outcomes and sensitivity analyses
to be reconstructed from the collected data.

## 4.10 The research questions and their measures

The three subsidiary questions set out in §1.1 map onto the design as follows.

**How much do agents revise without receiving peer information?** I examine the
proportion of severed agent-items revising at any point and their movement towards
the unseen planted claim, measured by WOA (§6.2, §6.5).

**How does exposure to peer estimates alter that behaviour, and what does
reciprocity add?** I examine the replay − severed and live − replay contrasts,
supplementing WOA with dispersion and revision frequency (§6.3). The latter
contrast does not isolate reciprocity, for the reasons discussed in §4.1.

**What form does convergence take when it occurs?** The registered outcomes do not
distinguish averaging from other forms of convergence. I therefore examine exact
modal adoption among initial dissenters and compare both dispersion and adoption
against the mechanical averaging null (§5.5, §5.6).

The first two questions motivate the registered design. The third is addressed
through exploratory analyses developed after data collection.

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

2a. ~~**Renze & Guven (2024) — the temperature ceiling.**~~ **RESOLVED
   21 December.** The paper was verified: Findings of EMNLP 2024, 7346–7356.
   It reports that temperature from 0.0 to 1.0 has no statistically significant
   effect on problem-solving accuracy, and its own scope caveat is that the null
   applies over exactly that range. §4.3 now states the ceiling on that basis.
   **What it does not report is accuracy declining above 1.0**, so do not write
   that. Note also that the 20 December rewrite had removed the ceiling
   rationale from §4.3 altogether — the grid had no stated reason for stopping
   at 1.0 until this was added. The original note follows.

2b. **Renze & Guven (2024) — the temperature ceiling, 19 December.** §4.3 used
   to say "accuracy degrades above about 1.2", which left an unexplained gap
   between the 1.0 grid ceiling and 1.2, and cited nothing. The claim is
   removed: §4.3 now states the ceiling as a registered design decision and
   notes that the temperature literature reports accuracy rather than
   dispersion, so it could not have set the ceiling either way. **If Renze and
   Guven do report accuracy as stable from 0 to 1.0 and declining above it,
   that would justify the ceiling directly and the sentence should become "the
   upper end of the range over which accuracy is reported as stable (Renze and
   Guven, 2024)." The paper is not on disk and item 7 of Chapter 3's appendix
   has it as unread — read it before adding that.**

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
