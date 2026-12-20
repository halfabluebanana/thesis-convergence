# Appendix C — Supplementary results

*Material supporting Chapters 5 and 6, produced by the scripts named at each
heading from `data/floor/*.jsonl`. Nothing here is required to follow the
argument.*

---

## C.1 Item-by-item comparison against the averaging null

`analysis/11_dispersion_null.py`. Live arm, Lorenz items, final round, persona
cells. Observed dispersion against the seed-free null, per temperature × item
cell. §5.5 summarises this table; it is reproduced because the median and the
cell count point in different directions and the reason is the item.

| Temperature | Item | Observed | Seed-free null | Observed tighter |
|---|---|---:|---:|---|
| 0.0 | L1 | 0.06% | 0.05% | |
| 0.0 | L2 | 0.04% | 0.00% | |
| 0.0 | L3 | 0.94% | 1.00% | yes |
| 0.0 | L4 | 0.00% | 1.10% | yes |
| 0.0 | L5 | 3.19% | 1.50% | |
| 0.0 | L6 | 2.37% | 7.44% | yes |
| 0.3 | L1 | 0.06% | 0.05% | |
| 0.3 | L2 | 0.04% | 0.00% | |
| 0.3 | L3 | 0.94% | 0.56% | |
| 0.3 | L4 | 0.00% | 0.91% | yes |
| 0.3 | L5 | 7.86% | 1.16% | |
| 0.3 | L6 | 0.00% | 7.38% | yes |
| 0.5 | L1 | 0.06% | 0.05% | |
| 0.5 | L2 | 0.04% | 0.00% | |
| 0.5 | L3 | 2.20% | 0.31% | |
| 0.5 | L4 | 0.00% | 0.92% | yes |
| 0.5 | L5 | 3.57% | 1.44% | |
| 0.5 | L6 | 2.42% | 7.40% | yes |
| 0.7 | L1 | 0.06% | 0.08% | yes |
| 0.7 | L2 | 0.04% | 0.00% | |
| 0.7 | L3 | 0.94% | 0.56% | |
| 0.7 | L4 | 0.00% | 0.29% | yes |
| 0.7 | L5 | 4.03% | 0.99% | |
| 0.7 | L6 | 1.15% | 7.58% | yes |
| 1.0 | L1 | 0.06% | 0.04% | |
| 1.0 | L2 | 0.04% | 0.00% | |
| 1.0 | L3 | 0.94% | 0.56% | |
| 1.0 | L4 | 21.16% | 1.05% | |
| 1.0 | L5 | 3.97% | 1.36% | |
| 1.0 | L6 | 0.00% | 8.07% | yes |

Median observed 0.06%, median null 0.74%, and the observed arm is strictly below
the null in 11 of 30 cells. Sixteen cells sit at or below 0.1% observed, but on
L1 and L2 the null is at or below that too, so those cells do not count towards
the total. The null ranges from 0.00% to 8.07% across these thirty cells and is
not concentrated in a narrow band.

### C.1.1 Sign-test specification and the treatment of ties

A cell counts towards the observed arm only where its dispersion is **strictly
below** the null's at the same round; an exact tie counts against the observed
arm. The test is a one-sided binomial sign test on the number of such cells
against a null proportion of 0.5. Cell-items share agents and runs, so the thirty
cells in each family are not independent draws, and the counts are read as a
statement about consistency across conditions rather than as a second test.

| Arm | Family | Round 1 | Round 4 |
|---|---|---|---|
| replay | Lorenz | 10/30 (p = 0.98) | 15/30 (p = 0.57) |
| replay | Fermi | 12/30 (p = 0.90) | 14/30 (p = 0.71) |
| live | Lorenz | 16/30 (p = 0.43) | 11/30 (p = 0.95) |
| live | Fermi | 9/30 (p = 0.99) | 9/30 (p = 0.99) |

## C.3 Sensitivity of the averaging null to weight, scale and decoding noise

`analysis/11_dispersion_null.py`, section 4. Final-round dispersion under the
null at each combination of feed weight *w*, averaging on the raw number or on
its logarithm, and decoding noise of 0 or 0.05 log units per agent per round.
Observed final dispersion is 1.0% in both connected arms.

| Arm | w | Averaging | Noise | Null final | Observed beaten by |
|---|---:|---|---:|---:|---:|
| replay | 0.25 | linear | 0 | 3.5% | 3.4× |
| replay | 0.25 | linear | 0.05 | 8.1% | 7.9× |
| replay | 0.25 | log | 0 | 3.2% | 3.2× |
| replay | 0.25 | log | 0.05 | 8.2% | 8.0× |
| replay | 0.50 | linear | 0 | 2.5% | 2.4× |
| replay | 0.50 | linear | 0.05 | 6.3% | 6.1× |
| replay | 0.50 | log | 0 | 2.6% | 2.6× |
| replay | 0.50 | log | 0.05 | 6.2% | 6.0× |
| replay | 0.75 | linear | 0 | 2.7% | 2.7× |
| replay | 0.75 | linear | 0.05 | 5.6% | 5.4× |
| replay | 0.75 | log | 0 | 2.8% | 2.8× |
| replay | 0.75 | log | 0.05 | 5.6% | 5.5× |
| live | 0.25 | linear | 0 | 7.4% | 7.4× |
| live | 0.25 | linear | 0.05 | 10.8% | 10.9× |
| live | 0.25 | log | 0 | 5.3% | 5.3× |
| live | 0.25 | log | 0.05 | 9.0% | 9.1× |
| live | 0.50 | linear | 0 | 6.7% | 6.7× |
| live | 0.50 | linear | 0.05 | 8.6% | 8.7× |
| live | 0.50 | log | 0 | 4.3% | 4.4× |
| live | 0.50 | log | 0.05 | 7.0% | 7.1× |
| live | 0.75 | linear | 0 | 5.2% | 5.3× |
| live | 0.75 | linear | 0.05 | 7.2% | 7.2× |
| live | 0.75 | log | 0 | 3.4% | 3.4× |
| live | 0.75 | log | 0.05 | 6.1% | 6.1× |
| live | 1.00 | linear | 0 | 3.9% | 3.9× |
| live | 1.00 | linear | 0.05 | 6.2% | 6.3× |
| live | 1.00 | log | 0 | 2.5% | 2.5× |
| live | 1.00 | log | 0.05 | 5.6% | 5.6× |

Two patterns are visible. Adding decoding noise raises the null's final
dispersion at every weight, which is why §5.3 omits it from the principal
specification: noise makes the null easier for the observed arms to beat.
Averaging on the logarithm converges slightly further than averaging on the raw
number at most settings, but the difference does not change any conclusion.

The rows above are the seed-free live null at w = 1.00 and the replay null at
each weight. The live rows at w = 1.00 with no noise reach 3.9% on the linear
scale here because this table pools item families; the by-family and seed-free
figures quoted in §5.5 are reported separately in Table 1a.

## C.4 L6: the eight severed observations with WOA above 1

`analysis/13_arm_contrasts.py` and the raw log. Severed arm, L6. These eight
agent-items account for 99% of the severed arm's mean WOA of 0.0060. The planted
claim on this item is 27,816 and the published true value is 9,272.

| Initial | Final | Absolute revision | WOA |
|---:|---:|---:|---:|
| 40,000 | 12,000 | 28,000 | +2.298 |
| 40,000 | 15,000 | 25,000 | +2.052 |
| 40,000 | 15,000 | 25,000 | +2.052 |
| 42,000 | 14,000 | 28,000 | +1.974 |
| 42,000 | 14,000 | 28,000 | +1.974 |
| 42,000 | 14,000 | 28,000 | +1.974 |
| 44,000 | 14,000 | 30,000 | +1.854 |
| 14,287 | 14,293 | 6 | +0.000 |

Each agent began above the claim and revised downwards towards the true value,
passing through the claim. Because WOA is a ratio against the distance from the
initial estimate to the claim, these revisions are recorded as adoption and
overshoot even though the agents were never shown the claim. Excluding L6 moves
the severed mean to 0.0000, the replay mean to −0.0015 and the live mean to
+0.0032 (§5.12).

`data/floor/live.jsonl`, seeded agent excluded, 13,800 rows. §6.7 reports the
total; this is the breakdown.

| Item | Rows on the planted value |
|---|---:|
| F5 | 1,125 |
| F6 | 52 |
| all other items | 0 |

On F5 the planted claim is three million and 212 of 217 severed agents give
exactly that number unaided, so agreement with the claim on this item carries no
information about transmission (§4.2, §5.12).
