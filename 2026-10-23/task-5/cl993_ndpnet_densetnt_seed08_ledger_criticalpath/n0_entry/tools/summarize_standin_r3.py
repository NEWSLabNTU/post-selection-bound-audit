"""Summary of the r3 CPU stand-in (entry r2 with the landed record) from the fetched copies in n0_entry/standin_03."""
import json, sys
from pathlib import Path
D = Path(sys.argv[1])
for line in (D / 'steps.txt').read_text().splitlines():
    name, rc, t = line.split()
    print('step', name, 'rc', rc, 'at', t)
for m in ('dense', 'ndp'):
    c = json.loads((D / f'checks_{m}.json').read_text())
    print(f'checks_{m} result {c["result"]} windows {len(c["windows"])} failures {len(c["failures"])} seconds {c.get("seconds")}')
    print(f'checks_{m} n0_sha256 {c["n0_sha256"]} checks_sha256 {c["checks_sha256"]}')
    for k, v in c['counts'].items():
        print(f'checks_{m} count {k} {v}')
    for k, v in c['negatives'].items():
        print(f'checks_{m} negative {k} {v}')
    k = json.loads((D / f'k_{m}.json').read_text())
    print(f'k_{m} result {k["result"]} failures {len(k["failures"])}')
    for a, v in sorted(k['arms'].items()):
        print(f'k_{m} arm {a} rows {v["rows"]} expected {v["expected"]} failures {v["failures"]}')
    for a, v in k['negatives'].items():
        print(f'k_{m} negative {a} {v}')
    d = json.loads((D / f'd_{m}.json').read_text())
    print(f'd_{m} result {d["result"]} failures {len(d["failures"])} seconds {d["seconds"]} n0_sha256 {d["n0_sha256"]} run_n0_sha256 {d["run_n0_sha256"]} check_sha256 {d["check_sha256"]}')
    for kk, v in d['counts'].items():
        print(f'd_{m} count {kk} {v}')
    for a, v in sorted(d['arms'].items()):
        print(f'd_{m} arm {a} records {v["records"]} failures {v["failures"]}')
    for a, v in d['negatives'].items():
        print(f'd_{m} negative {a} {v}')
    rec = json.loads((D / f'r2_{m}__receipt.json').read_text())
    print(f'r2_{m} receipt n0_sha256 {rec["n0_sha256"]} windows {rec["windows"]}')
    agg = {}
    for t in map(json.loads, (D / f'r2_{m}__timing.jsonl').read_text().splitlines()):
        if t['arm'] == 'window_setup':
            continue
        g = agg.setdefault(t['arm'], dict(F=0, W=0, input=0.0, landed=0.0, landed_insert=0.0, insert=0.0, commit=0.0, wall=0.0))
        g['F'] += t['forwards']; g['W'] += 1
        for kk in ('input', 'landed', 'landed_insert', 'insert', 'commit', 'wall'):
            g[kk] += t[kk]
    for a in sorted(agg):
        g, r = agg[a], rec['arms'][a]
        print(f'r2_{m} arm {a} forwards {g["F"]} landed_rows {r["landed_rows"]} bytes_per_row {r["sqlite_bytes"] / r["rows"]:.1f} '
              f'ms_per_forward input {1e3 * g["input"] / g["F"]:.3f} landed {1e3 * g["landed"] / g["F"]:.4f} landed_insert {1e3 * g["landed_insert"] / g["F"]:.4f} '
              f'insert {1e3 * g["insert"] / g["F"]:.4f} commit {1e3 * g["commit"] / g["F"]:.4f} wall {1e3 * g["wall"] / g["F"]:.3f} '
              f'per_window landed+insert_ms {1e3 * (g["landed"] + g["landed_insert"]) / g["W"]:.3f}')
