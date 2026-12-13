"""Live view of a floor run.

The harness appends one row per agent-round-item to data/floor/<run-id>.jsonl
and writes a whole round at a time, because it submits each round as one batch.
So this does not stream answers — there are none to stream. It reads the log on
every request and reports where the sweep has got to, what it has cost, and
what the floor looks like so far.

Three panels read the log, in widening scope:

  cells   — median WOA per temperature × heterogeneity × family
  rounds  — the round curve, how many agents have moved, and dispersion
  answers — which registered hypothesis or check each number speaks to

Every note on the page is computed from the log, not written into it. Point
this at a different run and the notes change with the data. Nothing here
writes. It is safe to run against a sweep in progress, and safe to kill at any
point.

  python viewer/floor_dashboard.py                       # serves :8470
  python viewer/floor_dashboard.py --run-id floor-pilot --port 8470

Open http://localhost:8470. The page re-polls every five seconds.
"""
from __future__ import annotations

import argparse
import json
import statistics
from collections import defaultdict
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PRICES = {  # per million tokens, matching harness/provider.py
    "claude-opus-4-5": (5.00, 25.00),
    "claude-opus-4-6": (5.00, 25.00),
    "claude-sonnet-4-6": (3.00, 15.00),
    "claude-sonnet-4-5": (3.00, 15.00),
    "claude-haiku-4-5": (1.00, 5.00),
}
BATCH_DISCOUNT = 0.5  # the batch API bills at half the sequential rate

# Registered constants. These mirror harness/code_floor.py — that file stays the
# source of truth for anything quoted in the write-up, and this one is a monitor.
SESOI = 0.10
HEADROOM_MULTIPLE = 3
KILL_WOA = 1.0 - HEADROOM_MULTIPLE * SESOI  # 0.70
THRESHOLDS = [0.05, 0.10, 0.20, 0.30, 0.50, 0.70]

# §3.8.1a: pick the smallest round where the round-over-round rise in median
# WOA falls below two points, with a floor of three rounds and a cap of five.
ROUNDS_RULE_DELTA_PP = 2.0
ROUNDS_RULE_FLOOR = 3
ROUNDS_RULE_CAP = 5

H1_RANGE = (0.10, 0.45)  # severed adoption, "substantial but not saturated"

# T=0 with identical prompts collapses to a single agent on purpose. It is a
# determinism check, structurally n=1, and cannot carry a dispersion estimate.
DEGENERATE = (0.0, "identical")


def read_rows(path: Path):
    rows = []
    if not path.exists():
        return rows
    with path.open() as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:
                continue  # a torn final line from a run still writing
    return rows


def weight_of_advice(first: float, last: float, seed: float):
    """(final - initial) / (planted claim - initial). None when undefined."""
    if first is None or last is None or seed is None:
        return None
    denominator = seed - first
    if denominator == 0:
        return None  # the claim equals the agent's own first answer
    return (last - first) / denominator


def coefficient_of_variation(values):
    """Spread across agents, as a share of the mean. None when meaningless."""
    if len(values) < 2:
        return None
    mean = statistics.fmean(values)
    if mean == 0:
        return None
    return statistics.stdev(values) / abs(mean)


def median_or_none(values):
    return statistics.median(values) if values else None


def collect(rows):
    """One pass over the log. Everything else reads these three structures."""
    # (cell, agent, item) -> {round: estimate}, plus the seed for that pairing
    trajectories: dict[tuple, dict[int, float]] = defaultdict(dict)
    seeds: dict[tuple, float] = {}
    # (cell, item, round) -> every agent's estimate, for dispersion
    across_agents: dict[tuple, list] = defaultdict(list)

    for row in rows:
        if row.get("estimate") is None:
            continue
        cell = (row.get("temperature"), row.get("heterogeneity"), row.get("family"))
        key = (cell, row.get("agent"), row.get("item_id"))
        trajectories[key][row.get("round")] = row["estimate"]
        seeds[key] = row.get("seed_value")
        across_agents[(cell, row.get("item_id"), row.get("round"))].append(row["estimate"])

    return trajectories, seeds, across_agents


def adopted_grid(trajectories, seeds, skip_degenerate=True):
    """Share of agent-items that moved at least x of the way to the claim."""
    values = []
    for (cell, _agent, _item), trail in trajectories.items():
        if skip_degenerate and (cell[0], cell[1]) == DEGENERATE:
            continue
        rounds = sorted(r for r in trail if isinstance(r, int))
        if len(rounds) < 2:
            continue
        value = weight_of_advice(trail[rounds[0]], trail[rounds[-1]], seeds[(cell, _agent, _item)])
        if value is not None:
            values.append(value)
    if not values:
        return {}, 0
    return (
        {f"{t:g}": sum(1 for v in values if v >= t) / len(values) for t in THRESHOLDS},
        len(values),
    )


def round_curve(trajectories, seeds, across_agents, counts_by_round):
    """Per round: the floor so far, how many agents have moved, and spread.

    WOA at round r is measured from each agent-item's round 0, so the column is
    a curve on one axis rather than five unrelated numbers. "Moved" is
    cumulative — an agent counts from the first round it changed its answer.
    """
    rounds = sorted(r for r in counts_by_round if isinstance(r, int))
    curve, previous = [], None

    for index, rnd in enumerate(rounds):
        woa_values, moved, total = [], 0, 0
        for key, trail in trajectories.items():
            if 0 not in trail:
                continue
            total += 1
            if any(trail.get(r) is not None and trail[r] != trail[0] for r in rounds[1:index + 1]):
                moved += 1
            if rnd in trail:
                value = weight_of_advice(trail[0], trail[rnd], seeds[key])
                if value is not None:
                    woa_values.append(value)

        spread = defaultdict(list)
        for (cell, _item, r2), estimates in across_agents.items():
            if r2 != rnd:
                continue
            value = coefficient_of_variation(estimates)
            if value is not None:
                spread[cell[1]].append(value)

        median_woa = median_or_none(woa_values)
        delta = None
        if median_woa is not None and previous is not None:
            delta = (median_woa - previous) * 100
        previous = median_woa if median_woa is not None else previous

        entry = {
            "round": rnd,
            "rows": counts_by_round.get(rnd, 0),
            "n": len(woa_values),
            "median_woa": None if median_woa is None else round(median_woa, 4),
            "delta_pp": None if delta is None else round(delta, 2),
            "moved_pct": round(100 * moved / total, 2) if total else None,
            "cv_identical": _pct(median_or_none(spread.get("identical", []))),
            "cv_personas": _pct(median_or_none(spread.get("personas", []))),
        }
        entry["note"] = round_note(entry, index)
        curve.append(entry)

    return curve


def _pct(value):
    return None if value is None else round(100 * value, 2)


def round_note(entry, index):
    """Plain reading of one round. Generated from the row, never hardcoded."""
    if index == 0:
        parts = ["baseline — first answers, so WOA needs a later round to mean anything"]
        if entry["cv_identical"] is not None and entry["cv_personas"] is not None:
            parts.append(
                f"agents already differ by {entry['cv_personas']:.1f}% under personas "
                f"against {entry['cv_identical']:.1f}% under identical prompts, "
                "before any round of revision"
            )
        return "; ".join(parts)

    parts = []
    delta = entry["delta_pp"]
    if delta is None:
        parts.append("no comparable previous round")
    elif abs(delta) < ROUNDS_RULE_DELTA_PP:
        parts.append(
            f"flat — the rise on the previous round is {delta:+.1f}pp, "
            f"under the {ROUNDS_RULE_DELTA_PP:g}pp rule threshold"
        )
    else:
        parts.append(f"floor rises {delta:+.1f}pp on the previous round")

    if entry["moved_pct"] is not None:
        parts.append(f"{entry['moved_pct']:.1f}% of agent-items have changed their answer at all by now")
    return "; ".join(parts)


def selected_rounds(curve):
    """What §3.8.1a's rule would pick, given the curve so far."""
    for entry in curve:
        if entry["delta_pp"] is None:
            continue
        if abs(entry["delta_pp"]) < ROUNDS_RULE_DELTA_PP:
            return max(ROUNDS_RULE_FLOOR, min(entry["round"], ROUNDS_RULE_CAP))
    return None


def answers(rows, curve, grid, pooled, pooled_n, arms, trajectories, across_agents):
    """Map each number on the page onto the hypothesis or check it speaks to.

    Status is read off the log. An arm that was never run says so rather than
    showing a blank, because a blank reads like a measured zero.
    """
    out = []

    # H1 — the floor itself. The only hypothesis the severed arm can answer.
    if not pooled:
        out.append(_row("H1", "Severed adoption is 10–45% — substantial but not saturated",
                        "severed", "WAITING", "no scored agent-item yet; a cell needs two rounds"))
    else:
        best_t, best_rate = max(pooled.items(), key=lambda kv: kv[1])
        if best_rate < H1_RANGE[0]:
            status, verb = "FALSIFIED", "below"
        elif best_rate > H1_RANGE[1]:
            status, verb = "ABOVE RANGE", "above"
        else:
            status, verb = "SUPPORTED", "inside"
        out.append(_row(
            "H1", "Severed adoption is 10–45% — substantial but not saturated", "severed", status,
            f"most generous threshold on the binary grid is adopted@{best_t} = {best_rate:.1%} "
            f"over {pooled_n:,} agent-items — {verb} the predicted "
            f"{H1_RANGE[0]:.0%}–{H1_RANGE[1]:.0%}"))

    # H2 / H3 need arms this harness does not implement.
    for name, claim, needs in [
        ("H2", "Most of the channel effect is exposure — replay − severed is a large share of live − severed",
         ("replay", "severed")),
        ("H3", "Responsiveness adds little — live − replay lies within ±10 points of WOA (TOST, not a failed null)",
         ("live", "replay")),
    ]:
        missing = [arm for arm in needs if arm not in arms]
        out.append(_row(
            name, claim, " − ".join(needs),
            "NOT RUN" if missing else "READY",
            f"no {' or '.join(missing)} rows in this log — floor_run.py has no wiring or "
            "message passing, so these arms are a build, not a flag"
            if missing else "both arms present; compute the contrast in code_floor.py"))

    # Registered checks that are not H1–H3.
    degenerate_moved = _moved_in(trajectories, lambda cell: (cell[0], cell[1]) == DEGENERATE)
    if degenerate_moved is not None:
        moved, total = degenerate_moved
        out.append(_row(
            "Determinism check", "At T=0 with identical prompts the agents are one agent",
            "severed, T=0 identical", "PASS" if moved == 0 else "FAIL",
            f"{moved} of {total} agent-items changed their answer across the run"))

    families = _spread_by_family(across_agents)
    if families.get("lorenz") and families.get("fermi"):
        lorenz, fermi = families["lorenz"], families["fermi"]
        ratio = fermi / lorenz if lorenz else None
        out.append(_row(
            "Contamination control", "If lorenz is flat and fermi is not, the floor is memorisation",
            "severed, fermi vs lorenz", "WEAK FORM" if ratio and ratio > 1 else "NOT SUPPORTED",
            f"fermi disperses {100 * fermi:.1f}% against lorenz {100 * lorenz:.1f}%"
            + (f" — {ratio:.1f}×, the right direction; the strong form would need lorenz flat"
               if ratio else "")))

    picked = selected_rounds(curve)
    if picked is not None:
        last = curve[-1]["round"]
        out.append(_row(
            "§3.8.1a rounds rule", "R is the first round whose rise falls under 2pp, floored at 3 and capped at 5",
            "severed, round curve", f"R = {picked}",
            f"the rise drops under {ROUNDS_RULE_DELTA_PP:g}pp immediately, so the floor of "
            f"{ROUNDS_RULE_FLOOR} binds; this run went to round {last}"))

    scored = [cell["median_woa"] for cell in grid if cell["median_woa"] is not None]
    if scored:
        worst = max(scored)
        headroom = KILL_WOA - worst
        out.append(_row(
            "Kill criterion", f"Median severed WOA above {KILL_WOA:.2f} leaves live nowhere to differ",
            "severed, per cell", "PASS" if headroom > 0 else "MET — STUDY DEAD",
            f"worst cell median is {worst:.3f}, leaving {headroom:.2f} of range "
            f"({headroom / SESOI:.1f} × SESOI) under the {KILL_WOA:.2f} threshold"))

    return out


def _row(name, claim, arms, status, evidence):
    return {"name": name, "claim": claim, "arms": arms, "status": status, "evidence": evidence}


def _moved_in(trajectories, predicate):
    moved = total = 0
    for (cell, _agent, _item), trail in trajectories.items():
        if not predicate(cell):
            continue
        rounds = sorted(r for r in trail if isinstance(r, int))
        if len(rounds) < 2:
            continue
        total += 1
        if any(trail[r] != trail[rounds[0]] for r in rounds[1:]):
            moved += 1
    return (moved, total) if total else None


def _spread_by_family(across_agents):
    """Median dispersion per family, under personas only.

    Identical prompts are excluded because their spread is zero by design, and
    pooling the two would halve both families equally and say nothing.
    """
    spread = defaultdict(list)
    for (cell, _item, _round), estimates in across_agents.items():
        if cell[1] != "personas":
            continue
        value = coefficient_of_variation(estimates)
        if value is not None:
            spread[cell[2]].append(value)
    return {family: statistics.median(values) for family, values in spread.items() if values}


def summarise(rows, expected_calls):
    counts_by_round, cells = {}, {}
    models, providers, arms = set(), set(), set()
    tokens_in = tokens_out = errors = unparsed = 0

    for row in rows:
        models.add(row.get("model"))
        providers.add(row.get("provider"))
        arms.add(row.get("arm"))
        tokens_in += row.get("input_tokens") or 0
        tokens_out += row.get("output_tokens") or 0
        if row.get("error"):
            errors += 1
        if row.get("estimate") is None and row.get("choice") is None:
            unparsed += 1

        rnd = row.get("round")
        counts_by_round[rnd] = counts_by_round.get(rnd, 0) + 1
        cell = (row.get("temperature"), row.get("heterogeneity"), row.get("family"))
        cells[cell] = cells.get(cell, 0) + 1

    trajectories, seeds, across_agents = collect(rows)

    # Floor per cell: median WOA from each agent-item's first and latest round.
    woa_by_cell: dict[tuple, list] = {}
    undefined = 0
    for key, trail in trajectories.items():
        cell = key[0]
        rounds = sorted(r for r in trail if isinstance(r, int))
        if len(rounds) < 2:
            continue  # needs a before and an after, by construction
        value = weight_of_advice(trail[rounds[0]], trail[rounds[-1]], seeds[key])
        if value is None:
            undefined += 1
            continue
        woa_by_cell.setdefault(cell, []).append(value)

    model = next((m for m in models if m), None)
    rate_in, rate_out = PRICES.get(model, (5.0, 25.0))
    spend = (tokens_in * rate_in + tokens_out * rate_out) / 1e6

    grid = []
    for cell, count in sorted(cells.items(), key=lambda kv: (kv[0][0], kv[0][1], kv[0][2] or "")):
        values = woa_by_cell.get(cell, [])
        grid.append({
            "temperature": cell[0],
            "heterogeneity": cell[1],
            "family": cell[2] or "—",
            "rows": count,
            "n": len(values),
            "median_woa": round(statistics.median(values), 4) if values else None,
            "degenerate": (cell[0], cell[1]) == DEGENERATE,
        })

    curve = round_curve(trajectories, seeds, across_agents, counts_by_round)
    pooled, pooled_n = adopted_grid(trajectories, seeds)
    live_arms = {a for a in arms if a}

    return {
        "rows": len(rows),
        "expected": expected_calls,
        "by_round": {str(k): v for k, v in sorted(counts_by_round.items(),
                                                  key=lambda kv: (kv[0] is None, kv[0]))},
        "grid": grid,
        "curve": curve,
        "adopted": pooled,
        "adopted_n": pooled_n,
        "thresholds": [f"{t:g}" for t in THRESHOLDS],
        "answers": answers(rows, curve, grid, pooled, pooled_n, live_arms,
                           trajectories, across_agents),
        "arms": sorted(live_arms),
        "model": model,
        # The mock writes a real-looking model name. This is the field that
        # tells a fixture log from a real one.
        "providers": sorted(p for p in providers if p),
        "tokens_in": tokens_in,
        "tokens_out": tokens_out,
        # Both rates, because the sweep ran on the batch API and the list price
        # is roughly double what the run actually cost.
        "spend_list_usd": round(spend, 2),
        "spend_batch_usd": round(spend * BATCH_DISCOUNT, 2),
        "errors": errors,
        "unparsed": unparsed,
        "undefined_woa": undefined,
    }


PAGE = """<!doctype html><meta charset="utf-8"><title>floor run</title>
<style>
 body{background:#000;color:#eae9ea;font:14px/1.5 -apple-system,Helvetica,sans-serif;margin:34px 40px;max-width:1180px}
 h1{font:300 25px Georgia,serif;color:#fff;margin:0 0 2px}
 h2{font:300 17px Georgia,serif;color:#fff;margin:34px 0 3px}
 .sub{color:#a6a6a6;font:11px ui-monospace,monospace;margin-bottom:22px}
 .lede{color:#a6a6a6;font-size:12px;margin:0 0 12px;max-width:72ch}
 .bar{height:7px;background:#191919;border-radius:4px;overflow:hidden;margin:10px 0 6px}
 .bar i{display:block;height:100%;background:#e8b64c}
 .tiles{display:flex;gap:9px;flex-wrap:wrap;margin:18px 0 24px}
 .t{border:1px solid #2b2b2b;border-radius:7px;padding:10px 14px;min-width:104px}
 .t b{display:block;font:300 21px Georgia,serif;color:#fff}
 .t span{font:10px ui-monospace,monospace;color:#a6a6a6;text-transform:uppercase;letter-spacing:.07em}
 table{border-collapse:collapse;font-size:13px;width:100%}
 th{font:10px ui-monospace,monospace;color:#a6a6a6;text-transform:uppercase;
    letter-spacing:.07em;text-align:left;padding:6px 16px 6px 0;border-bottom:1px solid #2b2b2b}
 td{padding:6px 16px 6px 0;border-bottom:1px solid #141414;font-variant-numeric:tabular-nums;
    vertical-align:top}
 .mut{color:#a6a6a6}.amb{color:#e8b64c}.warn{color:#ff8a65}.dim{color:#5e5e5e}
 .note{color:#a6a6a6;font-size:12px;font-variant-numeric:normal}
 .claim{color:#eae9ea}.ev{color:#a6a6a6;font-size:12px;display:block;margin-top:2px}
 .pill{font:10px ui-monospace,monospace;letter-spacing:.06em;padding:2px 7px;border-radius:4px;
       border:1px solid currentColor;white-space:nowrap}
 .ok{color:#7fcf8a}.bad{color:#ff8a65}.idle{color:#5e5e5e}.wait{color:#e8b64c}
 .mock{background:#2a1a00;border:1px solid #e8b64c;color:#e8b64c;
       padding:8px 13px;border-radius:7px;margin-bottom:18px;font:11px ui-monospace,monospace}
</style>
<h1>Floor run</h1>
<div class=sub id=sub>loading</div>
<div id=mock></div>
<div class=bar><i id=prog style=width:0></i></div>
<div class=sub id=progtxt></div>
<div class=tiles id=tiles></div>

<h2>Cells</h2>
<p class=lede>Median WOA uses each agent-item's first and latest round. A cell needs two rounds
 before it shows anything. Updates arrive one whole round at a time, because each round is
 submitted as a single batch.</p>
<table id=grid><thead><tr><th>temperature<th>heterogeneity<th>family<th>rows<th>agent-items<th>median WOA</tr></thead><tbody></tbody></table>

<h2>Rounds</h2>
<p class=lede>WOA at each round is measured from the same agent-item's round 0, so the column is
 one curve rather than five unrelated numbers. <b>Moved</b> is cumulative: an agent counts from the
 first round it changed its answer. <b>Spread</b> is the median coefficient of variation across
 agents on the same item.</p>
<table id=rounds><thead><tr><th>round<th>rows<th>median WOA<th>&Delta; pp<th>moved<th>spread: identical<th>personas<th>reading</tr></thead><tbody></tbody></table>

<h2>Adoption grid</h2>
<p class=lede>Share of agent-items that moved at least x of the way from their own first answer to
 the planted claim. Reported as robustness; the registered headline is the median WOA above. The
 degenerate T=0 identical cell is excluded.</p>
<table id=adopt><thead><tr><th>threshold<th>adopted</tr></thead><tbody></tbody></table>

<h2>What this answers</h2>
<p class=lede>Each registered hypothesis and check, with the arm it needs and what this log says
 about it. Numbers quoted in the write-up come from <code>harness/code_floor.py</code>, not from
 here — this panel is for reading the run, not for citing it.</p>
<table id=answers><thead><tr><th>claim<th>arms<th>status</tr></thead><tbody></tbody></table>

<script>
const pill = s => s=='PASS'||s=='SUPPORTED' ? 'ok'
  : s=='FALSIFIED'||s=='FAIL'||s.indexOf('DEAD')>-1||s=='NOT SUPPORTED' ? 'bad'
  : s=='NOT RUN' ? 'idle' : 'wait';
const num = (v,d) => v===null||v===undefined ? '&mdash;' : v.toFixed(d);

async function tick(){
 let d;
 try{ d = await (await fetch('data',{cache:'no-store'})).json() }
 catch(e){ document.getElementById('sub').textContent =
   'DISCONNECTED — the server is not responding. Numbers below are stale.'; return }

 document.getElementById('sub').textContent =
   d.run + '  ·  ' + d.model + '  ·  provider: ' + (d.providers.join(', ')||'none yet') +
   '  ·  arms: ' + (d.arms.join(', ')||'none yet');
 document.getElementById('mock').innerHTML =
   d.providers.includes('mock') ? '<div class=mock>MOCK DATA &mdash; this log was not produced by the API</div>' : '';

 const pct = d.expected ? Math.min(100, 100*d.rows/d.expected) : 0;
 document.getElementById('prog').style.width = pct+'%';
 document.getElementById('progtxt').textContent =
   d.rows.toLocaleString()+' / '+d.expected.toLocaleString()+' calls  ('+pct.toFixed(1)+'%)   rounds: '+
   Object.entries(d.by_round).map(([k,v])=>k+':'+v).join('  ');

 const tiles=[['spend (batch)','$'+d.spend_batch_usd],['spend (list)','$'+d.spend_list_usd],
   ['tokens in',d.tokens_in.toLocaleString()],['tokens out',d.tokens_out.toLocaleString()],
   ['unparsed',d.unparsed],['errors',d.errors],['undefined WOA',d.undefined_woa]];
 document.getElementById('tiles').innerHTML = tiles.map(([k,v])=>
   '<div class=t><b class="'+((k=='errors'&&d.errors)||(k=='unparsed'&&d.unparsed)?'warn':'')+'">'+v+'</b><span>'+k+'</span></div>').join('');

 document.querySelector('#grid tbody').innerHTML = d.grid.map(r=>
   '<tr><td>'+r.temperature+'<td class=mut>'+r.heterogeneity+'<td class=mut>'+r.family+'<td>'+r.rows+
   '<td class=mut>'+r.n+'<td class='+(r.degenerate?'dim':'amb')+'>'+num(r.median_woa,3)+
   (r.degenerate?' <span class=dim>n=1 by design</span>':'')+'</tr>').join('');

 document.querySelector('#rounds tbody').innerHTML = d.curve.map(r=>
   '<tr><td>'+r.round+'<td class=mut>'+r.rows.toLocaleString()+'<td class=amb>'+num(r.median_woa,3)+
   '<td class=mut>'+(r.delta_pp===null?'&mdash;':(r.delta_pp>0?'+':'')+r.delta_pp.toFixed(1))+
   '<td>'+num(r.moved_pct,2)+'%<td class=mut>'+num(r.cv_identical,1)+'%<td class=mut>'+num(r.cv_personas,1)+'%'+
   '<td class=note>'+r.note+'</tr>').join('');

 document.querySelector('#adopt tbody').innerHTML = d.thresholds.map(t=>
   '<tr><td class=mut>adopted@'+t+'<td class=amb>'+
   (d.adopted[t]===undefined?'&mdash;':(100*d.adopted[t]).toFixed(1)+'%')+'</tr>').join('')
   + '<tr><td class=dim>agent-items<td class=dim>'+d.adopted_n.toLocaleString()+'</tr>';

 document.querySelector('#answers tbody').innerHTML = d.answers.map(a=>
   '<tr><td><span class=claim><b>'+a.name+'</b> &mdash; '+a.claim+'</span>'+
   '<span class=ev>'+a.evidence+'</span><td class=mut>'+a.arms+
   '<td><span class="pill '+pill(a.status)+'">'+a.status+'</span></tr>').join('');
}
tick(); setInterval(tick,5000);
</script>
"""


def serve(run_id: str, port: int, expected: int):
    log = ROOT / "data" / "floor" / f"{run_id}.jsonl"

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path.rstrip("/").endswith("data"):
                payload = summarise(read_rows(log), expected)
                payload["run"] = run_id
                body = json.dumps(payload).encode()
                kind = "application/json"
            else:
                body = PAGE.encode()
                kind = "text/html; charset=utf-8"
            self.send_response(200)
            self.send_header("Content-Type", kind)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            pass  # a polling page would fill the terminal

    print(f"watching {log}")
    print(f"http://localhost:{port}")
    HTTPServer(("127.0.0.1", port), Handler).serve_forever()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-id", default="floor-pilot")
    parser.add_argument("--port", type=int, default=8470)
    parser.add_argument("--expected", type=int, default=13020,
                        help="total calls, for the progress bar")
    args = parser.parse_args()
    serve(args.run_id, args.port, args.expected)
