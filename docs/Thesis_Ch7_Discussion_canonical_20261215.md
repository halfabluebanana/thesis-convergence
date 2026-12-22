# 7. Discussion

*Draft, 15 December 2026; §7.2 and §7.3 written 21 December; §7.3 rewritten
22 December as the consolidated account of the confirmatory experiment, in six
design decisions plus the two parameters that must be resolved before a new
registration rather than inherited. That consolidation sets the division of
labour across the thesis: **§5.12 establishes the empirical problems with
planted-claim selection, §7.3 carries the proposed design and its justification,
and §8.4 summarises what the next experiment would establish.** The earlier
four-item list is superseded; its self-reliance-under-exposure item is now part
of decision 6, and its capability-and-position item is dropped as the one
extension that does not follow from anything the pilot measured. The spec asks
for findings against existing knowledge, limitations and future directions.
Limitations are stated in §5.13 and referenced here rather than repeated. §7.1
names Liu et al. (2026) rather than "a representative study", on the reasoning in
check 3 of the review appendix. A review appendix at the end is **not part of the
chapter**.*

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

## 7.3 The confirmatory experiment

The pilot's principal contribution is to specify the experiment that should
follow it. Its registered hypotheses were written against a floor it did not
find, its primary outcome proved insensitive to most of the revision it was
meant to measure, and its control arm differed from the experimental arm in
three respects rather than one. None of these is a failure of execution: each
follows from something the data established. This section gathers the resulting
design in one place, as six decisions that would have to be taken before a
confirmatory registration.

The population structure, estimation tasks and the factorial manipulation of
sampling temperature and prompt heterogeneity would be retained. The harness
itself requires no rebuilding: the pilot produced 45,648 logged responses with no
errors and no unparsed responses, and neither registered stopping criterion was
triggered (§6.9).

**1. Yoked replay.** The replay feed is currently harvested from severed runs,
which makes its messages both unresponsive and unexposed to the planted claim at
once. The live − replay contrast therefore combines reciprocity, message
provenance and exposure to the claim (§4.1), and the registered smallest effect
size of interest is applied to that composite. A yoked control is conventionally
yoked to the experimental condition, so the feed should be constructed from live
populations instead. The cost is that replay then depends on the dynamics of a
particular live run, which is the systematic difference Church (1964) identifies
in yoked designs, and the inferential procedure has to account for dependence
between paired runs rather than treating the arms as independent.

**2. Revised hypotheses.** H2 is registered as a ratio — replay − severed as a
share of live − severed. Both median contrasts returned exactly zero, so the
estimand was undefined. That would have held with ten runs per arm as readily as
with one, so it is a specification problem rather than a consequence of the
replication shortfall. A difference estimand would have been evaluable on the
pilot's own data. H1 requires different treatment: it predicted severed adoption
of 10% to 45% against an observed 0.29% to 0.50%, so the floor is now a measured
quantity rather than a hypothesis, and a confirmatory registration should
reconsider what it is for rather than predict it again.

**3. Revised primary outcome.** Median Weight of Advice is 0.00 in every arm, at
every temperature, in both item families and at every round, and it remains zero
in every bootstrap resample, which produces degenerate intervals (§6.3). It
cannot discriminate between conditions that differ substantially in revision
frequency. Discrete adoption should be registered in its place, with two
distinctions specified in advance: adoption of the round-0 modal estimate kept
separate from convergence on the terminal mode, since the two coincide in every
severed cell but differ in 25 of 60 live cells; and the averaging benchmark
itself fixed beforehand, including whether the planted claim is retained in the
simulated feed, because that choice alters the comparison (§5.5).

**4. Claim calibration.** Planted claims should be selected from an independent
calibration sample. §5.12 sets out why: on F5 the claim coincided with an
estimate agents generate unaided, leaving Weight of Advice undefined for most
severed observations, while on L6 independent revisions towards the truth passed
beyond the claim and produced values above 1 without any exposure. Because four
of the six Fermi anchors are round numbers and three times a round number is
another round number, these collisions were predictable rather than unlucky.

**5. Replication and inference.** Ten independent runs per arm would restore the
run as the unit of inference. The pilot's agent-item bootstrap is
anticonservative for H2 and H3 (§6.3.1), and one run leaves between-run variance
unestimated. At ten runs per arm each pairwise comparison admits 184,756
allocations, so a permutation distribution can be enumerated exactly — but
yoking replay to live removes the independence between those two arms that exact
permutation assumes, so the procedure must be revised rather than inherited.
Power should then be assessed against whichever estimand decision 3 selects,
estimating between-run variance and the intra-cluster correlation within each
arm. If the equivalence test proves underpowered at the registered bound, the
bound is reported with that limitation rather than widened (§4.7).

**6. Mechanism identification.** The confirmatory experiment would establish
whether excess discrete adoption reproduces and would separate exposure from
reciprocity. It would not establish why agents adopt. The pilot rules out the
most readily testable account — adoption is no more frequent when the modal
estimate is the more accurate one, and the number of neighbours holding it is
not consistently associated with adopting it (§5.7) — but informational
correction, retrieval and conformity remain mutually consistent with what is
observed. Distinguishing them requires a separate experiment that manipulates
the accuracy and the endorsement of supplied estimates independently, and it
should be registered as such rather than folded into the confirmatory design.

Two parameters inherited from the original registration should be resolved
before a new one rather than carried forward. The rule fixing the number of
rounds is defined on the first round at which median severed Weight of Advice
increases by less than 0.02; applied to the pilot it selects three rounds
(§4.8). If decision 3 moves the primary outcome away from median Weight of
Advice, that rule no longer refers to the registered outcome and has to be
restated. And the adoption threshold defining a neighbour as having adopted,
which the time-varying covariate in the registered hazard model depends on, was
never specified (§4.6).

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
