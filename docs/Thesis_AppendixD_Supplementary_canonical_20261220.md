# Appendix D — Supplementary analyses

*Reports additional analyses supporting Chapter 5: independent revision, the
specification of the averaging null, sensitivity to modal selection, the relative
accuracy of adopted estimates, local exposure and the placement of planted claims.
Unless otherwise specified, the comparisons are descriptive. Observations within
experimental cells share agents and runs, and the pilot contains only one run per
arm.*

---

## D.1 Independent revision, direct exposure and registered analyses

### D.1.1 Independent revision across experimental conditions

Severed agents retain their initial numerical estimates throughout the experiment
in 98.5% of agent-items.

At temperature zero, the single agent in the identical-prompt cell does not revise
on any of the twelve items. In the remaining identical-prompt cells, revision
increases slightly with temperature: 0% at temperatures 0.3 and 0.5, 0.7% at 0.7,
and 2.4% at 1.0. Revision rates in the persona cells range from 1.7% to 2.8%,
without a discernible relationship with temperature.

Independent revision occurs in approximately 1.5% of agent-items, corresponding to
forty agent-items exhibiting at least one revision. Median WOA remains zero across
all four revision rounds.

The registered discrete-time hazard specification is structurally inapplicable to
the severed arm because it uses the number of adopted neighbours as a covariate.
The absence of neighbours, rather than the low frequency of revision alone, is the
decisive limitation.

The hazard specification is also inapplicable to replay as originally defined,
since replay agents receive externally generated estimates rather than interacting
with adopting neighbours. In the live arm, the single run provides only one cluster
for the registered bootstrap procedure. The hazard model is therefore not fitted in
any arm (§4.6).

### D.1.2 Withdrawal of the predicted increase in the severed floor

The prediction in §3.8.1a of the pre-registration anticipated a mechanical increase
in the severed WOA floor across successive rounds. This prediction was withdrawn on
7 December, before experimental data collection, after a simulation failed to
reproduce the anticipated increase (Appendix B, entry 2).

The simulation, implemented in `analysis/08_woa_null.py`, adapted the earlier
averaging benchmark to the registered arms and WOA outcome.

The distinction between the two outcomes is important. Under suitable independence
assumptions, averaging K estimates reduces their variance from σ₀² to σ₀²/K. This
produces convergence without requiring an additional behavioural mechanism. WOA,
however, measures movement relative to the position of the planted claim, which
need not coincide with the centre of the estimates being averaged.

The simulation is distinct from the observed-data dispersion null examined in §5.5
and Appendix D.2.

In the experimental results, median WOA remains zero while severed dispersion on
Lorenz items decreases from 8.8% to 6.5%. The withdrawn prediction concerned WOA
rather than dispersion.

### D.1.3 Direct-exposure probe

The direct-exposure probe was specified and conducted on 15 December 2026,
following observation of the severed floor. It is exploratory and documented in
Appendix B, entry 4.

Each agent first provides an independent estimate and is subsequently shown the
planted claim, presented as another participant's answer. Agents do not communicate
with one another and receive no further feedback. The procedure follows the
Judge-Advisor System discussed in §3.2.

The probe uses the experimental grid over two rounds, comprising 5,208 model calls,
with no errors.

Following a single exposure, 51.7% of agent-items revise towards the planted claim.
Mean WOA is 0.27 and median WOA is 0.14.

No probe observation has a WOA greater than one, and seven have negative WOA.
Clipping observations to the unit interval leaves the mean unchanged at 0.27.

The probe is restricted to one exposure to a common planted estimate in the absence
of a network. It does not establish how agents respond to competing estimates or
repeated exchanges.

In the live arm, immediate neighbours of the seeded agent receive the planted claim
alongside seven other estimates. Despite direct exposure, their median WOA remains
zero. An exploratory comparison finds that their mean WOA is approximately 0.06
higher than that of agents further from the seed (one-sided permutation p = 0.057).
There is little difference between agents in rings 2 and 3. Further sensitivity
analyses are reported in Appendix D.5.

### D.1.4 Registered hypotheses and approximate equivalence analysis

H1 predicted severed adoption rates of 10–45%, depending on temperature and the
coding threshold. The expected-floor table in Appendix B anticipated rates of
10–25% at temperatures of approximately 0.3–0.5 and 30–45% at 0.7. These
expectations were based on theoretical reasoning rather than prior measurements.

Observed adoption ranges from 0.29% to 0.50% across the six registered thresholds,
substantially below the predicted range.

H2 concerns the proportion of the overall channel effect attributable to exposure
alone. Both median-based contrasts are zero, leaving the registered ratio
undefined.

H3 specifies an equivalence bound of ±0.10 WOA for the live − replay contrast, with
ten independent runs per arm. The pilot contains one run per arm.

An approximate analysis using the nine paired non-degenerate cells produces a 90%
interval of [−0.0596, +0.0766] for the difference in cell means. The agent-item
bootstrap produces a narrower interval of [−0.0336, +0.0517], although this
approach does not adequately account for dependence within runs.

Both intervals fall within the registered equivalence bound. However, the
registered median-based outcome has no variation across cells, and between-run
variance cannot be estimated.

Using the nine cells as approximate clusters, a paired difference test with 80%
power at α = .05 produces a minimum detectable effect of 0.117 WOA. This exceeds
the registered equivalence bound and reflects variation between experimental
conditions rather than between independent repetitions.

The pilot is therefore descriptively consistent with equivalence but cannot
establish H3 as registered. The original equivalence bound is retained.

### D.1.5 Sensitivity to adoption thresholds

The sensitivity of adoption rates to the coding threshold differs substantially
across arms.

In severed, adoption decreases from 0.50% to 0.29% across the registered threshold
range, a difference of 0.21 percentage points. In live, adoption decreases from
19.19% to 3.16%, approximately sixfold.

The rationale for reporting the full threshold surface is therefore more strongly
supported by the networked arms than by the severed arm.

## D.2 Supplementary dispersion-null analyses

### D.2.1 Construction of the averaging null

The averaging null is implemented in `analysis/11_dispersion_null.py`. Its initial
estimates are taken directly from the observed round-0 responses, so observed and
simulated dispersion are identical at round 0.

The null reproduces the experimental network structure. In live, agents receive
the simulated estimates of their lattice neighbours. After the first exchange,
these estimates are generated by the null itself. In replay, the feed is
reconstructed from the severed log and remains independent of simulated responses.

The principal specification assumes total deference to the feed (w = 1) and
excludes decoding noise.

The pre-registration originally specified decoding noise of 0.05 log units per
agent per round. Given the low rate of independent revision, this term is omitted
from the principal comparison. Adding independent noise would generally increase
simulated dispersion and make it easier for the observed arms to outperform the
benchmark. The omission therefore produces a more demanding benchmark and is
documented as a deviation from the pre-registration.

### D.2.2 Complete dispersion trajectories

**Table D.1 — Observed dispersion and the averaging null, persona cells, both item
families.**

| Arm | Series | r0 | r1 | r2 | r3 | r4 |
|---|---|---:|---:|---:|---:|---:|
| Replay | Observed | 11.0% | 2.4% | 1.0% | 1.0% | 1.0% |
| Replay | Seed-free null | 11.0% | 2.8% | 2.8% | 2.8% | 2.7% |
| Live | Observed | 10.7% | 1.0% | 1.0% | 1.0% | 1.0% |
| Live | Seed-free null | 10.7% | 3.3% | 1.7% | 1.2% | 0.9% |
| Live | Seeded null | 10.7% | 11.6% | 6.6% | 5.3% | 3.9% |

Retaining the planted claim in the live feed increases simulated dispersion from
10.7% to 11.6% in round 1. Comparing the observed arm against this specification
produces an apparent advantage of 10.5 percentage points, attributable in part to
the treatment of the injected estimate.

The seed-free specification excludes the injected agent from the feed. Observed and
simulated feeds consequently differ in their treatment of the seed. This favours
the null in one respect: simulated agents do not have to accommodate the injected
estimate encountered by observed live agents.

Pooling the two item families gives a final median dispersion of 0.9% under the
live null and 1.0% in the observed live arm. The observed arm reaches a similar
level of dispersion one to two rounds earlier.

### D.2.3 Proportion of convergence reproduced

**Table D.2 — Share of observed convergence reproduced by the seed-free null, by
arm and item family.**

| Arm | Family | Observed | Seed-free null | Share, pp | Share, ratio |
|---|---|---:|---:|---:|---:|
| Replay | Lorenz | 8.7% → 0.9% | 8.7% → 2.3% | 82% | 59% |
| Replay | Fermi | 16.2% → 4.9% | 16.2% → 4.0% | 107% | 115% |
| Live | Lorenz | 8.4% → 0.1% | 8.4% → 0.7% | 92% | 50% |
| Live | Fermi | 16.3% → 3.6% | 16.3% → 1.9% | 114% | 144% |

The two measures follow the reporting conventions established in §4.4. Values above
100% indicate that the null produces greater convergence than the observed arm.

On Fermi items, the null produces greater convergence in both connected arms. On
Lorenz items, final median dispersion is lower in the observed populations.

### D.2.4 Cell-level comparisons

**Table D.3 — Persona cells in which observed dispersion is strictly below the
seed-free null.**

| Arm | Family | Round 1 | Round 4 |
|---|---|---:|---:|
| Replay | Lorenz | 10/30 (p = 0.98) | 15/30 (p = 0.57) |
| Replay | Fermi | 12/30 (p = 0.90) | 14/30 (p = 0.71) |
| Live | Lorenz | 16/30 (p = 0.43) | 11/30 (p = 0.95) |
| Live | Fermi | 9/30 (p = 0.99) | 9/30 (p = 0.99) |

The reported one-sided binomial comparisons count a cell as a success only when
observed dispersion is strictly below the null. Ties are counted as non-successes.

These p-values are nominal. Since cells share agents and runs, the independence
assumption underlying the binomial comparison is not satisfied. The counts are
interpreted descriptively as an indication of consistency across conditions.

### D.2.5 Item-level variation and the L6 sensitivity analysis

The difference between the median and cell-level results on Lorenz items reflects
substantial variation between items. Across the thirty live Lorenz cells, final
dispersion under the null ranges from 0.00% to 8.07%.

On L1 and L2, observed and simulated estimates converge to nearly identical values.
The null reaches 0.00% on L2 in every cell and 0.04–0.08% on L1, compared with
observed dispersion of 0.04–0.06%.

On L4 and L6, observed convergence is greater than that of the null. For L6, final
dispersion under the null ranges from 7.4% to 8.1%, compared with 0.0–2.4% in the
observed live arm. For L4, the corresponding ranges are 0.3–1.1% and 0.0%. On L3
and L5, the null produces greater convergence.

L6 accounts for five of the eleven live Lorenz cells in which observed dispersion
is lower than the null. It also exhibits the highest identical-prompt dispersion in
the study.

Excluding L6 leaves a difference in final median dispersion: 0.06% in the observed
live arm compared with 0.56% under the null. However, the number of cells favouring
the observed arm falls from 11 of 30 to 6 of 25 in live, and from 15 of 30 to 10 of
25 in replay.

The median difference is therefore not entirely attributable to L6, although the
item accounts for a substantial proportion of the cells favouring the observed
arms.

### D.2.6 Sensitivity to averaging weights

At w = 0.25, 0.5 and 0.75, final dispersion ranges from 2.5% to 10.8% across
specifications using raw or log-transformed estimates, with or without decoding
noise.

Among the weights examined, only total deference produces convergence comparable in
magnitude to that observed in the connected arms.

This is an empirical result specific to the network and specifications examined.
For an operator of the form (1 − w)I + wA, increasing the weight does not
necessarily accelerate convergence when the averaging operator has negative
eigenvalues.

The weight required to reproduce the observed convergence is considerably higher
than the mean WOA of 0.27 in the direct-exposure probe. The two quantities are not
directly comparable, however: the probe measures the weight placed on one external
estimate, whereas the null assigns a weight to the mean of the available
neighbourhood feed.

## D.3 Supplementary discrete-adoption analyses

### D.3.1 Complete revision classifications

The discrete-adoption analysis was specified on 15 December 2026, after the
registered experimental arms and dispersion-null comparison had been conducted. It
is documented in Appendix B, entry 7, where the earlier term *capitulation* is
used.

Initial dissenters are agents whose round-0 estimate differs from the modal round-0
estimate in their cell. The reference estimate used to classify terminal adoption
follows the operational definition in §4.4.

**Table D.4 — Initial dissenters and their terminal revision classifications.**

| Arm | Dissenters | Exact modal adoption | Moved, not onto mode | Did not move |
|---|---:|---:|---:|---:|
| Severed | 355 | 0.0% | 5.1% | 94.9% |
| Replay | 351 | 42.7% | 47.0% | 10.3% |
| Live | 340 | 57.4% | 35.6% | 7.1% |
| *Probe* | *353* | *27.8%* | *38.0%* | *34.3%* |
| Replay null | 351 | 17.1% | 82.9% | 0.0% |
| Live null | 340 | 10.3% | 89.7% | 0.0% |

The averaging-null comparisons in this analysis use the original specification,
which retains the seed in the live feed.

Under the null, between 83% and 90% of dissenters finish at a revised estimate that
does not coincide exactly with the modal reference. Averaging distinct estimates can
produce a new numerical value, although this is not a mathematical necessity.

Exact modal adoption can also occur through averaging. For example, when all
estimates in a neighbourhood equal the modal reference, their arithmetic mean equals
that reference. Different combinations of estimates can also produce the same value.

The resulting null adoption rates are 10.3% in live and 17.1% in replay. The replay
null rate rises to 21.6% on Fermi items.

Across the population, the proportion of agents holding the modal estimate increases
from approximately 75% to 95.7% in live and 93.8–95.8% in replay. It remains at
approximately 75% in severed and falls to 4.3–27.1% under the averaging null.

**The reference estimate differs between the two ends of the measure.** A dissenter
is classified against the round-0 mode and terminal adoption against the mode at
the final round. These coincide in all sixty severed cells but differ in seven of
sixty replay cells, twenty-five of sixty live cells and thirty-four of sixty probe
cells. Where they differ, the terminal mode was absent from the round-0 estimates in
one replay cell, thirteen live cells and twenty probe cells. Thirty-eight of the 195
counted live adoptions, approximately a fifth, therefore terminate on a value that no
agent held initially. The reported rates are unaffected; what this bears on is the
description of the behaviour as adoption of a pre-existing estimate.

### D.3.2 Initial modal prevalence and tied modes

The modal estimate is not necessarily a majority estimate. In each arm, fifty of the
sixty eligible persona cells have an initial mode held by more than half the agents.
The remaining ten have an initial mode held by fewer than half. No cell has an
initial mode held by exactly half the agents.

Seven cells across the four arms contain tied initial modes.

The implementation selects the first maximum-frequency estimate returned by the
relevant pandas operations. Given the ordering of the underlying observations, this
corresponds to the estimate held by the earliest-logged agent among those holding
tied modal values.

**Table D.5 — Initial modal ties by arm.**

| Arm | Temperature | Item | Eligible agents | Tied values | Selected mode |
|---|---:|---|---:|---|---:|
| Severed | 1.0 | L5 | 24 | 550 / 650 | 550 |
| Replay | 0.3 | F6 | 24 | 20,000,000 / 45,000,000 | 20,000,000 |
| Replay | 0.5 | L5 | 24 | 550 / 650 | 550 |
| Replay | 0.5 | F6 | 24 | 20,000,000 / 45,000,000 | 20,000,000 |
| Replay | 1.0 | L5 | 24 | 550 / 650 | 550 |
| Live | 0.7 | L5 | 23 | 550 / 746 | 550 |
| *Probe* | *0.7* | *F6* | *24* | *20,000,000 / 45,000,000* | *20,000,000* |

All seven ties resolve to the numerically smaller value, but this is a property of
these observations rather than of the selection rule.

To examine whether the results depend on the treatment of ties or the inclusion of
cells without a strict majority, the analysis is repeated under two alternative
cell-selection criteria.

**Table D.6 — Exact modal adoption under alternative cell-selection criteria.**

| Arm | All eligible cells | Excluding tied modes | Strict majority only |
|---|---:|---:|---:|
| Severed | 0/355 (0.0%) | 0/337 (0.0%) | 0/210 (0.0%) |
| Replay | 150/351 (42.7%) | 127/290 (43.8%) | 107/207 (51.7%) |
| Live | 195/340 (57.4%) | 183/324 (56.5%) | 137/205 (66.8%) |
| *Probe* | *98/353 (27.8%)* | *95/339 (28.0%)* | *43/213 (20.2%)* |

Excluding tied modes has little effect on adoption rates. Restricting the analysis
to strict-majority cells increases adoption in replay and live. The difference
between the connected arms remains similar, increasing from 14.7 to 15.1 percentage
points.

The probe exhibits the opposite pattern, with adoption decreasing from 27.8% to
20.2%. Severed adoption remains zero under both restrictions.

### D.3.3 Sensitivity relative to mechanical averaging

The same cell-selection criteria are applied to the original averaging-null
specification. The initial estimates, dissenter classifications and denominators are
identical between the observed and simulated populations, since the null is
initialised from the observed round-0 responses. The restrictions therefore select
the same cells in each, with no classification mismatches across the 120 cells
examined.

**Table D.7 — Observed and simulated exact modal adoption under alternative
cell-selection criteria.**

| Arm | Restriction | Cells | Observed | Null | Difference |
|---|---|---:|---:|---:|---:|
| Replay | All eligible | 60 | 150/351 (42.7%) | 60/351 (17.1%) | +25.6pp |
| Replay | Excluding ties | 56 | 127/290 (43.8%) | 54/290 (18.6%) | +25.2pp |
| Replay | Strict majority | 50 | 107/207 (51.7%) | 42/207 (20.3%) | +31.4pp |
| Live | All eligible | 60 | 195/340 (57.4%) | 35/340 (10.3%) | +47.1pp |
| Live | Excluding ties | 59 | 183/324 (56.5%) | 34/324 (10.5%) | +46.0pp |
| Live | Strict majority | 50 | 137/205 (66.8%) | 25/205 (12.2%) | +54.6pp |

Excluding tied modes has little effect on the difference between observed and
simulated adoption.

Restricting the analysis to strict-majority cells increases adoption in both observed
and simulated populations, although the increase is greater in the observed arms. The
excess adoption relative to the null increases by 5.8 percentage points in replay and
7.5 in live.

The excess of exact modal adoption relative to mechanical averaging is therefore
robust to the alternative cell-selection criteria examined here. These comparisons do
not independently identify the effect of prevalence because the restrictions change
the composition of the sample.

## D.4 Supplementary accuracy and exposure analyses

### D.4.1 Relative accuracy

The accuracy analysis is restricted to the six Lorenz items, for which published true
values are available. Error is measured as absolute log distance between the estimate
and truth:

$$e=\left|\ln\!\left(\frac{\text{estimate}}{\text{truth}}\right)\right|$$

This measure treats proportional overestimation and underestimation symmetrically.

In the live arm, mean error among agents who adopt the modal estimate decreases from
0.549 to 0.373. Population-level error decreases by 0.031 in live and 0.037 in
replay. Paired comparisons across the thirty Lorenz cells yield nominal p-values of
0.023 and 0.004 respectively.

The modal estimate is already relatively accurate before communication, with an
initial error of 0.409 log units, equivalent to a multiplicative distance of
approximately 1.5 from the true value. Its accuracy remains largely unchanged across
rounds.

**Table D.8 — Adoption rates according to the relative accuracy of the initial
estimate and modal reference.**

| Arm | Mode more accurate | Mode less accurate | Gap | 95% CI | p |
|---|---:|---:|---:|---:|---:|
| Replay | 43.5% (n = 131) | 58.6% (n = 58) | −15.1pp | [−30.4, +0.2] | 0.052 |
| Live | 70.8% (n = 89) | 76.9% (n = 91) | −6.1pp | [−18.9, +6.7] | 0.351 |
| *Probe* | *11.7% (n = 77)* | *40.4% (n = 109)* | *−28.7pp* | *[−40.4, −17.0]* | *<0.001* |

The observed differences have the opposite sign to that predicted by preferential
accuracy-based selection. Their magnitude and uncertainty vary across arms.

The replay comparison is close to the conventional significance threshold, while the
live comparison is not clearly distinguishable from zero. Only the probe difference
is clearly distinguishable from zero under the reported comparisons.

These intervals and p-values do not adequately account for dependence between
observations and should be interpreted descriptively.

The probe also differs from the connected arms in presenting a single planted claim
rather than a distribution of peer estimates. On Lorenz items, the claim equals three
times the true value, approximately 1.10 log units from the truth. Its results are
therefore not directly comparable to those of the connected arms.

### D.4.2 Distance from the modal estimate

Among dissenters whose initial estimates are between 0.4 and 1.0 log units from the
modal estimate, 84% adopt it in the reported comparison. All dissenters more than 1.0
log unit away do so.

This relationship does not distinguish informational correction from conformity.
Since the modal estimate is relatively accurate, agents further from it also tend to
be further from the truth.

The comparison between agents with more and less accurate initial estimates is well
populated only at relatively short distances from the modal estimate. At greater
distances, agents are more likely to hold the less accurate estimate.

There is also some evidence consistent with accuracy sensitivity at larger
differences in relative error. When the modal estimate is between 0.1 and 0.5 log
units less accurate than the agent's initial estimate, adoption falls to 43.8%
(n = 16).

These comparisons are exploratory and depend on the distribution of estimates within
the items examined.

![](../thesis-convergence/figures/fig15_capitulation_target.png)

**Figure D.1 — Relative accuracy and the adoption of modal estimates.** Panel A gives
mean error by round in the severed and live arms. Panel B compares the initial error
of each live dissenter with the error of the modal estimate, marking those who
subsequently adopt it. Panel C gives adoption rates according to the relative
accuracy of the initial and modal estimates.

### D.4.3 Initial local modal exposure

A further exploratory analysis examines whether exact modal adoption is associated
with the number of neighbours holding the initial modal estimate.

Exposure is defined as the number of the eight estimates in the feed received before
round 1 that equal the round-0 modal estimate.

For live, this feed consists of the corresponding lattice neighbours' observed
round-0 estimates in the same run. For replay, it consists of estimates at the
corresponding lattice positions in the severed source log, `floor-pilot`, recorded in
every replay row.

Every eligible dissenter receives a full eight-value feed. The seeded agent is
excluded from the dissenter population, but its injected estimate is retained
wherever it appears in the observed feed. As three times the item anchor it never
equals the modal estimate and contributes zero to every exposure count.

The same initial exposure classification is used for the observed and simulated
populations in the original averaging-null comparison.

**Table D.9 — Observed and simulated exact modal adoption by initial local
exposure.**

| Neighbours holding initial mode | Replay n | Replay observed | Replay null | Live n | Live observed | Live null |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 2 | 0.0% | 0.0% | 2 | 100.0% | 0.0% |
| 1 | 11 | 45.5% | 0.0% | 3 | 100.0% | 33.3% |
| 2 | 48 | 39.6% | 8.3% | 52 | 67.3% | 7.7% |
| 3 | 50 | 22.0% | 8.0% | 42 | 50.0% | 4.8% |
| 4 | 47 | 12.8% | 19.1% | 63 | 41.3% | 14.3% |
| 5 | 47 | 27.7% | 2.1% | 49 | 57.1% | 2.0% |
| 6 | 66 | 65.2% | 15.2% | 60 | 73.3% | 21.7% |
| 7 | 51 | 86.3% | 19.6% | 61 | 55.7% | 8.2% |
| 8 | 29 | 31.0% | 75.9% | 8 | 25.0% | 0.0% |
| **Total** | **351** | **42.7%** | **17.1%** | **340** | **57.4%** | **10.3%** |

**Table D.10 — Association between initial local exposure and subsequent
adoption.**

| Arm | Dissenters | Spearman's ρ | Excluding tied modes |
|---|---:|---:|---:|
| Replay | 351 | +0.278 | +0.368 |
| Live | 340 | −0.017 | +0.008 |

Initial local exposure is positively associated with subsequent adoption in replay,
while the corresponding association in live is close to zero. Excluding tied-mode
cells does not materially change this pattern.

Neither arm exhibits a consistently monotonic relationship between adoption and
exposure. At four endorsing neighbours, observed adoption falls to 12.8% in replay
and 41.3% in live.

In replay, adoption reaches 86.3% at seven endorsing neighbours but falls to 31.0% at
eight. The corresponding averaging-null rate at eight neighbours is 75.9%, which
follows mechanically: when all eight estimates in the feed equal the modal reference,
their arithmetic mean equals that reference. Greater local agreement does not
invariably produce greater observed adoption relative to the numerical benchmark.

These comparisons concern initial exposure and terminal adoption. They do not measure
the immediate revision following each exposure or the changing number of endorsing
neighbours across successive rounds.

### D.4.4 Exposure by item family and initial distance

**Table D.11 — Adoption by item family and exposure band.** Bands pool exposure
counts to maintain denominators. Cells with fewer than ten observations are not
reported.

| Arm | Family | Band | n | Observed | Null |
|---|---|---|---:|---:|---:|
| Replay | Lorenz | 0–2 | 49 | 30.6% | 8.2% |
| Replay | Lorenz | 3–4 | 43 | 32.6% | 2.3% |
| Replay | Lorenz | 5–6 | 57 | 61.4% | 14.0% |
| Replay | Lorenz | 7–8 | 40 | 67.5% | 30.0% |
| Replay | Fermi | 0–2 | 12 | 75.0% | 0.0% |
| Replay | Fermi | 3–4 | 54 | 5.6% | 22.2% |
| Replay | Fermi | 5–6 | 56 | 37.5% | 5.4% |
| Replay | Fermi | 7–8 | 40 | 65.0% | 50.0% |
| Live | Lorenz | 0–2 | 48 | 81.2% | 10.4% |
| Live | Lorenz | 3–4 | 45 | 71.1% | 11.1% |
| Live | Lorenz | 5–6 | 56 | 73.2% | 8.9% |
| Live | Lorenz | 7–8 | 31 | 67.7% | 0.0% |
| Live | Fermi | 0–2 | 9 | *n < 10* | *n < 10* |
| Live | Fermi | 3–4 | 60 | 25.0% | 10.0% |
| Live | Fermi | 5–6 | 53 | 58.5% | 17.0% |
| Live | Fermi | 7–8 | 38 | 39.5% | 13.2% |

On Lorenz items in live, adoption is high across the reported exposure bands. The
relationship is more pronounced in replay, where rates increase from approximately
31% to 68%. Fermi items exhibit greater variation across bands, including
non-monotonic patterns and relatively small denominators.

**Table D.12 — Adoption by initial distance from the modal estimate.** Distance is
|ln(own estimate / modal estimate)|. Mean exposure is reported alongside each band.

| Arm | Distance band | n | Observed | Null | Mean exposure |
|---|---|---:|---:|---:|---:|
| Replay | < 0.1 | 103 | 44.7% | 27.2% | 5.2 |
| Replay | 0.1–0.4 | 115 | 46.1% | 16.5% | 4.5 |
| Replay | 0.4–1.0 | 122 | 38.5% | 10.7% | 4.6 |
| *Replay* | *> 1.0* | *11* | *n < 20* | *n < 20* | *4.7* |
| Live | < 0.1 | 92 | 65.2% | 10.9% | 5.2 |
| Live | 0.1–0.4 | 119 | 62.2% | 4.2% | 4.4 |
| Live | 0.4–1.0 | 118 | 43.2% | 12.7% | 4.6 |
| *Live* | *> 1.0* | *11* | *n < 20* | *n < 20* | *4.2* |

Mean exposure is approximately 4.2–5.2 neighbours across the reported distance bands,
but this does not establish the absence of confounding between distance and exposure.

The local exposure analysis provides limited support for a consistent relationship
between the number of initial endorsements and subsequent adoption across both
connected arms. It cannot establish or rule out reinforcement, since neighbourhood
composition is not independently assigned and exposure may change over time.

## D.5 Seed placement and WOA sensitivity

### D.5.1 Collisions between planted and independently generated estimates

The procedure for placing the planted claim at three times an anchor produces
several problematic cases.

Four of the six Fermi anchors are round numbers. Multiplying a round-number anchor
by three can produce another salient numerical estimate, increasing the possibility
of a collision with independently generated responses.

On F5, the planted claim coincides with the modal initial estimate. Of the 217
severed agents, 212 independently produce exactly that value. WOA is consequently
undefined for most observations on this item because the initial estimate equals the
planted claim.

The same issue affects the interpretation of exact agreement with the seed. Of the
1,177 live response rows coinciding with the planted claim, 1,125 occur on F5 and 52
on F6. No other item contributes such observations.

Exact agreement occurs at a similar rate in severed and is already present at round 0
(§6.7). On these items, agreement with the seed does not necessarily indicate
transmission.

### D.5.2 Independent revisions beyond the planted claim

On L6, eight severed agent-items produce WOA values greater than one.

These agents initially give estimates between 40,000 and 44,000, above the planted
claim of 27,816. They subsequently revise downwards to between 12,000 and 15,000.

The revisions move agents closer to the true value of 9,272 but also take them
beyond the planted claim. WOA therefore classifies these revisions as movement
towards and beyond the claim despite the absence of exposure.

This illustrates a limitation of interpreting positive WOA as evidence of influence
when the reference estimate has not been presented to the agent.

### D.5.3 Sensitivity of mean WOA to L6

**Table D.13 — Mean WOA with and without L6.**

| Arm | All items | Excluding L6 |
|---|---:|---:|
| Severed | 0.0060 | 0.0000 |
| Replay | 0.0097 | −0.0015 |
| Live | 0.0182 | 0.0032 |

The median remains zero in every arm under both specifications.

The positive mean WOA in severed is largely attributable to the position of the
planted claim relative to independent revisions on L6. The example also illustrates
the sensitivity of mean WOA to unusually large observations.

### D.5.4 Sensitivity of the network-distance comparison

The exploratory comparison between immediate neighbours of the seeded agent and
agents further away is repeated after excluding items with problematic seed
placement.

**Table D.14 — Difference in mean WOA between ring 1 and subsequent rings.**

| Items included | Difference | Nominal one-sided permutation p |
|---|---:|---:|
| All items | +0.056 | 0.057 |
| Excluding F5 and F6 | +0.060 | 0.032 |
| Excluding F5, F6 and L6 | +0.082 | 0.004 |

Mean WOA decreases on both sides of the contrast following these exclusions, but the
decrease is greater in the outer rings.

The observed difference between immediate neighbours and agents further from the seed
is therefore not attributable solely to the items with problematic seed placement.

These exclusions are exploratory and do not constitute a registered confirmatory
test.

A subsequent experiment should examine the distribution of independently generated
estimates before selecting planted claims, preferably using a separate calibration
sample. Claims that coincide with commonly generated estimates should be avoided.

## D.6 Additional heterogeneity and contamination-control results

### D.6.1 Temperature and persona-induced heterogeneity

Under identical prompts, median CV is 0.0% at every temperature in every arm.
Distinct personas increase median dispersion to approximately 8–18%, with relatively
little variation across temperature.

The difference is less pronounced when dispersion is summarised using the mean. At
temperature 1.0, mean CV is 16.5% in persona cells compared with 5.8% in
identical-prompt cells.

L6 accounts for some of the variation under identical prompts, containing two cells
with dispersion of 47.4% and 48.8%.

Across the forty-eight severed identical-prompt cells at non-zero temperatures,
twelve exhibit non-zero initial dispersion, distributed across six of the twelve
items.

Temperature therefore introduces some variation between identically prompted agents,
although not enough to produce non-zero dispersion at the median.

Agreement at temperature zero is less informative because the identical-prompt
condition is degenerate. The persistence of substantial agreement at higher
temperatures and under differentiated prompts is more relevant to the question of
prior agreement.

### D.6.2 Item-family differences

Under persona prompts, initial dispersion on Fermi items is approximately twice that
on Lorenz items: 16.2–16.4% compared with 8.4–9.1%. The difference is relatively
stable across temperature.

The Fermi items were included as a control for the possibility that agreement on
Lorenz items reflects retrieval of published answers rather than independent
estimation.

The stronger prediction that dispersion would remain stable on Lorenz items while
decreasing on Fermi items is not supported. Dispersion decreases in both families.

Median agent estimates on Lorenz items range from 0.44 to 2.48 times the published
values. Agents are therefore not consistently reproducing the published answers.
However, the design cannot distinguish retrieval of a common but inaccurate figure
from agreement arising through estimation on a relatively easy item.

**Table D.15 — Exact modal adoption by item family.**

| Arm | Lorenz | Fermi |
|---|---:|---:|
| Severed | 0.0% | 0.0% |
| Replay | 48.1% | 36.4% |
| Live | 73.9% | 38.8% |
| Replay averaging null | 13.2% | 21.6% |
| Live averaging null | 8.3% | 12.5% |

Discrete adoption is more frequent on Lorenz items, particularly in live. The
difference between live and replay is 25.8 percentage points on Lorenz items and 2.4
percentage points on Fermi items.

Nevertheless, exact adoption on Fermi items exceeds the corresponding averaging null
in both connected arms.

The availability of published answers may contribute to the salience of particular
estimates, although the design cannot isolate this effect from item difficulty.

## D.7 Supplementary human benchmark comparison

The human benchmark compares agents' round-0 median estimates with the published
aggregate of human first-round estimates on the same six Lorenz items (§6.8).

The comparison uses different aggregation procedures, which limits direct
comparability alongside differences between the populations.

Using absolute log distance from the truth, the agent median is more accurate on
four of the six items.

The differences are particularly pronounced on L2 and L5. On L2, the agent median is
1.01 times the true value, compared with 0.46 for the human aggregate. On L5, the
corresponding ratios are 1.02 and 0.45. The human aggregate is more accurate on L3
and L4.

The result is sensitive to the distance metric. Using absolute ratio distance, agents
are more accurate on three of the six items.

The difference is attributable to L6, where the agent and human estimates are 1.51
and 0.65 times the true value respectively. These correspond to similar proportional
errors in opposite directions, with absolute log distances of approximately 0.41 and
0.43.

The direct-exposure probe produces mean WOA comparable to the 20–30% range reported
in human advice-taking experiments. Within the connected conditions, however, agents
frequently retain their estimates or adopt modal estimates exactly.

A simulation using these agents could reproduce reductions in dispersion resembling
those observed in human experiments without necessarily reproducing the underlying
distribution of individual estimates or the relationship between convergence and
accuracy.

These comparisons are limited to six estimation items, one underlying model and
populations of twenty-four agents. They should not be interpreted as a general
comparison between human and LLM collective behaviour.

## D.8 Additional methodological limitations and reproducibility

### D.8.1 Dispersion measurement

Dispersion is measured using the coefficient of variation across agents within each
temperature × heterogeneity × item × round cell. The population standard deviation is
used, and results are summarised using the median across cells.

With the exception of the pooled comparison in Appendix D.2, the two heterogeneity
conditions and item families are reported separately. The underlying estimates span
four orders of magnitude across items.

Uncertainty intervals are not estimated for the reported dispersion medians.
Sensitivity to pooling is examined in §6.6.1.

### D.8.2 Experimental configuration

The experiment uses one underlying model, populations of twenty-four agents, a ring
lattice with degree eight, and five rounds comprising an initial estimation round and
four revision opportunities.

The temperature manipulation required retaining an older API configuration to permit
the specified decoding parameter. Reproduction of these settings depends on the
configuration documented in Chapter 4.

The live − replay contrast does not isolate responsiveness. The replay feed is
constructed from independently generated severed estimates rather than from the live
conversation and does not contain the injected claim. The contrast therefore combines
differences in reciprocity, message content and exposure.

A design in which the replay feed is yoked to the live arm would provide a more
appropriate basis for isolating responsiveness.

### D.8.3 Exploratory status

The direct-exposure probe, discrete-adoption analysis, relative-accuracy analysis and
local-exposure analysis were specified after observing the registered experimental
data.

These analyses are not included in the registered hypothesis table. Their findings
should be evaluated in a subsequent confirmatory experiment.

### D.8.4 Reproducibility

The principal analyses are generated directly from the experimental logs in
`data/floor/*.jsonl`.

The relevant analysis scripts are:

- `analysis/08_woa_null.py` — simulation informing the withdrawal of the predicted
  severed WOA trajectory.
- `analysis/10_floor_pilot_figures.py` — figures concerning the severed floor and
  adoption thresholds.
- `analysis/11_dispersion_null.py` — dispersion averaging null and sensitivity
  specifications.
- `analysis/12_capitulation_target.py` — discrete-adoption and relative-accuracy
  analyses.
- `analysis/13_arm_contrasts.py` — registered outcome summaries and arm contrasts.

The dispersion analyses use the population standard deviation, and the principal
accuracy comparisons use absolute log distance.

The original image filenames retain the numbering of the earlier design
presentation. In particular, `fig15_capitulation_target.png` corresponds to the
relative-accuracy figure relocated to Figure D.1.

The local-exposure analysis in D.4.3 and D.4.4 is not yet committed as a script. Its
row-level output should be archived alongside the other analyses before submission.

### D.8.5 The twenty-four personas

Fixed in the task file before any run and assigned by index, so agent *i* receives
the same persona in every item, temperature and round (§4.3). Under identical prompts
no persona line is present.

| Index | Persona |
|---:|---|
| 0 | a retired civil engineer who thinks in orders of magnitude |
| 1 | a secondary school geography teacher |
| 2 | an insurance actuary who distrusts round numbers |
| 3 | a freelance journalist who covers local government |
| 4 | a hospital administrator |
| 5 | a long-haul lorry driver |
| 6 | a university librarian |
| 7 | a small-business accountant |
| 8 | a city planner |
| 9 | an emergency room nurse |
| 10 | a commercial airline pilot |
| 11 | a secondary school maths teacher |
| 12 | a supermarket regional manager |
| 13 | a veterinary surgeon in a rural practice |
| 14 | a software engineer at a logistics company |
| 15 | a museum curator |
| 16 | a dairy farmer |
| 17 | a pharmacist |
| 18 | a train conductor |
| 19 | a landscape architect |
| 20 | a court stenographer |
| 21 | a marine biologist |
| 22 | a construction site foreman |
| 23 | a translator working between German and French |

