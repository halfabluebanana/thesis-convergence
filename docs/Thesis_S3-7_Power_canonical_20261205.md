# 3.7 Power and the design effect

*Draft 5 December 2026. **Deliberately unfinished.** The intra-cluster
correlation is measured by the pilot, not assumed, so the numbers this section
needs do not exist yet. What is written here is the formula, the reasoning, and
an explicit statement of what will be filled in and when. Drafting it before the
pilot is what stops the eventual number from being chosen to suit the result.*

---

## 3.7.1 Why this section is not a sample-size calculation

Twenty-four agents inside one run are not twenty-four independent observations.
In the live arm they can see each other by construction, so their answers are
correlated. Treating them as independent would overstate precision by a factor
that grows with how alike they are.

The standard correction is the design effect:

> DEFF = 1 + (m − 1) · ICC

where m = 24 is the number of agents per run and ICC is the intra-cluster
correlation — how much more alike two agents in the same run are than two agents
drawn from different runs. The effective sample size is the nominal size divided
by DEFF.

With m = 24 this bites hard and fast:

| ICC | DEFF | Effective agents per run | Share of nominal |
|---:|---:|---:|---:|
| 0.00 | 1.00 | 24.0 | 100% |
| 0.05 | 2.15 | 11.2 | 47% |
| 0.10 | 3.30 | 7.3 | 30% |
| 0.20 | 5.60 | 4.3 | 18% |
| 0.30 | 7.90 | 3.0 | 13% |
| 0.50 | 12.50 | 1.9 | 8% |
| 0.75 | 18.25 | 1.3 | 5% |
| 1.00 | 24.00 | 1.0 | 4% |

An intra-cluster correlation of 0.5 — not implausible in an arm where agents are
reading each other's answers — reduces twenty-four agents to the evidential
weight of fewer than two. This is the whole argument for analysing the arm
contrasts at the level of the run rather than the agent. It is not a
conservative preference; at any appreciable ICC the agent-level analysis is
simply wrong.

## 3.7.2 The asymmetry between the floor and the arm contrasts

The floor and the arm contrasts do not pay the same price, and the difference is
structural rather than a matter of analytic choice.

In the **severed arm there is no channel**. Agents cannot see one another, so
there is no mechanism by which their answers could be correlated beyond what the
shared model already induces. The intra-cluster correlation is expected to be at
or near zero and the agent-level analysis is legitimate. With twenty-four agents
across
the temperature × heterogeneity grid, the floor surface is the best-powered
quantity in the study.

In the **live arm the correlation is the phenomenon**. A high ICC there is not a
nuisance to be corrected away — it is the thing being measured. But it means the
arm contrasts rest on ten runs per arm rather than on 240 agent observations.

This asymmetry is one of the reasons the design was inverted in November and the
floor promoted to the headline: the part of the study that carries the main claim
is also the part that does not pay the design effect.

## 3.7.3 Where ten runs per arm comes from

Stated plainly, because it will be asked.

Ten replicates per arm is **not the output of a power calculation**. It is a
reallocation. The earlier design ran four cells at five replicates; the inversion
made the run the inferential unit, at which point five replicates meant comparing
five observations against five. The same budget was redistributed to three arms
at ten replicates — thirty runs rather than twenty — to put the comparison on a
less degenerate footing.

The supporting argument is precedent rather than power. Salganik, Dodds and Watts
(2006) ran eight independent worlds and analysed at the world level, which
establishes that a small number of independent runs analysed with rank-based
tests is standard practice in this literature rather than a retreat from a
larger design.

Ten per arm is adequate for the tests specified in §3.6. An exact permutation
test comparing ten against ten has 184,756 distinct arrangements, so the test has
ample resolution; the constraint is power to detect a difference, not the
granularity of the null distribution.

## 3.7.3a The number of runs

Ten is the registered minimum, not a target. The confirmatory number is fixed
here as a rule rather than as a constant, for the same reason the number of
rounds is (§3.8.1a): the quantity that determines it does not exist until the
pilot has run.

> The confirmatory number of runs per arm is the smallest N, not fewer than ten,
> whose minimum detectable effect for the arm contrasts falls at or below ten
> percentage points of Weight of Advice — computed from the between-run standard
> deviation measured in the pilot, and capped at the largest N the fixed call
> budget affords at the confirmatory number of rounds.

The rule can only raise N above ten. It cannot lower it. A sample size reduced
after seeing the data is indistinguishable from one chosen to suit the result,
and the protection a pre-registered rule offers depends on the rule being unable
to work in that direction.

The cap is expressed in rounds because the two are one decision. The call budget
is three arms × N runs × twenty-four agents × twelve items × R rounds, so N and R
trade directly against each other. At five rounds, ten runs per arm costs 43,200
calls; at three rounds the same spend buys seventeen. If the rule in §3.8.1a
selects a smaller R, the surplus is spent on N rather than returned as savings.
This is also the third place the two decisions are coupled — the first being the
kill criterion, and the second the replay bound, which weakens as R grows. The
first of those is weaker than it was: the coupling was asserted on 5 December on
the ground that the severed floor rises with R, and that claim was withdrawn on
7 December when the averaging null produced a floor flat across rounds
(§3.8.1a). The replay bound still couples the two.

A design-stage simulation sizes the requirement at three, eleven and thirty-four
runs as the floor loosens (`analysis/08_woa_null.py`, at the registered degree of
eight). Those figures come from the null's own variance rather than from a
measured intra-cluster correlation, so they frame the problem rather than settle
it and §3.7.5 item 2 stands unchanged.
What they do establish is the shape of the risk: ten runs is generous if the
floor comes in tight, marginally short in the middle case, and insufficient if
agents start far apart. That last regime is also the one where mechanical
averaging still reproduces most of the exposure contrast, so a single measurement
in the pilot — how far apart severed agents' first answers fall — decides both
whether the design has power and whether the contrast is identified.

## 3.7.4 The few-clusters problem

Ten clusters per arm is few. Cluster-robust standard errors are known to be
badly behaved in this regime, under-covering substantially. The mechanism
analysis in §3.6 therefore uses a wild cluster bootstrap rather than
conventional cluster-robust inference, and is reported as description rather
than as a tested claim. This is the same constraint that appears in any
panel analysis with a small number of groups, and it is a reason the hazard
model carries no part of the argument.

## 3.7.5 What is deliberately missing

Three quantities cannot be stated before the pilot runs, and are recorded here as
gaps rather than estimated:

1. **The intra-cluster correlation, per arm.** Measured from the pilot. Until it
   exists, the design effect is a formula and not a number, and no honest
   effective sample size can be quoted.
2. **The minimum detectable effect in Weight of Advice units.** The repository
   contains two calculations and neither settles the figure. The older one
   (`analysis/02_design_descriptives.py`) was written for the superseded design:
   five replicates, and an outcome defined as the change in dispersion across
   rounds in log units rather than as Weight of Advice. It was re-run at the
   registered degree of eight on 7 December so that the repository is internally
   consistent, which means it is no longer a record of what was computed in
   October; it is not quoted in this chapter either way. The newer one
   (`analysis/08_woa_null.py`) is in the right units at the right replicate
   count, but its between-run variance is the null's own rather than a measured
   quantity, so it bounds the requirement rather than establishing it. Settling
   the number still requires the intra-cluster correlation from item 1.
3. **Achieved power for the equivalence test.** Equivalence claims need more
   power than difference claims, and the bound is fixed at ten percentage points
   of Weight of Advice (§3.8.5). Whether thirty runs can support that bound is an
   empirical question the pilot answers.

If the pilot shows the equivalence test is underpowered at the pre-registered
bound, the response is to report the observed interval and state plainly that it
does not exclude effects larger than the bound. The bound is not moved to fit the
interval. That commitment is made here, before the data exist, for the same
reason the bound itself was fixed in advance.

---
---

# NOT PART OF THE CHAPTER — review notes

## What I did and did not do

- Wrote the formula, the design-effect table, the floor-versus-contrasts
  asymmetry, the honest provenance of ten runs, and the few-clusters constraint.
  All of these are stateable now.
- Did **not** invent an ICC, a minimum detectable effect, or an achieved-power
  figure. Those are §3.7.5 gaps.

## Decisions I made

| Decision | Rationale |
|---|---|
| **Said outright that ten is a reallocation, not a derivation** | It is, and a committee member who reads the build script will find out. Saying it first costs nothing and removes the only sharp question in the section |
| **Pre-committed to not moving the bound if underpowered** | This is the standard failure mode for equivalence testing and the cheapest possible thing to foreclose. Written into §3.7.5 |
| **Kept the stale minimum-detectable-effect calculation in, as provenance** | Deleting it looks like hiding it. Marked clearly as superseded and not quoted |

## What you need to decide

**1. The ICC values in the table are illustrative, not predictions.** I chose the
range 0 to 1 to show how fast the design effect bites. If you'd rather the table
spanned a narrower, more defensible range, say so — but the 0.5 row is doing
real argumentative work and I'd keep it.

**2. ~~R is still unset~~ — SETTLED 5 Dec.** Pilot at five rounds; the
confirmatory number comes from a pre-registered selection rule in §3.8.1a, capped
at five. Note the consequence for this section: the severed floor rises
mechanically with rounds, so the number of rounds and the §3.8.6 kill criterion
are coupled. If the pilot curve is still climbing at round five, the cap binds
and that fact is reported rather than absorbed.

**3. ~~The kill criterion disagrees with the code~~ — RESOLVED 5 Dec.** The
criterion is now median severed Weight of Advice above 0.70, derived as three
times the equivalence bound. `code_floor.py` was changed to match: `KILL_WOA` is
computed from `SESOI` and `HEADROOM_MULTIPLE` rather than written as a literal,
so the code and the pre-registration cannot drift apart silently. The binary grid
is printed as a diagnostic and nothing branches on it.

**4. New, and this section should probably say more about it.** The headroom
criterion is evaluated on the *median*, which is a statement about the centre of
the distribution and not about whether the arms are separable. Two cells with the
same median can differ in how much of their mass sits near 1.0. Worth a sentence
in §3.7.5 once the pilot shows what the distributions actually look like — I have
not added one, because writing it now would mean guessing.


---

## 3.7.5 Post-pilot: the stand-in power calculation for H3

*Added 20 December 2026, after the pilot. Not part of the 5 December
registration.*

The registered power quantities need ten runs per arm and could not be computed
(Appendix B, deviation 9). The substitute reported in §6.3.1 treats the nine
non-degenerate temperature × heterogeneity cells as stand-in clusters and asks
what paired difference that design could detect.

The between-cell standard deviation of the live − replay difference is 0.1099
across the nine cells (Table 6a). For a paired comparison at 80% power and
α = .05 two-sided, with eight degrees of freedom:

> MDE = (t₍.₉₇₅, ₈₎ + t₍.₈₀, ₈₎) × SD / √n
> = (2.306 + 0.889) × 0.1099 / 3
> = **0.117 of Weight of Advice**

against a registered smallest effect size of interest of 0.10. The pilot
therefore could not reliably distinguish a difference at the bound from no
difference.

Two caveats attach to the figure. It is computed from variation between
experimental conditions, not between independent repetitions of one condition,
which is the quantity the registration asks for; and the nine cells are not
independent, since they share agents and a single run per arm. It is reported as
an indication of the pilot's precision rather than as the registered power
analysis.
