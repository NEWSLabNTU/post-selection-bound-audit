"""Stand-in test of code/check_n1zero.py on the PC, no server, no model. Usage: <python> -B test_check_n1zero.py <new folder>
Builds run folders whose N1:0 rows copy the real 118 S0 row of their window (seed 06), for a five-window list with one window
without outside objects, then breaks one thing at a time. Expected exit codes are written beside each case."""
import json, shutil, sqlite3, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parents[1]; CP = H.parent; W = Path(sys.argv[1]); W.mkdir()
TAB = CP.parent / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/final_evidence_r4/native/windows.jsonl'
rows = {r['window_id']: r for r in map(json.loads, TAB.read_text().splitlines())}
n = lambda w: (len(rows[w]['roster']) - 1) * len(rows[w]['outside'])
over = '1276977da6bc1998'  # a window of seed 06 over 1e-3 m against 133: its rows must show up in GATE_R
wins = [next(w for w in rows if n(w) == 0)] + [w for w in rows if 0 < n(w) < 200][:3] + [over]
(W / 'wins.txt').write_text('\n'.join(wins) + '\n')
S0 = CP / 'dense_s0pre118/runs/s0_06a/S0_0.sqlite'; GZ = CP / 'dense_s0pre118/rows/s0_rows_20261006.gz'
E = 'b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461'; CK = '3483cbf8639bfbacfd0acde5fe226f5d241a386bb371cdb0ea5c3004bc0a97ce'
s0 = sqlite3.connect(f'file:{S0}?mode=ro', uri=True)


def build(name, seed=20261006, drop=False, bit=False, order=wins):
    d = W / name; d.mkdir(); db = sqlite3.connect(d / 'N1_0.sqlite')
    db.execute('CREATE TABLE metadata (key TEXT PRIMARY KEY,value TEXT)')
    db.execute('CREATE TABLE rows (window_id TEXT,key TEXT,top_index INTEGER,xy30 BLOB,scores BLOB,PRIMARY KEY(window_id,key)) WITHOUT ROWID')
    for k, v in dict(seed=seed, checkpoint_sha256=CK, n0_sha256=E, product='N1', amplitude=0.0, predictor='model', model='densetnt').items():
        db.execute('INSERT INTO metadata VALUES (?,?)', (k, json.dumps(v)))
    for w in order:
        t, x, s = s0.execute("SELECT top_index, xy30, scores FROM rows WHERE window_id=? AND key='S0'", (w,)).fetchone()
        for o in range(1, len(rows[w]['roster'])):
            for q in range(len(rows[w]['outside'])):
                y = x
                if w == wins[2] and (o, q) == (2, 0):
                    if drop:
                        continue
                    if bit:
                        y = bytes([x[0] ^ 1]) + x[1:]
                db.execute('INSERT INTO rows VALUES (?,?,?,?,?)', (w, f'N1:{o}:{q}', t, y, s))
    db.commit(); db.close()
    (d / 'timing.jsonl').write_text(''.join(json.dumps(dict(window_id=w, arm='window_setup')) + '\n' for w in order))
    return d


fails = []


def run(name, args, want, extra=None):
    out = W / f'{name}.json'
    args = [str(out) if a == 'OUT' else str(a) for a in args]
    r = subprocess.run([sys.executable, '-B', str(H / 'code/check_n1zero.py')] + args, capture_output=True, text=True)
    doc = json.loads(out.read_text()) if out.exists() else {}
    ok = r.returncode == want and (extra is None or extra(doc))
    print('PASS' if ok else 'FAIL', name, 'exit', r.returncode, 'expected', want, {k: doc.get(k) for k in ('rows', 'bitwise_equal_118_s0', 'bitwise_equal', 'keys_failed', 'identity_failed', 'gate_r', 'negatives', 'windows_gate_r', 'key_mismatch')}, r.stderr[-300:])
    if not ok:
        fails.append(name)


shard = lambda d, seed=20261006: ['shard', seed, d, W / 'wins.txt', S0, GZ, TAB, E, CK, 'OUT']
total = sum(map(n, wins))
run('good', shard(build('g')), 0, lambda d: d['rows'] == d['bitwise_equal_118_s0'] == total and d['gate_r']['failing_rows'] == n(over) and d['gate_r']['failing_windows'] == 1 and d['windows_gate_r'][0][0] == over)
run('one_bit', shard(build('b', bit=True)), 3, lambda d: d['bitwise_equal_118_s0'] == total - 1)
run('missing_row', shard(build('m', drop=True)), 2)
run('wrong_seed', shard(build('s', seed=20261007)), 2)
run('order', shard(build('o', order=wins[::-1])), 2)
run('two_extra_windows', ['shard', 20261006, W / 'g', H / 'shards/cpu_two.txt', S0, GZ, TAB, E, CK, 'OUT'], 2)
PC = H / 'shards/pc_a.txt'; pc = PC.read_text().split() + (H / 'shards/pc_b.txt').read_text().split(); (W / 'pc.txt').write_text('\n'.join(pc) + '\n')
wins_backup = wins; k = len((H / 'shards/pc_a.txt').read_text().split())
old = build('old', order=pc); a = build('pa', order=pc[:k]); b = build('pb', order=pc[k:])
run('pc_good', ['pc', old / 'N1_0.sqlite', W / 'pc.txt', 'OUT', a, b], 0, lambda d: d['rows'] == d['bitwise_equal'] == 53723)
db = sqlite3.connect(b / 'N1_0.sqlite'); w, key, x = db.execute('SELECT window_id, key, xy30 FROM rows LIMIT 1').fetchone()
db.execute('UPDATE rows SET xy30=? WHERE window_id=? AND key=?', (bytes([x[0] ^ 1]) + x[1:], w, key)); db.commit(); db.close()
run('pc_one_bit', ['pc', old / 'N1_0.sqlite', W / 'pc.txt', 'OUT', a, b], 3, lambda d: d['bitwise_equal'] == 53722)
run('pc_half_missing', ['pc', old / 'N1_0.sqlite', W / 'pc.txt', 'OUT', a], 3)
print('TEST_CHECK_N1ZERO', 'PASS' if not fails else f'FAIL {fails}')
