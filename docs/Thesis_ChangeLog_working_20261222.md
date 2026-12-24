# Thesis — what changed, and what is outstanding

**22 December 2026, updated through the afternoon. Not part of the thesis.** Submission is tomorrow at midnight. Companion to
`build/Thesis_ReviewHighlights.docx`, which is the same document with every edit
highlighted in place.

Everything below is committed on top of `d67829e`, the last commit before this
work began.

---

# Part 1a — 22 December

## Chapter 1 had never been given the Chapter 8 treatment

Four overclaims of the same class were still in it. Dissenters "adopt an
existing modal estimate"; the population "converges towards a value that was
already prevalent"; accuracy improves "through the adoption of an existing
value"; and communication increases prevalence "without increasing the
independence of the evidence". The 20 December commit message states outright
that the pre-existing description "does not stand" — that session fixed it in
Chapter 5 and left it in Chapter 1.

All four corrected, then Adeline rewrote §1.1's closing paragraph and §1.4's
second contribution, both of which are sharper than what they replaced and are
in. **That fresh paragraph reintroduced "existing modal estimates" for the
fourth time today.** It is the natural way to describe the finding and it is
wrong, which is why Figure 5 exists.

A sweep of every chapter and appendix for that phrasing came back clean — the
six remaining hits are all legitimate: conceptual framing in §1.1 and §3.1,
homophily in §1's opening, the correct caveats in §5.6 and D.3.1, and §5.7's
claim about the round-0 mode's accuracy, which genuinely is pre-existing.

## The single-agent artefact, and the vocabulary pass

§1.3 claimed median dispersion of zero "at every temperature", which includes
the one temperature where a single agent makes dispersion undefined. Corrected
in five places, then reworded twice more: the first fix raised a question it did
not answer, and the second had the arithmetic wrong. It now reads *twelve
questions at four temperatures, giving 48 combinations; in 36 of them, every
agent returned exactly the same number.* The arithmetic is visible, so "at each
temperature" cannot creep back.

**Jargon pass on the framing chapters.** "Cell" is now absent from Chapters 1
and 8 — it means one question at one temperature and is not defined until §4.4.
"Arm" was used from §1.2 onward and never introduced; §1.2 now names it once.
Chapters 3 to 6 and the appendices are deliberately untouched: precision is
their job and Appendix E backs them.

## Tables are single-spaced

Table cells carry BodyText, the body style, so the stylesheet cannot separate
them from prose. The build now overrides spacing paragraph by paragraph inside
each table after pandoc runs. **The exhibits section fell from 77 pages to 56,
and the document from 226 to 205.**

## References are closed

**Wang et al. (2023) identified** from the link Adeline supplied: *Self-consistency
improves chain of thought reasoning in language models*, ICLR 2023,
arXiv:2203.11171. Checked against the claim before adding — the paper does vary
sampling temperature and report accuracy, and does not measure dispersion
between sampled outputs. **Every citation in the thesis now has a reference
behind it, and every reference is cited.**

**Chen et al.'s page range confirmed** against the ACL Anthology: 251–306 and the
DOI are both correct as printed. It is simply a long Findings paper.

`build/Thesis_ReferenceWorksheet.docx` is a tick-list for the remaining pass:
one specific item (Kong et al.'s DOI) and 23 entries whose volume, issue, pages
and DOI are reconstructed and unopened.

## A warning about the Pages round trip

Two passages came back from the hand-edited draft damaged: three words had
vanished from the Centola sentence, and §1.4 arrived with two sentence-halves
spliced together. Neither was an edit — that is what copying prose out of a
rendered document and back does. **Every paste is now diffed against the
committed version before being applied.**


## A finding in the logs, not the prose

**The replay arm's temperature-zero identical-prompt cell contains no replay.**
Verified directly: 60 rows, one agent, `peers_shown = 0` in every row,
`advice_value` null in every row. The adjacent cell at temperature 0.3 has 1,440
rows, 24 agents and `peers_shown = 8` throughout.

The cause is structural. The replay feed is built from the estimates an agent's
lattice neighbours gave in the source run, and the source run's corresponding
cell also contains one agent — so no degree-eight feed can be constructed. The
replay collapse was therefore never an independent decision justified by expected
determinism at temperature zero. It is a consequence of the severed collapse.

This matters because §6.1 reported that agent's stability alongside the severed
arm's, which implied the replay manipulation was present and produced no
movement. It was absent. **§4.3 and §6.1 are both rewritten** to separate the
three arms' cases: severed and probe collapsed by design, replay collapsed as a
consequence, and the probe's planted claim was delivered to the single agent
while replay's feed was not. Both sections now also state that a population of
one has zero dispersion by construction, so that zero is not evidence of
agreement between agents.

§6.1 additionally notes that Table 11 retains the degenerate cell, leaving 60
rows inside the replay denominator in which no peer estimate was shown.

## §7.3 is now the consolidated confirmatory design

The proposed experiment was scattered across §2.3, §4.6, §4.7, §5.12 and §7.3,
and the first draft of §8.4 had begun specifying it more completely than the
section it deferred to. §7.3 now carries it as six decisions — yoked replay,
revised hypotheses, revised primary outcome, claim calibration, replication and
inference, mechanism identification — plus the two parameters that must be
resolved before a new registration rather than inherited: the rounds rule, which
is defined on median Weight of Advice and stops referring to the registered
outcome if that changes, and the adoption threshold the hazard covariate depends
on.

The division of labour is now explicit. **§5.12** establishes the empirical
problems with claim selection, **§7.3** carries the design, **§8.4** summarises.

Two judgement calls, both reversible and both flagged in the chapter header: the
old self-reliance-under-exposure item is folded into decision 6, and the
capability-and-position item is dropped as the one extension that followed from
other people's designs rather than from anything this pilot measured.

## Chapter 8 rewritten

Eight overclaims removed. Exact adoption is on the **terminal** mode and is not
necessarily a value held at round 0; averaging and discrete adoption are not
mutually exclusive, and what the analysis establishes is an excess rate against a
benchmark; initial agreement is measured directly rather than as a correlation;
informational independence is not measured at all; neither outcome measure is
wrong, each answers a different question; H2's ratio was undefined independently
of the replication shortfall; the floor is near zero rather than zero; and
agreement can be informative without constituting independent corroboration.

## The single-agent cell was being reported as a measured zero

The same artefact turned up a second time, in a different place. At temperature
zero under identical prompts **every cell holds one agent**, so the coefficient
of variation is undefined there, not zero. Five passages claimed median
dispersion of zero "at every temperature", which imports a mathematical
certainty into an empirical claim. §5.8 was already contradicting itself,
asserting every temperature and then counting the forty-eight *non-zero*
temperature cells two sentences later.

All five corrected: §1.3, §5.2, §5.8, §6.6 and §8.1. **The finding is unaffected
and reads better stated precisely** — four temperatures, twenty-four agents per
cell, median CV of exactly 0.0000%. Stated that way it is a stronger sentence
than "zero at every temperature" ever was.

§1.3 was then reworded a second time. "Zero across every experimental cell in
which it is defined" was accurate but raised a question it did not answer, in a
chapter that should not carry methodological caveats. It now reads: *zero at all
four temperatures at which twenty-four agents were run: every agent in the cell
gives the same number.*

## Eight figures, numbered 1 to 8

**The thesis had no Figure 1.** Captions ran 2, 3, 4 — the numbering simply
started at 2. Five schematics now fill the gap and sit where the prose has
repeatedly gone wrong, and the numbering was done in a single pass so this is
the last renumber.

| | Figure | Where |
|---|---|---|
| **1** | The live − replay contrast changes three things at once | §4.1 |
| **2** | Population size in every cell of the grid — 217 against 240 | §4.3 |
| **3** | What the single-agent cell establishes, and what it does not | §4.3 |
| **4** | What Weight of Advice reads at each position | §4.4 |
| **5** | Dissenters and adoption defined against different estimates | §5.6 |
| 6–8 | The three that already existed | §6.4, §6.6, §6.8 |

Figures 2 and 3 follow designs you drew. Figure 1 covers the hardest paragraph
in Chapter 4 — the three differences H3's equivalence bound is applied to
jointly. Figure 4 carries six cases prose cannot hold at once: zero, a half,
one, below zero, above one, and the undefined case. Figure 5 is the error that
appeared three times in drafts.

All five are schematics and say so; none plots measured data. Source is
`thesis-convergence/analysis/14_explainer_diagrams.py`, in the repository's house
plot style, with every distinction carried by position or fill as well as colour
so they survive greyscale printing.

**Still available if you want them:** the three arms rebuilt (`fig9_arms.png`
exists but its captions carry the one-capability framing Chapter 2 abandoned),
seed placement per item, the ring lattice with rings 1 to 3, the
registered-versus-exploratory timeline, and discrete adoption against averaging.

---

# Part 1b — 21 December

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
| Chapters 1–8 | 87 |
| References | 5 |
| Appendices A–E | 56 |
| Tables and figures | 56 |
| **Total** | **205** |

Chapter 3 measures 25 pages, not the 20.5 previously recorded. Since the 40–45
limit is not enforced, none of this needs cutting.

---

# Part 2 — Outstanding

## Blocking, in order

1. ~~Decide on single-spaced tables.~~ **Done** — the build does it, and
   pagination is settled at 205 pages.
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

## References — closed

**All 35 entries are verified. This is no longer outstanding.** The 23 written
from standing were resolved against the Crossref API on the evening of
22 December: each DOI fetched, and the returned title, journal, volume, issue,
pages and year compared with the entry as printed. All 23 agree, and no
discrepancy was found anywhere in the bibliography.

Twenty-nine entries carry a DOI and all twenty-nine resolve to the matching
paper. Six carry none, correctly — five arXiv preprints, plus Wang et al., since
ICLR issues no DOIs.

**Two corrections applied:**

- **Kong et al.** now carries the published article: *Nature Machine
  Intelligence*, 8(12), 1901–1911, DOI `10.1038/s42256-026-01345-2`. The
  published title spells out "Multi-large language model systems" where the
  arXiv preprint says "Multi-LLM Systems", so the title changed too.
- **Choi, Zhu & Li** was styled as a preprint while also naming the proceedings.
  It is now a proceedings entry. The venue checks out: arXiv's comments field
  reads NeurIPS 2025 Spotlight, and NeurIPS 2025 is volume 38.

**Chen et al.'s page range is correct.** 251–306, confirmed against Crossref as
well as the ACL Anthology. It is simply a long Findings paper, and the worry
recorded here on 22 December is retired.

The only values nothing confirmed are the closing pages of Allison (1982) and
Manski (1993), because Crossref stores a start page for both. Neither is worth
chasing.

Six entries are additionally cited **without having been read** — Cameron,
Gelbach & Miller; Church; Crutchfield; DeGroot; Friedkin & Johnsen; Golub &
Jackson. That is a separate matter from the bibliography, it is about what the
thesis cites rather than whether the citation is right, and it is recorded in the
citation checklist. Cameron, Gelbach & Miller was flagged unread in bold in
§3.5; that note has since been removed.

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
- **An abstract.** The guidance marks it optional. §8.1 gives you most of it.

## Deferred by agreement

**"Anticonservative"** appears once each in §6.3.1 and §7.2. It means a test
whose real false-positive rate exceeds its nominal one — intervals too narrow,
rejects too readily — which is what the agent-item bootstrap does to H2 and H3
by treating dependent agents as independent. The plain substitution is "would
overstate the precision of those tests". Adeline asked to come back to this.

**§8.4 opens with "revised estimands"**, the one place the conclusion still asks
something of the reader. "Revised outcome measures" would carry it.

## Lower value

Source lines under the tables, naming the log and the producing script.
More diagrams, if they earn their place: the three differences inside
live − replay, the replay feed's assembly including the broken cell, the ring
lattice with rings 1 to 3, seed placement per item, and the
registered-versus-exploratory timeline. The two highest-value ones are done.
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
