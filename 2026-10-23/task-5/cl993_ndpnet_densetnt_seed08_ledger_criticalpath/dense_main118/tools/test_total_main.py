"""PC test of total_main.py: checks written by hand from the real window table and shard lists, then one violation at a time. Usage: test_total_main.py <new folder>"""
import json, shutil, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parents[1]; CP = H.parent; W = Path(sys.argv[1]); W.mkdir(); T = CP.parent / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/final_evidence_r4/native/windows.jsonl'; SH = CP / 'dense_n1zero118/shards'
R = {r['window_id']: (len(r['roster']) - 1, len(r['outside'])) for r in map(json.loads, T.read_text().splitlines())}; fails = 0
def build(name, change=None):
    J = W / name; (J / 'done').mkdir(parents=True); (J / 'checks').mkdir()
    for s in (20261006, 20261007, 20261008):
        for k in range(12):
            w = (SH / f's{k:02d}.txt').read_text().split(); n = sum(R[x][0] for x in w); t = f'{s}_s{k:02d}'; b = dict(S0=len(w), D=n, R=sum(R[x][0] * R[x][1] for x in w), O=n)
            c = dict(seed=s, run=f'/j/runs/{t}_x_a1', windows=len(w), rows=sum(b.values()), by_type=b, s0_bitwise_equal=len(w), exit=0, rows_sha256='r', file_sha256='f', file_bytes=1)
            if change and t == '20261007_s04': change(c)
            (J / f'done/{t}').write_text(f'2026 /j/runs/{t}_x_a1\n'); (J / f'checks/{t}_x_a1.json').write_text(json.dumps(c))
    return J
def run(name, want, change=None):
    global fails
    J = build(name, change); p = subprocess.run([sys.executable, '-B', str(H / 'code/total_main.py'), str(J), str(SH), str(T), str(J / 'TOTAL.json')], capture_output=True, text=True); d = json.loads((J / 'TOTAL.json').read_text()); ok = p.returncode == want; fails += not ok
    print('PASS' if ok else 'FAIL', name, 'exit', p.returncode, d['bad'], d['expected_per_seed'], d['one_shard_missing'], p.stderr[-200:])
def one(k, v): return lambda c: c.__setitem__(k, v(c[k]))
run('good', 0); run('a_check_not_0', 2, one('exit', lambda x: 3)); run('one_row_less', 2, one('by_type', lambda b: dict(b, R=b['R'] - 1))); run('one_window_less', 2, one('windows', lambda x: x - 1)); run('one_s0_not_equal', 2, one('s0_bitwise_equal', lambda x: x - 1)); run('other_seed', 2, one('seed', lambda x: 20261006))
print('RESULT', 'PASS' if not fails else 'FAIL'); sys.exit(fails)
