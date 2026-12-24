# 2. Hypotheses

*Draft, 15 December 2026; rewritten 20 December so that H3's outcome matches
§5.4 and §6.3.1, the three differences inside live − replay replace the
one-capability framing, and the median-of-zero claim is no longer described as a
point mass. Formulas use `$$` delimiters, which pandoc renders as Word equations;
`\[ \]` is silently dropped.*

---

The three registered hypotheses concern independent revision, exposure to peer
estimates and the additional contribution of reciprocal communication. They
correspond to the severed floor, the replay − severed contrast and the
live − replay contrast, respectively.

The hypotheses and their associated nulls were registered on 5 December 2026,
before experimental data collection. The registration and subsequent amendments
are reproduced in Appendix B.

The third hypothesis concerns equivalence and therefore requires a pre-specified
smallest effect size of interest (SESOI). This is fixed at 0.10 WOA units,
informed by the mean WOA of 0.20–0.30 reported in the human advice-taking
literature (§3.2).

Soll and Larrick (2009) find that revision frequently takes one of a few discrete
forms: retaining an initial estimate, averaging it with the advice, or adopting
the advice outright. Their findings suggest that variation in WOA may reflect
differences in the form of revision rather than its magnitude alone. The median is
therefore registered as the cell-level statistic (§4.4), and the hypotheses below
are claims about that estimand rather than about revision behaviour in general.

## 2.1 Registered hypotheses

| Hypothesis | Alternative hypothesis | Null hypothesis |
|---|---|---|
| **H1 — The severed floor** | Agents exhibit movement towards the planted claim despite not receiving it. Adoption rates are predicted to range from 10% to 45%, depending on sampling temperature and the adoption threshold. | Severed agents do not exhibit movement towards the planted claim beyond chance. |
| **H2 — Exposure** | Exposure to peer estimates accounts for a substantial proportion of the overall channel effect. The replay − severed contrast constitutes a large share of the live − severed contrast. | Exposure contributes no additional movement towards the planted claim. The replay − severed contrast is zero. |
| **H3 — Responsiveness** | The live − replay contrast lies within the equivalence bounds of ±0.10 WOA units. | The live − replay contrast lies at or outside either equivalence bound. |

### H1 — The severed floor

The first hypothesis concerns the extent to which agents revise their estimates
independently of communication.

Since severed agents do not receive the planted claim, any movement towards it
occurs without exposure to that claim. Such movement may arise from stochastic
variation, independent reconsideration or common dispositions associated with the
underlying model.

The registered prediction is that adoption rates range from 10% to 45% across the
temperature and threshold grid. A floor of this magnitude would indicate
substantial independent revision while leaving room for additional movement
associated with communication.

### H2 — Exposure

The second hypothesis concerns the contribution of exposure to peer estimates in
the absence of reciprocal exchange.

Let $\theta_S$, $\theta_R$ and $\theta_L$ denote the registered WOA estimands
for the severed, replay and live arms, respectively. The proportion of the overall
channel effect associated with exposure is expressed as:

$$\frac{\theta_R - \theta_S}{\theta_L - \theta_S}$$

The hypothesis predicts that exposure accounts for a substantial proportion of the
overall channel effect.

This estimand requires a nonzero denominator. If the live − severed contrast is
zero, the proportion cannot be calculated. The implications of this condition for
the observed results are discussed in §2.3.

### H3 — Responsiveness

The third hypothesis concerns the magnitude of the difference between the live and
replay arms. The registered equivalence bounds are:

$$-0.10 < \theta_L - \theta_R < 0.10$$

The hypothesis is motivated by the possibility that exposure to peer estimates
accounts for much of the movement associated with communication, leaving a
comparatively small additional difference between replay and live.

However, the live − replay contrast does not isolate responsiveness. The replay
feed is harvested from severed runs, meaning that its messages are produced
independently of interaction and without exposure to the planted claim.

The contrast therefore incorporates three differences:

- Whether agents participate in reciprocal communication.
- Whether the estimates they receive are generated independently or through
  interaction.
- Whether the planted claim is introduced into the communication environment.

The equivalence bounds apply to the combined contrast. Establishing equivalence
would indicate that the net difference between the implemented conditions is
smaller than the SESOI. It would not establish that each of the three components
is individually negligible, since their effects could offset one another.

Isolating responsiveness would require a more closely matched replay condition,
using recordings from independent live runs. The harness already permits the
selection of a different source condition. This extension is discussed in §7.3.

## 2.2 Equivalence testing

H3 is evaluated through equivalence testing rather than a conventional test of
difference.

A non-significant difference between live and replay would not establish
equivalence. It could arise because the two conditions produce similar outcomes or
because the experiment lacks sufficient precision to distinguish them.

The registered procedure therefore uses two one-sided tests (TOST). Writing
$\Delta = \theta_L - \theta_R$, the hypotheses are:

$$H_0:\ \Delta \leq -0.10 \quad\text{or}\quad \Delta \geq 0.10$$

$$H_A:\ -0.10 < \Delta < 0.10$$

Both one-sided tests must reject their respective null hypotheses before
equivalence can be established.

At a significance level of 0.05 for each test, the corresponding 90% confidence
interval must lie entirely within the equivalence bounds, provided the interval
and tests are constructed using compatible procedures.

If the experiment is insufficiently precise to establish equivalence, the observed
interval is reported alongside this limitation. The bounds are not widened
retrospectively to accommodate the results.

The registered procedure requires independent run-level observations. The
implications of the reduced number of runs in the pilot are discussed in §4.6.

## 2.3 Outcomes of the registered hypotheses

I ran the three experimental arms on 12 and 15 December 2026. The pilot
contains one run per arm rather than the ten independent runs specified in the
registration.

The following table summarises the observed outcomes relative to the registered
predictions. Detailed results and analysis are presented in §6.3 and §5.4.

| Hypothesis | Outcome |
|---|---|
| **H1 — The severed floor** | **Prediction not supported.** The registered adoption rates range from 10% to 45%. Observed rates range from 0.29% to 0.50% across the registered thresholds. No threshold brings the observed floor within the predicted range. |
| **H2 — Exposure** | **Not evaluated.** Both the replay − severed and live − severed contrasts are zero on the registered median WOA estimand. The resulting ratio, 0/0, is undefined. |
| **H3 — Responsiveness** | **Descriptively consistent with equivalence; registered test not implemented.** Median WOA is zero in both arms, and the descriptive intervals for the contrasts fall within the registered equivalence bounds. However, the pilot does not contain the independent runs required to estimate between-run uncertainty or implement the registered equivalence test. |

The outcome of H1 establishes that the observed floor is considerably smaller than
anticipated. It does not establish that independent revision is entirely absent.

I report H2 as not evaluated rather than redefining it using a different
outcome.
Although dispersion exhibits substantial differences between the arms, replacing
the registered WOA estimand with dispersion would constitute a different
hypothesis. The re-specification required for a confirmatory experiment is
discussed in §7.3.

For H3, the observed similarity in median WOA must be distinguished from
equivalence established through statistical inference. Both conditions contain
individual revisions despite having medians of zero. Moreover, the live and replay
arms exhibit differences in other outcomes, including the frequency of revision
and exact modal adoption.

The pilot therefore establishes descriptive similarity on the registered median
outcome, but cannot establish equivalence between the experimental conditions more
generally.
