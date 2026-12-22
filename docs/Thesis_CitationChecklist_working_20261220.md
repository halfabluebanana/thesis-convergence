# Citation checklist — working document

## 21 December — the reference list now exists

`Thesis_References_canonical_20261221.md` holds 34 entries in APA 7th,
alphabetised. State of each:

**Verified against the source on 21 December — trust as printed (8).** Banerjee &
Moghaddas; Batra, Khandelwal, Khemani, Thukral, Gumber, Lim, Kumar & Tan; Chen,
Tong, Yang, He, Zhang, Qingyun, Wang & He; Choi, Zhu & Li; Hao, Wu, Qiu, Xiao,
Xu, Zheng & Qin; Kong, Lai, Piao & Evans; Liu, Xiong, Zhang & Tang; Renze &
Guven. Both "et al." problems are closed — Kong and Chen now have full author
lists.

**Verified 20 December with DOIs (3).** Centola; Centola & Macy; Granovetter.

**Written from standing — authors, years, titles and venues reliable; volume,
issue, pages and DOIs reconstructed and NOT checked (22).** One spot-check pass
needed before printing. A DOI either resolves or it does not, so the pass is
mechanical. Six of these are also cited without having been read, which is the
separate matter below: Cameron/Gelbach/Miller, Church, Crutchfield, DeGroot,
Friedkin & Johnsen, Golub & Jackson.

**One specific doubt left.** ~~Chen et al.'s page range~~ **confirmed against the
ACL Anthology, 22 December: 251–306 is correct**, as is the DOI
10.18653/v1/2026.findings-acl.13. It is simply a long Findings paper. Kong et al.
still has no DOI — it is in Nature Machine Intelligence as of 1 December 2026 and
the entry carries the arXiv preprint link instead.

### ~~Unresolved: Wang et al. (2023)~~ — RESOLVED 22 December

Identified as **Self-consistency improves chain of thought reasoning in language
models**, ICLR 2023, arXiv:2203.11171. Adeline supplied the link; the paper was
checked against the claim before the entry was added, and it is now in the
reference list. **Every citation in the thesis now has a reference behind it.**

The claim in §3.3 holds: the paper has a section headed "Self-Consistency is
Robust to Sampling Strategies and Parameters" that varies sampling temperature
and reports accuracy at each, and it does not measure dispersion between
independently sampled outputs as an outcome.

Two things worth knowing if §3.3 is revisited. The temperature sweep is a
robustness ablation of a decoding method rather than the subject of the paper,
and its range is roughly 0.3–0.7, so it does not underwrite the grid ceiling —
Renze and Guven does that. And self-consistency **depends on** independently
sampled outputs differing from one another, which is its entire mechanism, while
never measuring how much they differ. That is a sharper instance of the thesis's
own argument than the sentence currently makes, and is available as one extra
clause if wanted.

### Resolved by the 21 December lookups

- **Renze & Guven (2024) closes Chapter 4's open item 2a.** They report that
  temperature from 0.0 to 1.0 has no statistically significant effect on
  problem-solving accuracy, and their own scope caveat is that the null applies
  over 0.0–1.0. That justifies the grid ceiling directly, so §4.3's sentence can
  become "the upper end of the range over which accuracy is reported as stable
  (Renze and Guven, 2024)". Note what is **not** established: they do not report
  accuracy *declining* above 1.0, so do not write that.
- **arXiv:2610.02654 needs a second look at how §3.3 describes it.** Its headline
  finding is a sigmoid adoption kernel — complex contagion with a threshold
  sensitive to claim plausibility, source reliability and agent disposition. The
  abstract does say "further spread on clustered than random networks", so §3.3's
  clustered-versus-random claim stands, but **"at matched degree" is not
  confirmed by the abstract** and should be checked or dropped. More
  substantively, a measured sigmoid adoption kernel bears directly on §5.7, which
  reports no consistent monotone exposure–adoption relationship. That is a real
  contrast the thesis does not currently engage.
- **Who Convinced Whom's author list matches** what was recorded from the
  18 December reading, exactly.


*Not part of the thesis. Moved out of Chapter 3 on 20 December 2026 when that
chapter was rewritten and shortened; the chapter no longer carries a review
appendix. Everything below is the verification state as it stood at that point.
Items resolved since are marked in place.*

**Verified 20 December 2026 — full references supplied, with DOIs:**

- Centola, D., & Macy, M. (2007). Complex contagions and the weakness of long
  ties. *American Journal of Sociology*, 113(3), 702–734.
  DOI: 10.1086/521848
- Centola, D. (2010). The spread of behavior in an online social network
  experiment. *Science*, 329(5996), 1194–1197. DOI: 10.1126/science.1185231
- Granovetter, M. S. (1973). The strength of weak ties. *American Journal of
  Sociology*, 78(6), 1360–1380. DOI: 10.1086/225469

Granovetter is new to the thesis as of the 20 December Chapter 3 rewrite, where
it contextualises Centola and Macy's contribution. The recent multi-agent
preprints were not verified in that pass.

**Still open at the time of the move:**

- **Cameron, Gelbach & Miller (2008)** — cited from standing, not from a reading.
  §3.5 says so in the chapter text, in bold, and the flag stays until the paper
  is read. It also underwrites the wild cluster bootstrap in Appendix A.
- **Renze & Guven (2024); Wang et al. (2023)** — §3.3 asserts only that they
  measure accuracy rather than dispersion across instances. Confirm, and obtain
  full citations. If Renze and Guven report accuracy as stable from 0 to 1.0 and
  declining above it, §4.3's temperature-ceiling sentence can be replaced with
  "the upper end of the range over which accuracy is reported as stable (Renze
  and Guven, 2024)" — see item 2a of the former Chapter 4 appendix.
- **Who Convinced Whom (arXiv:2610.35930)** — the 3.1–7.4 percentage point
  figures came from `pdftotext` on the PDF rather than the published version.
  Verify before print. The verbatim quotation was removed from Chapter 3 in the
  20 December rewrite, which retires that part of the risk.
- **arXiv:2610.02654** — the 0.67 and 0.43 figures were removed from the chapter
  on 20 December because what they measure was never established. They were
  briefly restored in a later draft the same day and removed again for the same
  reason; the chapter now says only that clustered networks converge more than
  random ones at matched degree. If the figures go back in, confirm the quantity
  first.
- **Kong, Lai, Piao & Evans (2026); Chen et al. (2026)** — full author lists
  needed for both. "et al." is not acceptable in a reference list.
- **Nineteen further sources need page numbers**, and six are cited from standing
  rather than from a reading: Golub & Jackson (2010), DeGroot (1974), Friedkin &
  Johnsen (1990), Crutchfield (1955), Church (1964), Cameron/Gelbach/Miller
  (2008).

---

## The Chapter 3 review appendix as it stood on 19 December

# NOT PART OF THE CHAPTER — review appendix

Remove before submission. This records what the draft rests on that has not been
checked, so that nothing here reaches the examiner unverified.

## A. Citations that must be checked against the source before submission

**Tier 0 — a claim in the chapter depends on it.**

1. ~~**arXiv:2607.03695, *Social Networks of LLM Agents*.**~~ **RESOLVED
   2026-12-15 — decision 12 closed.** Read §12.4 and §13.1 directly. The
   baseline is "the round-0 majority over the distributed beliefs", single-shot
   and pre-discussion, with no sustained disconnected condition anywhere in the
   paper, and the narrow end of the attention grid concentrates a reader on one
   source rather than none. The gap survives, and now rests on four distinctions
   rather than on the round count alone — the task-structure one is the
   strongest and is the one §3.6 leads with. Quotes used in §3.3 and §3.6 are
   verbatim from §12.4 and §13.1; **check them against the PDF once more before
   submission**, since they were transcribed from a reading rather than copied
   from the file.

2. ~~**arXiv:2610.35930, *Who Convinced Whom*.**~~ **READ 2026-12-18.** Batra,
   Khandelwal, Khemani, Thukral, Gumber, Lim, Kumar & Tan, submitted 18 October
   2026. It is a floor precedent and is now cited in §3.3 and §3.6. Its matched
   reflection condition — "each agent receives the same round message with the
   other agents' responses removed, for the same number of rounds on the same
   questions" — is a sustained round-matched severed baseline, so §3.6 no longer
   claims one as new. Three agents, copies of one model, three rounds and twelve
   in the long-horizon analysis. **No yoked, replay or non-reciprocal condition
   appears anywhere in the paper**, so the middle arm survives as the gap.
   Its questions are multiple-choice, which also keeps §5.6 out of its reach.
   The quoted control sentence and the 3.1–7.4 point unanimity figures were
   taken from the PDF text; **check them against the published version before
   submission**, and get the full reference.

3. **Cameron, Gelbach & Miller (2008).** §3.5 states plainly that it is unread.
   The procedure is correctly described at the level of its reputation. Confirm
   the small-cluster recommendation and the threshold at which the wild cluster
   bootstrap is advised before the power appendix is final.

**Tier 1 — specifics quoted from the outline rather than from the paper.**

4. **arXiv:2606.00820** — 37%, 29.3%, and the 36.98 / 46.85 / 50.56 condition
   figures, and the 3.71-of-13.58-point derivation. The outline marks the first
   two **verified**. The three condition figures come from the handover record
   and the derivation from it; re-check both against Table 1.

5. **arXiv:2610.02654** — clustered 0.67 against random 0.43. Confirm what the
   quantity is. The draft deliberately does not name it, because the outline
   does not, and a wrong noun here would be worse than a vague one.

6. **Kong, Lai, Piao & Evans (2026); Chen et al. (2026).** Thirteen
   interventions; topology-not-identity. Both taken from the outline. Chen is
   cited as Findings of ACL — confirm the venue and year, and get full author
   lists for both. "et al." in a reference list is not acceptable.

7. **Wang et al. (2023); Renze & Guven (2024).** The draft asserts only that
   they measure accuracy rather than dispersion, which is the outline's own
   caution. Confirm, and get full citations.

**Checked against the outline and internally consistent, but still needing page
numbers and full references:** Manski (1993); Shalizi & Thomas (2011); Centola
(2010); Centola & Macy (2007); Kleinberg & Raghavan (2021); Lorenz et al.
(2011); Soll & Larrick (2009); Yaniv (2004); Bonaccio & Dalal (2006); Harvey &
Fischer (1997); Becker, Brackbill & Centola (2017); Valente (1996); Salganik,
Dodds & Watts (2006); Butts (2008); Stadtfeld & Block (2017); Steglich, Snijders
& Pearson (2010); Krackhardt (1988); Allison (1982); Lakens (2017).

## B. Where the draft departs from the outline, and why

- **§3.2 gained Becker, Brackbill & Centola (2017) as a qualifier on Lorenz**
  rather than as a free-standing citation. The outline lists it as "decentralised
  beat centralised". Written as a qualification it does useful work — it stops
  §3.6 implying that convergence is uniformly bad — and it supplies a second
  reason shape is cited rather than run.
- **§3.3 engages Kong and Chen rather than distinguishing from them.** The
  outline calls Kong "the nearest competitor" pointing "the opposite way". On
  the pilot result the two are consistent, so the draft says so. If you would
  rather hold them at arm's length, this is the paragraph to change.
- **§3.1 spends a paragraph on what is *not* inherited from Centola.** The
  outline flags this as a warning; the draft makes it an argument, because the
  traits-alongside-ties distinction is the cleanest statement of what is actually
  new here and it is better made early than defended late.
- **arXiv:2611.11714 is named as excluded** rather than silently omitted. One
  sentence, and it forecloses a reviewer asking why it is missing.

## C. Budget

Body is **4,353 words ≈ 17.4 pages** against a 3,750-word, 15-page target —
**2.4 pages over**, after the 18 December prose pass (which cut 59 words net:
the Who Convinced Whom additions earlier that day had taken the body to 4,412).

| § | Words | Pages | Target | Gap |
|---|---:|---:|---:|---:|
| 3.1 Identification | 731 | 2.9 | 750 | −19 |
| 3.2 Wisdom of crowds | 755 | 3.0 | 750 | +5 |
| 3.3 Multi-agent LLM work | 1,269 | 5.1 | 1,000 | **+269** |
| 3.4 Structure and unit | 566 | 2.3 | 500 | +66 |
| 3.5 Estimation | 482 | 1.9 | 500 | −18 |
| 3.6 The gap | 499 | 2.0 | 250 | **+249** |

The overage now sits in §3.3 and §3.6, and both grew for the same reason: the
Who Convinced Whom read. Both are argued content rather than padding, so
trimming them means cutting an argument — a decision for the final pass.

**The §3.6 task-structure cut recommended here was made on 18 December**: the
summary paragraph came out and its one necessary clause — disconnection
measures the task rather than the agent — was folded into the middle-arm
paragraph, which also gained Crutchfield's yoked control. The
exposure/responsiveness against exposure/realized-influence distinction stays
in full. What remains in §3.6 above its target is the Who Convinced Whom
engagement and the four-non-claims paragraph, and neither is a summary of
something said elsewhere; cutting further means cutting a claim boundary.

## D. Two things to decide

1. ~~**Whether §3.3 should state the pilot result.**~~ **Decided 18 December:
   §3.3 states the pilot and keeps the forward references.** The numbers were
   repointed the same day, and four of the five were wrong independently of the
   chapter swap, so the swap rule alone would not have fixed them. Resolved by
   what each target section actually reports:
   - §6.6 → **§6.8**, the human-benchmark comparison, which is where Lorenz's
     published aggregates appear (Table 12).
   - §6.5 → **§5.8** for the dispositional mechanism, twice — once against the
     structural-transition paper, once on whether temperature separates
     instances.
   - §6.5 → **§5.9** for the monoculture result.
   - §5.2 → **§5.3**, which states "the hazard model has almost nothing to
     model" nearly verbatim.
2. ~~**Whether the H3 equivalence argument belongs in §3.5 or §2.**~~ **Closed
   19 December by observation — both, and they already agree.** The number
   appears exactly twice, identically: Ch2's H3 row states "within 10
   percentage points of Weight of Advice" and §4.8 states "ten percentage
   points" with its anchor to the 20–30% band. §3.5 states the equivalence
   method with no number, and §3.2 names the anchor with no number. The guard
   this item existed for — never twice with different numbers — holds; nothing
   needs to move. If any of those four places is edited later, check the other
   three.
