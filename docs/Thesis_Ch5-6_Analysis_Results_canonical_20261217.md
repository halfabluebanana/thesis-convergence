# Analysis and Results

*Draft, 15 December 2026, reordered 17 December to the GR5999 sequence (Analysis, Results, Discussion). Supersedes the 12 December draft, which reported the
severed arm alone and stated that no contrast was available. All three
registered arms have since run, with an exploratory fourth condition. Every
number below is measured, from `data/floor/*.jsonl`. Sections map to the GR5999
structure: Analysis ≈ 12 pages, Results ≈ 3 — targets, not measurements; the 17
December Pages layout puts them at about 15 and 6. Prose pass 18 December:
banned verbs replaced, memo-voice sentences cut, cross-references corrected
(§7.3, §4.3, §5.3), the §5.4 agent-item interval matched to Table 6, the
"three to four times wider" claim corrected against the printed tables, and the
figure-numbering note rewritten to match the 17 December renumbering. 19
December, overloaded-word pass: "null" now means the averaging simulation only
and a measured zero is called zero; "grid" means the temperature × heterogeneity
design and the coding thresholds are the threshold surface throughout (H1's
registered "binary grid" wording is left alone where it quotes the hypothesis);
"bounds three differences" became "covers"; and "the claim" means the planted
number, with the argument sense written as "finding". Also 19 December: §5.2 rewritten —
it previously said the correlated-effects term "is zero on this outcome" and that
all convergence is therefore attributable to communication, which contradicts the
monoculture claim Chapters 1 and 3 lead on; the floor is now presented as the
expected result whose value is ruling out unaided drift. §5.1 now distinguishes
the 6 December averaging null, which ran on simulation, from the 15 December one
rebuilt on measured data.*

---

# 5. Analysis

*Draft, 15 December 2026; rewritten 20 December. Detail moved to Appendix D.
Table numbering: the relative-accuracy table is Table 3, not Table 4 — Table 4 is
"The runs" in §6.1.*

---

**Chapter 5 interprets; Chapter 6 presents.** The course guidance separates the
two and puts Analysis first: Results is "to objectively report what was found in
the study, without interpretation", with the tables and figures, while Analysis
"breaks down the statistical results and determines how the methods produced
those results". A reader who wants the numbers before the reading of them can take
Chapter 6 first; nothing in it depends on Chapter 5.

## 5.1 Overview of the analysis

This chapter examines two outcomes measured on the same agents. Weight of Advice
(WOA), the registered primary outcome, has a median of 0.00 in all three arms.
Dispersion, the registered secondary outcome, decreases substantially in the
connected arms.

Dispersion was originally the primary outcome but was superseded on 6 December,
after a simulation showed that mechanical averaging could reproduce 62–95% of the
reduction in dispersion. This change was documented before data collection
(Appendix B, entries 1 and 6).

The analysis revisits the averaging null using observed estimates (§5.5), examines
the individual revisions underlying convergence (§5.6), and considers whether modal
adoption is associated with accuracy or prevalence (§5.7). Although dispersion is a
registered outcome, its comparison against the observed-data averaging null is
exploratory, as are the subsequent analyses of discrete adoption, accuracy and
prevalence.

## 5.2 The severed floor

Median WOA is zero in every severed cell. Fewer than 2% of agent-items revise at
any point, providing little evidence of systematic movement towards an unseen
claim.

The absence of movement towards the planted claim should be distinguished from
agreement between agents. Under identical prompts, median initial dispersion is zero
at each of the four non-zero temperatures, for which all 24 agents were
instantiated. Assigning distinct personas introduces heterogeneity, although
approximately three quarters of agents in a cell already give the same numerical
estimate before communication.

Substantial agreement therefore precedes communication, while independent revision
remains rare.

## 5.3 Revision in the absence of peer exposure

Severed agents retain their initial estimates throughout the experiment in 98.5%
of agent-items. No temperature or heterogeneity condition exhibits a revision rate
above 3%.

The low frequency of independent revision motivates the omission of decoding noise
from the principal averaging null. Removing this source of variation favours
convergence under the null, providing a more demanding benchmark against which to
assess observed convergence. This constitutes a documented deviation from the
pre-registration. The implications for the registered hazard specification and the withdrawn prediction
concerning the severed WOA trajectory are detailed in Appendix D.1.

### 5.3a Revision following direct exposure to the planted claim

> *Exploratory. Specified on 15 December 2026 (Appendix B, entry 4).*

To distinguish independent stability from a general reluctance to revise, a
separate probe presents agents with the planted claim as another participant's
estimate, without introducing a network.

Following a single exposure, 51.7% of agent-items revise their initial estimates.
Of those with a defined Weight of Advice, seven move away from the claim rather
than towards it. Mean WOA is 0.27 and median WOA is 0.14. The mean falls within the
20–30% range reported in human advice-taking experiments (§3.2), although the
experimental settings differ.

The result suggests that the stability observed in the severed arm should not be
interpreted as a general reluctance to revise. It does not establish how agents
respond to competing estimates or successive exchanges.

## 5.4 The hypotheses

H1 predicted severed adoption rates of 10–45%, whereas observed rates range from
0.29% to 0.50% across the registered WOA thresholds. The prediction is not
supported.

H2 cannot be evaluated because both median-based contrasts are zero, leaving the
registered ratio undefined.

H3 could not be tested as registered because the pilot contains one rather than ten
independent runs per arm. Although the approximate interval across nine paired
experimental cells falls within the registered equivalence bounds, these cells do
not constitute independent run-level replications. Equivalence at the intended unit
of inference is therefore not established (§6.3.1).

Differences between the connected arms are instead examined descriptively through
dispersion and individual revision.

## 5.5 Convergence relative to the averaging null

To assess how much of the observed reduction in dispersion can be reproduced
through mechanical averaging, I construct a null using the agents' round-0
estimates and the experimental network structure.

In the live null, each agent receives the simulated estimates of its eight lattice
neighbours. In replay, the feed is reconstructed from the severed log and remains
independent of simulated revisions. The principal specification assumes total
deference (w = 1), with agents replacing their estimates with the arithmetic mean
of the available feed.

The principal dispersion comparison excludes the injected agent from the feed.
Retaining the planted claim increases simulated live dispersion from 10.7% to
11.6% in round 1, introducing an apparent advantage for the observed arm. The
seed-free specification instead favours the null by removing an outlying estimate
that observed live agents encounter. This holds for the dispersion comparison
reported here; removing the seed does not necessarily favour the null on every
outcome.

**Table 1a — Observed convergence and the seed-free averaging null.**

| Arm | Family | Observed CV | Null CV | Share reproduced (pp) |
|---|---|---:|---:|---:|
| Replay | Lorenz | 8.7% → 0.9% | 8.7% → 2.3% | 82% |
| Replay | Fermi | 16.2% → 4.9% | 16.2% → 4.0% | 107% |
| Live | Lorenz | 8.4% → 0.1% | 8.4% → 0.7% | 92% |
| Live | Fermi | 16.3% → 3.6% | 16.3% → 1.9% | 114% |

On Fermi items, the null produces greater convergence than the observed arms. On
Lorenz items, observed final median dispersion is lower, although the advantage is
not consistent across cells: observed dispersion falls below the null in 11 of 30
live cells and 15 of 30 replay cells. L6 accounts for a substantial proportion of
these differences (Appendix D.2).

The result depends on the weight assigned to the feed. Among the specifications
examined, only total deference produces convergence comparable in magnitude to that
observed. Lower weights yield final dispersion of 2.5–10.8%.

The analysis supports the decision to treat dispersion as a secondary outcome.
Mechanical averaging can reproduce much of the observed reduction in dispersion
under the total-deference specification. This establishes that convergence of a
comparable magnitude can arise through a simple numerical process, but does not
establish that the observed agents revise through that process. Dispersion alone is
insufficient to distinguish the individual revisions underlying convergence.

## 5.6 Discrete adoption

> *Exploratory. Specified on 15 December, following the dispersion-null comparison
> (Appendix B, entry 7).*

In the distinct-persona cells, approximately 75% of agents hold the modal estimate
at round 0, despite an initial CV of approximately 11%. Much of the initial
dispersion is therefore attributable to a minority whose estimates differ from the
modal value.

I follow these initial dissenters across rounds to examine how frequently they
arrive at exactly the terminal modal estimate of their population. A dissenter is
defined against the round-0 mode, while adoption is defined against the mode at the
final round (§4.4). I use the term *discrete adoption* to describe this behaviour
without attributing a motive to the revision. This differs from the registered
binary adoption measure, which concerns movement towards the planted claim.

The observed revisions are compared with those produced by the original
averaging-null specification, which retains the seed in the live feed. The
comparison is unaffected by that choice: rebuilding the null with the seed removed
from the live feed leaves both null adoption rates unchanged, at 10.3% in live and
17.1% in replay.

**Table 2 — Exact modal adoption among initial dissenters.**

| Arm | Observed | Averaging null | Difference |
|---|---:|---:|---:|
| Severed | 0/355 (0.0%) | — | — |
| Replay | 150/351 (42.7%) | 60/351 (17.1%) | +25.6pp |
| Live | 195/340 (57.4%) | 35/340 (10.3%) | +47.1pp |
| *Probe* | *98/353 (27.8%)* | — | — |
| Replay, strict majority | 107/207 (51.7%) | 42/207 (20.3%) | +31.4pp |
| Live, strict majority | 137/205 (66.8%) | 25/205 (12.2%) | +54.6pp |

Among initial dissenters, exact modal adoption occurs in 57.4% of cases in live
and 42.7% in replay, compared with 10.3% and 17.1% respectively under mechanical
averaging. The observed rates are approximately five and a half times the null rate
in live and two and a half times in replay. No initial dissenter adopts the terminal
modal estimate in the severed arm.

Adoption under the null is measured against the null's own simulated terminal mode,
recomputed from the simulated estimates in each cell. The comparison therefore asks
whether mechanical averaging produces convergence on an exact common value of its
own, not whether it reproduces the particular value the observed agents reached.

Across the population, the proportion holding the modal value increases from
approximately 75% to 95.7% in live and 93.8–95.8% in replay, while remaining stable
in severed.

The pattern persists when cells with tied initial modes are excluded. Restricting
the analysis to cells with a strict initial majority increases the observed–null
differences in both connected arms (Appendix D.3).

**The reference estimate is the terminal mode, not the initial one.** The initial
and terminal modes coincide in every severed cell but differ in 25 of 60 live
cells. In 13 of those cells, the terminal mode was held by no agent at round 0.
Roughly a fifth of the live adoptions counted above therefore land on a value that
was not present initially (Appendix D.3). Discrete adoption describes convergence
on a common terminal value rather than, necessarily, on a pre-existing estimate.

![](../thesis-convergence/figures/fig16_mode_distinction.png)

**Figure 5 — Dissenters and adoption are defined against different estimates.**
An agent counts as a dissenter where its round-0 estimate differs from the
round-0 mode, while adoption is counted against the mode at the final round.
Where the two differ, a dissenter can be recorded as adopting a value that no
agent held when the experiment began. The agent positions shown are illustrative;
the cell counts stated beneath the figure are measured.

Exact adoption of a previously held estimate resembles the adopt strategy
documented by Soll and Larrick (2009). The broader finding here is that convergence
on exact common values occurs substantially more frequently than under an averaging
benchmark constructed from the experimental network and initial estimates.

This helps reconcile the two principal outcomes. When most agents retain their
estimates, median WOA can remain zero while revisions among a minority
substantially reduce dispersion. The averaging null provides a reasonable account
of much of the aggregate convergence, but an incomplete account of the individual
behaviour producing it.

## 5.7 Accuracy and the adoption of modal estimates

> *Exploratory (Appendix B, entry 8).*

Agents may interpret agreement as evidence that an estimate is correct, or exposure
to an estimate may act as a retrieval cue. Alternatively, its prevalence may
contribute to adoption independently of accuracy.

### Accuracy

The six Lorenz items have published true values, allowing error to be measured as
absolute log distance, |ln(estimate / truth)|.

Mean error among live adopters decreases from 0.549 to 0.373. Population-level
error also decreases in live and replay, by 0.031 and 0.037 respectively. Modal
estimates are already relatively accurate before communication, with an initial
error of 0.409 log units.

To examine the relationship between adoption and accuracy, I compare adoption
rates according to whether the terminal modal estimate is closer to the truth than
the dissenter's initial estimate. The reference is the terminal mode, consistent
with the adoption measure in §5.6. Because this value is determined after
communication, the comparison is retrospective: it describes whether adoption is
more frequent when the eventual modal estimate is more accurate, but cannot
establish whether accuracy motivates the revision.

**Table 3 — Adoption according to relative accuracy.**

| Arm | Mode more accurate | Mode less accurate | Gap |
|---|---:|---:|---:|
| Replay | 43.5% (n = 131) | 58.6% (n = 58) | −15.1pp |
| Live | 70.8% (n = 89) | 76.9% (n = 91) | −6.1pp |
| *Probe* | *11.7% (n = 77)* | *40.4% (n = 109)* | *−28.7pp* |

Adoption is less frequent when the reference estimate is closer to the truth in
all three comparisons, although neither connected-arm difference is clearly
distinguishable from zero under the reported comparisons. The probe differs in
presenting a single planted claim rather than a distribution of peer estimates.

These results provide little evidence of preferential accuracy-based selection,
rather than evidence that accuracy is irrelevant. Detailed comparisons, including Figure D.1, are reported in Appendix D.4.

### Prevalence and reinforcement

Restricting the analysis to strict-majority cells increases the excess adoption
relative to the averaging null by 5.8 percentage points in replay and 7.5 in live.
This raises the possibility that prevalence contributes to adoption.

Drawing on the literature on social reinforcement (Centola and Macy, 2007), a
further exploratory analysis examines whether terminal modal adoption is associated
with the number of neighbours holding the initial modal estimate. Exposure is
measured using the eight estimates actually received before the first revision.
Since the initial and terminal modes need not coincide, this analysis concerns
exposure to initially prevalent estimates rather than necessarily to the estimate
eventually adopted.

Initial local exposure is positively associated with subsequent adoption in replay
(Spearman's ρ = 0.278, n = 351), but not in live (ρ = −0.017, n = 340). Neither arm
exhibits a consistently monotonic relationship across exposure counts. Excluding
tied modes does not materially change this pattern.

The higher adoption rates in strict-majority cells cannot therefore be
straightforwardly attributed to initial local reinforcement. Neighbourhood
composition is not independently assigned, and exposure may change across
subsequent rounds. Full results are reported in Appendix D.4.3 and D.4.4.

Taken together, these analyses leave the mechanism of discrete adoption
unresolved. The accuracy gains observed in the connected arms do not establish
preferential selection of more accurate estimates, and the association between
initial local exposure and subsequent adoption is inconsistent across arms. The
findings document convergence without identifying the process through which
particular estimates become focal.

## 5.8 Temperature and persona-induced heterogeneity

Under identical prompts, median initial CV in the severed arm is zero at each of
the four non-zero temperatures. The temperature-zero identical-prompt condition
contains a single agent, so its CV is mechanically zero and does not provide
evidence of agreement between agents (§4.3). Distinct personas
increase median dispersion to approximately 8–18%. Temperature nevertheless
introduces some variation: twelve of the forty-eight non-zero-temperature severed
identical-prompt cells exhibit non-zero initial dispersion, and the share rises
with temperature — every one of the twelve cells at 0.3 is unanimous, against
nine at 0.5, eight at 0.7 and seven at 1.0. Within the conditions examined,
assigning distinct personas produces greater initial numerical heterogeneity than
increasing sampling temperature alone.

## 5.9 Implications for model monoculture

Substantial agreement before communication persists even at higher temperatures and
under differentiated prompts. These findings are consistent with concerns about
algorithmic monoculture (Kleinberg and Raghavan, 2021), although the design does
not isolate the contribution of shared model parameters. Apparent collective
agreement must therefore be interpreted relative to the initial distribution of
estimates.

## 5.10 The contamination-control comparison

Initial persona-cell dispersion is approximately twice as high on Fermi items as on
Lorenz items. However, the stronger prediction that dispersion would remain stable
on Lorenz items while decreasing on Fermi items is not supported.

Discrete adoption is more frequent on Lorenz items, particularly in live (73.9%,
compared with 38.8% on Fermi items). Nevertheless, adoption on Fermi items also
exceeds the averaging null in both connected arms.

The availability of published answers may contribute to the salience of particular
estimates, but the design cannot distinguish this from differences in item
difficulty. Discrete adoption is therefore not confined to items with published
answers.

## 5.11 Comparison with human estimates

Agent estimates are closer to the truth on four of the six Lorenz items using
absolute log distance, and on three using absolute ratio distance (§6.8). The
comparison is limited by differences in aggregation and population.

Although mean WOA in the probe resembles that reported in human advice-taking
experiments, the substantial initial agreement and frequent exact adoption observed
here suggest that similar aggregate outcomes need not reflect similar individual
behaviour.

## 5.12 Implications for the experimental design

The pilot demonstrates the importance of calibrating planted claims against
independently generated estimates. On F5, the seed coincides with the initial modal
estimate, making WOA undefined for most severed observations. On L6, eight
independent revisions move towards the truth but beyond the planted claim,
producing WOA values greater than one despite the absence of exposure.

Excluding L6 reduces mean WOA substantially across the registered arms, while the
medians remain zero. These cases illustrate how seed placement affects the
interpretation of movement towards a claim (Appendix D.5).

A confirmatory experiment should select planted claims using a separate calibration
sample and avoid values that agents frequently generate without exposure. This
revision is incorporated into the proposed confirmatory design in §7.3.

## 5.13 Limitations

The study examines one model, twelve estimation items, a fixed network and one run
per arm. Between-run variance cannot be estimated. The live − replay contrast
combines differences in reciprocity, message content and exposure to the planted
claim, while the contamination control cannot separate recall from item difficulty.

The direct-exposure probe, the comparison against the observed-data averaging null,
and the analyses of discrete adoption, accuracy and local exposure were developed
after observing the registered experimental data. Their findings remain exploratory.
The implications of these limitations are considered in Chapter 7.

# 6. Results

## 6.1 The four runs

The pre-registered experimental grid consists of five temperatures (0, 0.3, 0.5,
0.7, 1.0) and two prompt conditions: identical prompts and 24 distinct personas.
Agents answered twelve scored items across two item families over five rounds.
Three experimental arms were run on this grid, alongside the two-round
exploratory probe described in §5.3a.

**Table 4 — The runs.**

| Run | Arm | Rows | Batch cost | Date |
|---|---|---:|---:|---|
| `floor-pilot` | severed | 13,020 | $11.91 | 12 Dec |
| `probe` | *exploratory* | 5,208 | $4.84 | 15 Dec |
| `replay` | replay | 13,020 | $12.58 | 15 Dec |
| `live` | live | 14,400 | $13.75 | 15 Dec |

Across the four runs, 45,648 rows were logged, including 120 seed injections that
did not require a model call. Of the 45,528 model calls, none resulted in errors
or unparsed responses. The total billed cost was $43.08 at batch rates, compared
with approximately $81 at standard rates. All rows record `claude-opus-4-5` as
the model and `anthropic` as the provider, with the exception of the 120 injected
rows, which incurred no cost. The replay run was resumed once following a socket
reset. The resumption is documented in the run log, and previously written rows
were skipped.

In the severed, probe and replay arms, the temperature-zero identical-prompt
condition was represented by a single agent rather than 24, giving 217
agent-slots per arm rather than 240. In the severed and replay arms that agent
retained its initial estimates for all twelve questions across all five rounds.
This establishes within-agent stability under the observed conditions. It does
not establish reproducibility across independently instantiated agents, since
only one agent was run there (§4.3).

The replay observation carries less than this comparison suggests. Because the
replay feed is drawn from the corresponding cell of the source run, which also
contains a single agent, that agent received no peer estimates at any round. The
replay manipulation is absent from the cell rather than present and without
effect, and the agent's stability is therefore uninformative about replay. The
probe's planted claim was delivered there as in every other cell.

In the live arm all 24 agents were instantiated, because differences in
neighbour estimates, including the planted claim, can generate heterogeneous
revision inputs despite identical initial prompts. The temperature-zero
identical-prompt cell is therefore not directly comparable across arms. In
particular, zero dispersion in a single-agent cell is a consequence of its
construction rather than evidence of population-level agreement.

With the exception of Table 11, the tables below exclude this degenerate cell,
reducing the number of agent-items in the severed and replay arms from 2,604 to
2,592. The seeded agent in the live arm is also excluded from the Weight of
Advice analysis, leaving 2,484 agent-items. Table 11 counts individual response
rows rather than agent-items. It excludes the seeded agent but retains the
degenerate cell, giving a denominator of 13,800 for the live arm against 14,400
in Table 4. Retaining that cell also leaves 60 rows inside the replay
denominator in which no peer estimate was shown.

## 6.2 Primary outcome: Weight of Advice

**Table 5 — Weight of Advice by arm.** The degenerate cell and the live arm's
seeded agent are excluded. An agent-item is classified as having moved if its
final answer differs from its initial answer. The measure includes all
agent-items with at least two rounds, including those for which Weight of Advice
is undefined because the planted claim coincides with the initial estimate.
*Moved* is a share of all agent-items; *Exactly zero* and *Negative* refer only to
the agent-items whose Weight of Advice is defined, so the first two shares do not
sum to one.

| Arm | Agent-items | WOA defined | Median | Mean | Moved | Exactly zero | Negative |
|---|---:|---:|---:|---:|---:|---:|---:|
| severed | 2,592 | 2,381 | **0.0000** | 0.0060 | 1.2% | 98.7% | 11 |
| replay | 2,592 | 2,381 | **0.0000** | 0.0097 | 19.6% | 78.7% | 162 |
| live | 2,484 | 2,282 | **0.0000** | 0.0182 | 30.8% | 66.5% | 138 |
| *probe* | *2,592* | *2,381* | *0.1429* | *0.2743* | *51.7%* | *43.8%* | *7* |

Median Weight of Advice is 0.00 in all three registered arms. This holds across
every retained temperature × heterogeneity × item family combination and at every
round, the degenerate cell having been excluded as described in §6.1.

The frequency of revision differs considerably between arms. Agent-items whose
final answer differs from their initial answer rise from 1.2% in severed to 19.6%
in replay and 30.8% in live, and the share sitting at exactly zero falls from
98.7% to 78.7% and 66.5%. The registered median does not capture any of this.
More than half of the observations in each arm sit at zero, so the median sits
there too.

Mean Weight of Advice also rises across the three arms, from 0.0060 to 0.0097 and
0.0182. In the severed arm, eight agent-items, all on L6, have a value greater
than 1 and account for 99% of the mean. §5.12 discusses the influence of these
observations.

## 6.3 The registered contrasts

**Table 6 — The three registered contrasts.** Bootstrap intervals at the 90%
level, based on 10,000 resamples of agent-items. That level corresponds to two
one-sided tests at α = .05.

| Contrast | Median | 90% CI | Mean | 90% CI |
|---|---:|---|---:|---|
| **H2**: replay − severed | +0.0000 | [+0.0000, +0.0000] | +0.0037 | [−0.0290, +0.0332] |
| live − severed | +0.0000 | [+0.0000, +0.0000] | +0.0122 | [−0.0191, +0.0394] |
| **H3**: live − replay | +0.0000 | [+0.0000, +0.0000] | +0.0085 | [−0.0336, +0.0517] |

All three registered contrasts yield a median difference of 0.00, with degenerate
confidence intervals. Given the concentration of observations at zero, between 66
and 99% across arms, the median remains zero in every bootstrap resample.

H2 cannot be evaluated as specified in the pre-registration. The hypothesis
concerns the proportion of the live − severed difference accounted for by
replay − severed. Both median differences are zero, so the proportion is
undefined. Using the means instead gives 30%, but the confidence intervals for
both differences include zero, so that figure cannot be interpreted with any
precision.

### 6.3.1 The contrasts at the registered unit of inference

The bootstrap intervals in Table 6 resample agent-items rather than independent
runs. As specified in §3.7.2 of the power appendix (Appendix A), the intended
unit of inference for the arm contrasts was the run. The distinction matters most
in the live arm, where dependence between agents is itself part of the
phenomenon under investigation. The agent-item bootstrap is appropriate for
estimating the agent-level floor, but is anticonservative for H2 and H3.

Ten runs per arm were registered and one was conducted (Appendix B, deviation 9).
As an approximation, the contrasts are recalculated on the nine non-degenerate
temperature × heterogeneity cells common to all three arms. Each cell contains 24
agents and is paired with its counterpart in the other arms. These cells are not
independent replications of one condition, since they differ in temperature and
prompt condition.

**Table 6a — Arm contrasts on cell means, nine paired cells.**

| Contrast | Mean | Between-cell SD | 90% CI | Within ±0.10 | Cells positive |
|---|---:|---:|---|---|---:|
| **H2**: replay − severed | +0.0036 | 0.0730 | [−0.0416, +0.0489] | yes | 4/9 |
| live − severed | +0.0121 | 0.1202 | [−0.0624, +0.0866] | yes | 7/9 |
| **H3**: live − replay | +0.0085 | 0.1099 | [−0.0596, +0.0766] | yes | 7/9 |

Median Weight of Advice remains 0.00 in each of the nine cells across all three
arms. There is therefore no between-cell variation in the medians, and the
analysis here is restricted to cell means.

All three intervals fall within ±0.10. Because the nine cells differ in
experimental condition, these intervals indicate the consistency of each contrast
across conditions rather than sampling uncertainty within a given condition
(§4.5). §5.4 discusses what this approximation can and cannot support for H3.

## 6.4 Robustness: the threshold surface

**Table 7 — Percentage of agent-items classified as adopters by arm, at each of
the six pre-registered coding thresholds.** Adoption here means movement towards
the planted claim by at least the specified proportion of the distance between
the initial estimate and the claim. This differs from adoption of the majority
value, reported in §5.6.

| Arm | @0.05 | @0.10 | @0.20 | @0.30 | @0.50 | @0.70 |
|---|---:|---:|---:|---:|---:|---:|
| severed | 0.50 | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 |
| replay | 11.09 | 6.76 | 4.28 | 4.12 | 3.91 | 3.11 |
| live | 19.19 | 9.25 | 6.05 | 5.61 | 4.43 | 3.16 |
| *probe* | *54.93* | *54.26* | *48.55* | *35.91* | *19.82* | *13.10* |

Differences between arms are more apparent across the six coding thresholds than
on the median. At the lowest threshold the adoption rate in the live arm is 38
times that of the severed arm. The difference narrows as the threshold rises, and
at 0.70 all three registered arms are within three percentage points of one
another.

![](../thesis-convergence/figures/fig13_h1_adoption.png)

**Figure 6 — Observed adoption rates in the severed arm against the range
predicted by H1.** Adoption rates fall below the predicted 10–45% at all six
pre-registered thresholds. A broken axis accommodates the difference of
approximately two orders of magnitude between observed and predicted rates.

## 6.5 Revision

**Table 8 — Severed agent-items whose estimates changed at least once across five
rounds.**

| Temperature | Identical prompts | 24 personas |
|---|---|---|
| 0.0 | **0 / 12 (0.0%)** | 5 / 288 (1.7%) |
| 0.3 | 0 / 288 (0.0%) | 6 / 288 (2.1%) |
| 0.5 | 0 / 288 (0.0%) | 6 / 288 (2.1%) |
| 0.7 | 2 / 288 (0.7%) | 8 / 288 (2.8%) |
| 1.0 | 7 / 288 (2.4%) | 6 / 288 (2.1%) |

In the severed arm, 40 agent-items (1.5%) changed their estimate at least once
over the five rounds. Ten of those later returned to their initial estimate,
which accounts for the difference between the revision rate reported here and the
movement rate of 1.2%, or 30 agent-items, reported in Table 5. The first measures
any change over the course of the experiment; the second compares only the
initial and final estimates.

On the second definition, movement occurs in 19.6% of agent-items exposed to
recorded peer responses, 30.8% of those exposed to live peers, and 51.7% of those
presented directly with a single numerical claim. These arms use the same model
and experimental grid, although the agents are instantiated separately.

## 6.6 Dispersion across agents

Dispersion is measured as the coefficient of variation across agents within each
temperature × heterogeneity × item × round cell, using the population standard
deviation. The values reported are medians across cells.

The median is 0.0% in the identical-prompt condition in every arm and at every
round, excluding the temperature-zero identical-prompt cell, whose single agent
makes its CV mechanically zero rather than evidence of agreement (§4.3). The
analysis below therefore concerns the persona
condition. The two are reported
separately because their distributions barely overlap: identical prompts
concentrate at zero, personas vary between about 8 and 18%. A pooled median would
fall between the two and describe neither. The item families are separated for
the same reason, which §6.6.1 illustrates.

**Table 9 — Median CV across agents in the persona condition, by round.**

| Arm | Family | r0 | r1 | r2 | r3 | r4 |
|---|---|---:|---:|---:|---:|---:|
| severed | Lorenz | 8.8% | 8.8% | 8.8% | 6.5% | 6.5% |
| | Fermi | 16.2% | 16.3% | 16.3% | 16.3% | 16.3% |
| replay | Lorenz | 8.7% | 2.4% | **0.9%** | 0.9% | 0.9% |
| | Fermi | 16.2% | 4.9% | 4.9% | 4.9% | 4.9% |
| live | Lorenz | 8.4% | **0.9%** | 0.9% | 0.5% | **0.1%** |
| | Fermi | 16.3% | 7.0% | 5.5% | 4.4% | 3.6% |
| *probe* | *Lorenz* | *9.1%* | *7.0%* | — | — | — |
| | *Fermi* | *16.4%* | *11.9%* | — | — | — |

Dispersion in the severed arm is close to stable on Fermi items and falls
modestly on Lorenz items, from 8.8% to 6.5%. Both networked arms converge
substantially further, on both families. On Lorenz items the median in the live
arm reaches 0.1% by round 4, at which point the estimates of the 23 subject
agents are nearly identical. Fermi items fall by roughly two thirds, and
appreciable variation remains in the final round.

![](../thesis-convergence/figures/fig14_dispersion_null.png)

**Figure 7 — Observed convergence and the averaging null.** Panels A and B show
dispersion across rounds for the four arms, separately by item family. Panel C
compares the two networked arms with the seed-free averaging null described in
§5.5. Panel D presents the analysis of revisions among dissenting agents
discussed in §5.6.

### 6.6.1 The effect of pooling item families

Pooled across both families, median dispersion in the probe appears nearly
unchanged between rounds 0 and 1, rising slightly from 11.6% to 11.7%. Examined
separately, dispersion falls in both: from 9.1% to 7.0% on Lorenz items and from
16.4% to 11.9% on Fermi items. The pooled median sits inside a concentration of
observations around 11.5% that stays stable between rounds while the rest of the
distribution moves.

An earlier interpretation of the pooled result held that exposure to a common
signal produced no convergence without mutual exposure. That interpretation was
withdrawn (Appendix B, B.3). The disaggregated results show that convergence does
occur in the probe, though to a lesser extent than in either networked arm at the
same round: on Lorenz items 7.0% against 0.9%, and on Fermi items 11.9% against
4.9–7.0%.

## 6.7 How far the planted claim travelled

The live arm is the only one in which the planted claim can propagate through the
network. It is injected into agent 6 at round 0. From round 1 that agent
generates its own responses, and it abandons the planted value in 87.5% of cells.

**Table 10 — Live arm by ring distance from the seeded agent.** Agents in ring 1
are directly exposed to the seeded agent's response; agents in ring 2 and beyond
can receive the claim only indirectly.

| Ring | Agents | Agent-items | Mean WOA | Median | Moved |
|---|---:|---:|---:|---:|---:|
| 1 | 8 | 797 | **+0.0544** | 0.0000 | 31.0% |
| 2 | 8 | 792 | +0.0025 | 0.0000 | 33.0% |
| 3 | 7 | 693 | −0.0054 | 0.0000 | 27.9% |

The difference in mean Weight of Advice between ring 1 and the rings beyond it is
+0.0556. A one-sided permutation test on 10,000 permutations gives p = 0.057.
Marginal, and reported as marginal.

The difference grows when the items whose planted claim coincides with commonly
generated estimates are excluded. Excluding F5 and F6 gives +0.066 (p = 0.032);
excluding L6 as well gives +0.090 (p = 0.004). §5.12 discusses these exclusions
and what they imply.

**Table 11 — Answers coinciding exactly with the planted value.**

| Arm | All rows | Rate | At round 0, before anyone read anything |
|---|---:|---:|---:|
| severed | 1,060 / 13,020 | 8.1% | 8.1% |
| replay | 1,084 / 13,020 | 8.3% | 8.1% |
| live | 1,177 / 13,800 | 8.5% | 8.2% |
| *probe* | *732 / 5,208* | *14.1%* | *8.1%* |

No registered arm shows a higher rate of exact agreement with the planted claim
than the severed arm, in which agents are never exposed to it, and the rate is
already present at round 0. On F5 and F6 the planted claim, set at three times
the anchor, coincides with an estimate agents frequently produce independently
(§5.12). Those two items account for all 1,177 such rows in the live arm; no
other item contributes any. Only the exploratory probe raises the rate, to 14.1%.

## 6.8 Accuracy against the human benchmark

**Table 12 — Median agent estimates at round 0 for Lorenz items, compared with
published values.**

| Item | True value | Agent median | Agent / truth | Human geometric mean | Human median |
|---|---:|---:|---:|---:|---:|
| L1 | 184 | 220 | 1.20 | 132 | 130 |
| L2 | 734 | 740 | 1.01 | 338 | 300 |
| L3 | 10,067 | 25,000 | 2.48 | 8,178 | 10,000 |
| L4 | 198 | 87 | 0.44 | 174 | 170 |
| L5 | 639 | 650 | 1.02 | 285 | 250 |
| L6 | 9,272 | 14,000 | 1.51 | 6,039 | 4,000 |

![](../thesis-convergence/figures/fig12_agent_vs_human.png)

**Figure 8 — Agent and human estimates relative to the true value.** The median
agent estimate and the geometric mean of the human estimates are expressed as
ratios to the true value, on a logarithmic axis. On log distance from truth,
|ln(estimate / truth)|, as defined in §5.7, the agents are closer than the human
sample on four of the six items. On absolute ratio distance they are closer on
three of six. The difference between the two counts is L6, where agent and human
estimates are similarly accurate — absolute log distances of 0.41 and 0.43.

## 6.9 Kill criteria

Neither pre-registered kill criterion was triggered.

The first concerns the headroom available for detecting an effect. Median Weight
of Advice in the severed arm is 0.00, well below the kill threshold of 0.70,
computed as 1 − 3 × SESOI.

The second concerns the extent of variation between agents. The pre-registration
specifies that the study should not proceed if estimates are nearly identical in
every cell, including distinct personas at non-zero temperature, since there
would be too little variation for the decomposition. No numerical threshold was
set for this criterion. Persona cells at non-zero temperature show dispersion of
8–18%, so agents produced estimates heterogeneous enough for the arm contrasts to
be examined.

---
