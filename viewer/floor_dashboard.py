"""Live view of a floor run.

The harness appends one row per agent-round-item to data/floor/<run-id>.jsonl
and writes a whole round at a time, because it submits each round as one batch.
So this does not stream answers — there are none to stream. It reads the log on
every request and reports where the sweep has got to, what it has cost, and
what the floor looks like so far.

Nothing here writes. It is safe to run against a sweep in progress, and safe to
kill at any point.

  python viewer/floor_dashboard.py                       # serves :8470
  python viewer/floor_dashboard.py --run-id floor-pilot --port 8470

Open http://localhost:8470. The page re-polls every five seconds.
"""
from __future__ import annotations

import argparse
import json
import statistics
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


def summarise(rows, expected_calls):
    cells, by_round, models, providers = {}, {}, set(), set()
    tokens_in = tokens_out = errors = unparsed = 0
    # (cell, agent, item) -> {round: estimate}
    trajectories: dict[tuple, dict[int, float]] = {}

    for row in rows:
        models.add(row.get("model"))
        providers.add(row.get("provider"))
        tokens_in += row.get("input_tokens") or 0
        tokens_out += row.get("output_tokens") or 0
        if row.get("error"):
            errors += 1
        if row.get("estimate") is None and row.get("choice") is None:
            unparsed += 1

        rnd = row.get("round")
        by_round[rnd] = by_round.get(rnd, 0) + 1

        cell = (row.get("temperature"), row.get("heterogeneity"), row.get("family"))
        cells.setdefault(cell, 0)
        cells[cell] += 1

        if row.get("estimate") is not None:
            key = (cell, row.get("agent"), row.get("item_id"))
            trajectories.setdefault(key, {})[rnd] = row["estimate"]
            trajectories[key]["seed"] = row.get("seed_value")

    # Floor per cell: median WOA from each agent-item's first and latest round.
    woa_by_cell: dict[tuple, list] = {}
    undefined = 0
    for (cell, _agent, _item), trail in trajectories.items():
        seed = trail.get("seed")
        rounds = sorted(r for r in trail if isinstance(r, int))
        if len(rounds) < 2:
            continue  # needs a before and an after, by construction
        value = weight_of_advice(trail[rounds[0]], trail[rounds[-1]], seed)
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
        })

    return {
        "rows": len(rows),
        "expected": expected_calls,
        "by_round": {str(k): v for k, v in sorted(by_round.items(), key=lambda kv: (kv[0] is None, kv[0]))},
        "grid": grid,
        "model": model,
        # The mock writes a real-looking model name. This is the field that
        # tells a fixture log from a real one.
        "providers": sorted(p for p in providers if p),
        "tokens_in": tokens_in,
        "tokens_out": tokens_out,
        "spend_usd": round(spend, 2),
        "errors": errors,
        "unparsed": unparsed,
        "undefined_woa": undefined,
    }


PAGE = """<!doctype html><meta charset="utf-8"><title>floor run</title>
<style>
 body{background:#000;color:#eae9ea;font:14px/1.5 -apple-system,Helvetica,sans-serif;margin:34px 40px}
 h1{font:300 25px Georgia,serif;color:#fff;margin:0 0 2px}
 .sub{color:#a6a6a6;font:11px ui-monospace,monospace;margin-bottom:22px}
 .bar{height:7px;background:#191919;border-radius:4px;overflow:hidden;margin:10px 0 6px}
 .bar i{display:block;height:100%;background:#e8b64c}
 .tiles{display:flex;gap:9px;flex-wrap:wrap;margin:18px 0 24px}
 .t{border:1px solid #2b2b2b;border-radius:7px;padding:10px 14px;min-width:104px}
 .t b{display:block;font:300 21px Georgia,serif;color:#fff}
 .t span{font:10px ui-monospace,monospace;color:#a6a6a6;text-transform:uppercase;letter-spacing:.07em}
 table{border-collapse:collapse;font-size:13px}
 th{font:10px ui-monospace,monospace;color:#a6a6a6;text-transform:uppercase;
    letter-spacing:.07em;text-align:left;padding:6px 16px 6px 0;border-bottom:1px solid #2b2b2b}
 td{padding:5px 16px 5px 0;border-bottom:1px solid #141414;font-variant-numeric:tabular-nums}
 .mut{color:#a6a6a6}.amb{color:#e8b64c}.warn{color:#ff8a65}
 .mock{background:#2a1a00;border:1px solid #e8b64c;color:#e8b64c;
       padding:8px 13px;border-radius:7px;margin-bottom:18px;font:11px ui-monospace,monospace}
</style>
<h1>Floor run</h1>
<div class=sub id=sub>loading</div>
<div id=mock></div>
<div class=bar><i id=prog style=width:0></i></div>
<div class=sub id=progtxt></div>
<div class=tiles id=tiles></div>
<table id=grid><thead><tr><th>temperature<th>heterogeneity<th>family<th>rows<th>agent-items<th>median WOA</tr></thead><tbody></tbody></table>
<div class=sub style=margin-top:20px>
 Median WOA uses each agent-item's first and latest round. A cell needs two rounds before it shows anything.
 Updates arrive one whole round at a time, because each round is submitted as a single batch.
</div>
<script>
async function tick(){
 let d;
 try{ d = await (await fetch('data',{cache:'no-store'})).json() }
 catch(e){ document.getElementById('sub').textContent =
   'DISCONNECTED \u2014 the server is not responding. Numbers below are stale.'; return }
 document.getElementById('sub').textContent =
   d.run + '  ·  ' + d.model + '  ·  provider: ' + (d.providers.join(', ')||'none yet');
 document.getElementById('mock').innerHTML =
   d.providers.includes('mock') ? '<div class=mock>MOCK DATA &mdash; this log was not produced by the API</div>' : '';
 const pct = d.expected ? Math.min(100, 100*d.rows/d.expected) : 0;
 document.getElementById('prog').style.width = pct+'%';
 document.getElementById('progtxt').textContent =
   d.rows.toLocaleString()+' / '+d.expected.toLocaleString()+' calls  ('+pct.toFixed(1)+'%)   rounds: '+
   Object.entries(d.by_round).map(([k,v])=>k+':'+v).join('  ');
 const tiles=[['spend','$'+d.spend_usd],['tokens in',d.tokens_in.toLocaleString()],
   ['tokens out',d.tokens_out.toLocaleString()],['unparsed',d.unparsed],
   ['errors',d.errors],['undefined WOA',d.undefined_woa]];
 document.getElementById('tiles').innerHTML = tiles.map(([k,v])=>
   '<div class=t><b class="'+((k=='errors'&&d.errors)||(k=='unparsed'&&d.unparsed)?'warn':'')+'">'+v+'</b><span>'+k+'</span></div>').join('');
 document.querySelector('#grid tbody').innerHTML = d.grid.map(r=>
   '<tr><td>'+r.temperature+'<td class=mut>'+r.heterogeneity+'<td class=mut>'+r.family+'<td>'+r.rows+
   '<td class=mut>'+r.n+'<td class=amb>'+(r.median_woa===null?'&mdash;':r.median_woa.toFixed(3))+'</tr>').join('');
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
