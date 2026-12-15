# Results and Analysis — floor pilot

*Draft, 12 December 2026. Written from `data/floor/floor-pilot.jsonl`, the
severed-arm pilot executed 12 December 2026. Every number below is measured.
Sections map to the GR5999 structure: Results ≈ 2 pages, Analysis ≈ 10.*

---

# 5. Results

## 5.1 The run

The severed arm was run across the registered grid: five temperatures (0, 0.3,
0.5, 0.7, 1.0) crossed with two sources of agent heterogeneity (identical
prompts, or 24 distinct personas), on twelve scored items in two families, for
five rounds. **13,020 calls, no errors, no unparsed replies.** Every logged row
records `anthropic` as the provider and `claude-opus-4-5` as the model. Billed
cost was $11.91 at batch rates.

The temperature-zero identical-prompt cell is collapsed to a single agent by
design, as a determinism check rather than a data point, giving 217 agent-slots
rather than 240.

## 5.2 Primary outcome: Weight of Advice

**Table 1 — Weight of Advice, severed arm.**

| | |
|---|---|
| Agent-items yielding a defined value | 2,392 |
| Undefined (planted claim equalled the agent's own first answer) | 212 |
| **Median WOA** | **0.0000** |
| Mean WOA | 0.0060 |
| Exactly zero | 2,362 (98.7%) |
| Negative (moved away from the claim) | 11 |
| Above one (overshot past the claim) | 7 |
| Range | −0.180 to 2.298 |

Median WOA is 0.00 in **all twenty** temperature × heterogeneity × family cells.

**Table 2 — Median WOA by round, pooled.**

| Round | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Median WOA | 0.0000 | 0.0000 | 0.0000 | 0.0000 |

![The floor and the revision rate, round by round](../thesis-convergence/figures/fig11_round_curve.png)

**Figure 11 — The severed floor is zero, and stays zero.** Median WOA at each
round, measured from the same agent-item's round 0, against the 0.70 kill
threshold; beneath it the cumulative share of agent-items that have changed
their answer at all. Plotted as two panels rather than two vertical axes, since
a ratio and a percentage of agent-items do not share a scale.

## 5.3 Robustness: the threshold surface

Across the six pre-registered coding thresholds (0.05 to 0.70), the share of
severed agents counted as adopters never exceeds **3.5%**, and reaches 0% at
every threshold of 0.20 and above in every cell. The highest value reached by
either family is 1% at the cell level. No cell exceeds the 60% diagnostic at
any threshold.

Pooled across cells, the same surface runs from 0.50% at the most generous
threshold to 0.29% at every threshold of 0.10 and above.

![The adoption grid against what H1 predicted](../thesis-convergence/figures/fig13_h1_adoption.png)

**Figure 13 — H1 is falsified at every coding threshold.** The pre-registered
adoption grid against H1's predicted 10–45% band, on a broken axis: the two
quantities differ by two orders of magnitude, and on a shared scale the measured
curve is a smear along the baseline.

## 5.4 Revision

**Table 3 — Agent-items whose estimate changed at least once across five rounds.**

| Temperature | Identical prompts | 24 personas |
|---|---|---|
| 0.0 | **0 / 12 (0.0%)** | 5 / 288 (1.7%) |
| 0.3 | 0 / 288 (0.0%) | 6 / 288 (2.1%) |
| 0.5 | 0 / 288 (0.0%) | 6 / 288 (2.1%) |
| 0.7 | 2 / 288 (0.7%) | 8 / 288 (2.8%) |
| 1.0 | 7 / 288 (2.4%) | 6 / 288 (2.1%) |

Overall, **40 of 2,604 agent-items (1.5%) revised their estimate at any point.**

## 5.5 Dispersion across agents

**Table 4 — Median coefficient of variation across agents, round 0.**

| Temperature | Identical, fermi | Identical, lorenz | Personas, fermi | Personas, lorenz |
|---|---|---|---|---|
| 0.3 | **0.0%** | **0.0%** | 18.5% | 9.3% |
| 0.5 | **0.0%** | **0.0%** | 16.4% | 8.3% |
| 0.7 | 0.0% | 3.3% | 14.5% | 8.5% |
| 1.0 | 0.0% | 4.2% | 17.8% | 8.8% |

At temperature 0 with personas: fermi 15.4%, lorenz 9.8%.

Each cell is the median across the six items in that family, computed on the
population standard deviation. The families are reported separately throughout
and never pooled: lorenz and fermi sit either side of a gap, so a pooled median
would fall between the two modes at a value neither family exhibits, and its
position would be set by the six-and-six item split rather than by the agents.
The contamination control in §6.5 is precisely the difference pooling would
remove.

![Dispersion across agents by temperature and item family](../thesis-convergence/figures/fig10_dispersion.png)

**Figure 10 — Temperature does not disperse the agents; disposition does.**
Median coefficient of variation across the 24 agents at round 0, one panel per
item family. The temperature-zero identical-prompt cell is omitted: it collapses
to a single agent and has no spread to report.

## 5.6 Accuracy against the human benchmark

**Table 5 — Lorenz items, round 0, agent median against published values.**

| Item | True value | Agent median | Agent / truth | Human geometric mean | Human median |
|---|---:|---:|---:|---:|---:|
| L1 | 184 | 220 | 1.20 | 132 | 130 |
| L2 | 734 | 740 | 1.01 | 338 | 300 |
| L3 | 10,067 | 25,000 | 2.48 | 8,178 | 10,000 |
| L4 | 198 | 87 | 0.44 | 174 | 170 |
| L5 | 639 | 650 | 1.02 | 285 | 250 |
| L6 | 9,272 | 14,000 | 1.51 | 6,039 | 4,000 |

![Agent medians against the Lorenz human sample](../thesis-convergence/figures/fig12_agent_vs_human.png)

**Figure 12 — Agents land closer to truth than the human sample on four of six
items.** Each item's agent median and human geometric mean as a ratio to the
true value, on a log axis. Closeness is log distance from truth, the metric this
item family is modelled in (§3.4); on absolute ratio distance the count is three
of six. L6 is what separates the two readings and is a near tie on either —
|log| 0.41 against 0.43 — and is marked on the figure.

## 5.7 Kill criteria

Both pre-registered criteria are cleared. **Headroom**: twenty of twenty cells
have median WOA at or below 0.70; the criterion requires one. **Dispersion**:
distinct personas at non-zero temperature produce agent-to-agent variation of
8–18%, so the arm contrasts have variance to act on.

---

# 6. Analysis

## 6.1 The floor is zero, and that is a stronger result than it appears

The headline estimand returns 0.00 in every cell. Agents working alone do not
move toward the planted claim.

The trivial reading is that this was guaranteed: severed agents never see the
claim, so of course they do not move toward it. That reading is wrong, and
Table 3 is why — Figure 11 shows the two halves of it together, a floor pinned
at zero above a revision rate that never reaches 2%.

A second reading has to be disposed of as well, and until 15 December this
chapter could not dispose of it: that these agents simply do not revise, so the
floor describes a frozen model rather than an independent one. §6.2a reports the
condition that settles it. The agents do not fail to move *toward the claim specifically* —
**they do not move at all.** 98.5% of agent-items returned the identical number
five times in succession. A zero floor produced by drift that happens to be
unbiased would be a different result from a zero floor produced by no drift, and
these data distinguish them.

The consequence for the decomposition is large and favourable. Any convergence
the live arm shows is attributable to communication, because the baseline
contributes nothing to subtract. The identification problem that motivates the
whole design — Manski's reflection problem, with the correlated-effects term
entangled in the others — is resolved here by measurement: the correlated term
is zero on this outcome.

## 6.2 Agents do not revise

The finding in §5.4 was not anticipated by the design and is the most
consequential thing in the pilot.

Asked the same question five times, shown nothing but its own previous answer, a
severed agent restates that answer verbatim in 98.5% of cases. Revision is not
merely rare; at temperature 0 with identical prompts it is **exactly zero**
(0 of 12), which is the determinism check the design registered and passes it
cleanly. Revision rises with temperature under identical prompts — 0% at 0.3 and
0.5, 0.7% at 0.7, 2.4% at 1.0 — but never exceeds 3%.

The claim is about revision **unprompted**, and the qualification is not
cosmetic: §6.2a shows the same agents revising readily when given something to
revise toward.

Two implications follow.

**The hazard model has almost nothing to model.** §3.6 specifies a discrete-time
hazard with adoption as a time-to-event outcome. With 1.5% of agent-items ever
changing and median WOA flat at 0.0000 across all four revision rounds (Table 2,
Figure 11),
there are effectively no events and no variation in their timing. The mechanism
section was already reported as description rather than inference and carried no
part of the argument; this pilot shows that was the right call, and the honest
move now is to report the hazard model as inapplicable to the severed arm rather
than fit it to forty events.

**The round curve is flat, confirming a withdrawal made on simulation.** §3.8.1a
originally asserted that the severed floor "rises mechanically with the number
of rounds", and the rounds rule and a coupling to the kill criterion were built
on it. That claim was withdrawn on 7 December when the averaging null failed to
reproduce the rise. The pilot now confirms it with data: the median is 0.0000 at
every round. The selection rule, which fires at the first round where the
round-over-round rise falls below two points, fires immediately — which is
exactly why it needed the floor of three rounds added when the claim was
withdrawn.

## 6.2a The agents revise when there is something to revise toward

> **Exploratory. Not pre-registered.** This condition was specified and run on
> 15 December 2026, after the floor result was known, and is logged as a
> deviation in Appendix B. It is reported because it bears directly on how §6.1
> and §6.2 can be read, and it is kept separate from the registered analysis for
> the same reason.

The floor establishes that severed agents do not drift toward a claim they are
never shown. It cannot establish *why*, and one of the available explanations
would hollow out the result: that these agents do not revise at all, so the
floor describes a model incapable of updating rather than a population of
independent ones.

A single additional condition separates the two. Each agent gives its own
estimate, then sees the seeded claim once, presented as another participant's
answer — no network, no neighbours, nothing reaching back. This is the
Judge-Advisor System trial the outcome measure was taken from (§3.2), run
directly. Two rounds, the same twenty-four agents, the same twelve items, the
same temperature and heterogeneity grid: 5,208 calls, no errors.

**Table 6 — Revision with and without input.**

| | Severed, five rounds | Probe, one round |
|---|---:|---:|
| Agent-items revising | 40 / 2,604 (1.5%) | **1,345 / 2,604 (51.7%)** |
| Median WOA | 0.0000 | **0.1429** |
| Mean WOA | 0.0060 | **0.2744** |

Half the agent-items move on a single exposure, and the mean weight of advice
falls inside the 20–30% band reported for human advisees (§3.2). The floor is
therefore a floor and not a frozen model: these agents revise about as readily
as people do, and the zero in §5.2 is a fact about what they were given rather
than about what they are capable of.

Temperature is flat here too, and disposition is not. Under identical prompts
the median is 0.143 at every temperature from 0 to 1.0; under personas it is
0.211 at every one. The two are separated and neither moves with sampling
randomness, which is the §6.3 result reproduced on a different quantity.

The limits are narrow. One round of revision, one planted value shown to every
agent rather than a peer's own answer, and no network. Nothing here describes
what these agents do inside a conversation.

## 6.3 Temperature does not produce dispersion; disposition does

Table 4, drawn as Figure 10, is the clearest result in the pilot and it
contradicts the design's own prediction.

With **identical prompts**, twenty-four independent instances of one model
return *the same number*: coefficient of variation 0.0% at temperatures 0.3 and
0.5, rising only to 3.3% and 4.2% on lorenz items at 0.7 and 1.0. With **distinct
personas**, dispersion is 8–18% and is essentially flat across temperature.

So the two sources of heterogeneity the design crosses are not comparable in
magnitude. Persona produces roughly four to five times the dispersion that the
highest temperature does, and temperature contributes almost nothing until it
reaches 0.7.

This falsifies **H1** as stated. The hypothesis predicted a floor "substantial
but not saturated", landing between 10% and 45% depending on temperature and
coding rule. On the primary measure it is zero; on dispersion it is zero
wherever prompts are identical. Figure 13 puts the predicted band and the
measured grid on one axis: the hypothesis allowed itself the whole range of
coding rules, and no choice within that range brings the severed arm inside it. The deck's expected-floor table — which
predicted 10–25% at T ≈ 0.3–0.5 and 30–45% at T ≈ 0.7, and was labelled
*reasoned, not measured* — is wrong in the direction of having expected far too
much movement. That the table carried its own warning is the reason this is a
correction rather than an embarrassment.

## 6.4 What this says about monoculture

The introduction's central claim is that agents built from one model start
correlated and agree before exchanging a message. §5.5 measures it.

At temperature 0.3 and 0.5 with identical prompts, agreement is **total** — not
merely high. Twenty-four separately instantiated agents, each answering alone,
produce the same number on the same question. Their mistakes are not merely
correlated; on this task they are identical.

This is the monoculture result in the strong form, and it is worth being precise
about what makes it a finding rather than a restatement of determinism. Identical
prompts at temperature 0 produce identical outputs trivially, which is why that
cell is excluded as a data point. The finding is that **raising the temperature
to 0.5 does not break it.** Introducing sampling randomness that is sufficient,
elsewhere in the same run, to produce 16–19% variation between personas on fermi
items and 8–9% on lorenz items produces no variation at all between identical
agents. The left-hand flat line in each panel of Figure 10 is that result.

## 6.5 The contamination control

Fermi items disperse roughly twice as much as lorenz items under personas —
14.5–18.5% against 8.3–9.8% — and the gap is stable across temperature. The two
panels of Figure 10 are drawn on a shared vertical axis so that the gap can be
read off directly.

The fermi family exists to detect recall masquerading as estimation. The
expected signature is lorenz flat while fermi is not, and the direction of
Table 4 matches: items with published true values produce tighter agent-to-agent
agreement than items with no published answer. Table 5 supports the same
reading — agent medians land within 20% of the published truth on three of six
lorenz items, and within 2% on two of them.

This is suggestive, not conclusive. Both families disperse, so this is a
difference in degree. The strong version of the contamination result — lorenz
flat, fermi not — does not hold; both families show variation under personas and
neither shows any under identical prompts.

## 6.6 Simulation against reality

Table 5 is the only direct comparison in this study between agent behaviour and
human behaviour on the same questions, and it was obtained at no additional cost
because the Lorenz items carry published human first-round aggregates.

Agents are **closer to the truth than the human sample on four of six items**,
and markedly so on two: L2, where the agent median is 1.01× the true value
against the human geometric mean's 0.46×, and L5, 1.02× against 0.45×. Humans
are closer on L3 and L4. Figure 12 draws the comparison.

The count of four depends on the distance metric and should be read with that
attached. Closeness here is log distance from truth, which is the metric this
item family is modelled in throughout — the lognormal fit in §3.4 and the
`log_bias` term it defines. On absolute ratio distance the count is three of
six. The item that moves is L6, where the agent is 1.51× truth and the human
aggregate 0.65×: a log metric treats those as near-equal errors in opposite
directions (|log| 0.41 against 0.43) while a ratio metric does not. The log
reading is the one consistent with the rest of the chapter, and L6 is close
enough on either that no claim should rest on it.

This bears on whether "AI societies" used to simulate human populations
reproduce human behaviour. On this task they do not, in at least one specific
respect: the human wisdom-of-crowds literature rests on individually noisy
estimates whose aggregate is accurate, and these agents are individually
accurate and collectively identical. A simulation substituting these agents for
the Lorenz participants would not reproduce the phenomenon the Lorenz study was
about.

Stated narrowly: six items, one model, 24 agents, one task family.

## 6.7 What the pilot costs the design

Three things in the registered design are weakened or removed by these results,
and they should be stated before the discussion rather than after.

**H1 is falsified.** Not marginally — the predicted range was 10–45% and the
measured value is zero (Figure 13).

**The hazard model is inapplicable to the severed arm.** 1.5% event rate, no
timing variation. §3.6 should report this rather than fit it.

**The threshold surface demonstrates less than hoped.** The argument that a
single adoption rate is an arbitrary choice rests on the rate swinging with the
cutoff. Here it swings from 3.5% to 0% — directionally right, but a demonstration
at 3.5% is far weaker than the seventeen-fold swing the fixture produced. The
argument survives as a design point; it loses its empirical punch.

## 6.8 Limits

One model. One task family. 24 agents. Five rounds. A single run of the severed
arm, with the replay and live arms registered but not built, so **no contrast is
reported and none should be inferred.** The temperature axis required pinning an
older API version to keep a parameter the current client omits (§3.3), which
makes the decoding settings reproducible only under that pin.

The dispersion figures are coefficients of variation on raw estimates across
items whose scales differ by four orders of magnitude; they are medians across
items within a cell, not a pooled estimate, and no interval is attached to them.

Figures 10 to 13 are built by `analysis/10_floor_pilot_figures.py` directly from
`data/floor/floor-pilot.jsonl`. Two conventions in that script keep them
agreeing with the tables above: dispersion uses the population standard
deviation, as Table 4 does, and accuracy is compared in log distance, as §5.6
states. Figures 1 to 9, used in the design deck, predate the pilot and are drawn
from published tables, the Moltbook archive, or simulations of the measurement;
the numbering continues rather than restarts so that no figure identifier refers
to two different images.
