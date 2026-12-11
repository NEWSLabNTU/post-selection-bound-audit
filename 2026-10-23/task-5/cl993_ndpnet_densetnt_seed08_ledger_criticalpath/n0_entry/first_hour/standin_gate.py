"""Precondition of the N0 first hour: the DenseTNT CPU stand-in passed P, T, U (n0_checks_r2) and K (marker round trip).

Usage: python -B standin_gate.py <stand-in job dir>
Exit 0 only if steps.txt lists dense_checks, dense_k and dense_k_read with rc 0, and checks_dense.json and k_dense.json
have result PASS. NDPNet results are printed, not required (the first hour runs DenseTNT only).
"""
import json, sys
from pathlib import Path

d = Path(sys.argv[1])
steps = {}
if (d / 'steps.txt').exists():
    for line in (d / 'steps.txt').read_text().splitlines():
        name, rc, _ = line.split()
        steps[name] = rc
need = ('dense_checks', 'dense_k', 'dense_k_read')
ok = all(steps.get(s) == '0' for s in need)
for name in ('checks_dense', 'k_dense', 'checks_ndp', 'k_ndp'):
    p = d / f'{name}.json'
    result = json.loads(p.read_text()).get('result') if p.exists() else 'ABSENT'
    print('STANDIN', name, result, flush=True)
    if name in ('checks_dense', 'k_dense'):
        ok = ok and result == 'PASS'
print('STANDIN_STEPS', json.dumps(steps), 'GATE', 'PASS' if ok else 'FAIL', flush=True)
raise SystemExit(0 if ok else 1)
