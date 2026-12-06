# Convergence attribution in agent networks

MA thesis, Columbia QMSS, 2026–27. Adviser: Greg Eirich.

**When a group of LLM agents converges on the same answer, how much of that
convergence was transmitted through their interaction, and how much is shared
disposition inherited from a common base model — and what signature in the
interaction log separates the two?**

> **Nothing in this repository is a result.** No agent has been run. Everything
> here is either a human benchmark reconstructed from published tables, an
> observational measurement from a public dataset, or a simulation of the
> measurement itself. Stage 1 — the severed arm — is the prerequisite for every
> networked condition and has not been executed.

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

## Design

Agents answer numeric estimation questions with known true values, then revise
over three rounds. Four communication arms:

| arm | what the agent sees | what it measures |
|---|---|---|
| severed | nothing — channel cut, prompt otherwise identical | the floor, and the recursive self-conditioning null |
| connected | the peers it is wired to | floor plus transmission |
| sham | real messages replayed from independent severed runs, nobody responding | echo |
| contrarian | minority positions from the tail of that same corpus | whether influence can push against the prior |

A second factor varies wiring among connected agents: severed, sparse-random and
clustered at matched density, and dense. The primary estimand is the difference
`connected − severed`.

## What is in here

```
analysis/
  01_human_benchmark.py    Lorenz et al. (2011) Table 1 -> fitted lognormals, fig1
  02_design_descriptives.py  the DeGroot null, outcome variable and power, fig2 + fig3
  03_wiring_diagram.py     the four wiring conditions drawn at g = 24, fig4
  04_sensitivity.py        sweeps the null's own free parameters, fig5
  08_woa_null.py           the same null in registered units, fig7
                           severed/replay/live, Weight of Advice
  style.py                 shared matplotlib style
data/
  items_tierA.csv          six items transcribed by hand from Lorenz et al. Table 1
  items_tierA_fitted.csv   the same, with mu, sigma, log bias and the held-out check
  sensitivity_grid.csv     output of 04
export/                    descriptive-statistics write-up and notebook
figures/                   everything the scripts produce
```

Run any script from the repository root:

```bash
python3 analysis/01_human_benchmark.py
```

Requires numpy, pandas, scipy, matplotlib, networkx.

## Things worth knowing before reading the code

**The item fit uses two of three reported aggregates.** A lognormal is pinned by
the geometric and arithmetic means. The median is deliberately held out, so the
residual measures how far the real distribution departs from the assumption.
Mean residual is −0.083; item L6 is −0.41 and is worst-behaved on three separate
indicators.

**The true value for Swiss population density is 184, not 219.** The 219 figure
appears in earlier drafts and is wrong.

**The DeGroot simulation is a null to beat, not a prediction.** It models agents
mechanically averaging what they are shown, with no social process at all. Two
hypotheses were written in a form that pure arithmetic already satisfied; both
were re-specified before any money was spent. That is what the simulation was
for.

**The null's own parameters were unmeasured, and that matters.** `04_sensitivity.py`
was written after peer review pointed out that the updating weight and decoding
noise were fixed at arbitrary values. The conclusion survives both — sham
reproduces 62–95% of connected across the grid — but the headline "81–85%" was an
artefact of one assumed weight. It does *not* survive the number of messages
shown: at K = 1 the ratio falls to 15%. K is a design choice, so it gets
pre-registered rather than left at its default.

**Those shares are on the old outcome.** Everything above measures how closely
agents agree. The study now measures how far each agent moves toward a planted
claim, and `08_woa_null.py` re-runs the same null in those units. The share
falls to roughly −3% and −7%, and only returns — at 65% — when agents start far
apart. Quote 62–95% only as history: it describes a measure the design no longer
uses.

**The disconnected condition is not unoccupied.** Kong, Lai, Piao & Evans (2026)
report convergence under single-agent recursive self-conditioning. What remains
unoccupied is using it as an estimand with a yoked control, which is what the
sham and contrarian arms are for.

## Not included

`data/raw/lorenz2011.pdf` is git-ignored — it is the published paper, not mine to
redistribute. The open ETH mirror is at
`sg.ethz.ch/publications/2011/lorenz2011how-social-influence/`.

## Related

Working viewer with the live simulation: https://linlinlin.online/thesis/
Written version: https://linlinlin.online/projects/thesis-convergence-attribution.html
