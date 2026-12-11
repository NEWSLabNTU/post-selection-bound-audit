"""Synthetic test of estimate_hours.py: known seconds per forward and setup must give the closed-form hours.

Usage: python -B test_estimate_hours.py WINDOWS_JSONL SCRATCH_DIR
Synthetic first hour: every sampled window complete; spf M 0.017, R0 0.020, V0 0.018 s; setup 0.05 s per window.
Synthetic stand-in: input per forward N1 0.003, N1b 0.004 (both amplitudes), so N1b adds 0.001 s per forward.
Expected per pass: F_total * spf + 5858 * 0.05 s. A second case with R0 wall doubled must change N1 hours (must fail
the first expectation).
"""
import json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
win = Path(sys.argv[1]); scratch = Path(sys.argv[2]); scratch.mkdir(parents=True, exist_ok=False)
rows = {json.loads(x)['window_id']: json.loads(x) for x in win.read_text().splitlines()}
table = HERE / 'first_hour_windows.json'
sample = [w.strip() for w in (HERE / 'first_hour_windows.txt').read_text().splitlines() if w.strip()]
SPF = {'main_0': 0.017, 'N1_0': 0.020, 'N2_0': 0.018}


def make(run, r0_factor=1.0):
    run.mkdir()
    with (run / 'timing.jsonl').open('w') as f:
        for i, w in enumerate(sample):
            r = rows[w]; n, L = len(r['roster']) - 1, len(r['outside'])
            for arm, F in (('main_0', r['actions']), ('N1_0', n * L), ('N2_0', r['actions'])):
                wall = F * SPF[arm] * (r0_factor if arm == 'N1_0' else 1.0)
                f.write(json.dumps(dict(window_id=w, position=i, arm=arm, forwards=F, apply=0.0, input=wall / 2, model=wall / 2,
                                        insert=0.0, commit=0.0, wall=wall)) + '\n')
            f.write(json.dumps(dict(window_id=w, position=i, arm='window_setup', setup=0.05, digest='x', time=0)) + '\n')


make(scratch / 'run_a'); make(scratch / 'run_b', r0_factor=2.0)
with (scratch / 'standin.jsonl').open('w') as f:
    for arm, per in (('N1_0', 0.003), ('N1_0.1', 0.003), ('N1b_0', 0.004), ('N1b_0.1', 0.004), ('N2_0', 0.003), ('N2_0.01', 0.003)):
        f.write(json.dumps(dict(window_id='w', arm=arm, forwards=1000, input=1000 * per, wall=1000 * per)) + '\n')
tot = dict(actions=sum(r['actions'] for r in rows.values()), nL=sum((len(r['roster']) - 1) * len(r['outside']) for r in rows.values()),
           noO=sum(r['actions'] - (len(r['roster']) - 1) for r in rows.values()))
setup_h = 5858 * 0.05 / 3600
want = dict(M=tot['actions'] * 0.017 / 3600 + setup_h, N1=tot['nL'] * 0.020 / 3600 + setup_h, N1b=tot['nL'] * 0.021 / 3600 + setup_h,
            N2_with_O=tot['actions'] * 0.018 / 3600 + setup_h, N2_without_O=tot['noO'] * 0.018 / 3600 + setup_h)
ok = {}
for case in ('run_a', 'run_b'):
    out = scratch / f'{case}.json'
    r = subprocess.run([sys.executable, '-B', str(HERE / 'estimate_hours.py'), '--run', str(scratch / case), '--table', str(table),
                        '--windows', str(win), '--standin', str(scratch / 'standin.jsonl'), '--out', str(out)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    got = json.loads(out.read_text())['hours_per_pass']
    ok[case] = all(abs(got[k] - v) < 1e-9 for k, v in want.items())
    print(case, {k: (round(got[k], 6), round(v, 6)) for k, v in want.items()})
print('TEST', 'PASS' if ok['run_a'] and not ok['run_b'] else 'FAIL', ok)
