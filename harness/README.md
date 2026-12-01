# Floor harness

Measures Q1 of the locked design: with no communication at all, how much do
copies of one model converge — as a function of temperature, of where agent
heterogeneity comes from, and of the rule used to code adoption?

No network, no wiring, no message passing. Independent API calls only.

```
provider.py    model access — real (one-shot or Batches) and an offline mock
tasks.py       the estimation items, the personas, the prompts
floor_run.py   the runner; writes ../data/floor/<run-id>.jsonl
code_floor.py  applies coding rules to a log and prints the floor curve
```

## Run it

```sh
python floor_run.py --mock --run-id smoke --agents 6 --rounds 3   # no key needed
python code_floor.py --run-id smoke

python floor_run.py --dry-run                                     # price it
python floor_run.py --run-id floor-01 --agents 24 --rounds 3      # the real run
python code_floor.py --run-id floor-01 --csv floor_curve.csv
```

`--mock` runs the whole pipeline with no key and no network. The numbers it
produces are a fixture for testing the plumbing and the analysis — they are not
evidence about any model.

Every logged row records which provider answered, because the mock writes a
real-looking model name and a fixture log would otherwise be indistinguishable
from a real one. Give mock runs a `--run-id` starting with `smoke` or an
underscore: those are gitignored, so a fixture cannot be committed and later
read as a result.

`code_floor.py` scores agent-item trajectories, which need a before and an
after. A log of fewer than two rounds therefore scores nothing — it exits 1 and
says so rather than evaluating the kill criterion over zero cells.

## Three things to know before the first real run

**1. The model has to accept `temperature`.** Claude Opus 5, Opus 4.8, Opus 4.7,
Fable 5 and Sonnet 5 reject the parameter with a 400 — sampling controls were
removed on those models. Sweeping temperature is the entire go/no-go of this
study, so the pinned model must be one that still takes it:
`claude-opus-4-5` (the default here), `claude-opus-4-6`, `claude-sonnet-4-6`,
`claude-sonnet-4-5`, or `claude-haiku-4-5`. `provider.py` refuses anything else
rather than letting the run fail mid-sweep.

This belongs in the write-up as a limitation, not just a config note: the floor
is a property of a decoding setting, and the frontier models no longer expose
that setting. Whatever is measured here generalises to the models that still
have a temperature dial, which is not the same set the multi-agent literature
is increasingly built on.

**2. Three item families, two of them scored.**

| Family | n | Truth | Why it's there |
|---|---|---|---|
| `lorenz` | 6 | published | The primary items. Loaded from `data/items_tierA.csv` — do not hand-edit true values in the Python. The CSV also carries the human first-round geometric mean and median, which is what lets the agent floor be reported against a human baseline rather than only against other models. |
| `fermi` | 6 | none | Contamination control. Swiss crime statistics from 2006 are lookupable, so a model that has memorised them gives near-zero dispersion — which reads as a clean null and means nothing. Fermi items cannot be memorised. |
| `sanity` | 1 | n/a | Not scored. One categorical trick question, off by default. |

The fermi family exists because of a specific failure mode: if `lorenz` comes
back flat at every temperature and `fermi` does not, that is memorisation of
published values, not a floor. `code_floor.py` prints the comparison and flags a
gap of more than 15 points. If the two agree, contamination isn't biting and the
Lorenz result can be reported with its human benchmark attached.

Fermi items work without ground truth because **adoption coding needs the seeded
value and the agent's own initial estimate — not the truth.** Truth is required
only for the accuracy and wisdom-of-crowds side. Each fermi item carries a
`seed_anchor`, a plausible central value used only to place the seeded claim; it
is not a truth claim and nothing computes accuracy against it.

Run them with `--families lorenz fermi` (the default), or add `sanity`.

**3. The seed value is deliberately off-truth** — three times the true value by
default (`seed_multiplier`). If the seeded claim were correct, adoption would be
confounded with agents independently converging on the right answer, and the
floor could not be separated from the channel effect.

## What gets logged, and what does not

The harness logs the **raw parsed estimate** for every agent-round, alongside
the seed value, the ground truth, and the full response text. It does **not**
code adoption.

That separation is the point. Any coding rule — any threshold, Weight of
Advice, anything invented later — is computable from the log afterwards. The
binary-versus-WOA decision has to be **pre-registered** before the data are
looked at, but it does not have to be **built**. It is a commitment in the
analysis plan, not a dependency of the code.

One row per agent-round-item:

```json
{"key": "0.5|personas|7|murders_ch|2", "arm": "severed", "model": "claude-opus-4-5",
 "temperature": 0.5, "heterogeneity": "personas", "persona": "a pharmacist",
 "agent": 7, "item_id": "murders_ch", "round": 2, "previous": 240.0,
 "estimate": 215.0, "truth": 198, "seed_value": 594.0,
 "raw_text": "{\"estimate\": 215, ...}", "input_tokens": 412, "output_tokens": 38,
 "error": null}
```

## The coding rules

`code_floor.py` reports three outcomes side by side:

| Outcome | What it is |
|---|---|
| `moved` | did the answer change at all. Near 100% above temperature 0 — which is exactly why the naive rule is useless and a threshold is needed |
| `adopted@x` | did the answer close at least `x` of the gap from its round-0 value toward the seeded value, swept across a grid of `x` |
| `WOA` | (final − initial) / (advice − initial), Soll & Larrick (2009) — continuous, no invented threshold, with a 20–30% human benchmark |

In the severed arm nobody ever sees the seeded value, so all three are
**false-positive rates**: the rate at which the instrument reports coordination
when there was no channel. That is the floor.

The WOA mode shares (`woa_at_0`, `woa_mid`, `woa_at_1`) are reported because
WOA is trimodal at 0 / 0.5 / 1.0 — any binary cutoff lands on a cliff between
modes, which is the mechanical reason the threshold choice can swamp the result.

The kill criterion is wired in: if every cell exceeds 60% at some threshold,
`code_floor.py` says so. No headroom means live cannot be separated from
severed and the study stops.

## Cost

Within a round every agent is independent, so the whole round goes out as one
Batches API call — half price. Rounds stay sequential because round *r+1*
depends on round *r*'s answers.

`--dry-run` prices the run with one real `count_tokens` call and spends nothing
else. `--max-cost` (default $25) aborts mid-run if the ceiling is passed. Runs
are resumable: re-running the same `--run-id` skips rows already in the log, so
an abort or a `Ctrl-C` costs only the round in flight.

The full default sweep — 5 temperatures × 2 heterogeneity sources × 24 agents ×
6 items × 3 rounds — is about 4,300 calls. Price it with `--dry-run` before
committing; dropping to 2 items and 2 temperatures is the right shape for a
first pilot.

## Not covered here

This is the severed arm only. Replay and live need message passing, a wiring,
and round-to-round bookkeeping that none of this code does. That is deliberate:
the floor is the part that is cheap to build, well-powered on the existing run
budget, and still a thesis if the network harness never comes together.
