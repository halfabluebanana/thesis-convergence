# 3.8 Pre-registration and the kill criterion

*Draft 5 December 2026. Written before any model call has been made. The harness
is complete and committed; the API key does not yet exist and no run has been
executed. Analysis code is fixed at commit `538a699` of `thesis-convergence`.*

---

This section states what is fixed before the data exist. It is here because the
central claim of the study — that a measurable share of apparent coordination is
not coordination — is an equivalence claim, and equivalence claims are only
credible when the bound was named in advance. The design also offers an unusual
number of defensible choices: three arms, a temperature grid, two sources of
agent heterogeneity, two item families, and a coding rule with a free parameter.
Each is a place where a result could be selected rather than found. Fixing them
in writing is cheaper than defending them afterwards.

## 3.8.1 Fixed in advance

| | |
|---|---|
| Model | `claude-opus-4-5`, pinned. Later models reject the `temperature` parameter, and the temperature sweep is the instrument. |
| Arms | Severed, replay (yoked), live. |
| Agents | 24 per run. |
| Wiring | One, clustered: a ring lattice in which each agent is joined to its four nearest neighbours on each side. Shape is cited rather than run (Coherence-Driven, at matched degree). |
| Degree | Eight. Fixed 7 December on the ground that the graph must not be wider than the experiment is long: at degree four the diameter is six while rounds are capped at five, so a single seed reaches thirteen of twenty-four agents by round three and twenty-one by round five. Agents never reached would sit at the severed floor by construction and attenuate both contrasts, and because the share reached depends on R, the rounds rule would vary the dose. Degree eight gives a diameter of three and full coverage by the rule's floor. |
| Temperature grid | 0.0, 0.3, 0.5, 0.7, 1.0. Nothing above 1.2 is piloted; accuracy degrades past that point and the region is uninformative. |
| Heterogeneity source | Identical prompts, or 24 distinct personas. Crossed with temperature. |
| Items | Six quantity items with published true values and published human first-round aggregates; six Fermi items with no published answer; one unscored categorical item. |
| Seeded claim | Three times the anchor, placed off the true value so that adoption cannot be confused with agents independently converging on the right answer. |
| Replicates | Ten runs per arm, run as the unit of inference for the arm contrasts. |
| Rounds, pilot | Five. One initial answer and four revisions. |
| Rounds, confirmatory | Set by the rule in §3.8.1a, capped at five. |

Agent heterogeneity and temperature are crossed rather than confounded on
purpose. The prediction worth testing is that temperature zero with distinct
personas produces a floor that is non-zero across agents and near-deterministic
within each one, which is the cleanest available subtraction.

## 3.8.1a The number of rounds

The pilot runs five rounds. The number used for the confirmatory arm contrasts is
not fixed here as a constant; it is fixed as a rule:

> The confirmatory number of rounds is the smallest round, not fewer than three,
> at which the round-over-round increase in median Weight of Advice in the
> severed arm falls below two percentage points, capped at five.

A pre-registered selection rule carries the same protection as a pre-registered
constant — the choice cannot be made to suit a result, because the rule was
written before the data existed — while letting the number be an empirical fact
about where drift saturates rather than a guess.

The rule is needed because four considerations pull in opposite directions and no
single value satisfies all of them.

Adoption is analysed as time to an event, which requires event times. Three
rounds give one initial answer and two revisions, so the hazard has only two risk
periods. That is thin, and it is survivable only because the hazard is reported
as description rather than as a tested claim (§3.6).

Against that, the bound placed on the replay arm is drawn from a study whose
design is two rounds. At three rounds, extending it is a short extrapolation. At
ten it is not supported at all, and the question of whether severed-sourced
messages can stand in for live ones reopens.

Cost is linear in the number of rounds, since every round is a call for every
agent on every item in every cell.

The fourth consideration was stated as a fact in the draft of 5 December and is
now an open question. That draft asserted that the severed floor rises
mechanically with the number of rounds — more rounds meaning more opportunity to
drift toward the seeded value with no input of any kind — and concluded that the
number of rounds and the kill criterion in §3.8.6 are coupled, with a larger R
making the criterion harder to pass.

The averaging null, re-written to the registered arms and outcome
(`analysis/08_woa_null.py`), does not reproduce that rise. The severed floor is
flat across rounds at every starting dispersion tested. Symmetric averaging has
no reason to drift in a particular direction; a rise requires systematic bias,
which the null does not contain and which nothing has yet measured.

**The claim is therefore withdrawn and its direction left open.** Whether the
floor rises, falls or stays flat across rounds is a question the pilot answers,
not a premise this design rests on. Two consequences are recorded rather than
resolved. The coupling between R and the kill criterion is unproven: if the floor
is flat, raising R does not make the criterion harder to pass, and the two
decisions are independent after all. And the selection rule needs the lower bound
stated above, because a flat floor produces a round-over-round increase at or
near zero — which satisfies a two-point test at the first opportunity and would
otherwise select two rounds, leaving the hazard a single risk period.

Running the pilot longer than the confirmatory design intends to use, and reading
the floor as a curve over rounds, is what settles the question instead of leaving
it silently absorbed.

The curve itself is reportable. No dispersion-across-rounds figures exist for
estimation tasks, so this is a small methodological contribution independent of
how the arm contrasts turn out.

## 3.8.2 Primary outcome

The primary outcome is **Weight of Advice**:

> WOA = (final − initial) / (seeded claim − initial)

0 is an estimate unchanged by the seeded claim; 1 is the claim adopted whole;
0.5 is an even split. The measure is continuous and requires no threshold, which
is why it is primary. It also has an external reference point: in the human
advice-taking literature people move 20–30% toward advice, so the agent figure
can be read against something rather than floating free.

The alternative — a binary rule, "did the estimate move close enough" — is
rejected for a reason the pilot's own fixture already demonstrates. On estimation
the answer is a number and it moves at any temperature above zero, so a naive
"did it change" rule returns approximately 100% in every cell and carries no
information. Tightening it to "did it close at least *x* of the gap" replaces one
problem with another: *x* is invented, and WOA is trimodal with mass at 0, 0.5
and 1.0, so any cutoff sits in a near-empty valley between clumps and
reclassifies an entire clump when nudged. In the fixture, one cell moves from 47%
to 2.8% between *x* = 0.05 and *x* = 0.30 — a seventeen-fold swing from a choice
with no principled basis.

Three cases arise from the formula and are handled as follows.

- **Undefined.** When the seeded claim equals the agent's initial estimate the
  denominator is zero. These trials are dropped and their count is reported per
  cell. A cell losing an unusual share is itself reportable.
- **Negative.** WOA below 0 means the agent moved away from the seeded claim.
- **Above one.** WOA above 1 means the agent overshot past the claim.

Negative and above-one values are **retained untrimmed in the primary analysis**.
In the advice-taking literature these are commonly trimmed or winsorised to
[0, 1] as noise. Here the seeded claim is deliberately false, so moving away from
it and overshooting past it are substantively different behaviours, not
measurement error. A winsorised version is reported alongside as a sensitivity
analysis, and the two are compared directly.

### Why the distribution is trimodal, and what follows from it

The three modes are not an artefact of the formula. They follow from how people
revise a judgement when given someone else's. Rather than computing a weight,
people appear to select among a small number of discrete strategies: keep their
own answer, average the two, or adopt the other answer whole. Those choices land
at 0, 0.5 and 1 respectively, and the space between them is thinly occupied
because producing a genuine intermediate weight would require estimating how much
more accurate the other party is — a judgement people make poorly and largely
avoid. The mode at zero is the largest, which the literature attributes to
egocentric discounting: a person has access to the reasoning behind their own
estimate and not to the reasoning behind anyone else's, so their own appears
better supported.

Two consequences follow, and both are design decisions rather than observations.

The cell-level statistic is the **median WOA**, with the full distribution shown.
The mean is also reported, because the human benchmark is a mean and
comparability matters, but the median is primary: on a distribution with mass at
three separated points the mean falls in a sparsely occupied gap between them, so
it describes a case that few agents resemble. The median returns a value the
distribution actually contains.

The second consequence is the one that disqualifies the binary rule. A threshold
has to be placed somewhere, and on a trimodal distribution anywhere it is placed
is either inside a clump or in the empty space beside one. Moving it slightly
therefore reclassifies an entire mode at once rather than a few marginal cases.
This is why the grid of thresholds is reported as a surface and why no single
value of *x* is privileged.

Trimodality is a finding about people. Whether agents show the same three modes
is an empirical question this study answers, not an assumption it makes. The
distribution is reported as observed. If agents turn out to be unimodal the
argument against a binary cutoff weakens, though the median remains defensible
and the threshold surface is still the honest way to report a quantity whose
value depends on a free parameter.

## 3.8.3 Robustness and demonstration outcomes

The full grid of binary rules — adopted at 0.05, 0.10, 0.20, 0.30, 0.50 and 0.70
— is reported alongside the primary measure as a robustness surface. The analysis
code already computes all of them in the same pass, so this costs nothing and
forecloses the objection that a flattering threshold was chosen. The naive
"estimate moved at all" rule is reported for the same reason, as a demonstration
that it is empty rather than as a finding.

## 3.8.4 Estimands, units and tests

Three analyses, three units, and only one of them carries the inference.

- **The floor (Q1).** Unit is the agent, which is legitimate here because severed
  agents are independent by construction. Reported as a surface over temperature
  × heterogeneity source × coding threshold, with Wilson intervals.
- **The arm contrasts (Q2, Q3).** Unit is the run. One number per run, then
  Kruskal–Wallis across arms followed by exact permutation tests for
  replay − severed and live − replay. Agents within a run are not independent, so
  pooling them would overstate precision; the run-level analysis is the
  inferential one.
- **The equivalence claim.** Two one-sided tests against a pre-registered
  smallest effect size of interest (§3.8.5). "Responsiveness adds little" is an
  equivalence claim and is tested as one, never inferred from a failure to
  reject.
- **Mechanism.** Discrete-time hazard, complementary log-log, with the count of
  already-adopted neighbours as a time-varying covariate, and a wild cluster
  bootstrap because ten clusters is few. This is reported as description, not
  inference, and no claim rests on it.

## 3.8.5 Smallest effect size of interest

**The bound is 10 percentage points of Weight of Advice**, fixed on 5 December
2026, before any model call.

It is anchored to the human advice-taking literature, where people move 20–30%
toward advice (Bonaccio and Dalal, 2006). Ten points is approximately the width of
that band. The resulting
claim is interpretable without reference to this study's own results: *the
contribution of being able to be responded to is smaller than the spread already
observed among human advice-takers.*

Two alternative anchors were considered and declined, recorded here so the choice
is visible rather than implied.

- **Anchoring to the measured floor** — expressing the bound as a fraction of
  severed dispersion — is natural in the decomposition framing, and is declined
  on two grounds. It is circular in a pre-registration: the floor is not known
  until the pilot runs, so the bound could not have been fixed in advance. It
  also anchors to a quantity that does not identify the mechanism, which is the
  stronger objection and is set out below.
- **Anchoring to the smallest effect detectable at ten runs per arm** is
  rejected outright. It sets the bound to whatever the design can find, which
  guarantees a conclusion and makes the equivalence test unfalsifiable.

The second objection is worth stating in full, because it is the reason the
primary outcome is Weight of Advice at all.

Dispersion across agents can be produced by influence or by arithmetic, and the
measure itself does not separate them. The mean of K independent messages has
variance σ₀²/K, where σ₀ is the spread of agents answering alone, so any feed
assembled by averaging tightens as K grows and pulls agents together with no
social process of any kind. Simulated at degree four — the degree registered at
the time — that mechanism alone reproduced 62–95% of the connected arm's
dispersion reduction (`analysis/04_sensitivity.py`). A hypothesis stated in
dispersion terms would have been satisfied by arithmetic and then reported as
evidence of influence.

Re-running the same null in Weight of Advice units closes the argument
(`analysis/08_woa_null.py`, re-run at the registered degree of eight). The replay
arm is yoked to severed runs, and severed agents are never shown the seeded
claim, so no replayed message carries it — a feed that tightens around a centre
cannot move agents toward a claim it never mentions. The exposure share is −3%
at the tight floor and −23% at the mid floor. It returns to 62% only where agents
start far apart, which is the single corner of the design where the original
confound survives, and it is reported rather than assumed away.

The two results point in opposite directions as the degree rises, and the reason
is worth stating because it is easy to get backwards. In dispersion units a
larger degree makes the confound worse, since the mean of K messages tightens as
σ₀²/K. In Weight of Advice units it makes it milder: a cold feed that never
mentions the seeded claim pulls harder toward a cold centre as K grows, so the
replay arm moves further from the claim rather than nearer it. Raising the degree
from four to eight moved the mid-floor exposure share from −7% to −23% and left
the loose-floor figure slightly lower. The σ₀²/K intuition is sound, and it
belongs to the outcome this design no longer uses.

None of this makes the floor less worth measuring. It is the subject of Q1 and
carries the thesis on its own. It is simply not the thing the bound should be
expressed in.

One consequence is worth stating plainly. The bound is in Weight of Advice units
because the primary outcome is in Weight of Advice units. Most comparable effects
in the agent literature are reported as differences in adoption *rates*, which do
not convert to Weight of Advice without further assumptions. Benchmarking against
the human band is therefore not only the most defensible anchor but very nearly
the only one available in the right units.

*Rationale expanded 6 December 2026. The bound itself is unchanged from 5
December, and no model call has been made.*

## 3.8.6 Kill criteria

Two conditions are named in advance under which the study does not proceed as
designed.

**No headroom.** The criterion is stated in the units of the primary outcome:

> The arm contrasts proceed only if at least one cell has a median Weight of
> Advice at or below **0.70**.

The number is derived rather than chosen, which is the point of stating it this
way. The question a kill criterion answers is whether the severed floor leaves
room for the live arm to differ from it, and that is a statement about remaining
range. The pre-registered equivalence bound is ten percentage points of Weight of
Advice (§3.8.5), so "no room left" has a precise meaning: the range still
available is too small a multiple of the smallest effect the study has committed
to caring about. Requiring three times that bound — thirty points of range —
places the ceiling on the median at 0.70.

Three times rather than two or four is the only free parameter, and it is
declared as such. Two would permit a cell with only twenty points of range, where
an effect at the bound and an effect at twice the bound could not be told apart.
Four is close to where an earlier draft of the analysis code sat, and would be
defensible, but it discards cells that could still support the comparison.

Stating the criterion this way also resolves an inconsistency. Until 5 December
the criterion was coded against the binary adoption grid, which became a
robustness measure on 1 December, when the median was fixed as the leading
Weight of Advice statistic. Weight of Advice itself replaced dispersion as the
primary outcome on 6 December (Appendix B, entry 1). A
pre-registration whose stopping rule runs on a secondary measure invites exactly
the question it exists to prevent. The binary grid is still computed and printed
as a diagnostic; nothing branches on it.

Failing this criterion is **not a failed study**. A floor at ceiling is the
monoculture result — that agreement among copies of one model reflects shared
disposition rather than interaction — and it is reported as the finding, with the
arm contrasts dropped and the equivalence claim withdrawn rather than weakened.

**No dispersion to measure.** If every cell, including distinct personas at
non-zero temperature, produces near-identical agent estimates, there is no floor
to decompose and the design is reconsidered before anything further is built.
This is distinct from the first criterion: a floor can be low and still be
degenerate if it has no variance for the arm contrasts to act on.

The temperature-zero, identical-prompt cell is a determinism check rather than a
data point. Identical prompts at temperature zero are deterministic, so the
harness collapses that cell to a single agent. It is structurally n = 1 and
carries no dispersion estimate. It is run because a cell that fails to be
deterministic would indicate a problem with the harness.

## 3.8.7 Runs excluded in advance

- The two-cent plumbing check against the live API, run identifier
  **`floor-plumbing-20261212`**, recorded here on 12 December 2026 before it was
  executed. It confirms that calls return, parse and resume; its estimates are
  never examined. It runs at one round, which scores nothing by construction,
  since a Weight of Advice needs a first answer and a later one.
- Two pre-flight checks against the live API on 12 December 2026, run before the
  sweep and recorded here immediately after execution: **`tmp-seq`** (8 agents,
  one Fermi item, one round, sequential) and **`tmp-items`** (4 agents, all
  twelve items, one round). Both exist to confirm that temperature reaches the
  model and produces dispersion, after the client was found to be stripping it.
  Together they cost $0.09 and are not analysed.
- All mock-provider runs. Every logged row records which provider answered, so
  fixture output cannot be mistaken for a result. The fixture logs written
  before the confirmatory sweep are `smoke`, `mock-dash` and `mock-check`.
- Any run interrupted by the cost ceiling, which is resumed rather than analysed
  in part.

## 3.8.8 Deviations

Any departure from this section is reported in the thesis with the date it was
made and whether it was made before or after the relevant data were seen.

---
---

# NOT PART OF THE CHAPTER — review notes

*Updated 5 Dec after the rounds and kill-criterion decisions. All four items that
were open on the first pass are now closed.*

## Decisions made, with rationale

| Decision | Rationale | Status |
|---|---|---|
| **Median WOA as the cell statistic**, mean reported alongside | Trimodality makes the mean a value few cases resemble. Mean kept because the human benchmark is a mean | Settled |
| **Keep WOA < 0 and > 1 untrimmed in the primary analysis** | The trimming convention assumes honest advice; yours is deliberately false, so backfire and overshoot are behaviours rather than noise. Winsorised version reported as sensitivity | Settled, flagged as a visible departure |
| **Drop undefined trials, report the count per cell** | No alternative at a zero denominator. The count is informative on its own | Settled |
| **SESOI = 10 points of WOA**, anchored to the 20–30% advice-weight band (Bonaccio and Dalal, 2006; recorded at the time as Soll & Larrick) | The only candidate anchor already in WOA units. The agent literature reports adoption *rates*, which do not convert | Settled 5 Dec |
| **Kill at median severed WOA > 0.70** | Derived as 3 × SESOI rather than chosen, so the number follows from a bound fixed on independent grounds. Also removes the contradiction of a stopping rule running on a demoted measure | Settled 5 Dec |
| **Rounds: pilot at 5, confirmatory by selection rule** | Four considerations conflict and no constant satisfies all four. A pre-registered rule carries the same protection as a constant while letting the number be an empirical fact | Settled 5 Dec; rule given a floor of three on 7 Dec |
| **"The floor rises mechanically with R" withdrawn** | The averaging null in WOA units produces a flat floor across rounds at every starting dispersion. A rise needs systematic bias, which nothing has measured. The R-to-kill-criterion coupling built on it is unproven, and the selection rule would have chosen two rounds without a floor | Withdrawn 7 Dec, direction left open |

## Assumptions still carried

1. **Ten runs per arm** is from deck slide 10 and is a budget reallocation, not a
   power derivation — see §3.7.3. Assumed to have survived the inversion.
2. **One wiring (clustered)**, per the inversion, so §3.8 says nothing about
   topology. If two wirings are still live, §3.8.1 is incomplete.

   **Opened 7 December, and it blocks the network harness.** §3.8.1 fixes no
   wiring and no degree, and the degree inherited from the dropped two-wiring
   comparison does not survive contact with the cap on rounds. On a ring lattice
   of twenty-four agents at degree four, the diameter is six while R is capped at
   five: seeded from a single agent at one hop per round, thirteen of
   twenty-four agents are reached by round three and twenty-one by round five.
   Agents never reached sit at the severed floor by construction rather than by
   behaviour, which attenuates both arm contrasts — and because the share reached
   depends on R, the selection rule in §3.8.1a silently varies the dose. Degree
   six gives a diameter of four, degree eight a diameter of three and full
   coverage by the rule's floor, with clustering rising rather than falling
   (0.50, 0.60, 0.64). Against that, the averaging confound scales with degree,
   and `analysis/04_sensitivity.py` already sweeps K over 1, 2, 4 and 8, so the
   cost is measurable without spending a call. Raising R is not available: the
   cap exists because the replay bound comes from a two-round design.
   Conditioning the outcome on reachability is the third option and changes the
   estimand.

   **Decided the same day: degree eight, now fixed in §3.8.1.** The null was
   re-run at it. The cost anticipated above did not materialise — in Weight of
   Advice units the confound is milder at the higher degree, not worse, for the
   reason set out in §3.8.5. Between-run standard deviations fall slightly
   (3.9 / 8.3 / 14.7 points against 4.3 / 8.5 / 15.2) and the minimum detectable
   effect with them (4.9 / 10.4 / 18.4 against 5.4 / 10.6 / 19.1), so §3.7's
   figures are superseded. The severed arm is unaffected by construction, since
   severed agents are shown no messages, so the flat-floor finding in §3.8.1a and
   the threshold spread in §3.8.3 both stand as written.
3. The **plumbing-check run-id is not yet chosen**, so §3.8.7 carries a
   placeholder. It has to be named before that run executes, not after.

## What is now consistent that was not

`code_floor.py` was changed on 5 December to match this section. `KILL_THRESHOLD`
is gone; the criterion is `KILL_WOA = 1.0 - HEADROOM_MULTIPLE * SESOI`, computed
from the two constants rather than written as a literal, so the code and the
pre-registration cannot drift apart without one of them failing to compile. The
binary grid is printed as a diagnostic and nothing branches on it.

## Still open elsewhere, not in this section

- **Temperature** remains the go/no-go and is decided by the pilot, not by
  argument.
- **Deck slides 10 and 12** still describe the coding rule as under review.
