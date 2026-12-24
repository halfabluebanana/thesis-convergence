# Convergence attribution in agent networks

MA thesis, Columbia QMSS, 2026–27. Adeline Setiawan. Adviser: Greg Eirich.

**To what extent does agreement within a population of language-model agents
arise independently of communication, and how does communication alter
individual judgements and collective agreement?**

## Why the question

Studies of multi-agent LLM systems report consensus, coordination and diversity
collapse. Every one of those measurements is

    observed convergence  =  baseline homogeneity  +  transmitted convergence

and interprets the second term. Agents built from one model with one prompt start
correlated: they agree before they exchange a single message. This is Manski's
reflection problem, and in observational network data it is not identified.

Agent systems are the first setting where ties and traits are independently
assignable — the model is held fixed and the channel is a switch — so the
confound becomes an experimental contrast rather than an impossibility result.

## What ran

Four runs, December 2026, against `claude-opus-4-5`. The logs are in
`data/floor/` and every number in the thesis is computed from them.

| run | arm | what the agent sees | rows |
|---|---|---|---:|
| `floor-pilot` | severed | nothing — the channel is cut | 13,020 |
| `replay` | replay | estimates recorded from the severed run, which cannot respond | 13,020 |
| `live` | live | its neighbours in a degree-eight ring lattice, with a planted claim injected into one agent at round 0 | 14,400 |
| `probe` | *exploratory* | the planted claim alone, with no competing estimates, over two rounds | 5,208 |

Twenty-four agents answer twelve estimation items — six from Lorenz et al.
(2011) with published true values, six Fermi items without — across five rounds
indexed 0 to 4. Round 0 is the initial independent estimate, so each agent-item
has four opportunities to revise. The grid crosses five sampling temperatures
(0, 0.3, 0.5, 0.7 and 1.0) with two prompt conditions, identical instructions
and twenty-four distinct personas, giving ten cells.

The primary outcome is Weight of Advice toward the planted claim, reported as a
median. Dispersion across agents is secondary. Discrete adoption — whether an
initial dissenter ends on exactly the terminal modal estimate — is exploratory
and was specified after data collection.

**One run per arm, not the ten that were registered.** The registered run-level
tests are therefore not computable, and the thesis reports the study as a pilot.
Appendix B of the thesis logs this and every other deviation.

## Layout

```
harness/
  floor_run.py             runs one arm of the design
  provider.py              model access; a mock provider runs the plumbing with no key
  tasks.py                 the twelve items and the twenty-four personas
  peers.py                 who an agent hears from, and what they said
  code_floor.py            codes the floor from a run log, as a curve rather than a number

analysis/
  01_human_benchmark.py      Lorenz et al. (2011) Table 1 to fitted lognormals
  02_design_descriptives.py  design-stage descriptives, before any model call
  03_wiring_diagram.py       the wiring conditions considered at the design stage
  04_sensitivity.py          sensitivity of the averaging null to its own free parameters
  05_rem_recovery.py         whether a relational event model recovers reciprocity from logs
  06_moltbook_events.py      an observational archive turned into an event stream
  07_observatory_depth.py    thread depth in that archive
  08_woa_null.py             the averaging null in the registered outcome's units
  09_arms_diagram.py         the three arms, drawn
  10_floor_pilot_figures.py  figures 7 and 9 — adoption against H1, agents against humans
  11_dispersion_null.py      figure 8 — dispersion against the averaging null
  12_capitulation_target.py  figure D.1 — what adopting agents land on
  13_arm_contrasts.py        the registered contrasts and H3's equivalence test
  14_explainer_diagrams.py   figures 1 to 5 — the design explainers
  15_magnitude_vs_form.py    figure 6 — what the averaging benchmark reproduces
  style.py                   shared plot styling

data/floor/                the four run logs, one JSON object per agent-round-item
figures/                   everything the scripts produce
viewer/                    a live dashboard for watching a run in progress
export/                    the October descriptive-statistics write-up
```

## Running it

The analysis scripts read the committed logs and need no key. Run any of them
from the repository root:

```bash
python3 analysis/11_dispersion_null.py
```

Requires numpy, pandas, scipy, matplotlib, networkx.

Re-running the experiment itself needs an Anthropic API key in the environment.
`provider.py` also carries a mock provider that returns plausible numbers with
no network, which is how the harness was tested before any money was spent.

## Things worth knowing before reading the code

**The item fit uses two of three reported aggregates.** A lognormal is pinned by
the geometric and arithmetic means. The median is deliberately held out, so the
residual measures how far the real distribution departs from the assumption.
Mean residual is −0.083; item L6 is −0.41 and is worst-behaved on three separate
indicators.

**The true value for Swiss population density is 184, not 219.** The 219 figure
appears in earlier drafts and is wrong.

**The averaging null is a null to beat, not a prediction.** It models agents
mechanically averaging what they are shown, with no social process at all. Two
hypotheses were written in a form that pure arithmetic already satisfied; both
were re-specified before any money was spent. That is what the simulation was
for.

**The null's own parameters were unmeasured, and that matters.**
`04_sensitivity.py` was written after peer review pointed out that the updating
weight and decoding noise were fixed at arbitrary values.

**The 62–95% share is history.** It measured how closely agents agree, under the
design's original outcome. Dispersion was superseded as the primary outcome on
6 December, before data collection, for exactly that reason. Quote the figure
only as that history, not as a result.

**Mock runs are not committed.** Run ids beginning `smoke` or an underscore are
fixtures for testing the plumbing, not evidence about any model, and are
git-ignored so that one cannot later be read as a real result.

## Not included

`data/raw/lorenz2011.pdf` is git-ignored — it is the published paper, not mine to
redistribute. The open ETH mirror is at
`sg.ethz.ch/publications/2011/lorenz2011how-social-influence/`.

## Related

Working viewer with the live simulation: https://linlinlin.online/thesis/
Written version: https://linlinlin.online/projects/thesis-convergence-attribution.html
