"""PC test of total_n2.py: shard checks written by hand from the real window table and shard lists (equal + stored = all actions without O), then one violation at a time. Usage: test_total_n2.py <new folder>"""
import json, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parents[1]; CP = H.parent; W = Path(sys.argv[1]); W.mkdir(); T = CP.parent / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/final_evidence_r4/native/windows.jsonl'; SH = CP / 'dense_n1zero118/shards'
R = {r['window_id']: 1 + (len(r['roster']) - 1) * (1 + len(r['outside'])) for r in map(json.loads, T.read_text().splitlines())}; fails = 0
def build(name, change=None):
    J = W / name; (J / 'done').mkdir(parents=True); (J / 'checks').mkdir()
    for s in (20261006, 20261007, 20261008):
        for k in range(12):
            w = (SH / f's{k:02d}.txt').read_text().split(); t = f'{s}_s{k:02d}'; n = sum(R[x] for x in w); g = dict(rows_not_equal=0, windows_not_equal=[], first_choice_differs=0, max_m=0.0, max_score=0.0)
            c = dict(seed=s, run=f'/j/runs/{t}_x_a1', main_run=f'/m/runs/{t}_y_a1', windows=len(w), rows=n, equal_rows=n, stored_rows=0, gate_v=g, exit=0, equal_list_sha256='e', file_sha256='f', file_bytes=1)
            if change and t == '20261007_s04': change(c, w)
            (J / f'done/{t}').write_text(f'2026 /j/runs/{t}_x_a1\n'); (J / f'checks/{t}_x_a1.json').write_text(json.dumps(c))
    return J
def run(name, want, change=None, see=None):
    global fails
    J = build(name, change); p = subprocess.run([sys.executable, '-B', str(H / 'code/total_n2.py'), str(J), str(SH), str(T), str(J / 'TOTAL.json')], capture_output=True, text=True); d = json.loads((J / 'TOTAL.json').read_text()); ok = p.returncode == want and (see is None or see(d)); fails += not ok
    print('PASS' if ok else 'FAIL', name, 'exit', p.returncode, d['bad'], d['expected_rows_per_seed'], d['one_shard_missing'], d['20261007']['gate_v'], p.stderr[-200:])
def put(**k): return lambda c, w: c.update(k)
def hit(c, w): c.update(equal_rows=c['equal_rows'] - 2, stored_rows=2, gate_v=dict(rows_not_equal=2, windows_not_equal=[w[0]], first_choice_differs=1, max_m=2e-3, max_score=0.1))
run('good', 0, see=lambda d: d['expected_rows_per_seed'] == 3150786 and all(d[s]['bitwise_equal'] == 3150786 and d[s]['gate_v']['rows_not_equal'] == 0 for s in ('20261006', '20261007', '20261008')))
run('two_rows_not_equal_is_a_reading', 0, hit, lambda d: d['20261007']['gate_v'] == dict(rows_not_equal=2, windows_not_equal=1, first_choice_differs=1, max_m=2e-3) and d['20261007']['bitwise_equal'] == 3150784 and d['20261006']['gate_v']['rows_not_equal'] == 0)
run('a_check_not_0', 2, put(exit=3)); run('one_row_less', 2, lambda c, w: c.update(rows=c['rows'] - 1, equal_rows=c['equal_rows'] - 1)); run('equal_and_stored_do_not_add_up', 2, lambda c, w: c.update(equal_rows=c['equal_rows'] - 1)); run('other_seed', 2, put(seed=20261006))
print('RESULT', 'PASS' if not fails else 'FAIL'); sys.exit(fails)
