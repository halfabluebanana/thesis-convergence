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

# 5. Analysis and Interpretation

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

I revisit the averaging null using observed estimates (§5.5), examine the
individual revisions underlying convergence (§5.6), and consider whether modal
adoption is associated with accuracy or prevalence (§5.7). Although dispersion is a
registered outcome, its comparison against the observed-data averaging null is
exploratory, as are the subsequent analyses of discrete adoption, accuracy and
prevalence.

## 5.2 The severed floor

Median WOA is zero in every severed cell. Agents retain their initial estimates
throughout the experiment in 98.5% of agent-items, and no temperature or
heterogeneity condition exhibits a revision rate above 3%.

This stability should be distinguished from agreement between agents. Under
identical prompts, median initial dispersion is zero at each of the four non-zero
temperatures. Even with distinct personas, approximately three quarters of agents
in a cell already hold the same estimate before communication.

Given the low frequency of independent revision, I omit decoding noise from the
principal averaging null. This favours convergence under the null, setting a more
demanding benchmark for observed convergence. This deviation from the
pre-registration and its implications for the registered hazard specification are
discussed in Appendix D.1.

## 5.3 Revision under direct exposure

> *Exploratory. Specified on 15 December 2026 (Appendix B, entry 4).*

To distinguish independent stability from a general reluctance to revise, I
introduce a separate probe in which agents receive the planted claim as another
participant's estimate, without introducing a network.

Following a single exposure, 51.7% of agent-items revise their initial estimates.
Of those with a defined WOA, seven move away from the claim. Mean WOA is 0.27 and
median WOA is 0.14. The mean falls within the 20–30% range reported in human
advice-taking experiments (§3.2), although the experimental settings differ.

I therefore do not interpret the stability observed in the severed arm as a
general reluctance to revise. The probe does not, however, establish how agents
respond to competing estimates or successive exchanges.

## 5.4 Assessment of the registered hypotheses

H1 predicted severed adoption rates of 10–45% across the registered WOA
thresholds. Instead, I observe rates of 0.29–0.50%. The severed arm exhibits
considerably greater stability in the absence of peer exposure than anticipated.

I cannot evaluate H2 using the registered estimand. Median WOA is zero in all
three arms, leaving both the numerator and denominator of the registered ratio at
zero.

For H3, the mean-based comparison across nine paired cells is consistent with the
registered equivalence bounds: the live − replay contrast is +0.0085, with a 90%
confidence interval of [−0.0596, +0.0766], within the bounds of ±0.10. However,
with one rather than ten independent runs per arm, I cannot establish equivalence
at the registered unit of inference (§6.3.1). Nor would equivalence in mean WOA
necessarily imply equivalence in individual revision behaviour.

I therefore examine differences between the connected arms descriptively through
dispersion and the distribution of individual revisions.

## 5.5 Convergence relative to the averaging null

To assess how much of the observed reduction in dispersion can be reproduced
through mechanical averaging, I construct a null using the agents' round-0
estimates and the experimental network structure.

In the live null, agents receive simulated estimates from their lattice
neighbours. In replay, I reconstruct the feed from the severed log, independently
of simulated revisions. In the principal specification, I assume total deference
(w = 1): agents replace their estimates with the arithmetic mean of the available
feed.

For the principal dispersion comparison, I exclude the injected agent from the
feed. Retaining the planted claim increases simulated live dispersion from 10.7%
to 11.6% in round 1. Removing it favours the null in this comparison by excluding
an outlying estimate that observed live agents encounter.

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

Mechanical averaging under total deference reproduces much of the observed
reduction in dispersion. This supports my decision to treat dispersion as a
secondary outcome: the magnitude of convergence alone does not establish the
process producing it.

## 5.6 Discrete adoption

> *Exploratory. Specified on 15 December, following the dispersion-null comparison
> (Appendix B, entry 7).*

In the distinct-persona cells, approximately 75% of agents hold the modal estimate
at round 0, despite an initial CV of approximately 11%. I follow the remaining
agents, termed initial dissenters, to examine how frequently they arrive at exactly
the terminal modal estimate (§4.4). I refer to this behaviour as *discrete
adoption*, distinguishing it from the registered binary adoption measure concerning
movement towards the planted claim.

Under the averaging null, I measure adoption against its own simulated terminal
mode rather than the observed terminal mode. Removing the seed from the live feed
leaves the null adoption rates unchanged.

**Table 2 — Exact modal adoption among initial dissenters.**

| Arm | Observed | Averaging null | Difference |
|---|---:|---:|---:|
| Severed | 0/355 (0.0%) | — | — |
| Replay | 150/351 (42.7%) | 60/351 (17.1%) | +25.6pp |
| Live | 195/340 (57.4%) | 35/340 (10.3%) | +47.1pp |
| *Probe* | *98/353 (27.8%)* | — | — |
| Replay, strict majority | 107/207 (51.7%) | 42/207 (20.3%) | +31.4pp |
| Live, strict majority | 137/205 (66.8%) | 25/205 (12.2%) | +54.6pp |

Among initial dissenters, 57.4% adopt the terminal modal estimate in live and
42.7% in replay, compared with 10.3% and 17.1% respectively under mechanical
averaging. No initial dissenter adopts the terminal modal estimate in severed.

Across the population, the proportion holding the modal value increases from
approximately 75% to 95.7% in live and 93.8–95.8% in replay, while remaining stable
in severed.

The pattern persists when I exclude cells with tied initial modes. When I restrict
the analysis to cells with a strict initial majority, the observed–null differences
increase in both connected arms (Appendix D.3).

The initial and terminal modes coincide in every severed cell but differ in 25 of
60 live cells. In 13 of those cells, the terminal mode was held by no agent at
round 0. Roughly a fifth of the live adoptions counted above therefore land on a
value that was not present initially (Appendix D.3). Discrete adoption therefore
encompasses both convergence on existing estimates and convergence on newly
generated values.

![](../thesis-convergence/figures/fig16_mode_distinction.png)

**Figure 5 — Dissenters and adoption are defined against different estimates.**
An agent counts as a dissenter where its round-0 estimate differs from the
round-0 mode, while adoption is counted against the mode at the final round.
Where the two differ, a dissenter can be recorded as adopting a value that no
agent held when the experiment began. The agent positions shown are illustrative;
the cell counts stated beneath the figure are measured.

Exact adoption of a previously held estimate resembles the adopt strategy
documented by Soll and Larrick (2009). Here, convergence on exact common values
occurs considerably more frequently than under mechanical averaging. This also
helps reconcile the registered outcomes: revisions among a minority can
substantially reduce dispersion while median WOA remains zero.

The two comparisons are best read together. Mechanical averaging reproduces how
far the population converges while failing to reproduce how it gets there.

![](../thesis-convergence/figures/fig21_magnitude_vs_form.png)

**Figure 6 — What the averaging benchmark reproduces, and what it does not.**
Both panels show the live arm in the distinct-persona cells. Median dispersion
falls from 10.7% at round 0 to 1.0% observed against 0.9% under the benchmark,
while exact adoption among initial dissenters is 57.4% observed against 10.3%.
The benchmark therefore accounts for the magnitude of convergence but not for the
frequency with which dissenters arrive at exactly the terminal modal estimate.

## 5.7 Accuracy and the adoption of modal estimates

> *Exploratory (Appendix B, entry 8).*

I examine discrete adoption in relation to two properties of an estimate: its
accuracy and its prevalence. Agents may interpret agreement as evidence of
accuracy, encounter an estimate that acts as a retrieval cue, or respond to its
prevalence independently of its accuracy.

### Accuracy

For the six Lorenz items, I measure error as absolute log distance from the
published true value, |ln(estimate / truth)|.

Mean error among live adopters decreases from 0.549 to 0.373. Population-level
error also decreases in live and replay, by 0.031 and 0.037 respectively. Modal
estimates are already relatively accurate before communication, with an initial
error of 0.409 log units.

I compare adoption rates according to whether the terminal modal estimate is
closer to the truth than the dissenter's initial estimate. Since the reference
value is determined after communication, the comparison is retrospective and cannot
establish whether accuracy motivates adoption.

**Table 3 — Adoption according to relative accuracy.**

| Arm | Mode more accurate | Mode less accurate | Gap |
|---|---:|---:|---:|
| Replay | 43.5% (n = 131) | 58.6% (n = 58) | −15.1pp |
| Live | 70.8% (n = 89) | 76.9% (n = 91) | −6.1pp |
| *Probe* | *11.7% (n = 77)* | *40.4% (n = 109)* | *−28.7pp* |

Adoption is less frequent when the reference estimate is closer to the truth in
all three comparisons, although neither connected-arm difference is clearly
distinguishable from zero. The probe differs in presenting a single planted claim.
These results provide little evidence of preferential accuracy-based selection
(Appendix D.4).

### Prevalence and reinforcement

When I restrict the analysis to strict-majority cells, excess adoption relative to
the averaging null increases by 5.8 percentage points in replay and 7.5 in live.
This raises the possibility that prevalence contributes to adoption.

Drawing on Centola and Macy (2007), I examine whether terminal modal adoption is
associated with the number of neighbours holding the initial modal estimate. I
measure exposure using the eight estimates each agent receives before the first
revision round. Since the initial and terminal modes need not coincide, this measures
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

Neither relative accuracy nor initial local exposure consistently accounts for the
observed adoption patterns. The mechanism of discrete adoption remains unresolved.

## 5.8 Temperature and persona-induced heterogeneity

Under identical prompts, median initial CV in the severed arm is zero at each of
the four non-zero temperatures. The temperature-zero identical-prompt condition
contains a single agent, so its CV is mechanically zero rather than a measure of
agreement (§4.3).

Temperature nevertheless introduces some variation: all twelve cells at 0.3 are
unanimous, compared with nine at 0.5, eight at 0.7 and seven at 1.0. Distinct
personas increase median dispersion to approximately 8–18%, producing greater
numerical heterogeneity than temperature alone.

## 5.9 Implications for model monoculture

The persistence of initial agreement is consistent with concerns about algorithmic
monoculture (Kleinberg and Raghavan, 2021), although my design does not isolate
the contribution of shared model parameters. I therefore interpret collective
agreement relative to the initial distribution of estimates.

## 5.10 The contamination-control comparison

Initial persona-cell dispersion is approximately twice as high on Fermi items as on
Lorenz items. However, I find no support for the stronger prediction that
dispersion would remain stable on Lorenz items while decreasing on Fermi items.

Discrete adoption is more frequent on Lorenz items, particularly in live (73.9%,
compared with 38.8% on Fermi items). Nevertheless, adoption on Fermi items also
exceeds the averaging null in both connected arms.

The availability of published answers may contribute to the salience of particular
estimates, but the design cannot distinguish this from differences in item
difficulty. Discrete adoption is therefore not confined to items with published
answers.

## 5.11 Comparison with human estimates

The median initial agent estimate is closer to the truth than the human geometric
mean on four of the six Lorenz items using absolute log distance, and on three
using absolute ratio distance. The four-of-six result also holds when comparing
agent and human medians (§6.8). Differences in population composition and initial
agreement limit the interpretation of this comparison.

## 5.12 Implications for the experimental design

Two items illustrate the limitations of my approach to seed selection. On F5, the seed coincides with the initial modal
estimate, making WOA undefined for most severed observations. On L6, eight
independent revisions move towards the truth but beyond the planted claim,
producing WOA values greater than one despite the absence of exposure.

Excluding L6 reduces mean WOA substantially across the registered arms, while the
medians remain zero. These cases illustrate how seed placement affects the
interpretation of movement towards a claim (Appendix D.5).

For the confirmatory experiment, I propose selecting planted claims using a
separate calibration sample and avoiding values that agents frequently generate
without exposure (§7.3).

## 5.13 Limitations

I examine one model, twelve items and a fixed network, with one run per arm. I
therefore cannot estimate between-run variance. The live − replay contrast does not
isolate reciprocity, and the contamination-control comparison cannot distinguish
recall from item difficulty.

The probe, the observed-data averaging comparison, and the analyses of discrete
adoption, accuracy and local exposure remain exploratory. I consider their
implications in Chapter 7.

# 6. Experimental results

## 6.1 The four runs

The pre-registered experimental grid consists of five temperatures (0, 0.3, 0.5,
0.7, 1.0) and two prompt conditions: identical prompts and twenty-four distinct
personas.
Agents answered twelve scored items across two item families over five rounds.
Three experimental arms were run on this grid, alongside the two-round
exploratory probe described in §5.3.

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

The temperature-zero identical-prompt condition contains one agent in the
severed, probe and replay arms, giving 217 agent-slots per arm rather than the
live arm's 240. In severed and replay, the single agent retains its initial
estimates for all twelve items across five rounds. Since no peer estimates are
available to replay in this cell, the observation establishes within-agent
stability rather than stability under peer exposure. The probe manipulation
remains intact (§4.3).

I exclude this cell from comparative analyses because its population size and
exposure conditions differ across arms.

Except for the descriptive comparisons in Tables 11 and 12, the outcome tables
below exclude this degenerate cell, reducing the number of agent-items in the
severed and replay arms from 2,604 to 2,592. The seeded agent in the live arm is also excluded from the Weight of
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

The frequency of revision differs considerably between arms. The proportion of
agent-items whose final estimate differs from their initial estimate rises from
1.2% in severed to 19.6% in replay and 30.8% in live. Among observations with
defined WOA, the proportion at exactly zero falls from 98.7% to 78.7% and 66.5%,
respectively. Since more than half of the defined observations in each arm remain
at zero, these differences are not reflected in median WOA.

Mean Weight of Advice also rises across the three arms, from 0.0060 to 0.0097 and
0.0182. In the severed arm, eight agent-items, all on L6, have a value greater
than 1 and account for 99% of the mean. §5.12 discusses the influence of these
observations.

## 6.3 Estimates of the registered arm contrasts

**Table 6 — Estimates of the three registered contrasts.** Descriptive 90%
bootstrap intervals based on 10,000 resamples of agent-items. These intervals do
not account for within-run dependence (§6.3.1).

| Contrast | Median | 90% CI | Mean | 90% CI |
|---|---:|---|---:|---|
| **H2**: replay − severed | +0.0000 | [+0.0000, +0.0000] | +0.0037 | [−0.0290, +0.0332] |
| live − severed | +0.0000 | [+0.0000, +0.0000] | +0.0122 | [−0.0191, +0.0394] |
| **H3**: live − replay | +0.0000 | [+0.0000, +0.0000] | +0.0085 | [−0.0336, +0.0517] |

All three registered contrasts yield a median difference of 0.00, with degenerate
confidence intervals. Given the concentration of observations at zero, between 66
and 99% across arms, the median remains zero in every bootstrap resample.

H2 cannot be evaluated using the registered median-based estimand because both
contrasts are zero. Substituting mean WOA yields a ratio of approximately 30%.
However, the intervals for both component contrasts include zero, making this
alternative ratio unstable and unsuitable for quantifying the contribution of
exposure.

### 6.3.1 Paired cell-level contrasts

The bootstrap intervals in Table 6 resample agent-items rather than independent
runs. The registered unit of inference for the arm contrasts is the run
(Appendix A, §3.7.2). Resampling agent-items describes variation under the
empirical distribution but does not account for repeated observations within
agents or dependence within runs. I therefore treat these intervals as
descriptive rather than as substitutes for run-level inference.

Ten runs per arm were registered and one was conducted (Appendix B, deviation 9).
As an approximation, the contrasts are recalculated on the nine non-degenerate
temperature × heterogeneity cells common to all three arms. Each cell is paired
with its counterpart in the other arms. The instantiated populations contain
twenty-four agents per cell, with the seeded agent excluded from the live WOA
analysis. These cells are not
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

## 6.4 Sensitivity to adoption thresholds

**Table 7 — Percentage of agent-items classified as adopters by arm, at each of
the six pre-registered coding thresholds.** Adoption here means movement towards
the planted claim by at least the specified proportion of the distance between
the initial estimate and the claim. This differs from discrete adoption of the
terminal modal estimate, reported in §5.6.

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

**Figure 7 — Observed adoption rates in the severed arm against the range
predicted by H1.** Adoption rates fall below the predicted 10–45% at all six
pre-registered thresholds. A broken axis accommodates the difference between
observed and predicted rates.

## 6.5 Frequency of individual revision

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

Median CV is 0.0% in the identical-prompt condition in every arm and at every
observed round, excluding the temperature-zero identical-prompt cell (§4.3). I
therefore examine the persona condition separately, where median initial
dispersion ranges from approximately 8% to 18%. Pooling the two prompt conditions
would obscure their different distributions. I also report the item families
separately, for reasons illustrated in §6.6.1.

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

Dispersion in the severed arm remains broadly stable on Fermi items and falls
modestly on Lorenz items, from 8.8% to 6.5%. Both networked arms converge
substantially further on both families. On Lorenz items, median dispersion in the
live arm reaches 0.1% by round 4. On Fermi items, dispersion falls by roughly
three quarters, although appreciable variation remains in the final round.

![](../thesis-convergence/figures/fig14_dispersion_null.png)

**Figure 8 — Observed convergence and the averaging null.** Panels A and B show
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

## 6.7 Movement towards the planted claim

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

The difference in mean WOA between ring 1 and the rings beyond it is +0.0556. A
one-sided permutation test using 10,000 permutations yields p = 0.057. The
contrast increases to +0.066 (p = 0.032) when F5 and F6 are excluded, and to
+0.090 (p = 0.004) when L6 is also excluded. These comparisons are exploratory
and should be interpreted in light of dependence within the network. §5.12
discusses the sensitivity of WOA to seed placement on these items.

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

**Figure 9 — Agent and human estimates relative to the true value.** The median
agent estimate and the geometric mean of the human estimates are expressed as
ratios to the true value, on a logarithmic axis.

The agent figure is the median round-0 estimate in the severed arm, taken across
all five temperatures and both prompt conditions with no exclusions, giving 217
estimates per item. The human
figures are from Lorenz et al. (2011, Table 1), which reports the arithmetic
mean, geometric mean and median of the pooled first estimates of 144
participants.

Using absolute log distance from the truth, |ln(estimate / truth)| as defined in
§5.7, the median initial agent estimate is closer to the published true value
than the human geometric mean on four of the six Lorenz items. Using absolute
ratio distance, this falls to three of six. The difference arises on L6, where
the two estimates have similar log errors, 0.41 and 0.43. I treat absolute log
distance as the principal measure, because it treats equivalent multiplicative
overestimation and underestimation symmetrically, and absolute ratio distance as
a sensitivity comparison.

The result is not sensitive to the choice between the two reported human
aggregation statistics. Compared with the human median rather than the geometric
mean, the agent median is closer to the truth on the same four items.

I treat this comparison as descriptive. The populations differ in their
composition and degree of initial agreement. The comparison therefore concerns
the accuracy of aggregate estimates rather than the relative accuracy of
individual human and model judgements.

## 6.9 Assessment of registered stopping criteria

Neither pre-registered kill criterion was triggered.

The first concerns the headroom available for detecting an effect. The
registration requires at least one severed cell to have a median WOA at or below
0.70, calculated as 1 − 3 × SESOI. Median WOA is zero in every severed cell, so
the criterion for discontinuing the arm contrasts is not met.

The second concerns the extent of variation between agents. The pre-registration
specifies that the study should not proceed if estimates are nearly identical in
every cell, including distinct personas at non-zero temperature, since there
would be too little variation for the decomposition. No numerical threshold was
set for this criterion. Persona cells at non-zero temperature show dispersion of
8–18%, so agents produced estimates heterogeneous enough for the arm contrasts to
be examined.

---
