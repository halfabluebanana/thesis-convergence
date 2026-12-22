# 7. Discussion

*Draft, 15 December 2026; §7.2 and §7.3 written 21 December, so all three
sections are now drafted. The spec asks for findings against existing knowledge,
limitations and future directions. Limitations are stated in §5.13 and are
referenced here rather than repeated. §7.3 item 1 no longer calls the
median-of-zero a point mass, matching the 20 December correction in Chapter 2.
§7.1 now names Liu et al. (2026) rather than "a representative study", on the
reasoning in check 3 of the review appendix. A review appendix at the end is
**not part of the chapter**.*

---

## 7.1 A measured value where the literature carries an assumption

The models this result speaks to all contain a parameter for how far an agent
stays anchored to its own prior rather than updating toward what it reads.
Friedkin and Johnsen (1990) introduce it as an anchoring term on DeGroot
averaging, and recent agent-population work carries it forward as a harness
setting, fixed by the experimenter — Liu et al. (2026) assign followers a
self-reliance of 0.8 and their pinned source 1.0, neither value derived from
measurement (§3.3).

The floor reported in §6.4 is a measurement of what that parameter stands in
for, taken under the one condition in which it is identifiable. With no peer
input at all, self-reliance cannot be confounded with influence, because there
is no influence to confound it with. The measured value sits at the extreme of
the range those models assume: across five rounds, forty of 2,604 agent-items
revised their estimate at any point, and at temperature zero with identical
prompts none did.

Self-reliance as those models use it governs updating *in the presence* of
input, where the floor measures revision in its absence, so the two are not the
same quantity. An exploratory condition run after the pilot supplies the second
one. Shown the seeded claim once, presented as another participant's answer and
with no network and no reciprocity, **51.7% of agent-items revised in a single
round, with a median weight of advice of 0.143 and a mean of 0.274** across
2,604 agent-items. The mean falls inside the 20–30% band the human
advice-taking literature reports (§3.2). That condition was not
pre-registered — it was specified and run on 15 December, after the floor
result was known — and it is reported here as exploratory for that reason.

Read together the two numbers say something the models do not currently
express. Self-reliance is not a property of the agent on this evidence; it is a
property of the situation. With nothing to attend to these agents are almost
perfectly anchored, and with something to attend to they weight it about as
heavily as people do. A model that fixes self-reliance as a single constant
cannot represent both, and the constants those harnesses assign sit between the
two measured values rather than at either.

The limits are narrow and should be stated with the result. One round of
revision, one planted value shown to every agent rather than a peer's genuine
answer, no network, and no reciprocity. What this establishes is that the floor
is a floor and not an artefact of agents incapable of revision; it does not
establish what these agents do inside a conversation. The live arm does, and
§5.6 and §5.7 report it: inside a conversation these agents do not weight a
peer's answer at all, they adopt its exact value.

## 7.2 What the control buys, and what it does not

The identification problem set out in §3.1 is discharged here by construction
rather than by adjustment. Where observational network studies must separate
influence from prior similarity within a model, this design assigns the
communication condition: the severed arm removes peer input, and the replay arm
removes reciprocity while retaining it. The claim that agreement preceded
communication is therefore a measurement rather than an inference, and it needs
no assumption about how the population came to be similar.

Two costs follow. The first is external validity. One model, one task family,
twenty-four agents and a single fixed topology license claims about this
population under these conditions and no more; whether either principal finding
survives a different model or a task that distributes information across agents
is untested.

The second is narrower but closer to home. A control is only as good as its
matching, and this one is imperfectly matched: because the replay feed is
harvested from severed runs, the live − replay contrast carries reciprocity,
message provenance and exposure to the planted claim together (§4.1). Assigning
the condition removes the confound between influence and prior similarity. It
does not, by itself, make the assigned conditions differ in only one respect.

## 7.3 Future directions

Four extensions follow from the pilot, in ascending order of what each would
cost.

1. **Re-specify H2 so that it survives a floor of zero.** The hypothesis is a
   ratio, replay − severed as a share of live − severed, and both terms came
   back at exactly zero, so it cannot be computed as worded (§2). A difference
   rather than a share would have been evaluable on this data. Any future
   registration of this contrast should state the estimand in a form that a zero
   denominator does not destroy. This one costs a wording decision and nothing
   else.
2. **Fix the replay arm's source before building it.** The feed is yoked to
   severed runs, which makes it cold and seedless at once, so live − replay
   covers three differences rather than one (§4.1). A yoked control is
   conventionally yoked to the experimental condition; harvesting from a live
   run removes both wrinkles, at the cost of the run-to-run dependence Church
   (1964) warns about.
3. **Self-reliance under exposure.** A two-round condition in which agents are
   shown a peer's estimate would measure the quantity §7.1 brackets, and would
   cost a fraction of the pilot.
4. **Capability and position.** Agent populations are now studied with the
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
sentence. It is a qualification, not an argument, and §5.8 carries the same point.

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

3. ~~**§7.1 says "a representative study".**~~ **RESOLVED 21 December — named.**
   §7.1 now says Liu et al. (2026), on the reasoning recorded here: §3.3 engages
   the paper directly, so naming it in the discussion is normal practice rather
   than argument. §4.1 still deliberately does not name it, which is the right
   asymmetry for a methodology section. The full reference was obtained on
   21 December and is in the reference list; the attribution of the 0.8 and 1.0
   values still rests on the transcribed reading flagged in check 2 below, which
   this change does not resolve.

4. **The 2,604 denominator** is agent-items including the degenerate cell. §6.4
   uses the same figure, so the two agree; confirm that is still true after any
   revision to §6.4.
