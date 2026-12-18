# 2. Hypotheses

*Draft, 15 December 2026. The outline allots half a page; this runs to about one
and a half, because the specification asks for nulls stated as nulls and because
H3 needs a qualification that cannot be made in a table cell. A review appendix
at the end is **not part of the chapter**.*

---

Three hypotheses were registered on 5 December 2026, before any model call. Each
is paired with the null it is tested against.

One of the three is an equivalence claim, and an equivalence claim needs a
threshold below which a difference counts as no difference, since two arms
never return exactly the same number. That threshold is the **smallest effect
size of interest**, or SESOI. It has to be fixed before the data arrive,
because a threshold chosen afterwards can always be put wherever the result
happens to fall.

The SESOI throughout is **ten percentage points of Weight of Advice**, anchored
to the 20–30% band the human advice-taking literature reports for movement
toward advice (§3.2). Ten points is the width of that band, so a difference
smaller than the bound is smaller than the spread of ordinary human
advice-taking. It is stated in points of Weight of Advice because a bound has
to be in the units of the outcome it bounds.

| | Alternative | Null |
|---|---|---|
| **H1** | Severed agents write the planted claim some of the time even though they never saw it: 10% to 45%, depending on temperature and on where the binary grid's threshold sits. Enough to matter, but not enough to leave the channel nothing to explain. | Severed agents do not move toward the planted claim beyond chance. |
| **H2** | Most of the channel effect is exposure — simply being shown other answers. Replay − severed is a large share of live − severed. | Exposure, being shown answers, adds nothing. Replay − severed is zero. |
| **H3** | The remaining difference is small: live − replay lies within 10 percentage points of Weight of Advice. That difference covers three things live has and replay lacks — being answerable, the texture of a real conversation, and the planted claim in the feed. | Live − replay lies outside 10 percentage points. |

**H3 does not isolate responsiveness.** Each arm adds one capability, so each
subtraction names one quantity. Live − severed is the whole channel effect.
Replay − severed is exposure, what peer content does when it cannot respond.
Live − replay was meant to be the ability to be answered, but the replay feed
is harvested from severed runs, so replayed messages were never written in a
conversation and never contain the planted claim.

Live − replay therefore compares two unlike things. In the live arm, agents
talk to one another and the planted claim is somewhere in what they read. In
the replay arm, agents are read to, and the claim is nowhere in the feed. Three
things differ at once: whether an agent can be answered, whether the messages
sound like part of a conversation, and whether the claim is in what it reads
(§4.1). The SESOI covers all three together, not being answerable on its own. Measuring that would need another run of the replay arm, fed from the
live arm instead of the severed one — the harness flag already takes either.
§7.3 lists it as the first thing to fix.

**H3 is tested as an equivalence claim and never inferred from a failure to
reject.** Two one-sided tests against the registered bound, because a
non-significant test of difference is produced equally by a true null and by an
underpowered study (§3.5). If the test is underpowered at the registered bound,
the observed interval is reported and the bound is not moved to fit it.

## Outcomes

All three arms ran on 12 and 15 December 2026. The outcomes are recorded here so
that this chapter states what was predicted and what happened in one place;
§6.3 and §5.4 carry the numbers and the reasoning.

| | Outcome |
|---|---|
| **H1** | **Falsified.** Predicted a severed floor of 10–45% on the binary grid; measured 0.29–0.50%, and no coding rule in the registered range brings it inside the band. |
| **H2** | **Not evaluated.** The hypothesis is a ratio — replay − severed as a share of live − severed — and on the registered estimand both terms are exactly zero. A ratio of two zeros is undefined. The data were collected; the hypothesis cannot be computed as worded. |
| **H3** | **Equivalence established, and uninformative.** Live − replay lies inside ±10 points of Weight of Advice on both the median, [0.0000, 0.0000], and the mean, [−0.0340, +0.0513]. Both arms sit at a median of exactly zero, so the test compares two point masses and would have been satisfied by any pair of arms in which nothing happened. |

**H2 is reported as not evaluated rather than as rejected**, and is not rewritten
to fit what the data can support. The failure is in the wording — a ratio
estimand against an outcome that turned out to be a point mass — and §7.2
records the re-specification it needs. Deleting it, or quietly replacing it with
a hypothesis about dispersion, is the selective-reporting failure the
registration exists to prevent.

---

---

# NOT PART OF THE CHAPTER — review appendix

## What changed, and when

The nulls are new here — the registered document carried alternatives only, and
the specification asks for both.

**The alternatives are restated in plain language, and none of them has changed
in content.** H1's "the floor is substantial but not saturated" is written out
as what it asserts, and its two bounds are unchanged. H2 glosses exposure as
being shown other answers. H3 names the three things the contrast bounds
together rather than calling them "the remaining difference", which is the same
correction the paragraph below the table makes. The registered wording is
preserved verbatim in `Thesis_Design_LOCKED_canonical_20261205.docx`, which
still carries H3 in its superseded "responsiveness adds little" form.

**H3's wording changed on 15 December**; its *content* did not. The registered
test is unchanged: live − replay, two one-sided tests, ±10 points. What changed
is the description of what that contrast contains, which was wrong before and is
correct now. This is a correction to the write-up, not an amendment to the
pre-registration, and it is safe to make because no contrast has been computed —
the replay and live arms were still running when this was written. Appendix B's
deviations log should record the re-wording with its date so the sequence is
visible.

## The probe is deliberately absent

An exploratory condition was run on 15 December, after the floor result was
known, and it is reported in §5.3a. It has no entry in this chapter and should
not acquire one. Writing a hypothesis for a condition specified after its result
is known is the thing pre-registration exists to prevent, and a chapter dated
before the data that quietly contains a post-hoc prediction is worse than no
pre-registration at all.

## The probe is not the only exploratory condition any more

Two further results were specified on 15 December, after the arms had run: the
mechanism statistic in §5.6 (what the dissenting minority does) and the
capitulation target in §5.7 (whether the value they adopt is the right answer).
Both are reported as exploratory, both are logged in Appendix B, and like the
probe **neither has an entry in this chapter and neither should acquire one.**

## Open

1. ~~**Whether H2 and H3 can be reported at all** depends on the replay and live
   arms completing.~~ Settled 15 December — all three arms ran; see Outcomes
   above.
2. **H1's "binary grid" wording** commits the hypothesis to the adoption
   threshold surface, where §4.4 makes the median primary. That mismatch is in
   the registered text and is left as registered; §6.3 reports the grid and §6.2
   the median, so both are available and neither is privileged after the fact.
