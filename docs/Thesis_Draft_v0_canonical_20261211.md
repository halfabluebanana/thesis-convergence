# Attributing convergence in agent populations

**Draft v0 — skeleton against the GR5999 structure.** 11 December 2026.

This is the shape of the document, not the document. Every section states its
page budget, what exists, and what it is written from. **Nothing here is final
prose.** Status words are used strictly:

- **READY** — the argument is settled and written down somewhere; this is
  transcription
- **PARTIAL** — material exists but needs writing
- **EMPTY** — nothing exists
- **BLOCKED** — waits on the pilot

Conversion used throughout: double-spaced 12pt ≈ **250 words per page**.

---

## The structure, against the spec

| § | Section | Pages | Words | Status | Written from |
|---|---|---:|---:|---|---|
| — | Cover page | 1 | — | READY | title, GR5999-03, Greg Eirich |
| — | Table of contents | 1 | — | READY | generated last |
| 0 | Abstract | 0.5 | 125 | EMPTY | write last |
| 1 | Introduction and research question | 2 | 500 | **READY** | `Thesis_Ch1_OpenQuestions…md` + deck 1–3 |
| 2 | Hypotheses | 0.5 | 125 | **PARTIAL** | deck 12. **Nulls are not yet stated as nulls** |
| 3 | Literature review | **15** | **3,750** | **EMPTY** | reading list v4, ~28 sources. **The long pole** |
| 4 | Data collection and methodology | **10** | 2,500 | **PARTIAL** | §3.1–3.6 unwritten; §3.7–3.8 over-long |
| 5 | Analysis | **10** | 2,500 | **BLOCKED** | floor pilot |
| 6 | Results | 2 | 500 | **BLOCKED** | floor pilot |
| 7 | Discussion | 2 | 500 | PARTIAL | deck 16 |
| 8 | Conclusion | 1 | 250 | PARTIAL | deck 17 |
| — | References | — | — | EMPTY | ~28 sources, APA, alphabetised |
| — | Appendices | — | — | **READY** | §3.7 and §3.8 move here in full |
| | **Total text** | **43** | **~10,750** | | |

**Three structural facts.**

The literature review is **the largest section in the thesis** and is at zero.
It is bigger than methodology and bigger than analysis. Everything else is
smaller than it feels.

**§3.7 (1,567 words ≈ 6.3 pp) and §3.8 (3,329 ≈ 13.3 pp) total 19.6 pages
against a 10-page methodology budget** that must also carry §3.1–3.6. They move
to appendices in full, with a two-page summary in §4. This is not a cut — it
keeps the pre-registration intact, dated and visibly written before the data,
which is the whole point of it.

**Analysis is 10 pages and Results only 2.** The weight is on interpreting the
floor, not reporting it. If the pilot does not run, **12 of 43 pages have no
content.**

---

## 1. Introduction and research question — 2 pp · READY

Not a literature review. An overview of the whole thesis.

- Agents built from one model start correlated; they agree before exchanging a
  message. Observed convergence = baseline homogeneity + exposure +
  transmission, and published work reports the sum while interpreting the last
  term.
- The three sub-questions, and which one this thesis measures.
- **Lead with monoculture** — the planted claim sits off the true value, so
  agreement-on-something-false is counted rather than inferred.
- State the scope honestly in the introduction, not only in limitations: one
  model, one task family, 24 agents, one arm executed.

Source: `Thesis_Ch1_OpenQuestions_canonical_20261211.md` (which three open
questions this answers, which four it informs, and the eight to leave out).

---

## 2. Hypotheses — 0.5 pp · PARTIAL

Have H1–H3. **Missing: the nulls, stated as nulls**, which the spec asks for
explicitly.

| | Alternative | Null |
|---|---|---|
| H1 | The floor is substantial but not saturated — severed adoption 10–45% on the binary grid, depending on temperature and coding rule | Severed agents do not move toward the planted claim beyond chance |
| H2 | Most of the channel effect is exposure — replay − severed is a large share of live − severed | Exposure adds nothing over the floor |
| H3 | Responsiveness adds little — live − replay is small | **Stated as equivalence, not as a null to fail to reject.** live − replay lies within ±10 points of WOA |

H3 is the one to be careful with: *"coordination is small"* is an equivalence
claim and is tested as one (TOST), never inferred from a failure to reject.
Write the SESOI into this section, not only into methodology.

---

## 3. Literature review — 15 pp · EMPTY · **the weekend's work**

Outline below. Roughly 3,750 words. Tells a story, no hypotheses, no
conditional language, every fact cited.

### 3.1 Why influence cannot be read off observation — ~3 pp

The identification problem, stated first because it is why the design is a
control rather than a regression.

- **Manski (1993)** — the reflection problem; endogenous, contextual and
  correlated effects are entangled. This thesis is that problem with the
  correlated-effects term made directly observable.
- **Shalizi & Thomas (2011)** — homophily and contagion are generically
  confounded in observational network data. The impossibility result the design
  routes around.
- **Centola (2010)**, **Centola & Macy (2007)** — experiments that assign ties;
  simple against complex contagion. ⚠️ These are why the claim is *traits*
  assignable alongside ties, **not** ties assignable for the first time.
- **Kleinberg & Raghavan (2021)** — algorithmic monoculture; correlated outcomes
  from a shared model, read substantively rather than as a nuisance.

### 3.2 Wisdom of crowds, and where the outcome measure comes from — ~3 pp

- **Lorenz, Rauhut, Schweitzer & Helbing (2011), PNAS** — the task
  specification, and convergence without accuracy gain. The six scored items and
  the human first-round aggregates come from here.
- **Soll & Larrick (2009)** — Weight of Advice. People select among discrete
  strategies rather than computing a weight, which is why the distribution is
  trimodal and why the median leads.
- **Yaniv (2004)** — egocentric discounting; why the mode at zero is the largest.
- **Bonaccio & Dalal (2006)** — the advice-taking review; the 20–30% band.
- **Harvey & Fischer (1997)** — the Judge-Advisor System paradigm this task
  implements.
- **Becker, Brackbill & Centola (2017), PNAS** — estimation in networks;
  decentralised beat centralised.

### 3.3 What has been measured in multi-agent LLM populations — ~4 pp

The occupied ground. Cite and differentiate; do not claim.

- **Not All Flips Are Conformity** (arXiv:2606.00820) — a severed control in a
  debate setting. 37% of answers change with no peer input; 29.3% adopt a peer
  answer net of that. **Verified.**
- **Debate or Vote** (NeurIPS 2025, arXiv:2508.17536) — measures the pre-debate
  aggregate: the severed baseline under another name, in the decision-rule domain.
- **Who Convinced Whom** (arXiv:2610.35930) — second floor precedent. ⚠️ Still
  flagged unread since 22 November.
- **Social Networks of LLM Agents** (arXiv:2607.03695) — its independent baseline
  is round-0 or pre-discussion, **not a sustained multi-round severed arm.**
  ⚠️ That distinction is what the remaining gap rests on and **has not been
  verified against the paper** (decision 12, Tier 0).
- **Coherence-Driven Belief** (arXiv:2610.02654) — network shape at matched
  degree; clustered 0.67 vs random 0.43. Why shape is cited rather than run.
- **Kong, Lai, Piao & Evans (2026)**, Semantic Collapse (arXiv:2605.17193) —
  thirteen interventions, none restoring semantic diversity. The nearest
  competitor; points the opposite way from the wording-before-conclusions idea.
- **Chen et al. (2026)**, Diversity Collapse, Findings of ACL — attributes
  collapse to topology rather than identity labels.
- **Wang et al. (2023)**, **Renze & Guven (2024)** — temperature and accuracy.
  ⚠️ They measure accuracy, not dispersion; they bound the sweep, not the floor.

⚠️ **Do not cite** Information Networks (arXiv:2611.11714) — withdrawn by its
authors a day after submission.

### 3.4 Structure, diffusion and the unit of inference — ~2 pp

- **Valente (1996)** — network exposure as a time-varying covariate.
- **Salganik, Dodds & Watts (2006)** — eight parallel worlds; the precedent for
  treating the run as the unit and for ten replicates.
- **Butts (2008)**, **Stadtfeld & Block (2017)**, **Steglich, Snijders & Pearson
  (2010)**, **Krackhardt (1988)** — the network-dynamics toolkit. Relevant again
  only if recipients become chosen rather than broadcast; say so and move on.

### 3.5 Estimating under the constraints this design creates — ~2 pp

- **Allison (1982)** — discrete-time hazard; why not Cox, too many ties.
- **Lakens (2017)** — equivalence testing; asserting smallness needs more power
  than asserting difference.
- **Cameron, Gelbach & Miller (2008)** — wild cluster bootstrap for few clusters.
  ⚠️ Specified in §3.7 and **still unread**.

### 3.6 The gap — ~1 pp

Severed controls exist in debate settings. Shape at matched degree exists. A
two-part decomposition exists. The combination — exposure held fixed,
responsiveness removed, on agents that converse — does not.

⚠️ **Do not claim**: that nobody runs a disconnected baseline · that shape is
open · that the decomposition is novel as a move.

---

## 4. Data collection and methodology — 10 pp · PARTIAL

Target ~2,500 words. §3.7 and §3.8 move to appendices; this section summarises
them in about two pages.

| Sub | Content | Status | Source |
|---|---|---|---|
| 4.1 | Design — three arms, three subtractions, the yoked control | EMPTY | deck 6–7; Crutchfield (1955), Church (1964) |
| 4.2 | Task and item set — two scored families, why Fermi | EMPTY | deck 10; Lorenz et al. (2011) |
| 4.3 | Agents and heterogeneity — 24 agents, personas vs identical, the temperature constraint as scope | EMPTY | deck 3 |
| 4.4 | **Outcome and coding** — WOA, median primary, trimodality, the three edge cases | EMPTY | **longest; draft first.** §3.8.2 has the argument |
| 4.5 | Estimands and units — agent for Q1, run for Q2/Q3 | EMPTY | deck 13; Salganik et al. (2006) |
| 4.6 | Estimation — Wilson, Kruskal–Wallis, permutation, TOST, hazard as description | EMPTY | deck 13–14 |
| 4.7 | Power and the design effect — formula stated, ICC left as a gap | **summary only** | Appendix A |
| 4.8 | Pre-registration and the kill criterion | **summary only** | Appendix B |

**Variables, for the spec's "explain your terms":**

- **Dependent**: Weight of Advice = (final − initial) / (planted claim − initial).
  Continuous. Median primary; mean reported for comparability with the human
  benchmark. Only `final` and `initial` are measured — the planted claim is set
  by design at 3× the item anchor.
- **Independent / manipulated**: arm (severed / replay / live); temperature
  (0, 0.3, 0.5, 0.7, 1.0); heterogeneity source (identical prompts / 24 personas).
- **Analysis parameter, not manipulated**: the adoption threshold. Applied after
  the fact, free, and reported as a surface — which is why it is dangerous and
  pre-registered.
- **Units**: the agent for Q1 (severed agents are independent by construction);
  the run for Q2 and Q3 (agents within a run are not).

**Data**: generated, not collected. 13,020 calls for the floor pilot — 217 agent
slots across ten cells × 12 items × 5 rounds. One row per agent-round-item in
`data/floor/<run-id>.jsonl`, logging the raw estimate, the agent's previous
answer, truth, seed value, raw text, token counts and which provider answered.
**Adoption is not coded in the harness**, so every coding rule stays computable
afterwards.

---

## 5. Analysis — 10 pp · BLOCKED on the pilot

The spec wants this to be the second-largest section. The floor surface can
carry it:

1. The floor by cell — median WOA across temperature × heterogeneity, with
   Wilson intervals.
2. **The threshold surface** — the same data at six coding rules. The
   demonstration that a single adoption rate is an arbitrary choice.
3. **Contamination control** — lorenz against fermi. Flat lorenz beside
   non-flat fermi indicates memorisation, not a floor.
4. **The human comparison** — agent WOA against the 20–30% band, on the same
   questions. Narrow but real evidence on simulation versus reality.
5. The determinism cell — T = 0 with identical prompts, n = 1 by construction.
6. The floor as a curve over rounds — no published figures exist for estimation
   tasks.
7. Whether the kill criterion is met, and what follows if it is.

⚠️ **If the pilot does not run, this section and §6 are empty** and the thesis
becomes design-and-pre-registration only.

---

## 6. Results — 2 pp · BLOCKED

Neutral reporting, tables, no interpretation. Tables carry the per-cell medians
and the threshold grid.

## 7. Discussion — 2 pp · PARTIAL

Findings against existing knowledge; limitations; future directions. From deck
16: few clusters per arm, the coding rule, floor saturation, cold replay text,
one task family. Causal inference is bounded by the control, not by adjustment.

## 8. Conclusion — 1 pp · PARTIAL

From deck 17. What generalises, what does not, what the programme opens.

## References — EMPTY

~28 sources, APA, alphabetised, in exact agreement with the citations.

## Appendices

- **A** — §3.7 Power and the design effect, in full
- **B** — §3.8 Pre-registration and the kill criterion, in full, dated
- **C** — the item set, both families, with sources and human aggregates
- **D** — acronym and terms key (deck 18 glossary)
