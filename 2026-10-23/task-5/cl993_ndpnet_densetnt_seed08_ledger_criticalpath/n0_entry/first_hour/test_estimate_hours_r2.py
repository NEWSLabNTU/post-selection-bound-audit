"""Synthetic test of estimate_hours_r2.py: known first-hour timing, stand-in input times and landed costs must give the
closed-form hours and storage.

Usage: python -B test_estimate_hours_r2.py WINDOWS_JSONL SCRATCH_DIR
First hour and stand-in as test_estimate_hours.py (spf M 0.017, R0 0.020, V0 0.018 s; setup 0.05 s; N1b input +0.001 s).
Synthetic r2 stand-in (landed): per forward N1 0.0005 + insert 0.0002 + commit excess 0.0002 = 0.0009 s; N1b 0.002 +
0.001, commit excess negative -> 0, = 0.003 s; per window N2 0.012 + commit excess 0.002 (eps 0.01) and 0.012 + 0
(eps 0.1), mean 0.013 s; gate R 0.0001 s per forward; gate V 0.003 s per window. Bytes per row: N1_0.1 5000,
N1b_0.1 9000, N1_0 4600, N2_0.01 4700, N2_0.1 4700, N2_0 4600.
Case b doubles the N1_0.1 landed seconds and must fail the expectation of case a.
"""
import json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
win = Path(sys.argv[1]); scratch = Path(sys.argv[2]); scratch.mkdir(parents=True, exist_ok=False)
rows = {json.loads(x)['window_id']: json.loads(x) for x in win.read_text().splitlines()}
table = HERE / 'first_hour_windows.json'
sample = [w.strip() for w in (HERE / 'first_hour_windows.txt').read_text().splitlines() if w.strip()]
SPF = {'main_0': 0.017, 'N1_0': 0.020, 'N2_0': 0.018}

run = scratch / 'run'; run.mkdir()
with (run / 'timing.jsonl').open('w') as f:
    for i, w in enumerate(sample):
        r = rows[w]; n, L = len(r['roster']) - 1, len(r['outside'])
        for arm, F in (('main_0', r['actions']), ('N1_0', n * L), ('N2_0', r['actions'])):
            wall = F * SPF[arm]
            f.write(json.dumps(dict(window_id=w, position=i, arm=arm, forwards=F, apply=0.0, input=wall / 2, model=wall / 2,
                                    insert=0.0, commit=0.0, wall=wall)) + '\n')
        f.write(json.dumps(dict(window_id=w, position=i, arm='window_setup', setup=0.05, digest='x', time=0)) + '\n')
with (scratch / 'standin.jsonl').open('w') as f:
    for arm, per in (('N1_0', 0.003), ('N1_0.1', 0.003), ('N1b_0', 0.004), ('N1b_0.1', 0.004), ('N2_0', 0.003), ('N2_0.01', 0.003)):
        f.write(json.dumps(dict(window_id='w', arm=arm, forwards=1000, input=1000 * per, wall=1000 * per)) + '\n')

# per forward (F = 1000, one line) or per window (4 lines of 250 forwards)
PERF = {'N1_0': (0.0001, 0.0, 0.001), 'N1_0.1': (0.0005, 0.0002, 0.0012), 'N1b_0': (0.0001, 0.0, 0.001), 'N1b_0.1': (0.002, 0.001, 0.0009)}
PERW = {'N2_0': (0.003, 0.0, 0.01), 'N2_0.01': (0.01, 0.002, 0.012), 'N2_0.1': (0.01, 0.002, 0.01)}
BPR = {'N1_0.1': 5000, 'N1b_0.1': 9000, 'N1_0': 4600, 'N2_0.01': 4700, 'N2_0.1': 4700, 'N2_0': 4600, 'N1b_0': 4600, 'main_0': 4600}


def make_landed(d, n1_factor=1.0):
    d.mkdir()
    with (d / 'timing.jsonl').open('w') as f:
        for arm, (l, li, c) in PERF.items():
            k = n1_factor if arm == 'N1_0.1' else 1.0
            f.write(json.dumps(dict(window_id='w', arm=arm, forwards=1000, landed=1000 * l * k, landed_insert=1000 * li, commit=1000 * c)) + '\n')
        for arm, (l, li, c) in PERW.items():
            for j in range(4):
                f.write(json.dumps(dict(window_id=f'w{j}', arm=arm, forwards=250, landed=l, landed_insert=li, commit=c)) + '\n')
        f.write(json.dumps(dict(window_id='w', arm='window_setup', setup=0.0)) + '\n')
    (d / 'receipt.json').write_text(json.dumps(dict(arms={a: dict(rows=1000, sqlite_bytes=1000 * b) for a, b in BPR.items()})))


make_landed(scratch / 'landed_a'); make_landed(scratch / 'landed_b', n1_factor=2.0)
tot = dict(actions=sum(r['actions'] for r in rows.values()), nL=sum((len(r['roster']) - 1) * len(r['outside']) for r in rows.values()),
           noO=sum(r['actions'] - (len(r['roster']) - 1) for r in rows.values()))
S = 5858 * 0.05
want = dict(N1=(tot['nL'] * (0.020 + 0.0009) + S) / 3600, N1b=(tot['nL'] * (0.021 + 0.003) + S) / 3600,
            N2_with_O=(tot['actions'] * 0.018 + 5858 * (0.05 + 0.013)) / 3600,
            N2_without_O=(tot['noO'] * 0.018 + 5858 * (0.05 + 0.013)) / 3600,
            gate_R=(tot['nL'] * (0.020 + 0.0001) + S) / 3600,
            gate_V_with_O=(tot['actions'] * 0.018 + 5858 * (0.05 + 0.003)) / 3600)
want_storage = (tot['nL'] * (5000 + 9000 + 4600) + tot['actions'] * (4700 + 4700 + 4600)) / 1e9
ok = {}
for case in ('landed_a', 'landed_b'):
    out = scratch / f'{case}.json'
    r = subprocess.run([sys.executable, '-B', str(HERE / 'estimate_hours_r2.py'), '--run', str(run), '--table', str(table),
                        '--windows', str(win), '--standin', str(scratch / 'standin.jsonl'), '--landed', str(scratch / case),
                        '--out', str(out)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    res = json.loads(out.read_text())
    got = res['hours_per_pass_with_landed']
    st = res['storage_per_seed_with_landed']['option_A_with_O_GB']
    ok[case] = all(abs(got[k] - v) < 1e-9 for k, v in want.items()) and abs(st - want_storage) < 1e-9
    print(case, {k: (round(got[k], 6), round(v, 6)) for k, v in want.items()}, 'storage', round(st, 6), round(want_storage, 6))
print('TEST', 'PASS' if ok['landed_a'] and not ok['landed_b'] else 'FAIL', ok)
