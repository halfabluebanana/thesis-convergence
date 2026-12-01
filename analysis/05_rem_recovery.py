"""Can a relational event model recover reciprocity and inertia from our logs?

The question this answers is a build constraint: how many rounds do we need, and
does the log have to carry a timestamp per message or is a round number enough?

We generate event streams where the true reciprocity and inertia effects are
known, then fit the model back and ask whether the known values are recovered.
Three combinations of how agents behaved and what the log kept:

  round-level, logged by round   agents react to whole rounds; log keeps rounds
  event-level, logged by event   agents react message by message; log keeps each
  event-level, logged by round   agents react fast, log only keeps rounds
                                 -- the misspecification case

A relational event model's likelihood is a conditional logit: at each event the
observed sender-receiver pair competes against every pair that could have
happened instead. We sample that comparison set rather than using all of it,
which is standard practice and is also what Part 2 needs at 39,700 agents.

What it found, against the prior expectation going in: round-level logging does
NOT make reciprocity unidentifiable. Reciprocity across rounds is still
reciprocity. Coverage is nominal in all three combinations. The binding
constraint is the number of rounds -- power is 0.24-0.64 at R=3 and reaches
0.96+ at R=10. Coarse logging of a fast process costs attribution rather than
detection: at R=3 it moves weight off reciprocity and onto inertia, and that
bias is gone by R=10.

Writes figures/fig6_rem_recovery.png and data/rem_recovery.csv.
"""

import warnings
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from statsmodels.discrete.conditional_models import ConditionalLogit

import style

warnings.filterwarnings("ignore")

FIG = Path(__file__).resolve().parent.parent / "figures"

# True effects we will try to recover.
TRUE = {"inertia": 0.80, "reciprocity": 1.20}

G = 24                      # agents, matching the existing design
R_GRID = [3, 5, 10, 20, 40]  # rounds to sweep
N_REP = 25                  # replications per cell
N_CONTROLS = 12             # sampled non-events per observed event
RNG = np.random.default_rng(20261123)


def dyads(g):
    """All ordered sender-receiver pairs."""
    return [(i, j) for i in range(g) for j in range(g) if i != j]


def statistics(counts, g):
    """Inertia and reciprocity for every dyad, given a count matrix.

    inertia      how often this sender has already written to this receiver
    reciprocity  how often this receiver has already written to this sender

    Logged to keep a few very active pairs from dominating the scale.
    """
    inertia = np.log1p(counts)
    reciprocity = np.log1p(counts.T)
    return inertia, reciprocity


def simulate(g, n_rounds, fast, rng):
    """Draw an event stream under known effects.

    fast=True   agents react event by event: a reply can answer something sent
                moments earlier, within the same round
    fast=False  agents react only to whole rounds: nothing inside a round is
                visible until the round closes

    Sampling each event proportional to exp(theta . x) is the generative model
    that matches the conditional-logit likelihood, so recovery failures are
    attributable to resolution rather than to a mismatched simulator.
    """
    counts = np.zeros((g, g))
    pair_list = dyads(g)
    idx = np.array(pair_list)
    events = []

    for _ in range(n_rounds):
        inertia, recip = statistics(counts, g)
        round_events = []

        for _ in range(g):
            if fast:
                inertia, recip = statistics(counts, g)

            x_in = inertia[idx[:, 0], idx[:, 1]]
            x_re = recip[idx[:, 0], idx[:, 1]]
            eta = TRUE["inertia"] * x_in + TRUE["reciprocity"] * x_re
            p = np.exp(eta - eta.max())
            p /= p.sum()

            k = rng.choice(len(pair_list), p=p)
            s, r = pair_list[k]
            round_events.append((s, r))

            if fast:
                counts[s, r] += 1

        if not fast:
            for s, r in round_events:
                counts[s, r] += 1

        events.extend(round_events)

    return events


def design(events, g, event_level, rng):
    """Rebuild the analyst's view of the stream as conditional-logit strata.

    event_level=True   the log carries per-event timestamps, so statistics can
                       be computed from everything that happened before
    event_level=False  the log only records which round an event belonged to,
                       so statistics are frozen at the round boundary

    Setting event_level=False while the data were generated with fast=True is
    the misspecification case: a fast process observed through a coarse log.
    """
    counts = np.zeros((g, g))
    pair_list = dyads(g)
    index = {p: k for k, p in enumerate(pair_list)}
    rows = []
    stratum = 0

    n_rounds = len(events) // g
    for rd in range(n_rounds):
        chunk = events[rd * g:(rd + 1) * g]
        inertia, recip = statistics(counts, g)

        for s, r in chunk:
            if event_level:
                inertia, recip = statistics(counts, g)

            observed = index[(s, r)]
            # Sample competitors from the pairs that did not occur.
            pool = rng.choice(len(pair_list), size=N_CONTROLS + 1, replace=False)
            pool = [k for k in pool if k != observed][:N_CONTROLS]

            for k in [observed] + list(pool):
                a, b = pair_list[k]
                rows.append({
                    "y": int(k == observed),
                    "inertia": inertia[a, b],
                    "reciprocity": recip[a, b],
                    "stratum": stratum,
                })
            stratum += 1

            if event_level:
                counts[s, r] += 1

        if not event_level:
            for s, r in chunk:
                counts[s, r] += 1

    return pd.DataFrame(rows)


def fit(df):
    """Return estimates and standard errors, or None if the fit fails."""
    try:
        m = ConditionalLogit(
            df["y"], df[["inertia", "reciprocity"]], groups=df["stratum"]
        ).fit(disp=0)
        return m.params.to_dict(), m.bse.to_dict()
    except Exception:
        return None


def main():
    # (label, how the agents actually behaved, what the log preserved)
    regimes = [
        ("round-level, logged by round", False, False),
        ("event-level, logged by event", True, True),
        ("event-level, logged by round", True, False),   # the misspecification case
    ]
    records = []

    for regime, fast, event_level in regimes:
        for n_rounds in R_GRID:
            for rep in range(N_REP):
                rng = np.random.default_rng(RNG.integers(1 << 32))
                events = simulate(G, n_rounds, fast, rng)
                out = fit(design(events, G, event_level, rng))
                if out is None:
                    continue
                params, bse = out
                for term in TRUE:
                    lo = params[term] - 1.96 * bse[term]
                    hi = params[term] + 1.96 * bse[term]
                    records.append({
                        "regime": regime,
                        "R": n_rounds,
                        "term": term,
                        "estimate": params[term],
                        "se": bse[term],
                        "covers": lo <= TRUE[term] <= hi,
                        "significant": lo > 0 or hi < 0,
                    })
            print(f"  {regime:<30s} R={n_rounds:<3d} done", flush=True)

    res = pd.DataFrame(records)
    summary = (
        res.groupby(["regime", "R", "term"])
        .agg(
            mean_estimate=("estimate", "mean"),
            coverage=("covers", "mean"),
            power=("significant", "mean"),
            mean_se=("se", "mean"),
            n=("estimate", "size"),
        )
        .reset_index()
    )
    summary["truth"] = summary["term"].map(TRUE)
    summary["bias"] = summary["mean_estimate"] - summary["truth"]

    cols = ["regime", "R", "term", "truth", "mean_estimate", "bias",
            "coverage", "power", "n"]
    print("\n" + summary[cols].to_string(index=False, float_format="%.3f"))
    summary.to_csv(FIG.parent / "data" / "rem_recovery.csv", index=False)

    # One panel per effect; one line per timing regime.
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), sharex=True)
    for ax, term in zip(axes, TRUE):
        for regime, _, _ in regimes:
            sub = summary[(summary.regime == regime) & (summary.term == term)]
            ax.plot(sub["R"], sub["mean_estimate"], marker="o", label=regime)
        ax.axhline(TRUE[term], ls="--", lw=1, color="0.4")
        ax.set_title(f"{term}  (true = {TRUE[term]})")
        ax.set_xlabel("rounds (R)")
        ax.set_ylabel("recovered estimate")
    axes[0].legend(frameon=False, fontsize=9)
    fig.suptitle(
        f"Can a relational event model recover known effects?  g={G}, "
        f"{N_REP} replications per point"
    )
    fig.tight_layout()
    fig.savefig(FIG / "fig6_rem_recovery.png", dpi=160)
    print(f"\nwrote {FIG / 'fig6_rem_recovery.png'}")


if __name__ == "__main__":
    main()
