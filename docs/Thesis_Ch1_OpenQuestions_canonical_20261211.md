# Chapter 1 framing — which open questions this thesis answers

*Written 11 December 2026, before any run. Drafting material for the
introduction, not a chapter section. Companion to
`Thesis_Methods_Outline_canonical_20261205.docx`.*

The field's open problems in multi-agent systems are usually listed as a dozen
or so headings. This thesis speaks to three of them, informs four more, and has
nothing to say about the rest. Writing that down is the point: the introduction
should claim the three and leave the others out, rather than gesture at a field
and imply coverage.

The scope that limits every claim below: **one model, one task family (numeric
estimation), 24 agents, five rounds, one wiring that will not be run, and — as
of writing — no data.**

---

## Directly answered

### Monoculture

> Every agent runs on the same base model, so their mistakes are linked and they
> can agree with each other even when they are all wrong.

This is Q1 restated. The severed floor **is** the measurement of correlated error
from a shared base model: agents that never communicate, moving or not moving
toward a claim none of them received.

Two features make the fit exact rather than approximate. The planted claim is
placed **off the true value**, so the outcome variable is movement toward
something false — "agree even when wrong" is what is being counted, not inferred.
And the Fermi family has no published answer at all, so a flat lorenz result
beside a non-flat fermi result would indicate memorisation rather than a floor.

If the floor comes in high, the worry becomes a number. No published figure
exists for dispersion or Weight of Advice across rounds on estimation tasks.

**This is the strongest claim available and should lead the introduction.**

### Emergent behaviour — the attribution half only

> We cannot yet predict when groups of agents will collude, herd, or create norms
> nobody designed.

This thesis does not predict when. It supplies the baseline any such claim has to
clear: how much of the apparent coordination was present before anyone
communicated. That converts emergence from an observation into a quantity with a
null attached.

The decomposition — baseline homogeneity, exposure, transmission — is the frame.
Only the first term will be measured; the second and third are registered and
unexecuted.

### Evaluation and benchmarks — as a methods contribution

> Most tests are small, short and artificial.

Two reusable things come out of this design rather than out of its results.

The **severed / replay / live triad** is a control set any study of agent
convergence can adopt, with the yoked arm named from Crutchfield (1955) and
Church (1964) rather than invented.

The **pre-registered threshold surface** is a measurement discipline. The
demonstration is already in hand: the same simulated data gives 31% of severed
agents counted as adopters at a threshold of 0.05 and approximately none at 0.70,
with temperature held still. Any benchmark reporting a single adoption rate is
reporting an arbitrary choice. **This argument holds even if no pilot ever runs**,
because it is about design, not findings.

---

## Partially informs

**Simulation versus reality.** The lorenz items carry published *human*
first-round aggregates, so agent Weight of Advice can be compared to the human
20–30% band **on the same questions**. Narrow, but a real data point on whether
AI societies behave like the people they are used to simulate. It costs nothing
extra and should survive any cut.

**Scaling.** Adjacent, not answered. The σ₀²/K argument is a scaling result about
message count, and the degree analysis — diameter against the cap on rounds — is
structural. But group size is fixed at 24, so nothing here speaks to whether more
agents help or add noise.

**Group-level alignment.** A floor produced by shared disposition is a group-level
failure mode that no per-agent audit detects. This design quantifies one component
of it. State as an implication, carefully, not as a result.

**Oversight at scale.** One sentence at most: if the monitors share the base
model, the floor applies to them too.

---

## Not touched — leave out of the introduction

Identity and provenance · prompt injection between agents · reputation across
organisations · agent markets, pricing and bid collusion · mechanism design ·
protocols and their governance (MCP, A2A) · discovery and routing · liability
for harm in a chain of agents.

Nothing in this design bears on any of them. Gesturing at them to widen the
apparent contribution is the failure this file exists to prevent.

---

## Where this lands in the deck

Slide 5's "a literature at risk" card is already the monoculture framing — *"if
the transmitted component is small, work on emergent agent behaviour is measuring
monoculture."* That is the thread for chapter 1. Slide 5's **Implications** block
carries the three payoffs in plain words.
