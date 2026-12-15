# 7. Discussion

*Draft, 15 December 2026. Target ~500 words ≈ 2 pages — the spec asks for
findings against existing knowledge, limitations, and future directions. §7.1 is
drafted; the rest carry scope and source. Limitations are stated in §6.8 and are
referenced here rather than repeated. A review appendix at the end is **not part
of the chapter**.*

---

## 7.1 A measured value where the literature carries an assumption

The models this result speaks to all contain a parameter for how far an agent
stays anchored to its own prior rather than updating toward what it reads.
Friedkin and Johnsen (1990) introduce it as an anchoring term on DeGroot
averaging, and recent agent-population work carries it forward as a harness
setting, fixed by the experimenter — a representative study assigns followers a
self-reliance of 0.8 and its pinned source 1.0, neither value derived from
measurement (§3.3).

The floor reported in §5.4 is a measurement of what that parameter stands in
for, taken under the one condition in which it is identifiable. With no peer
input at all, self-reliance cannot be confounded with influence, because there
is no influence to confound it with. The measured value sits at the extreme of
the range those models assume: across five rounds, forty of 2,604 agent-items
revised their estimate at any point, and at temperature zero with identical
prompts none did.

The qualification matters and should not be elided. Self-reliance as those
models use it governs updating *in the presence* of input, and what is reported
here is revision in its absence. The two are not the same quantity, and this
study does not establish that an agent which will not drift alone will not move
when shown a peer's answer. It establishes the floor against which any such
measurement has to be read, which is the narrower claim and the one the design
supports.

## 7.2 What the control buys, and what it does not

*To draft, ~150 words. Causal inference here is bounded by the control rather
than by adjustment — the identification argument of §3.1 is discharged by
construction, not by a model. The corresponding cost is external validity: one
model, one task family, 24 agents. Source: deck 16.*

## 7.3 Future directions

*To draft, ~150 words. Three, in order of what each would cost.*

1. **Fix the replay arm's source before building it.** The feed is yoked to
   severed runs, which makes it cold and seedless at once, so live − replay
   bounds three differences rather than one (§4.1). A yoked control is
   conventionally yoked to the experimental condition; harvesting from a live
   run removes both wrinkles, at the cost of the run-to-run dependence Church
   (1964) warns about.
2. **Self-reliance under exposure.** A two-round condition in which agents are
   shown a peer's estimate would measure the quantity §7.1 brackets, and would
   cost a fraction of the pilot.
3. **Capability and position.** Agent populations are now studied with the
   central agent's capability varied against the periphery's. That design
   attributes herding to position rather than to capability, and it assumes a
   baseline it does not run; the floor reported here is that baseline.

---

---

# NOT PART OF THE CHAPTER — review appendix

## Budget

§7.1 is 242 words ≈ 1.0 page, §7.3 is 151 and effectively drafted, §7.2 is 46
and is scope only. That is 439 of a 500-word chapter with one section still to
write, so §7.2 has about 60 words — too few. Either it borrows from §7.3, which
is a list and compresses well, or the chapter runs slightly over, which is the
better option given §3 is already 1.3 pages over and the total still lands near
budget.

§7.1 taking a fifth of the chapter is deliberate: it is the only place the
thesis argues that its null has value to someone else's model, and the spec asks
first for findings against existing knowledge.

If the chapter has to come down, cut the third paragraph of §7.1 to a single
sentence. It is a qualification, not an argument, and §6.8 carries the same point.

## Checks

1. **Friedkin & Johnsen (1990) is cited from standing**, as in §3.3. Same
   verification batch as Golub & Jackson, DeGroot, Crutchfield and Church.

2. **The self-reliance parameter values** — 0.8 for followers, 1.0 for the
   pinned source — are transcribed from a reading of arXiv:2607.03695 §12.2, not
   copied from the file. The paper's stated convention is that 1.0 is full
   DeGroot updating and values below it anchor an agent to its own prior, which
   sits oddly with the pinned source being the agent that never updates.
   **Check the convention before this sentence is final.** §7.1 is written so
   that the argument survives either reading — it says the values are assigned
   rather than measured, which is the load-bearing claim — but the parenthetical
   should not misstate their design.

3. **§7.1 says "a representative study".** Name it, or do not, consistently with
   §4.1, which deliberately does not name it. Here the convention should
   probably flip: §3.3 engages the paper directly, so §7 naming it is normal
   discussion practice rather than argument.

4. **The 2,604 denominator** is agent-items including the degenerate cell. §5.4
   uses the same figure, so the two agree; confirm that is still true after any
   revision to §5.4.
