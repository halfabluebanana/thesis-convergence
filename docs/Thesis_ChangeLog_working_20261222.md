# Thesis — what changed, and what is outstanding

**22 December 2026. Not part of the thesis.** Companion to
`build/Thesis_ReviewHighlights.docx`, which is the same document with every edit
highlighted in place.

Repository HEAD is `729ec37`. Everything below is committed in three commits on
top of `d67829e`.

---

# Part 1 — What changed

## New sections, written from scratch

**Chapter 8 — Conclusion.** 980 words, about 5 pages. Reinstated after being
dropped on 20 December, because the guidance asks for a conclusion as its own
section covering generalisability, the limits of the research and the future
direction — none of which the discussion covers. §8.1 findings, §8.2 the larger
issue, §8.3 limits, §8.4 future direction. Every number is taken from Chapters 5
and 6; nothing was recomputed and nothing new is asserted. §7.1's self-reliance
argument is deliberately not repeated.

**References.** 34 entries, APA 7th, alphabetised. Did not exist before. See
Part 2 for what still needs checking.

**Appendix E — Acronyms and terms.** 11 acronyms and 21 terms, about 4 pages.
Required by the guidance and absent. It also expands DEFF, which §4.7 introduced
as a formula label and never spelled out, and it carries the SESOI external
anchoring that had been trimmed out of Chapter 4. Written deliberately without
tables, because the build pulls every table to the back and would otherwise have
scattered the glossary.

**Cover page.** Columbia University, Master's Thesis GR5999-03, the title, your
name, Professor Kenneth Grossberger, Advisor Greg Eirich. Built into the
pipeline, verified alone on page 1 with Chapter 1 beginning on page 2.

## Chapter 7 — finished

It had one of its three sections written. §7.2 was a 46-word scope note reading
"*To draft, ~150 words*" and §7.3 was an undrafted list. Both are now prose.

- **§7.2** argues that the identification problem of §3.1 is discharged by
  construction rather than by adjustment, then states the two costs: external
  validity, and the narrower one — that assigning the condition removes the
  confound between influence and prior similarity but does not make the assigned
  conditions differ in only one respect, which is exactly what happened to
  live − replay.
- **§7.3** gained a lead sentence. Item 1 no longer calls the median of zero a
  "point mass", which the 20 December rewrite of Chapter 2 had already corrected
  everywhere else.
- **§7.1** now names Liu et al. (2026) rather than "a representative study",
  acting on check 3 of the chapter's own review appendix. This is the one edit
  made on a recommendation you had not explicitly confirmed; it reverts easily.
- Its header pointed at **§5.8** for limitations. §5.8 is temperature and persona
  heterogeneity. Limitations are **§5.13**.

## Chapter 4 — two additions

- **§4.10** maps the three research questions from §1.1 onto the arms and
  measures that answer each, which the guidance asks for inside the methodology
  section. It says plainly that no registered outcome answers the third question,
  which is why the exploratory analysis exists.
- **§4.3** had no stated reason for stopping the temperature grid at 1.0 — the
  20 December rewrite had deleted it. Renze and Guven, verified on 21 December,
  report no statistically significant accuracy effect over 0.0 to 1.0, which
  justifies the ceiling directly. **They do not report accuracy declining above
  1.0**, so that must not be written.

## Four cross-references corrected

| Where | Said | Should say |
|---|---|---|
| §4.3 | the personas are in Appendix C | **Appendix D.8.5** |
| §5.7 | local-exposure results in Appendix D.5 | **D.4.3 and D.4.4** |
| §5.12 | seed placement in Appendix D.6 | **D.5** |
| Appendix C | sign-test section as `C.1.1` | **`C.2`**, which is what the contents page says |

The last one confirms the round trip through the built docx flattened a heading
level when that appendix was restored. The other two were off by exactly one
section, consistent with Appendix C's material having been folded into D.

## Build

- The submission build **never included Appendices C and D**. Every page figure
  it had ever produced understated the document by roughly half its appendix
  material. They are in now, along with Chapter 8, the references and Appendix E.
- `build_review_highlights.py` is new: the same document with this session's
  edits highlighted, taken from `git diff` rather than from a list, so nothing is
  missed.

## What the real pagination turned out to be

The 70-page figure in the old handover was a words-per-page estimate. Measured,
double-spaced, with exhibits pulled to the back:

| | Pages |
|---|---:|
| Chapters 1–8 | 82 |
| References | 5 |
| Appendices A–E | 56 |
| Tables and figures | 73 |
| **Total** | **217** |

Chapter 3 measures 25 pages, not the 20.5 previously recorded. Since the 40–45
limit is not enforced, none of this needs cutting.

---

# Part 2 — Outstanding

## Blocking, in order

1. **Decide on single-spaced tables.** First only because it moves pagination,
   and the contents page cannot be finalised until it is settled. The exhibits
   section is 73 pages of double-spaced tables; single-spacing is conventional
   and would likely halve it.
2. **Regenerate the table of contents.** The existing one has no Chapter 8, no
   Appendix E, no real References entry, and page numbers about half the true
   values. The build now prints accurate per-section pagination, so this is
   transcription rather than estimation.
3. **Page numbers and the cover-page section break, in Pages.** Reveal the footer
   fields by hovering near the bottom margin; if nothing appears, the Document
   sidebar has Header and Footer checkboxes that a pandoc-built file often opens
   with switched off. Then Insert → Page Number. For the cover to carry no
   number: section break after it, then in Document → Section untick "Match
   previous section" and set "Start at 1".
4. **Final build, export, submit.**

## References — the part you are taking on

**11 entries are verified against the source and can be trusted as printed.**
Banerjee & Moghaddas; Batra et al.; Chen et al.; Choi, Zhu & Li; Hao et al.;
Kong, Lai, Piao & Evans; Liu, Xiong, Zhang & Tang; Renze & Guven; Centola;
Centola & Macy; Granovetter.

**23 entries are written from standing.** Authors, years, titles and venues are
reliable. Volume, issue, page numbers and DOIs are reconstructed and have not
been checked. A DOI either resolves or it does not, so the pass is mechanical:

Allison · Becker · Bonaccio · Butts · Cameron · Church · Crutchfield · DeGroot ·
Friedkin · Golub · Harvey · Kleinberg · Krackhardt · Lakens · Lorenz · Manski ·
Salganik · Shalizi · Soll · Stadtfeld · Steglich · Valente · Yaniv

**Three specific items to resolve:**

- **Wang et al. (2023)** is cited in §3.3 and **has no entry in the reference
  list** — the intended paper could not be identified from the citation. Either
  name it or strike it from that sentence; Renze and Guven carries the claim
  unaided. The guidance names citation–reference agreement explicitly, so this
  is the one defect of its kind in the document.
- **Chen et al.** is recorded as Findings of ACL 2026, pages 251–306. A 56-page
  Findings paper is unusual and the range may be wrong.
- **Kong et al.** has no DOI. It is in *Nature Machine Intelligence* as of
  1 December 2026; the entry currently carries the arXiv preprint link instead.

Six of the 23 are additionally cited **without having been read** — Cameron,
Gelbach & Miller; Church; Crutchfield; DeGroot; Friedkin & Johnsen; Golub &
Jackson. That is a separate matter from the bibliography and is recorded in the
citation checklist. Cameron, Gelbach & Miller remains flagged unread in bold in
§3.5 by your instruction.

## Decisions only you can make

- **Figure 3 panel C** may plot the seeded null while §5.5 now uses the seed-free
  one. The caption says seed-free. The PNG cannot be inspected from here.
- **The 1 vs 6 December amendment date.** §4.8 says the pre-registration was
  amended once on 6 December; its own §3.8.4 says Weight of Advice became primary
  on 1 December. Both cannot be true, and an examiner reading both will ask.
- **Appendix A's subsections are numbered 3.7.1–3.7.5** rather than A.1–A.5,
  because the appendix reproduces the pre-registration's §3.7. Defensible, but it
  reads as an error unless the appendix says why. One sentence.
- **A read-through of Appendix C.** It is still the copy reconstructed from the
  built docx rather than the original. The flattened heading is fixed; whether
  anything else was lost in that round trip is unknown. It is only 3 pages.
- **The confirmatory-design consolidation.** 45 minutes, no new data: gathering
  the design out of §2.3, §4.6, §4.7, §5.12 and §7.3 into one place so that the
  pilot reads as specifying the real experiment rather than as a study that
  missed its predictions. Not started.
- **An abstract.** The guidance marks it optional. §8.1 gives you most of it.

## Lower value

Source lines under the thirteen tables, naming the log and the producing script.
Chapter 3's conditional language, which sits against the guidance's "no
conditional language" for a literature review — though much of the hedging marks
what the design genuinely cannot identify, and cutting it would overclaim.

## Not done, and not a gap

The confirmatory experiment itself. Ten runs per arm against the pilot's one is
thirty sweeps, roughly 400,000 model calls, about $380 at batch rates and up to a
day of batch time. It would also falsify fifteen passages stating that the pilot
contains one run per arm, require rewriting Chapters 5 and 6 and Appendices C and
D around new numbers, and — decisively — collapse the exploratory/confirmatory
distinction the thesis is built on, since the exploratory findings are already
known. The thesis is written as a pilot throughout. This is scope, not omission.

---

# Where things are

- Canonical text: `docs/*.md`. `build/` is derived and gitignored; Pages edits
  there are lost on rebuild.
- Submission build: `python3 build/build_submission_estimate.py` — double-spaced
  12pt Times, review appendices stripped, exhibits at the back, real pagination
  read back from Pages' own PDF.
- Highlighted review copy: `python3 build/build_review_highlights.py`.
- Verification state for every citation: `docs/Thesis_CitationChecklist_working_20261220.md`.
- Always pass `--resource-path=docs` to pandoc by hand, or figures silently drop.
- Equations use `$$`. `\[ \]` renders as an empty `[ ]` and deletes the formula.
