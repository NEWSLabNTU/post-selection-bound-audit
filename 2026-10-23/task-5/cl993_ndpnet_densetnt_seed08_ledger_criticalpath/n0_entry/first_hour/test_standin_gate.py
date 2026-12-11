"""Test standin_gate.py: a complete PASS folder must exit 0; each single-field violation must exit non-zero.

Usage: python -B test_standin_gate.py SCRATCH_DIR
"""
import json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
root = Path(sys.argv[1]); root.mkdir(parents=True, exist_ok=False)


def make(name, steps_rc=None, results=None):
    d = root / name; d.mkdir()
    rc = dict(dense_checks='0', dense_k='0', dense_k_read='0', ndp_checks='0', ndp_k='0', ndp_k_read='0')
    rc.update(steps_rc or {})
    (d / 'steps.txt').write_text(''.join(f'{k} {v} 2026-12-08T00:00:00+08:00\n' for k, v in rc.items()))
    res = dict(checks_dense='PASS', k_dense='PASS', checks_ndp='PASS', k_ndp='PASS')
    res.update(results or {})
    for k, v in res.items():
        if v is not None:
            (d / f'{k}.json').write_text(json.dumps(dict(result=v), indent=1))
    return d


cases = {'pass': (make('pass'), 0),
         'dense_k rc 1': (make('a', {'dense_k': '1'}), 1),
         'checks_dense FAIL': (make('b', results={'checks_dense': 'FAIL'}), 1),
         'k_dense absent': (make('c', results={'k_dense': None}), 1),
         'ndp FAIL only (not required)': (make('d', results={'k_ndp': 'FAIL'}), 0)}
ok = True
for name, (d, want) in cases.items():
    r = subprocess.run([sys.executable, '-B', str(HERE / 'standin_gate.py'), str(d)], capture_output=True, text=True)
    got = 0 if r.returncode == 0 else 1
    ok &= got == want
    print(name, 'exit', r.returncode, 'expected', want, 'OK' if got == want else 'WRONG')
print('TEST', 'PASS' if ok else 'FAIL')
