"""Build the v4 thesis reading list.

  Thesis_Reading_List_v4_canonical_20261205.docx

Supersedes v3. Same organising principle — every gating read is tied to the
decision it resolves — with the decision table brought up to 5 December and the
reading order rewritten for the days actually left.

Inherits house style from the same template the other thesis documents clone.
Re-runnable. Overwrites its own output only.
"""

import os
import sys

# The shared builders and the house-style template live in ../docs. fresh()
# clones the template using that module's own directory, so only the output
# path belongs to this folder.
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                os.pardir, "docs"))

from build_locked_docs import fresh, h1, h2, body, bullets, table

HERE = os.path.dirname(os.path.abspath(__file__))


def build():
    doc = fresh()

    h1(doc, "Thesis reading list v4 — the three gap decisions")
    body(doc, "Date: 5 December 2026 · Thesis due: 22 December 2026 — 17 days · "
               "Supersedes Thesis_Reading_List_v3_canonical_20261205.docx")

    # ------------------------------------------------------------ read first
    h2(doc, "Read this first")
    body(doc, "Why this is a v4 and not an edit. v3 was organised around four "
              "measurement decisions, all of which are now closed. What remains open is "
              "a different kind of question: not how to measure, but how narrowly the "
              "contribution can be claimed. Three decisions of that kind are promoted to "
              "Tier 0 below. They are the only reading that changes what the thesis is "
              "allowed to say.")
    body(doc, "What is preserved. v3's organising principle — every gating read tied to "
              "the decision it resolves — was right and is kept, as is the tier "
              "structure, the occupancy list and the do-not-cite list.")
    body(doc, "Canonical. This document is canonical for thesis reading. The Obsidian "
              "file Fellowship/Research Themes/Reading List.md is the Fellows list and "
              "contains unrelated material; its §16 is a partial copy of this one. If "
              "the two drift, this document wins.")
    body(doc, "Verification status. Items carried from v3 keep v3's own status. Nothing "
              "new has been read since 26 November — the four weeks since went into the "
              "harness, §3.7 and §3.8, not into reading.")

    # ------------------------------------------------- if you read only three
    h2(doc, "If you read only three")
    bullets(doc, [
        "Who Convinced Whom (arXiv:2610.35930) — already downloaded, flagged unread "
        "on 22 and 26 November. Second floor precedent.",
        "Debate or Vote (NeurIPS 2025) — measures the pre-debate aggregate, which is "
        "the severed baseline under another name.",
        "Multi-LLM Systems Exhibit Robust Semantic Collapse (arXiv:2605.17193) — "
        "already downloaded. The nearest competitor, and it points the opposite way "
        "from H4.",
    ])
    body(doc, "All three bear on what may be claimed rather than on how anything is "
              "measured. That is the difference between this list and v3: the "
              "measurement decisions are settled and the exposure now is to overclaiming, "
              "which has already happened once on the public project page.")

    # ------------------------------------------------------------ the design
    h2(doc, "The design this list now serves")
    table(doc, ["", ""], [
        ["Question", "How much of the convergence observed in agent populations is "
                     "attributable to communication at all?"],
        ["Q1 Floor", "With no communication, how much do copies of one model converge — "
                     "across temperature and heterogeneity source?"],
        ["Q2 Exposure", "Net of the floor, how much comes from messages merely "
                        "arriving? replay − severed"],
        ["Q3 Responsiveness", "Net of exposure, how much required an actual exchange? "
                              "live − replay"],
        ["Arms", "Severed · Replay · Live"],
        ["Wiring", "One — clustered ring lattice, k = 8. Degree fixed 7 Dec on "
                   "reachability: at k = 4 the diameter is 6 against 5 rounds"],
        ["Runs", "3 arms × 10 replicates = 30. A reallocation, not a power derivation "
                 "— see §3.7"],
        ["Unit", "The run for the arm contrasts; the agent for the floor, which pays no "
                 "design effect"],
        ["Outcome", "Weight of Advice, continuous. Median primary, mean reported for "
                    "comparability with the human benchmark. SETTLED 1 Dec"],
        ["Equivalence bound", "10 percentage points of WOA, anchored to the 20–30% human "
                              "band. SETTLED 5 Dec"],
        ["Rounds R", "Pilot 5. Confirmatory by rule in §3.8.1a — first round the floor "
                     "stops rising by 2 points, now floored at 3 and capped at 5"],
        ["Task", "Estimation in the Lorenz style, not coding"],
    ])
    body(doc, "Deck: Thesis_Design_v8_canonical_20261205.pptx. Design: "
              "Thesis_Design_LOCKED_canonical_20261205.docx. Pre-registration: "
              "Thesis_S3-8_PreRegistration_canonical_20261205.md.")

    # ------------------------------------------------------ the decision table
    h2(doc, "The decision table")
    body(doc, "The spine of the list. Decisions 1–11 are carried from v3 with their "
              "status updated. Decisions 12–15 are new.")
    table(doc, ["Open decision", "What closes it", "Status"], [
        ["1. Adoption-coding rule", "Soll & Larrick (2009)",
         "CLOSED 1 Dec — WOA primary, the adopted@x grid as robustness"],
        ["2. Temperature and the floor", "Wang et al. (2023) · Renze & Guven (2024)",
         "OPEN — the go/no-go. Sweep bounded at 0.0–1.2; the value is unset"],
        ["3. Unit of analysis", "Salganik, Dodds & Watts (2006)",
         "CLOSED — the run for contrasts, the agent for the floor"],
        ["4. Replay source — cold messages", "Not All Flips (read) · Church (1964)",
         "Leaning resolved. Note the bound weakens as R grows"],
        ["5. Estimator", "Allison (1982)",
         "CLOSED — discrete-time hazard, written into §3.6"],
        ["6. Reporting a null — the SESOI", "Lakens (2017)",
         "CLOSED 5 Dec — 10 percentage points of WOA"],
        ["7. Few-cluster inference", "Cameron, Gelbach & Miller (2008)",
         "OPEN — wild cluster bootstrap specified in §3.7, reference still unread"],
        ["8. Rounds R", "Valente (1996) · Centola (2010)",
         "OPEN and blocking. Harness default is 3; the R >= 10 figure was powered for "
         "the relational event model and died with it"],
        ["9. Broadcast or chosen recipients", "Butts (2008) · Stadtfeld & Block (2017)",
         "Tier 4 — decides nothing before 22 December"],
        ["10. Seed position", "—", "CLOSED — randomise, report sensitivity"],
        ["11. Advisor sign-off", "—", "Not a reading problem"],
        ["12. How narrow is the gap claim?",
         "Who Convinced Whom · Debate or Vote · Social Networks of LLM Agents",
         "NEW — Tier 0, highest stakes"],
        ["13. Does H4 survive?", "Kong et al. (2026) · Chen et al. (2026)",
         "NEW — Tier 0"],
        ["14. Is the floor monoculture or baseline?",
         "Chen et al. (2026) · Kleinberg & Raghavan (2021)", "NEW — Tier 0"],
        ["15. Which measure the kill criterion runs on", "—",
         "CLOSED — WOA. code_floor.py filters on woa_median against KILL_WOA, computed "
         "from SESOI; the grid survives only as a printed diagnostic"],
    ])

    # ------------------------------------------------------------- tier zero
    h2(doc, "Tier 0 — gating, this week")

    body(doc, "Decision 12 — how narrow is the gap claim? This governs what §3.1 and the "
              "introduction may assert. A false gap claim was live on the public project "
              "page for weeks once already, which is the reason this sits at the top.")
    bullets(doc, [
        "Who Convinced Whom, arXiv:2610.35930 — downloaded, unread since 22 November. "
        "Second floor precedent.",
        "Debate or Vote, NeurIPS 2025, arXiv:2508.17536 — isolates the multi-agent "
        "contribution by measuring the pre-debate aggregate. The severed baseline "
        "arriving under a different name, in the decision-rule domain. Engage directly; "
        "do not cite in passing.",
        "Social Networks of LLM Agents, arXiv:2607.03695 — its independent baseline is "
        "round-0 or pre-discussion, NOT a sustained multi-round severed arm. That "
        "distinction is what the remaining gap rests on, and it has not been verified "
        "against the paper.",
    ])
    body(doc, "The question to answer while reading: is the claim that nobody runs a "
              "sustained severed arm, or something narrower? Write the surviving sentence "
              "down before moving on.")

    body(doc, "Decision 13 — does H4 survive? H4 predicts that wording converges ahead of "
              "conclusions. Kong et al. report the opposite: substance converging "
              "underneath surface variety.")
    bullets(doc, [
        "Multi-LLM Systems Exhibit Robust Semantic Collapse, Kong, Lai, Piao & Evans, "
        "arXiv:2605.17193 — downloaded. Thirteen interventions, none restoring semantic "
        "diversity. Check whether any functions as a disconnected baseline, which would "
        "also bear on decision 12.",
        "Diversity Collapse in Multi-Agent LLM Systems, Chen et al., Findings of ACL "
        "2026 — downloaded. An appendix ablation attributes collapse to topology rather "
        "than to identity labels.",
    ])
    body(doc, "Read with one constraint already in hand. Every pre-registered measure is "
              "numeric — Weight of Advice on estimates, plus the binary grid. Nothing "
              "measures similarity of wording, so as the design stands H4 cannot be "
              "tested. The harness does log each reply's raw text, so the data would "
              "exist, but a measure added after the pilot runs is not pre-registered.")
    body(doc, "Outcome: keep H4 as stated, reverse it, or drop it. All three are "
              "defensible; leaving it ambiguous is not. The constraint above argues "
              "against keeping it as a fourth tested hypothesis — the live choices are "
              "dropping it, or carrying it as a limitation the reading informs.")

    body(doc, "Decision 14 — is the floor a monoculture finding or a measurement "
              "baseline? If the severed floor lands near ceiling, that is either a "
              "substantive result about shared disposition or a methods result about what "
              "a baseline is worth. It decides the shape of the discussion chapter.")
    bullets(doc, [
        "Chen et al. again — alignment described as a global semantic regulariser "
        "producing a floor that structural interventions do not fully breach. That floor "
        "is this thesis's quantity, observed incidentally by authors not looking for it.",
        "Algorithmic monoculture and social welfare, Kleinberg & Raghavan, PNAS 118:22 "
        "(2021) — the substantive reading of correlated outcomes from a shared model. "
        "Not yet downloaded.",
    ])

    # -------------------------------------------------------------- tier one
    h2(doc, "Tier 1 — before the pilot")
    bullets(doc, [
        "Valente, Social Networks 18:1 (1996), 69–89, and Centola, Science (2010) — "
        "closes decision 8. Network exposure as a time-varying covariate, and the input "
        "to re-deriving R for adoption spread rather than for reciprocity detection.",
        "Cameron, Gelbach & Miller, Review of Economics and Statistics 90:3 (2008) — "
        "closes decision 7. Wild cluster bootstrap for few clusters. Specified in §3.7 "
        "and still unread; pair with MacKinnon & Webb on few-cluster failure modes.",
        "Church, Psychological Bulletin 62:2 (1964) — the yoked-control critique, which "
        "is the cold-message problem under its original name. Read before the defence "
        "rather than before the pilot.",
    ])

    # ------------------------------------------------------------- tier two +
    h2(doc, "Tier 2 — the identification spine")
    body(doc, "Unchanged from v3 and still load-bearing. These make the research question "
              "legible as social science; most are already read.")
    bullets(doc, [
        "Manski (1993) — the reflection problem; why peer effects are not identified "
        "observationally.",
        "Shalizi & Thomas (2011) — homophily and contagion generically confounded. The "
        "impossibility result the design routes around.",
        "Crutchfield (1955) — the sham arm run on people; seventy-year pedigree for the "
        "replay condition.",
        "Lorenz, Rauhut, Schweitzer & Helbing (2011), PNAS — the task specification, and "
        "convergence without accuracy gain.",
        "Becker, Brackbill & Centola (2017), PNAS — estimation in networks; decentralised "
        "beat centralised.",
        "Soll & Larrick (2009) and Bonaccio & Dalal (2006) — promoted into the spine. "
        "Between them they supply the outcome variable, its edge cases and the "
        "equivalence bound.",
    ])

    h2(doc, "Tier 3 — occupancy: cite and differentiate, do not claim")
    bullets(doc, [
        "Not All Flips Are Conformity, arXiv:2606.00820 — severed control in a debate "
        "setting; 37% of answers change with no peer input.",
        "Coherence-Driven Belief Formation, arXiv:2610.02654 — clustered 0.67 against "
        "random 0.43 at matched degree. Read and resolved 23 November.",
        "Reliability–Contagion Feasibility, arXiv:2607.21912 — independently states the "
        "exposure-volume confound. Cite it; it converts a private worry into a response "
        "to a published objection.",
        "At Equal Inference Cost, Multi-Agent Structure Does Not Beat a Single Frozen "
        "Agent, arXiv:2609.04217 — the strongest statement of the null.",
        "Flooding Spread of Manipulated Knowledge, arXiv:2407.07791 — downloaded. "
        "Propagation established without decomposition.",
    ])
    body(doc, "Do not claim: that nobody runs a disconnected baseline · that the shape "
              "question is open · that the decomposition is novel as a move.")

    h2(doc, "Tier 4 — deferred, shape and content")
    bullets(doc, [
        "Centola & Macy (2007) · Centola (2010) — simple against complex contagion.",
        "Social Norm Diffusion in Societies, arXiv:2610.18501 — the content-cost "
        "dimension.",
        "Butts (2008) · Stadtfeld & Block (2017) · Steglich, Snijders & Pearson (2010) · "
        "Krackhardt (1988) — the network-dynamics toolkit. Relevant again only if "
        "recipients become chosen rather than broadcast.",
        "Prins, Shafiee Kamalabad & Oberski (2027) — receiver inference; matters only "
        "for an observational companion chapter.",
    ])

    h2(doc, "Tier 5 — depth on demand")
    bullets(doc, [
        "Capability-gap framing, occupied: arXiv:2601.11327 · arXiv:2602.13639 · "
        "arXiv:2605.06028.",
        "Status generalisation for the named next study: Berger, Cohen & Zelditch "
        "(1972) · Correll & Ridgeway (2003).",
        "Coding-rule depth: Yaniv (2004) · Moussaïd et al. (2013) · Harvey & Fischer "
        "(1997), the Judge-Advisor System paradigm this task implements.",
    ])

    # ---------------------------------------------------------- reading order
    h2(doc, "Reading order for the days that are left")
    table(doc, ["When", "Read", "Then"], [
        ["5–6 Dec", "Who Convinced Whom · Kong et al.",
         "Both already downloaded. First pass at decisions 12 and 13"],
        ["6 Dec", "Pull three PDFs from CLIO",
         "Debate or Vote · Social Networks of LLM Agents · Kleinberg & Raghavan"],
        ["7 Dec", "Chen et al., Diversity Collapse", "Close decision 14"],
        ["8–9 Dec", "Debate or Vote · Social Networks of LLM Agents",
         "Close decision 12. Write the surviving gap sentence into §3.1"],
        ["9 Dec", "Valente · Centola", "Set R. Unblocks §3.8.1 and therefore the pilot"],
        ["10 Dec onward", "Nothing new",
         "Run the pilot, then draft §3.4. Everything below Tier 1 is write-up reading"],
    ])
    body(doc, "Tiers 2 to 5 are write-up reading. None of it blocks the harness, and none "
              "of it should be read before the pilot runs.")

    # -------------------------------------------------------------- the nots
    h2(doc, "What this list does not contain, and what must not be cited")
    bullets(doc, [
        "Information Networks, arXiv:2611.11714 — WITHDRAWN by its authors a day after "
        "submission. Removed from the deck. Must not be cited.",
        "Any claim that a single initialisation sentence moved collective payoff more "
        "than three times the topology range. Search asserted it; direct fetch did not "
        "confirm it.",
        "A resolution of the clustering-coefficient discrepancy — C around 0.17 in notes "
        "against 0.04 realised. Less urgent under a single wiring, still unresolved.",
        "Any dispersion-across-temperature figures for estimation tasks. None exist. "
        "This is the gap the pilot fills, and it is a small methodological contribution "
        "in its own right.",
        "Eight papers surfaced on 24 November that remain unverified — one search pass, "
        "not read.",
    ])

    out = os.path.join(HERE, "Thesis_Reading_List_v4_canonical_20261205.docx")
    doc.save(out)
    return out


if __name__ == "__main__":
    print(f"wrote {build()}")
