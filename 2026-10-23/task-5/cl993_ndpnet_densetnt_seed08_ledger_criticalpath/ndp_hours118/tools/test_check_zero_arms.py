"""Synthetic test of ndp_hours118/code/check_zero_arms.py (12-11). Builds three-arm runs in the N0 sqlite schema for two
windows in a fresh temporary folder and checks four cases: identical arms; one V0 row changed by 1e-9 m; one R0 row
moved by 2e-3 m; a missing main_0 key.

Usage: python -B test_check_zero_arms.py <check_zero_arms.py> <scratch dir (must not exist)>
"""
import json, sqlite3, subprocess, sys
from pathlib import Path
import numpy as np

script, scratch = Path(sys.argv[1]), Path(sys.argv[2])
scratch.mkdir(parents=False, exist_ok=False)
windows = [dict(window_id='w0', roster=[1, 2, 3], outside=[7, 8]), dict(window_id='w1', roster=[4, 5], outside=[9])]


def action_keys(row):
    n, L = len(row['roster']) - 1, len(row['outside'])
    return ['S0'] + [f'D:{i}' for i in range(1, n + 1)] + [f'R:{i}:{j}' for i in range(1, n + 1) for j in range(L)] + [f'O:{i}' for i in range(1, n + 1)]


def n1_keys(row):
    n, L = len(row['roster']) - 1, len(row['outside'])
    return [f'N1:{o}:{q}' for o in range(1, n + 1) for q in range(L)]


def value(w, k):
    rng = np.random.default_rng(abs(hash((w, k))) % (2 ** 32))
    return rng.normal(size=(6, 30, 2)).astype('<f8'), rng.random(6).astype('<f8')


def build(case):
    d = scratch / case
    (d / 'inputs').mkdir(parents=True)
    (d / 'inputs' / 'windows.jsonl').write_text('\n'.join(json.dumps(r) for r in windows) + '\n')
    (d / 'windows.txt').write_text('w0\nw1\n')
    run = d / 'run'
    run.mkdir()
    for arm in ('main_0', 'N1_0', 'N2_0'):
        db = sqlite3.connect(run / f'{arm}.sqlite')
        db.execute('CREATE TABLE metadata (key TEXT PRIMARY KEY,value TEXT)')
        db.execute('CREATE TABLE rows (window_id TEXT,key TEXT,top_index INTEGER,xy30 BLOB,scores BLOB,PRIMARY KEY(window_id,key)) WITHOUT ROWID')
        db.executemany('INSERT INTO metadata VALUES (?,?)', [('model', '"ndpnet"'), ('checkpoint_sha256', '"abc"')])
        for row in windows:
            w = row['window_id']
            keys = n1_keys(row) if arm == 'N1_0' else action_keys(row)
            for k in keys:
                xy, sc = value(w, 'S0' if arm == 'N1_0' else k)
                if case == 'v_changed' and arm == 'N2_0' and w == 'w1' and k == 'D:1':
                    xy = xy.copy(); xy[0, 0, 0] += 1e-9
                if case == 'r_moved' and arm == 'N1_0' and w == 'w0' and k == 'N1:2:1':
                    xy = xy + 2e-3
                if case == 'missing_key' and arm == 'main_0' and w == 'w1' and k == 'O:1':
                    continue
                db.execute('INSERT INTO rows VALUES (?,?,?,?,?)', (w, k, int(sc.argmax()), xy.tobytes(), sc.tobytes()))
        db.commit(); db.close()
    (run / 'timing.jsonl').write_text('\n'.join(json.dumps(dict(window_id=w, arm='window_setup')) for w in ('w0', 'w1')) + '\n')
    out = d / 'check.json'
    p = subprocess.run([sys.executable, '-B', str(script), '--run', str(run), '--inputs', str(d / 'inputs'),
                        '--windows', str(d / 'windows.txt'), '--out', str(out)], capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    return json.loads(out.read_text())


expect = {'identical': (True, True, True), 'v_changed': (False, True, True), 'r_moved': (True, False, True),
          'missing_key': (True, True, False)}
ok = True
for case, (v, r, keys) in expect.items():
    res = build(case)
    got = (res['V0_bitwise_all'], res['R0_within_tolerance_all'], res['keys_ok'])
    neg = res['negatives']
    good = got == (v, r, keys) and neg['V0'] == 'fails as required' and neg['R0'] == 'fails as required'
    ok &= good
    print(case, 'PASS' if good else 'FAIL', got, neg, res['arms']['V0']['max_abs_xy_m'], res['arms']['R0']['max_abs_xy_m'], len(res['failures']))
print('TEST_CHECK_ZERO_ARMS', 'PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
