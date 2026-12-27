"""Synthetic test of build_ref.py and x118_flips.py (own tooling, CL1017-06). Usage: python -B test_x118_tools.py <scratch dir>

Builds two windows of synthetic ledger rows, the gzip stream fetch133_rows.sh would send, and an N0-style run.
Cases: build_ref PASS with the right digest and FAIL with a wrong one; x118_flips on an identical run (0 flips, all rows
bitwise equal, negative control fails as required, no input digest mismatch); one main_0 top_index changed (1 flip,
one row less equal); one reference window digest changed (1 input mismatch); one N2_0 row moved 1e-4 m (0 flips, one row
over 1e-6 m, none over 1e-3 m).
"""
import gzip, hashlib, json, shutil, sqlite3, struct, subprocess, sys
from pathlib import Path
import numpy as np

CODE = Path(__file__).resolve().parents[1] / 'code'
S = Path(sys.argv[1]); shutil.rmtree(S, ignore_errors=True); S.mkdir(parents=True)
rng = np.random.default_rng(7)
wins = [dict(window_id='w0', roster=[1, 2, 3], outside=[9, 8]), dict(window_id='w1', roster=[4, 5], outside=[7])]
(S / 'inputs').mkdir()
(S / 'inputs/windows.jsonl').write_text('\n'.join(json.dumps(w) for w in wins) + '\n')
(S / 'windows.txt').write_text('w0\nw1\n')


def keys(w):
    n, L = len(w['roster']) - 1, len(w['outside'])
    return ['S0'] + [f'D:{i}' for i in range(1, n + 1)] + [f'R:{i}:{j}' for i in range(1, n + 1) for j in range(L)] + [f'O:{i}' for i in range(1, n + 1)]


def n1(w):
    n, L = len(w['roster']) - 1, len(w['outside'])
    return [f'N1:{o}:{q}' for o in range(1, n + 1) for q in range(L)]


ref = {}
for w in wins:
    for k in keys(w):
        ref[(w['window_id'], k)] = (int(rng.integers(6)), rng.normal(size=(6, 60, 2)), rng.random(6))
COLS = 'model,seed,checkpoint_sha256,window_id,sdc_id,anchor,action,consumed_ids,outgoing,incoming,top_index,xy60,scores'
h, raw = hashlib.sha256(), b''
for w in wins:
    for k in sorted(keys(w)):
        top, xy, sc = ref[(w['window_id'], k)]
        head = json.dumps(['densetnt', 20261006, 'c' * 64, w['window_id'], 1, 20, k, '[]', 0, 0, top]).encode()
        r = struct.pack('<III', len(head), xy.nbytes, sc.nbytes) + head + xy.tobytes() + sc.tobytes()
        raw += r; h.update(r)
(S / 'rows.gz').write_bytes(gzip.compress(raw, mtime=0))
nrows = sum(len(keys(w)) for w in wins)


def run(*a):
    return subprocess.run([sys.executable, '-B', *map(str, a)], capture_output=True, text=True)


r1 = run(CODE / 'build_ref.py', S / 'rows.gz', S / 'windows.txt', h.hexdigest(), nrows, S / 'ref.sqlite')
r2 = run(CODE / 'build_ref.py', S / 'rows.gz', S / 'windows.txt', '0' * 64, nrows, S / 'ref_bad.sqlite')
results = {'build_ref_pass': 'REF_BUILD PASS' in r1.stdout and r1.returncode == 0,
           'build_ref_wrong_sha_fails': 'REF_BUILD FAIL' in r2.stdout and r2.returncode == 1}


def make_run(d, top_change=None, move_n2=None):
    d.mkdir()
    for arm in ('main_0', 'N1_0', 'N2_0'):
        db = sqlite3.connect(d / f'{arm}.sqlite')
        db.execute('CREATE TABLE metadata (key TEXT PRIMARY KEY,value TEXT)')
        db.execute('CREATE TABLE rows (window_id TEXT,key TEXT,top_index INTEGER,xy30 BLOB,scores BLOB,PRIMARY KEY(window_id,key)) WITHOUT ROWID')
        db.execute('INSERT INTO metadata VALUES (?,?)', ('checkpoint_sha256', json.dumps('c' * 64)))
        for w in wins:
            for k in (n1(w) if arm == 'N1_0' else keys(w)):
                top, xy, sc = ref[(w['window_id'], 'S0' if arm == 'N1_0' else k)]
                xy30 = np.ascontiguousarray(xy[:, :30, :]).copy()
                if arm == 'main_0' and top_change == (w['window_id'], k):
                    top = (top + 1) % 6
                if arm == 'N2_0' and move_n2 == (w['window_id'], k):
                    xy30[0, 0, 0] += 1e-4
                db.execute('INSERT INTO rows VALUES (?,?,?,?,?)', (w['window_id'], k, top, xy30.tobytes(), sc.tobytes()))
        db.commit(); db.close()
    t = [json.dumps(dict(window_id=w['window_id'], arm='window_setup', digest='d' + w['window_id'])) for w in wins]
    (d / 'timing.jsonl').write_text('\n'.join(t) + '\n')
    return d


def flips(run_dir, ref_timing, name):
    r = run(CODE / 'x118_flips.py', '--run', run_dir, '--ref', S / 'ref.sqlite', '--inputs', S / 'inputs', '--windows', S / 'windows.txt',
            '--ref-timing', ref_timing, '--out', S / f'{name}.json')
    assert r.returncode == 0, r.stderr
    return json.loads((S / f'{name}.json').read_text())


same = make_run(S / 'run_same')
o = flips(same, same / 'timing.jsonl', 'same')
results['identical_no_flips'] = all(a['top_flips'] == 0 and a['bitwise_equal'] == a['rows'] for a in o['arms'].values()) \
    and o['arms']['main_0']['rows'] == nrows and o['negative_top_flip'] == 'fails as required' and not o['input_digest_mismatch']
o = flips(make_run(S / 'run_top', top_change=('w1', 'D:1')), same / 'timing.jsonl', 'top')
results['one_top_change_one_flip'] = o['arms']['main_0']['top_flips'] == 1 and o['arms']['main_0']['bitwise_equal'] == nrows - 1 \
    and o['arms']['N2_0']['top_flips'] == 0
bad_t = S / 'ref_timing_bad.jsonl'
bad_t.write_text((same / 'timing.jsonl').read_text().replace('dw1', 'dXX'))
o = flips(same, bad_t, 'digest')
results['digest_mismatch_found'] = len(o['input_digest_mismatch']) == 1 and o['input_digest_mismatch'][0][0] == 'w1'
o = flips(make_run(S / 'run_move', move_n2=('w0', 'S0')), same / 'timing.jsonl', 'move')
a = o['arms']['N2_0']
results['small_move_counted'] = a['top_flips'] == 0 and a['rows_over_1e-6_m'] == 1 and a['rows_over_1e-3_m'] == 0 and a['bitwise_equal'] == nrows - 1
for k, v in results.items():
    print(k, 'PASS' if v else 'FAIL')
print('TEST_X118_TOOLS', 'PASS' if all(results.values()) else 'FAIL')
