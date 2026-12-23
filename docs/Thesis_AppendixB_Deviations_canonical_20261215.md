# Appendix B — Pre-registration and deviations log

*Compiled 15 December 2026. The pre-registration itself is
`Thesis_S3-8_PreRegistration_canonical_20261205.md`, dated 5 December 2026 and
written before any model call. This appendix carries it in full and records,
in date order, every departure from it.*

---

## B.1 What was registered, and when

The registered design was fixed on **5 December 2026**. No model call had been
made on the study grid at that point; the first was on 12 December. The
registered content is the outcome measure (Weight of Advice toward a planted
claim, median primary, the adopted@x grid as robustness), the three arms
(severed, replay, live), the three hypotheses in Chapter 2, the smallest effect
size of interest (10 points of WOA, anchored to the 20–30% advice-weight band in
the human advice-taking literature), the kill
criterion (median severed WOA above 0.70, implemented in code as 1 − 3 × SESOI
so that the registration and the implementation cannot drift apart), and the
rounds rule (the first round where the round-over-round rise in median WOA falls
below two points, with a floor of three rounds and a cap of five).

## B.2 Deviations, in date order

Each entry records what changed, when, why, and whether data existed at the
time. That last column is the one that matters: a change made before data is a
design decision, and a change made after it is a deviation that has to be
labelled.

### 1. Outcome variable replaced — 6 December 2026, before any data

Dispersion across agents (coefficient of variation) was the original primary
outcome. It was replaced by Weight of Advice.

**Why.** An averaging null showed that mechanical DeGroot averaging, with no
social process of any kind, reproduced 81–85% of a connected arm's dispersion
reduction in the October formulation and 62–95% in the December port. A
convergence statistic that arithmetic reproduces cannot attribute convergence to
a social process, so "the connected arm converged" would have been a finding
that averaging satisfies on its own.

**State of the data.** None existed. This is a design decision, not a deviation,
and it is recorded here because dispersion is reported again in §6.6 and §5.5
and the reader is entitled to the sequence.

### 2. §3.8.1a's rising-floor claim withdrawn — 7 December 2026, before any data

The pre-registration asserted that the severed floor "rises mechanically with
the number of rounds", and both the rounds rule and a coupling to the kill
criterion were built on it.

**Why.** The averaging null does not produce a rising floor: symmetric averaging
with symmetric noise leaves the median flat. The claim was withdrawn and the
rounds rule was given a floor of three rounds, which it needs once the rise it
was keyed to is known not to exist.

**Confirmed by data on 12 December.** Median severed WOA is 0.0000 at every
round.

### 3. Graph degree fixed at 8 — 7 December 2026, before any data

Registered as a ring lattice without a degree. Fixed at degree 8 on twenty-four
agents,
giving a diameter of three, so that a single seed can reach every agent within
the five rounds the design allows. At degree 4 the diameter is six and agents
never reached would sit at the floor by construction.

### 4. The probe condition — specified 15 December 2026, AFTER the floor result

**Exploratory. Not registered. Reported in §5.3.**

Each agent answers, then sees the seeded claim once, presented as another
participant's answer. No network. Two rounds, 5,208 calls, $4.84.

**Why, and why after.** The severed floor came back at zero. One reading would
have hollowed that out — that these agents do not revise at all, so the floor
describes a frozen model rather than an independent one. Nothing in the
registered design separates the two. The probe does, and it could not have been
specified earlier because the result it answers did not exist.

**How it is reported.** As exploratory, everywhere, with the date it was
specified. It has no entry in Chapter 2 and must not acquire one: writing a
hypothesis for a condition whose result is already known is the thing
pre-registration exists to prevent.

### 5. H3's wording corrected — 15 December 2026, before any contrast was computed

The registered test is unchanged: live − replay, two one-sided tests, ±10 points
of WOA. What changed is the **description of what that contrast contains.**

An earlier formulation read "responsiveness adds little", implying the contrast
isolates the ability to be answered. It does not. The replay feed is harvested
from severed runs, so it is cold *and* seedless, and the contrast bounds three
differences together: the ability to be answered, the conversational texture of
messages produced inside a conversation, and the presence of the planted claim
in what is read.

**State of the data.** The replay and live arms were still running. No contrast
had been computed. This is a correction to the write-up, not an amendment to the
test, and the sequence is recorded here so that can be checked.

### 6. The dispersion null re-run in dispersion units — 15 December 2026, AFTER all arms

**Reported in §5.5. `analysis/11_dispersion_null.py`.**

Deviation 1 retired dispersion on an averaging null stated in dispersion units.
When all three arms came back null on Weight of Advice while dispersion
collapsed from 11% to 1%, dispersion was reconsidered — which required putting
it back through the same null, now against measured data rather than simulation.

**Why this is a deviation and not simply an analysis.** The outcome being
re-examined was retired by a decision recorded before data existed, and it is
being revisited because the registered primary came back null. That is the
circumstance in which outcome-switching happens, so the order of reporting is
fixed against it: Weight of Advice stays primary, is reported first and in full
in §6.2–§6.3, and dispersion appears afterwards as a secondary carrying its
history in the sentence that introduces it.

**Result.** The collapse does not clear the null. Plain averaging over the same
wiring reaches the same place one to two rounds later, and averaging explains
70–83% of the observed collapse on a percentage-point measure, 43–59% on a ratio
scale. Dispersion is reported as a secondary outcome that fails its null, and no
claim in the thesis rests on its magnitude.

### 7. The mechanism statistic — specified 15 December 2026, AFTER all arms

**Exploratory. Reported in §5.6.**

The share of round-0 dissenters whose final answer is the cell's modal final
answer, to the digit, against the same quantity computed on the averaging null.

**Why, and why after.** It was specified in response to deviation 6. Once the
dispersion collapse failed its null, the question became whether anything in the
data distinguishes the observed arms from averaging, and the discrete signature
is what does: averaging lands on an interior value and these agents land on the
terminal modal estimate exactly.

**How it is reported.** Exploratory, with the date, wherever it appears. No entry
in Chapter 2.

### 8. The capitulation target — specified 15 December 2026, AFTER all arms

**Exploratory. Reported in §5.7. `analysis/12_capitulation_target.py`.**

Whether the value adopted in deviation 7 is closer to the published truth than
the answer the agent gave it up for, and whether that predicts who capitulates.

**Why, and why after.** Deviation 7 leaves two readings open — correction and
conformity — and they are different claims. The test separating them is
computable from data already collected, on the six lorenz items that carry
published truths.

**How it is reported.** Exploratory, with the date. No entry in Chapter 2. The
test separates the two readings only weakly, and §5.7 reports the intervals: the
gap carries the same sign in all three arms but is distinguishable from zero
only in the probe.

### 9. One run per arm instead of ten — the confirmatory stage was not run

**The largest deviation in this log. Reported in §6.3.1 and §5.4.**

The registration fixes **"Replicates: ten runs per arm, run as the unit of
inference for the arm contrasts"**, with ten as a minimum rather than a target:
§3.7.3a sets the confirmatory number by a rule, the smallest N not fewer than
ten whose minimum detectable effect for the arm contrasts falls at or below ten
points of WOA, computed from the between-run standard deviation measured in the
pilot.

**What ran is one sweep per arm.** Each sweep covers the full temperature ×
heterogeneity grid, so there are nine non-degenerate cells of twenty-four agents
in each
arm — but those cells differ by condition and are a grid, not replicates of one
condition. There is one realisation of each arm.

**Consequences, all of which are reported rather than worked around.**

- The confirmatory stage of the study was never run. What exists is the pilot.
- §3.7.3a's rule cannot be evaluated: with one run per arm the between-run
  standard deviation it is keyed to does not exist.
- The arm contrasts are reported at the cell level, nine paired cells, as the
  closest available substitute for the registered unit (§6.3.1). Agent-item
  intervals are also reported, marked as anticonservative for H2 and H3, and are
  correct only for the agent-level floor.
- **The study is underpowered at its own bound.** The minimum detectable effect
  for a paired contrast at nine cells is 0.117 of WOA against a SESOI of 0.10.
  Chapter 2 fixed the response to this case in advance: report the observed
  interval, do not move the bound.

**Why.** Budget. §3.7.4 costs ten runs per arm at five rounds at 43,200 calls
per arm; the four runs that exist total 45,648 rows across all arms, at $43.08.
The registered replication is roughly a ten-fold increase on what was spent.

**What this does not affect.** The floor is an agent-level quantity by
construction and is not subject to this (§3.7.2); the dispersion and mechanism
results in §5.5–§5.7 are computed per cell and reported per cell, and the
averaging null is yoked cell by cell to the same data, so none of them rests on
treating one run as ten.

## B.3 Two readings withdrawn after being recorded

Both were taken on 15 December and corrected the same day, before either reached
a chapter. They are recorded because the chapters now state the opposite.

**The on-claim count is not transmission.** 1,177 rows in the live arm end on the
planted value exactly, and this was briefly read as transmission reaching a
minority and stopping. The severed arm, where the claim is shown to nobody,
produces the same thing at the same rate — 1,060 rows, 8.1% — and the rate is
already 8.1–8.2% at round 0, before any agent has read anything. The seed is
three times a round anchor, so it is a number agents reach unaided. §6.7 reports
it as a base rate.

**The probe's dispersion does move.** Pooled across item families the probe reads
11.6% at round 0 and 11.7% at round 1, which was read as a common signal
producing no convergence without mutual exposure. Split by family, both families
fall — lorenz 9.1% → 7.0%, fermi 16.4% → 11.9%. The pooled median sits in a dense
band that is stable while everything around it moves, which is precisely the
artefact the no-pooling rule exists to prevent. §6.6.1 reports it.

## B.4 Standing rules that were not deviated from

Recorded so that the absence of an entry is informative rather than ambiguous.

- **The median leads on Weight of Advice**, with the adopted@x grid as
  robustness. Settled 1 December, unchanged.
- **SESOI is 10 points of WOA**, anchored to the human advice-taking literature
  and recorded at the time as Soll & Larrick. The 20–30% advice-weight band is
  reported in Bonaccio and Dalal's (2006) review, which is what §3.2 cites; Soll
  and Larrick (2009) supply the discrete revision strategies behind the choice of
  the median, not the band. Settled 5 December, unchanged, and never moved to fit
  an observed interval.
- **The kill criterion is computed, not restated** — 1 − 3 × SESOI in
  `harness/code_floor.py` — so the registered threshold and the implemented one
  cannot drift.
- **The rounds rule** fired as specified.
- **Temperature was swept and came back flat.** This is a measured null, not an
  open question, and it is reported as one.
- **No hypothesis was deleted.** H2 could not be computed as worded and is
  reported in Chapter 2 and §5.4 as not evaluated, with the re-specification it
  needs recorded in §7.2.
