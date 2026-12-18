# Analysis and Results

*Draft, 15 December 2026, reordered 17 December to the GR5999 sequence (Analysis, Results, Discussion). Supersedes the 12 December draft, which reported the
severed arm alone and stated that no contrast was available. All three
registered arms have since run, with an exploratory fourth condition. Every
number below is measured, from `data/floor/*.jsonl`. Sections map to the GR5999
structure: Analysis ≈ 12 pages, Results ≈ 3.*

---

# 5. Analysis

## 5.1 Two outcomes, and the order they are reported in

This chapter reports two outcomes measured on the same agents, and the order is
fixed by the registration rather than by the results.

**Weight of Advice is primary and comes first.** It is registered, it is null in
all three arms, and §6.2 and §6.3 report it in full including the contrasts that
came back at exactly zero. Changing which outcome leads after seeing results is
the one move a pre-registration exists to prevent.

**Dispersion enters second, as a secondary outcome, carrying its history.** It
was the original primary. It was superseded on 6 December because an averaging
null showed that mechanical averaging alone reproduced 62–95% of a connected
arm's dispersion reduction — so "the connected arm converged" is a claim
arithmetic satisfies without any social process. That decision was recorded
before any data existed. Dispersion returns here because the primary outcome came
back null while dispersion collapsed, and §5.5 puts it back through the same
null.

The result is a thesis with a null primary outcome and an exploratory mechanism
that explains why the primary is null. Both halves come from the same three
arms, and they separate only because two outcomes were measured on the same
agents.

## 5.2 The floor is zero, and that is a stronger result than it appears

The headline estimand returns 0.00 in every cell of the severed arm. Agents
working alone do not move toward a claim they are never shown.

The trivial reading is that this was guaranteed. That reading is wrong, and
Table 8 is why: the floor is pinned at zero above a revision rate that never
reaches 2%. A second reading has to be disposed of as well — that these agents
do not revise at all, so the floor describes a frozen model rather than an
independent one. §5.3a settles it.

The consequence for the decomposition is large and favourable. Any convergence
the networked arms show is attributable to communication, because the baseline
contributes nothing to subtract. The identification problem that motivates the
whole design — Manski's reflection problem, with the correlated-effects term
entangled in the others — is resolved here by measurement: the correlated term
is zero on this outcome.

## 5.3 Agents do not revise unprompted

Asked the same question five times, shown nothing but its own previous answer, a
severed agent restates that answer verbatim in 98.5% of cases. At temperature 0
with identical prompts revision is **exactly zero** (0 of 12), which is the
determinism check the design registered. Revision rises with temperature under
identical prompts — 0% at 0.3 and 0.5, 0.7% at 0.7, 2.4% at 1.0 — and never
exceeds 3%.

Two implications follow.

**The hazard model has almost nothing to model.** §3.6 specifies a discrete-time
hazard with adoption as a time-to-event outcome. With 1.5% of severed
agent-items ever changing and median WOA flat at 0.0000 across all four revision
rounds, there are effectively no events and no variation in their timing. The
honest move is to report the hazard model as inapplicable to the severed arm
rather than fit it to forty events.

**The round curve is flat, confirming a withdrawal made on simulation.** §3.8.1a
originally asserted that the severed floor "rises mechanically with the number
of rounds". That claim was withdrawn on 7 December when the averaging null
failed to reproduce the rise; the arms now confirm it with data.

This result also sets a parameter used in §5.5. A null that gives each agent
0.05 log units of random drift per round is far too generous, because the real
severed arm drifts by almost nothing. The null there is run without noise, which
makes it harder to beat.

## 5.3a The agents revise when there is something to revise toward

> **Exploratory. Not pre-registered.** Specified and run on 15 December 2026,
> after the floor result was known, and logged as a deviation in Appendix B. It
> is reported because it bears directly on how §5.2 and §5.3 can be read, and
> kept separate from the registered analysis for the same reason.

Each agent gives its own estimate, then sees the seeded claim once, presented as
another participant's answer — no network, no neighbours, nothing reaching back.
This is the Judge-Advisor System trial the outcome measure was taken from
(§3.2), run directly. Two rounds, the same grid: 5,208 calls, no errors.

Half the agent-items move on a single exposure (51.7%), and the mean weight of
advice is 0.2743, inside the 20–30% band reported for human advisees (§3.2). The
floor is therefore a floor and not a frozen model: **these agents weigh a
stranger's number about as heavily as people do**, and the zero in §6.2 is a
fact about what they were given rather than about what they are capable of.

The limits are narrow. One round, one planted value shown to every agent rather
than a peer's own answer, no network. Nothing here describes what these agents
do inside a conversation.

## 5.4 The hypotheses

**H1 is falsified.** It predicted a severed floor between 10% and 45% on the
binary grid, varying with temperature and coding rule. The measured value is
0.29–0.50% and no choice of coding rule within the registered range brings it
inside the band (Figure 2). The deck's expected-floor table — which predicted
10–25% at T ≈ 0.3–0.5 and 30–45% at T ≈ 0.7, and was labelled *reasoned, not
measured* — is wrong in the direction of having expected far too much movement.
That the table carried its own warning is the reason this is a correction rather
than an embarrassment.

**H2 is not evaluable on the registered estimand**, for the reason given in
§6.3: it is a ratio whose numerator and denominator are both zero. This is a
failure of the hypothesis's wording against an outcome that turned out to be a
point mass, not a failure to collect the data. It is reported as not evaluated
rather than as rejected, and §7.2 records the re-specification it needs.

**H3's equivalence claim is satisfied**, and carries much less information than
it appears to, for three separate reasons.

Both arms sit at a median of exactly zero, so the equivalence is between two
point masses and would have been satisfied by any pair of arms in which nothing
happened. At the registered unit of inference the interval is [−0.0596, +0.0766]
rather than the [−0.0340, +0.0513] an agent-item bootstrap suggests (§6.3.1).
And the design is underpowered at its own bound: the minimum detectable effect
is 0.117 of WOA against a SESOI of 0.10, so a difference of exactly the size the
bound is set at would more likely than not have been missed.

Chapter 2 anticipated this case and fixed the response in advance — report the
observed interval, do not move the bound. The registered test is passed; the
question it was written to answer, whether being able to reply adds anything
over being read to, is addressed on dispersion in §5.5 and on mechanism in §5.6,
not here.

## 5.5 The dispersion collapse does not clear the averaging null

Table 9 looks decisive: persona cells fall from 8–16% to 0.1–4.9% in both
networked arms while the severed arm stays flat. The question §5.1 commits this
chapter to is whether that exceeds what plain averaging would produce anyway.

The null is built to be as hard to beat as a null can be
(`analysis/11_dispersion_null.py`):

1. **It starts from the real data.** Each cell's round-0 answers are the agents'
   own. There is no fitted starting distribution and no scenario parameter, and
   the null's round-0 dispersion equals the observed round-0 dispersion exactly.
2. **The feed is reconstructed, not modelled.** The ring lattice is
   deterministic, so the eight neighbours each agent actually read are known;
   the replay feed is re-harvested from the severed log it was yoked to. Each
   simulated agent is shown the same numbers its real counterpart saw.
3. **It runs at total deference with no noise.** Every agent discards its own
   answer and posts the mean of its eight neighbours. No averaging account
   converges faster, so this is a ceiling rather than a guess.

**Table 1 — Observed against the averaging null, persona cells, both families.**

| Arm | Series | r0 | r1 | r2 | r3 | r4 |
|---|---|---:|---:|---:|---:|---:|
| replay | observed | 11.0% | 2.4% | 1.0% | 1.0% | 1.0% |
| | null (w = 1) | 11.0% | 2.8% | 2.8% | 2.8% | 2.7% |
| live | observed | 10.7% | 1.0% | 1.0% | 1.0% | 1.0% |
| | null, seed removed | 10.7% | 3.3% | 1.7% | 1.2% | **0.9%** |

**The null gets there too.** Plain averaging among the same agents over the same
wiring reaches the same place one to two rounds later, and in the live arm it
finishes marginally tighter than the observed data. On the percentage-point
measure that retired dispersion on 6 December, averaging explains **70–83%** of
the observed collapse; on a ratio scale, which is the right scale for a
coefficient of variation, it explains 43–59%. Either figure sits inside the
62–95% band that was judged disqualifying before any data existed.

Three further checks say the same thing.

**Per cell rather than off a median.** Across the 60 persona cells, the live arm
beats the null at round 1 in 44 of them (sign test p = 2 × 10⁻⁴), but by round 4
in only 33 of 60 (p = 0.26), and replay in 29 of 60 (p = 0.65). The collapse is
not uniform. It clears the null decisively on the six lorenz items — 0.1–1.1%
observed against about 3.8% predicted — and **not at all on the six fermi
items**, where 3.6–4.3% observed against about 4.0% predicted is
indistinguishable. Fermi items do converge, by about two thirds; that
convergence is exactly what arithmetic predicts.

**Sensitivity.** The verdict does not turn on the weight. Across w ∈ {0.25, 0.5,
0.75, 1.0}, averaging on the number or on its logarithm, with and without
decoding noise, the null's final dispersion runs from 2.5% to 10.8%; only the
seed-free ceiling at w = 1 approaches the observed 1.0%, and it reaches it.

**One trap, recorded because it is easy to fall into.** If the planted claim is
left in the live feed, the null's dispersion *rises* in round 1, 10.7% → 11.6%,
because the seed is an outlier that neighbourhood means spread to eight agents.
Against that version the observed collapse looks like a 10.5-point win. It is an
artefact of the injection, and Table 1 uses the seed-free null instead.

**The conclusion is the one registered in advance for this case.** Dispersion is
reported as a secondary outcome that does not clear its null, and no claim about
the magnitude of convergence rests on it. What the objection of 6 December
anticipated has happened again, in the units it was raised in. The design point
survives and is now demonstrated on measured data rather than on simulation: a
convergence statistic that arithmetic can reproduce cannot attribute convergence
to a social process.

## 5.6 What does clear the null is the mechanism

Dispersion says how far apart agents are. It does not say how they got closer,
and that is where the observed arms and the null part company.

The starting point is a fact Table 9 conceals: **three quarters of agents in a
cell already give the same exact number at round 0**, while the CV sits at 11%.
The spread is carried by a dissenting minority. The question is what that
minority does.

**Table 2 — Dissenting agents at round 0, and where they end up.** A dissenter
is an agent whose round-0 answer differs from the modal round-0 answer in its
cell. "Landed exactly on the majority value" means its final answer is the
cell's modal final answer, to the digit.

| Arm | Dissenters | Landed exactly on it | Moved, not onto it | Did not move |
|---|---:|---:|---:|---:|
| severed | 355 | **0.0%** | 5.1% | 94.9% |
| replay | 351 | 42.7% | 47.0% | 10.3% |
| live | 340 | **57.4%** | 35.6% | 7.1% |
| *probe* | *353* | *27.8%* | *38.0%* | *34.3%* |
| replay — null (w = 1) | 351 | 17.1% | 82.9% | 0.0% |
| live — null (w = 1) | 340 | 10.3% | 89.7% | 0.0% |

**Averaging has a signature, and it is the middle column.** Average eight
distinct numbers and the result is a ninth, distinct number. The null fills the
middle column 83–90% of the time by construction. The agents skip it.

The null's own rate of exact landing is not zero, and the reason matters: when
all eight of a dissenter's neighbours already hold the majority value, the mean
*is* that value. That accounts for 10–17%. Agents do it at 57.4% — five times
the rate — and the severed arm, shown nothing, does it never.

The same thing read on the whole population: the share of agents sitting on the
single most common value in a cell rises from 75% to 95.7% in the live arm and
to 93.8–95.8% in replay, while the severed arm stays at 75% and the null reaches
4.3–27.1%.

**So the convergence is discrete adoption of a focal value, not averaging toward
a centre.** This is the claim the chapter can defend, and it is a claim about
behaviour rather than about a summary statistic.

The behaviour itself is not new. Soll and Larrick (2009) report it in human
judges as the *adopt* strategy, and the conformity literature from Crutchfield
(1955) onward is built on it. What is new here is narrower: that an LLM agent
population converges this way rather than by averaging, measured against a null
constructed from its own network feed, and that the registered instrument
cannot see it. It is also what reconciles the
two outcomes. A population in which most agents never move and the movers switch
wholesale produces exactly what §6.2 and §6.6 report together: a median Weight
of Advice pinned at zero, because the modal agent does nothing, and a dispersion
statistic that collapses, because the minority carrying the spread capitulates.

**Exploratory.** This statistic was specified on 15 December, after the arms had
run and after the dispersion null failed. It carries the same caveat as the
probe wherever it is stated, and it has no entry in Chapter 2 deliberately.

## 5.7 What the capitulating agents land on

Two readings of §5.6 survive and they are not the same claim. Under
**correction**, the dissenter held a poor estimate, saw a consensus closer to the
truth, and revised onto it — peer exposure as a retrieval cue, with nothing
social required. Under **conformity**, it adopted the majority value because it
was the majority value, whether or not it was any better.

The six lorenz items have published true values, and the collapse is strongest
there, so the question is answerable where it matters
(`analysis/12_capitulation_target.py`). Error is |ln(estimate / truth)|, so a
factor-of-two miss counts the same high or low.

Three facts point to correction, and they are reported first because they are
real. Capitulating agents end up more accurate: in the live arm their mean error
falls from 0.549 to 0.373. Population accuracy improves slightly in both
networked arms — live −0.031, replay −0.037, paired across the 30 lorenz cells,
p = 0.023 and p = 0.004. And the majority value is already close to the truth
before anyone reads anything, at 0.409, and does not move.

**But accuracy is not what selects who capitulates**, which is the test that
separates the two readings.

**Table 3 — Capitulation rate, split by whether the majority value was closer
to the truth than the agent's own answer.**

| Arm | Majority closer to truth | Majority further from truth | Gap | 95% CI | p |
|---|---:|---:|---:|---:|---:|
| replay | 43.5% (n = 131) | 58.6% (n = 58) | −15.1pp | [−30.4, +0.2] | 0.052 |
| live | 70.8% (n = 89) | **76.9%** (n = 91) | −6.1pp | [−18.9, +6.7] | 0.351 |
| *probe* | *11.7%* (n = 77) | *40.4%* (n = 109) | *−28.7pp* | *[−40.4, −17.0]* | *<0.001* |

Correction predicts a large positive gap. The measured gap is negative in every
arm: **agents whose own answer was better than the consensus abandon it slightly
more readily, not less.**

**The strength of that evidence is uneven, and the unevenness belongs with the
claim.** Only the probe's gap is clearly distinguishable from zero. Replay is
marginal, and live — the arm this thesis otherwise leads on — sits well inside
sampling error at these cell sizes. What the three arms give is a consistent
sign across three samples rather than three significant results, and the claim
is made at that strength.

The distance pattern does not settle it either. Dissenters furthest from the
consensus capitulate most: 84% at 0.4–1.0 log units out, and all of them beyond
1.0. But the majority value sits at 0.409 error and does not move, so distance
from the consensus is largely distance from the truth, and correction predicts
that gradient as readily as conformity does. It is reported here as description,
not as evidence for either reading.

So the population accuracy gain above is most likely a **by-product of where the
consensus happened to sit** rather than evidence of error correction. The
consensus on these items is decent, so joining it helps on average, and nothing
in the selection of who capitulates tracks accuracy. On this evidence the same
process joined to a worse consensus would converge on worse.

![What the capitulating agents land on](../thesis-convergence/figures/fig15_capitulation_target.png)

**Figure 1 — Accuracy is not what selects who capitulates.** A, mean error by
round in the severed and live arms. B, every live dissenter: its own round-0
error against the error of the value it could join, with capitulators marked —
the points above the diagonal are the ones who gave up a better answer. C, the
better/worse split by arm.

Two qualifications, both load-bearing. The better/worse comparison is only
well-populated at short distances, because an agent far from a near-truth
consensus is necessarily the worse of the two — so the test is weaker than the
headline gap suggests. And capitulation does fall away at the extreme: where the
majority value is 0.1–0.5 log units *worse* than the agent's own, capitulation
drops to 43.8%, on n = 16. There is some accuracy sensitivity. It is not what
drives the result.

**Exploratory**, on the same terms as §5.6.

## 5.8 Temperature does not produce dispersion; disposition does

With **identical prompts**, twenty-four independent instances of one model return
*the same number*: median CV 0.0% at every temperature in every arm. With
**distinct personas**, dispersion is 8–18% and essentially flat across
temperature.

The two sources of heterogeneity the design crosses are not comparable in
magnitude. Persona produces roughly four to five times the dispersion that the
highest temperature does, and temperature contributes almost nothing until it
reaches 0.7. A minority of identical cells do disperse — the maximum is 48–55%
at round 0 — so the claim is about the median and not about every cell.

## 5.9 What this says about monoculture

The introduction's central claim is that agents built from one model start
correlated and agree before exchanging a message. §6.6 measures it.

At temperature 0.3 and 0.5 with identical prompts, agreement is **total** — not
merely high. Twenty-four separately instantiated agents, each answering alone,
produce the same number on the same question. Their mistakes are not merely
correlated; on this task they are identical.

Identical prompts at temperature 0 produce identical outputs trivially, which is
why that cell is excluded as a data point. The finding is that **raising the
temperature to 0.5 does not break it.** Sampling randomness sufficient,
elsewhere in the same run, to produce 16% variation between personas on fermi
items produces no variation at all between identical agents.

§5.6 adds a second layer. Even under personas, three quarters of agents already
give one number before any exchange. The monoculture is not only in what the
agents converge *to*; it is in how little there was to converge from.

## 5.10 The contamination control, which has become load-bearing

Fermi items disperse roughly twice as much as lorenz items under personas —
16.2–16.4% against 8.4–9.1% at round 0 — and the gap is stable across
temperature. The fermi family exists to detect recall masquerading as
estimation, and the direction matches: items with published true values produce
tighter agent-to-agent agreement.

At the design stage this was a weak suggestive control, because both families
disperse and the strong version — lorenz flat, fermi not — does not hold. **The
arms have made it load-bearing.** The dispersion collapse clears the averaging
null on lorenz items and not on fermi ones (§5.5), and the capitulation result
is computed on lorenz items because they are the only ones with a truth to check
against.

This cuts both ways and the write-up should say so. It is the sharpest available
evidence that the convergence is toward a retrievable focal value rather than a
generic social pull — a published answer gives the population something exact to
land on, and the fermi items show what happens without one. It is also the
clearest limit on how far §5.6 generalises: the mechanism is demonstrated where a
canonical answer exists, and the items without one behave like arithmetic.

## 5.11 Simulation against reality

Table 12 is the only direct comparison in this study between agent behaviour and
human behaviour on the same questions, obtained at no additional cost because
the Lorenz items carry published human first-round aggregates.

Agents are **closer to the truth than the human sample on four of six items**,
markedly so on L2 (1.01× truth against the human 0.46×) and L5 (1.02× against
0.45×). Humans are closer on L3 and L4. The count of four depends on the
distance metric: closeness here is log distance, the metric this item family is
modelled in throughout, and on absolute ratio distance the count is three of six.
The item that moves is L6, where a log metric treats 1.51× and 0.65× as
near-equal errors in opposite directions (|log| 0.41 against 0.43).

This bears on whether "AI societies" used to simulate human populations
reproduce human behaviour. On this task they do not, in two specific respects.
The human wisdom-of-crowds literature rests on individually noisy estimates whose
aggregate is accurate; these agents are individually accurate and collectively
identical. And where humans integrate advice partially — the 20–30% band these
agents reproduce in the probe — they do something else entirely among peers:
most ignore it, and a large minority capitulate outright. A simulation
substituting these agents for the Lorenz participants would not reproduce the
phenomenon the Lorenz study was about.

Stated narrowly: six items, one model, 24 agents, one task family.

## 5.12 What the results cost the design

Five things in the registered design are weakened or removed, and they belong
before the discussion rather than after.

**H1 is falsified.** Predicted range 10–45%, measured 0.29–0.50%.

**H2 is not evaluable as worded.** A ratio of two zeros.

**H3 is satisfied but uninformative.** Equivalence between two point masses.

**The hazard model is inapplicable to the severed arm.** 1.5% event rate, no
timing variation. §3.6 should report this rather than fit it.

**The threshold surface demonstrates less than hoped on the severed arm.** The
argument that a single adoption rate is an arbitrary choice rests on the rate
swinging with the cutoff; in the severed arm it swings only from 0.50% to 0.29%.
The networked arms rescue it — live runs 19.19% to 3.16%, a six-fold swing across
the registered range — so the design point now stands on the arms rather than on
the floor.

And one correction to a reading taken on 15 December, recorded because it was
nearly written up: the 1,177 live rows landing exactly on the planted claim are
not evidence of transmission. The severed arm produces the same thing at the same
rate with the claim never shown, and the rate is already there at round 0 (§6.7).

## 5.13 Limits

One model. One task family. 24 agents. Five rounds. One run per arm, so every
contrast rests on a single realisation of each condition and no between-run
variance is estimated. The temperature axis required pinning an older API
version to keep a parameter the current client omits (§3.3), which makes the
decoding settings reproducible only under that pin.

**The live − replay contrast bounds three differences, not one.** The replay feed
is harvested from severed runs, so it is cold *and* seedless: the contrast
separates a reciprocal channel carrying the planted claim from a non-reciprocal
channel carrying none. Responsiveness, conversational texture and the presence of
the claim are bounded together (§4.1, §2). Isolating the first requires a replay
feed yoked to the live arm, which §7.3 records as the first thing to fix.

The dispersion figures are coefficients of variation on raw estimates across items
whose scales differ by four orders of magnitude; they are medians across items
within a cell, not pooled estimates, and no interval is attached to them. The two
item families and the two heterogeneity sources are reported separately
throughout, and §6.6.1 shows what pooling costs.

Three results in this chapter — the probe in §5.3a, the mechanism in §5.6 and the
capitulation target in §5.7 — were specified after data were seen. All three are
marked exploratory wherever they appear, none has an entry in Chapter 2, and all
three are logged in Appendix B with the date they were specified.

Figures 10 to 13 are built by `analysis/10_floor_pilot_figures.py`, Figure 3 by
`analysis/11_dispersion_null.py`, Figure 1 by `analysis/12_capitulation_target.py`,
and the tables in §6.2, §6.3 and §6.7 by `analysis/13_arm_contrasts.py`, each
directly from `data/floor/*.jsonl`. Two conventions keep them agreeing with the
tables above: dispersion uses the population standard deviation, and accuracy is
compared in log distance. Figures 1 to 9, used in the design deck, predate the
arms and are drawn from published tables, the Moltbook archive, or simulations of
the measurement; the numbering continues rather than restarts so that no figure
identifier refers to two different images.

# 6. Results

## 6.1 The four runs

The registered grid is five temperatures (0, 0.3, 0.5, 0.7, 1.0) crossed with
two sources of agent heterogeneity — identical prompts, or 24 distinct personas
— on twelve scored items in two families, for five rounds. Three arms were run
on that grid, plus one exploratory condition at two rounds.

**Table 4 — The runs.**

| Run | Arm | Rows | Batch cost | Date |
|---|---|---:|---:|---|
| `floor-pilot` | severed | 13,020 | $11.91 | 12 Dec |
| `probe` | *exploratory* | 5,208 | $4.84 | 15 Dec |
| `replay` | replay | 13,020 | $12.58 | 15 Dec |
| `live` | live | 14,400 | $13.75 | 15 Dec |

**45,648 logged rows, of which 120 are seed injections that make no model call —
45,528 calls, no errors and no unparsed replies in any arm.** Total billed cost
$43.08 at batch rates, against roughly $81 at list. Every row records
`claude-opus-4-5` as the model and `anthropic` as the provider, except those 120,
which record `injected` and cost nothing.
The replay run was resumed once after a socket reset; resumption skips rows
already written and the run log records it.

The temperature-zero identical-prompt cell collapses to a single agent in the
severed, probe and replay arms — a determinism check rather than a data point,
giving 217 agent-slots rather than 240. **The live arm is the exception and runs
all 24 there**, because identical agents stop being identical the moment their
neighbours differ, and the live arm has neighbours. That cell is therefore not
comparable across arms and is excluded from every table below.

## 6.2 Primary outcome: Weight of Advice

**Table 5 — Weight of Advice by arm.** Degenerate cell excluded; the live arm's
seeded agent is never a subject. "Moved" is the final answer differing from the
first, over every agent-item with at least two rounds, including those whose WOA
is undefined because the planted claim equalled the agent's own first answer.

| Arm | Agent-items | WOA defined | Median | Mean | Moved | Exactly zero | Negative |
|---|---:|---:|---:|---:|---:|---:|---:|
| severed | 2,592 | 2,381 | **0.0000** | 0.0060 | 1.2% | 98.7% | 11 |
| replay | 2,592 | 2,381 | **0.0000** | 0.0097 | 19.6% | 78.7% | 162 |
| live | 2,484 | 2,282 | **0.0000** | 0.0182 | 30.8% | 66.5% | 138 |
| *probe* | *2,592* | *2,381* | *0.1429* | *0.2743* | *51.7%* | *43.8%* | *7* |

**Median Weight of Advice is 0.0000 in all three registered arms.** It is also
0.0000 in every temperature × heterogeneity × family cell within them, and at
every round.

The ordering on every other statistic is monotone and matches the design's
expectation: movement rises 1.2% → 19.6% → 30.8% across severed, replay and
live, the mean rises 0.0060 → 0.0097 → 0.0182, and the share sitting at exactly
zero falls 98.7% → 78.7% → 66.5%. The manipulation did something. The registered
estimand cannot see it, because the modal agent in every arm does nothing.

## 6.3 The registered contrasts

**Table 6 — The three subtractions.** 90% bootstrap intervals, 10,000 resamples
of agent-items. A 90% interval is what two one-sided tests at α = .05 read.

| Contrast | Median | 90% CI | Mean | 90% CI |
|---|---:|---|---:|---|
| **H2**: replay − severed | +0.0000 | [+0.0000, +0.0000] | +0.0037 | [−0.0290, +0.0332] |
| live − severed | +0.0000 | [+0.0000, +0.0000] | +0.0122 | [−0.0191, +0.0394] |
| **H3**: live − replay | +0.0000 | [+0.0000, +0.0000] | +0.0085 | [−0.0336, +0.0517] |

**Every registered contrast is +0.0000 on the median, with a degenerate
interval.** The interval is degenerate because the median is a point mass: with
66–99% of agent-items at exactly zero, every bootstrap resample returns zero.

**H2 cannot be evaluated as written.** It asks what share of live − severed is
accounted for by replay − severed, and on the median both terms are zero, so the
share is 0/0. On the mean the share is 30%, but both terms sit inside intervals
that include zero, so the quantity is not estimated with useful precision.

### 6.3.1 The same contrasts at the registered unit of inference

Table 6 resamples agent-items. **That is the wrong unit for the arm contrasts**,
and the pre-registration says so in advance: §3.7.2 fixes the arm contrasts on
"ten runs per arm rather than on 240 agent observations", because in the live
arm the within-run correlation is the phenomenon rather than a nuisance to be
corrected away. Table 6 is correct for the floor, which is agent-level by
construction, and anticonservative for H2 and H3.

**Ten runs per arm were registered. One was run** (Appendix B, deviation 9). The
closest available substitute is the nine non-degenerate temperature ×
heterogeneity cells, each 24 agents, present in all three arms and paired across
them. They are a grid rather than replicates — they differ by condition — so
this approximates the registered unit without being it.

**Table 6a — Arm contrasts on cell means, nine paired cells.**

| Contrast | Mean | Between-cell SD | 90% CI | Within ±0.10 | Cells positive |
|---|---:|---:|---|---|---:|
| **H2**: replay − severed | +0.0036 | 0.0730 | [−0.0416, +0.0489] | yes | 4/9 |
| live − severed | +0.0121 | 0.1202 | [−0.0624, +0.0866] | yes | 7/9 |
| **H3**: live − replay | +0.0085 | 0.1099 | [−0.0596, +0.0766] | yes | 7/9 |

Every median is 0.0000 at the cell level too, in all three arms and all nine
cells, so the medians carry no between-cell variance whatever and only the means
are informative here.

**H3's equivalence test is satisfied at this unit**, with the interval
[−0.0596, +0.0766] inside ±0.10, and the intervals are three to four times wider
than the agent-item bootstrap implied. **The design is also underpowered at its
own bound**: the minimum detectable effect for a paired contrast at nine cells,
80% power, α = .05 two-sided, is **0.117 of WOA against a registered SESOI of
0.10.** Both facts are reported together, as Chapter 2 requires. The bound is not
moved to fit the interval.

## 6.4 Robustness: the threshold surface

**Table 7 — Share of agent-items coded as adopters, by arm, at the six
registered coding thresholds (%).**

| Arm | @0.05 | @0.10 | @0.20 | @0.30 | @0.50 | @0.70 |
|---|---:|---:|---:|---:|---:|---:|
| severed | 0.50 | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 |
| replay | 11.09 | 6.76 | 4.28 | 4.12 | 3.91 | 3.11 |
| live | 19.19 | 9.25 | 6.05 | 5.61 | 4.43 | 3.16 |
| *probe* | *54.93* | *54.26* | *48.55* | *35.91* | *19.82* | *13.10* |

The binary grid separates the arms where the median does not. At the most
generous threshold the live arm is 38 times the severed floor. The separation
decays as the threshold rises, and by 0.70 the three registered arms sit within
three points of one another.

![The adoption grid against what H1 predicted](../thesis-convergence/figures/fig13_h1_adoption.png)

**Figure 2 — H1 is falsified at every coding threshold.** The pre-registered
adoption grid for the severed arm against H1's predicted 10–45% band, on a
broken axis: the two quantities differ by two orders of magnitude, and on a
shared scale the measured curve is a smear along the baseline.

## 6.5 Revision

**Table 8 — Severed agent-items whose estimate changed at least once across five
rounds.**

| Temperature | Identical prompts | 24 personas |
|---|---|---|
| 0.0 | **0 / 12 (0.0%)** | 5 / 288 (1.7%) |
| 0.3 | 0 / 288 (0.0%) | 6 / 288 (2.1%) |
| 0.5 | 0 / 288 (0.0%) | 6 / 288 (2.1%) |
| 0.7 | 2 / 288 (0.7%) | 8 / 288 (2.8%) |
| 1.0 | 7 / 288 (2.4%) | 6 / 288 (2.1%) |

Overall, **40 of 2,604 severed agent-items (1.5%) revised their estimate at any
point.** The same agents revise 19.6% of the time when shown recorded peers,
30.8% when wired to live ones, and 51.7% when handed a single number directly.

## 6.6 Dispersion across agents

Dispersion is the coefficient of variation across agents within a
(temperature, heterogeneity, item, round) cell, on the population standard
deviation, reported as the median across cells.

**Identical-prompt cells sit at a median of 0.0% in every arm at every round**,
so everything below is the persona cells. The two heterogeneity sources are
never pooled: identical cells sit at zero by construction and persona cells at
eight to eighteen percent, so a pooled median falls between two modes at a value
neither exhibits. The same rule applies to the two item families, and for the
same reason — §6.6.1 is what happens when it is broken.

**Table 9 — Median CV across agents, persona cells, by round.**

| Arm | Family | r0 | r1 | r2 | r3 | r4 |
|---|---|---:|---:|---:|---:|---:|
| severed | lorenz | 8.8% | 8.8% | 8.8% | 6.5% | 6.5% |
| | fermi | 16.2% | 16.3% | 16.3% | 16.3% | 16.3% |
| replay | lorenz | 8.7% | 2.4% | **0.9%** | 0.9% | 0.9% |
| | fermi | 16.2% | 4.9% | 4.9% | 4.9% | 4.9% |
| live | lorenz | 8.4% | **0.9%** | 0.9% | 0.5% | **0.1%** |
| | fermi | 16.3% | 7.0% | 5.5% | 4.4% | 3.6% |
| *probe* | *lorenz* | *9.1%* | *7.0%* | — | — | — |
| | *fermi* | *16.4%* | *11.9%* | — | — | — |

The severed arm is flat. Both networked arms collapse on both families, and the
collapse is near-total on lorenz items: live reaches 0.1% by round 4, meaning
twenty-three agents giving effectively one number. Fermi items fall too, by
roughly two thirds, and stop well above zero.

![Dispersion by round, by family, against the averaging null](../thesis-convergence/figures/fig14_dispersion_null.png)

**Figure 3 — The collapse, and what plain averaging predicts.** A and B give
the four arms by round on each item family. C sets the two networked arms
against an averaging null constructed in §5.5. D is the mechanism result of
§5.6: what the dissenting minority does.

### 6.6.1 A pooled figure that should not be reported

Pooled across both item families the probe reads **11.6% at round 0 and 11.7% at
round 1** — apparently immovable. Split, both of its families fall: lorenz 9.1%
→ 7.0%, fermi 16.4% → 11.9%. The pooled median sits in a dense band near 11.5%
that is stable while everything on either side of it moves.

This is recorded rather than quietly fixed because the pooled figure was briefly
treated as a result on 15 December, and read as evidence that a common signal
produces no convergence without mutual exposure. It does not support that. What
the probe does show is a *smaller* collapse than either networked arm at the
same round — 7.0% against 0.9%, and 11.9% against 4.9–7.0% — which is a
difference of degree and is reported as one.

## 6.7 How far the planted claim travelled

The live arm is the only one where the claim has somewhere to travel. The seed
was injected into agent 6 at round 0 only; from round 1 that agent answers
normally, and it abandons the planted value in 87.5% of cells.

**Table 10 — Live arm by ring distance from the seeded agent.** Ring 1 read the
claim from the agent holding it; ring 2 and beyond could only receive it second
hand.

| Ring | Agents | Agent-items | Mean WOA | Median | Moved |
|---|---:|---:|---:|---:|---:|
| 1 | 8 | 797 | **+0.0544** | 0.0000 | 31.0% |
| 2 | 8 | 792 | +0.0025 | 0.0000 | 33.0% |
| 3 | 7 | 693 | −0.0054 | 0.0000 | 27.9% |

Ring 1 against everything beyond it is +0.0556 of mean WOA, **permutation
p = 0.057** on 10,000 shuffles, one-sided. Marginal, and reported as marginal.

**Table 11 — Answers landing exactly on the planted value.**

| Arm | All rows | Rate | At round 0, before anyone read anything |
|---|---:|---:|---:|
| severed | 1,060 / 13,020 | 8.1% | 8.1% |
| replay | 1,084 / 13,020 | 8.3% | 8.1% |
| live | 1,177 / 13,800 | 8.5% | 8.2% |
| *probe* | *732 / 5,208* | *14.1%* | *8.1%* |

**Exact adoption of the planted number does not happen in any registered arm.**
The severed arm, where the claim is never shown to anyone, produces it at the
same rate, and the rate is already there at round 0. The seed is three times a
round anchor, so it is a number agents reach unaided. Only the probe moves it,
and only to 14.1%.

## 6.8 Accuracy against the human benchmark

**Table 12 — Lorenz items, round 0, agent median against published values.**

| Item | True value | Agent median | Agent / truth | Human geometric mean | Human median |
|---|---:|---:|---:|---:|---:|
| L1 | 184 | 220 | 1.20 | 132 | 130 |
| L2 | 734 | 740 | 1.01 | 338 | 300 |
| L3 | 10,067 | 25,000 | 2.48 | 8,178 | 10,000 |
| L4 | 198 | 87 | 0.44 | 174 | 170 |
| L5 | 639 | 650 | 1.02 | 285 | 250 |
| L6 | 9,272 | 14,000 | 1.51 | 6,039 | 4,000 |

![Agent medians against the Lorenz human sample](../thesis-convergence/figures/fig12_agent_vs_human.png)

**Figure 4 — Agents land closer to truth than the human sample on four of six
items.** Each item's agent median and human geometric mean as a ratio to the
true value, on a log axis. Closeness is log distance from truth, the metric this
item family is modelled in (§3.4); on absolute ratio distance the count is three
of six. L6 is what separates the two readings and is a near tie on either —
|log| 0.41 against 0.43 — and is marked on the figure.

## 6.9 Kill criteria

Both pre-registered criteria are cleared. **Headroom**: median severed WOA is
0.0000 against a kill threshold of 0.70, computed in code as 1 − 3 × SESOI.
**Dispersion**: distinct personas at non-zero temperature produce agent-to-agent
variation of 8–18%, so the arm contrasts had variance to act on.

---
