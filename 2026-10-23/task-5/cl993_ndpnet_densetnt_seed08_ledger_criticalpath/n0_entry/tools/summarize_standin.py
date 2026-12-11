"""One-line-per-fact summary of the N0 CPU stand-in (fetched files), for claims in the delivery.

Usage: python -B summarize_standin.py <fetched dir> <out txt>
Reads checks_dense.json, checks_ndp.json, k_dense.json, k_ndp.json, steps.txt, k_dense__timing.jsonl, k_ndp__timing.jsonl.
"""
import json, sys
from pathlib import Path

d, out = Path(sys.argv[1]), Path(sys.argv[2])
lines = []
for step in (d / 'steps.txt').read_text().splitlines():
    name, rc, when = step.split()
    lines.append(f'step {name} rc {rc} at {when}')
for model in ('dense', 'ndp'):
    c = json.loads((d / f'checks_{model}.json').read_text())
    lines.append(f'checks_{model} result {c["result"]} windows {len(c["windows"])} failures {len(c["failures"])} seconds {c["seconds"]}')
    lines.append(f'checks_{model} n0_sha256 {c["n0_sha256"]} checks_sha256 {c["checks_sha256"]}')
    for k, v in sorted(c['counts'].items()):
        lines.append(f'checks_{model} count {k} {v}')
    for k, v in sorted(c['negatives'].items()):
        lines.append(f'checks_{model} negative {k} {v}')
    k = json.loads((d / f'k_{model}.json').read_text())
    lines.append(f'k_{model} result {k["result"]} failures {len(k["failures"])}')
    for arm, v in sorted(k['arms'].items()):
        lines.append(f'k_{model} arm {arm} rows {v["rows"]} expected {v["expected"]} failures {v["failures"]}')
    for name, v in sorted(k['negatives'].items()):
        lines.append(f'k_{model} negative {name} {v}')
    sums = {}
    for t in (json.loads(x) for x in (d / f'k_{model}__timing.jsonl').read_text().splitlines() if x.strip()):
        if t['arm'] == 'window_setup':
            continue
        s = sums.setdefault(t['arm'], dict(F=0, input=0.0, wall=0.0))
        s['F'] += t['forwards']; s['input'] += t['input']; s['wall'] += t['wall']
    for arm, s in sorted(sums.items()):
        lines.append(f'k_{model} cpu_marker arm {arm} forwards {s["F"]} input_ms_per_forward {1000 * s["input"] / s["F"]:.3f} wall_ms_per_forward {1000 * s["wall"] / s["F"]:.3f}')
out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
print('\n'.join(lines))
