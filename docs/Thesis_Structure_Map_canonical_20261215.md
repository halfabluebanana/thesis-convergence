# Thesis structure — what each chapter is, and what is left

*Compiled 15 December 2026. Thesis due 22 December. This is a map of the
document, not part of it. Page targets come from
`Thesis_Draft_v0_canonical_20261211.md`; word counts are measured from the files
and include the review appendices, which are not part of the chapters.*

---

## The chapters

| Ch | Title | Target | Words | State |
|---|---|---:|---:|---|
| 1 | Introduction and research question | 2 pp | 878 | **Drafted 17 Dec, long by ~1.5 pp** |
| 2 | Hypotheses | 0.5 pp | 1,065 | Drafted, outcomes added |
| 3 | Literature review | 15 pp | 5,196 | Drafted |
| 4 | Data collection and methodology | 10 pp | 4,099 | Complete |
| 5 | Analysis | 10 pp | 4,206 | Rewritten 15 Dec, renumbered 17 Dec |
| 6 | Results | 2 pp | 2,435 | Rewritten 15 Dec, renumbered 17 Dec |
| 7 | Discussion | 2 pp | 1,079 | §7.1 only |
| ~~8~~ | ~~Conclusion~~ | — | — | **Dropped 20 December — the thesis ends at Chapter 7** |
| A | Power and the design effect | — | 2,018 | Drafted |
| B | Pre-registration and deviations | — | 2,000 | **Created 15 Dec** |

**Chapter 1 — `Thesis_Ch1_Introduction_canonical_20261217.md`.** Drafted as
prose on 17 December, framed on convergence without adoption rather than on
monoculture: the memo's recommended lead assumed a high floor, and the floor
came in at zero. 878 words against a 500-word target, with the cut list in its
review appendix. The decision on the opening anecdote is still open.

`Thesis_Ch1_OpenQuestions_canonical_20261211.md` remains as the scoping memo it
always was — which of the field's open questions this thesis may claim. It is
not a chapter and two of its statements are now stale. Keep it for the
*not touched* list, which is still the right discipline.

**Chapter 2 — `Thesis_Ch2_Hypotheses_canonical_20261215.md`.** H1, H2 and H3,
each paired with the null it is tested against, plus the qualification that H3
does not isolate responsiveness. Now carries an Outcomes table: H1 falsified, H2
not evaluable, H3 equivalence established but uninformative.

**Chapter 3 — `Thesis_Ch3_LitReview_canonical_20261213.md`.** Six sections.

- 3.1 Why influence cannot be read off observation
- 3.2 Wisdom of crowds, and where the outcome measure comes from
- 3.3 What has been measured in multi-agent LLM populations
- 3.4 Structure, diffusion and the unit of inference
- 3.5 Estimating under the constraints this design creates
- 3.6 The gap

**Chapter 4 — `Thesis_Ch4_Methodology_canonical_20261215.md`.** 4.1 design, three
arms and three subtractions · 4.2 task and item set · 4.3 agents and
heterogeneity · 4.4 outcome and coding · 4.5 estimands and units · 4.6
estimation · 4.7 power · 4.8 pre-registration and kill criterion, plus Variables
and Data sections for the spec's "explain your terms".

**Chapters 5 and 6 — `Thesis_Ch5-6_Analysis_Results_canonical_20261217.md`.**
One file, two chapters. Rewritten on 15 December around all four arms; the
previous draft reported the severed arm alone and said no contrast was
available. **Reordered on 17 December** to the GR5999 sequence — Analysis,
Results, Discussion — which reversed the two chapters, so sections, tables and
figures were all renumbered.

*Chapter 5, Analysis.* Two outcomes and the order they are reported in · the
floor is zero · agents do not revise unprompted · 5.3a the probe · the
hypotheses · the dispersion collapse does not clear the averaging null · what
does clear the null is the mechanism · what the capitulating agents land on ·
temperature versus disposition · monoculture · the contamination control, which
has become load-bearing · simulation against reality · what the results cost the
design · limits.

*Chapter 6, Results.* The four runs · Weight of Advice by arm · the registered
contrasts · the threshold surface · revision · dispersion across agents, split
by item family · a pooled figure that should not be reported · how far the
planted claim travelled · accuracy against the human benchmark · kill criteria.

**Analysis now runs ahead of the results it cites**, which the ordering forces:
Chapter 5 points forward into Chapter 6 thirteen times and quotes four of its
tables. Tables are numbered in reading order, so Analysis holds Tables 1–3 and
Results holds 4–12. The thesis's four figures were renumbered 1–4 at the same
time — they previously began at Figure 12, because the numbering followed the
analysis scripts rather than the document. Image filenames still carry the old
numbers and were deliberately not renamed.

**Chapter 7 — `Thesis_Ch7_Discussion_canonical_20261215.md`.** §7.1 is written —
a measured value where the literature carries an assumption. §7.2 (what the
control buys and what it does not) and §7.3 (future directions) are stubs.

**Appendix B — `Thesis_AppendixB_Deviations_canonical_20261215.md`.** What was
registered on 5 December, then nine deviations in date order, each marked for
whether data existed when it was made. Then two readings taken on 15 December
and withdrawn the same day.

---

## One inconsistency to settle before assembly

**The order of 5 and 6 is settled** — 17 December, Analysis then Results then
Discussion, which is what `Thesis_Draft_v0` had planned before it was retired.
The chapter file has been reordered to match.

**The review appendices.** Chapters 2, 3, 4 and 7 each end with a block headed
`NOT PART OF THE CHAPTER — review appendix`: notes on what still needs checking,
budget, open decisions. These must be stripped when the document is assembled.
They are a large share of some files — roughly a fifth of Chapter 3, which is
also where the citations-to-verify list lives, so that block is the starting
point for the references section rather than something to delete unread.

---

## What is left to write

1. ~~**Chapter 1**~~ — drafted 17 Dec. What remains is a 378-word cut and the
   decision on the opening anecdote.
2. The **abstract**. Chapter 8 was dropped on 20 December; Chapter 7 closes the thesis.
3. **§7.2 and §7.3**, about 300 words.
4. **References**, roughly 28 sources. Six are cited from standing rather than
   from reading — Golub & Jackson (2010), DeGroot (1974), Friedkin & Johnsen
   (1990), Crutchfield (1955), Church (1964), Cameron/Gelbach/Miller (2008) —
   and a verification pass produces most of the bibliography as a by-product.
   Chapter 3's review appendix lists what each source still needs.
5. **Deck slides 3 and 12**, and delete the stray
   `Thesis_Design_v8_canonical_20261207.pptx` sitting outside the repo, which
   restarts the divergence if it is left there.
6. **arXiv:2610.35930 (Who Convinced Whom)** is the last unread Tier 0 item and
   §3.6 slightly overclaims without it. Worth an hour only if everything above
   lands early; a mild overclaim in the literature review costs less than an
   unfinished chapter.

---

## Where the analysis lives

Repo `thesis-convergence`, scripts that produce what the chapters cite:

| Script | Produces |
|---|---|
| `10_floor_pilot_figures.py` | Figures 10–13 |
| `11_dispersion_null.py` | Figure 14, the averaging null, the mechanism table |
| `12_capitulation_target.py` | Figure 15, conformity versus correction |
| `13_arm_contrasts.py` | The arm tables, H3's equivalence test, the ring effect |

Logs are `data/floor/{floor-pilot,probe,replay,live}.jsonl`. Every table in
Chapters 5 and 6 is reproducible from those four files and these four scripts.
