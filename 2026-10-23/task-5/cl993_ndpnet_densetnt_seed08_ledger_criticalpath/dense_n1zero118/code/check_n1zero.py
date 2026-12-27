"""CL1077 checks on 118, CPU, no labels, read-only on every input.

  python -B check_n1zero.py pc <12-11 N1_0.sqlite> <pc windows file> <out.json> <run dir> [<run dir> ...]
      positive control: the r4 N1:0 rows of the 95 windows (one or more runs together) against the 12-11 rows of entry r1:
      same keys, top_index, xy30 and scores bitwise.   exit 0 equal, 3 not equal
  python -B check_n1zero.py shard <seed> <run dir> <shard windows file> <118 S0_0.sqlite> <133 S0 rows .gz> <windows.jsonl> <entry sha> <weight sha> <out.json>
      KEYS      the run holds exactly the N1 keys enumerated from the window table for the shard's windows, and timing.jsonl
                lists the shard's windows in order
      IDENTITY  run metadata: seed, weight, entry, table, product N1, amplitude 0, predictor model; both S0 sources carry the same weight
      SELF      each row bitwise equal to the 118 S0 row of its window (top_index, xy30, scores)
      GATE_R    a reading: rows with max abs difference over 1e-3 m against the 133 main-ledger S0 (first 30 steps), rows with
                another first choice, largest difference, largest score difference
      exit 0; 2 keys or identity; 3 a row not bitwise equal to the 118 S0; 4 a negative control did not fail
Negative controls on in-memory copies of the first window with rows: one row dropped must fail KEYS; one byte changed must be
counted by SELF; one row moved by 2e-3 m must be counted by GATE_R.
"""
import gzip, hashlib, json, sqlite3, struct, sys
from pathlib import Path
import numpy as np


def ro(p):
    return sqlite3.connect(f'file:{p}?mode=ro', uri=True)


def meta(db):
    return {k: json.loads(v) for k, v in db.execute('SELECT key, value FROM metadata')}


def finish(res, path, code):
    res['script_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest(); res['exit'] = code
    Path(path).open('x').write(json.dumps(res, indent=1)); print('CHECK', json.dumps({k: v for k, v in res.items() if k not in ('windows_not_equal', 'windows_gate_r')}), flush=True)
    sys.exit(code)


Q = 'SELECT key, top_index, xy30, scores FROM rows WHERE window_id=?'
if sys.argv[1] == 'pc':
    old, wins, runs = ro(sys.argv[2]), open(sys.argv[3]).read().split(), [ro(Path(p) / 'N1_0.sqlite') for p in sys.argv[5:]]
    where = {}
    for db in runs:
        for (w,) in db.execute('SELECT DISTINCT window_id FROM rows'):
            assert w not in where, 'window in two runs'
            where[w] = db
    res = dict(mode='pc', windows=len(wins), rows=0, bitwise_equal=0, key_mismatch=[], extra_windows=sorted(set(where) - set(wins)), max_abs_m=0.0,
               entries=[meta(db)['n0_sha256'] for db in runs], old_entry=meta(old)['n0_sha256'], weights=sorted({meta(db)['checkpoint_sha256'] for db in runs + [old]}))
    neg = None
    for w in wins:
        A = {r[0]: r[1:] for r in old.execute(Q, (w,))}; B = {r[0]: r[1:] for r in where[w].execute(Q, (w,))} if w in where else {}
        if set(A) != set(B):
            res['key_mismatch'].append([w, len(A), len(B)]); continue
        for k in A:
            res['rows'] += 1; res['bitwise_equal'] += A[k] == B[k]
            if A[k] != B[k]:
                res['max_abs_m'] = max(res['max_abs_m'], float(np.abs(np.frombuffer(A[k][1], '<f8') - np.frombuffer(B[k][1], '<f8')).max()))
        if neg is None and A:
            k = sorted(A)[0]; x = bytearray(B[k][1]); x[0] ^= 1
            neg = (B[k][0], bytes(x), B[k][2]) != A[k]
    res['negative_one_bit'] = 'fails as required' if neg else 'DID NOT FAIL'
    good = res['rows'] == res['bitwise_equal'] == 53723 and not res['key_mismatch'] and not res['extra_windows'] and len(res['weights']) == 1 and neg
    res['result'] = 'PASS' if good else 'FAIL'
    finish(res, sys.argv[4], 0 if good else 3)

seed, run, wfile, s0_path, gz, table_path, entry, weight, out = int(sys.argv[2]), Path(sys.argv[3]), *sys.argv[4:11]
table = {r['window_id']: r for r in map(json.loads, Path(table_path).read_text().splitlines())}
wins = open(wfile).read().split()
db, s0 = ro(run / 'N1_0.sqlite'), ro(s0_path)
m, ms = meta(db), meta(s0)
ref133, seeds133 = {}, set()
with gzip.open(gz, 'rb') as f:
    while True:
        lens = f.read(12)
        if not lens:
            break
        a, b, c = struct.unpack('<III', lens); body = f.read(a + b + c); h = json.loads(body[:a])
        assert h[6] == 'S0' and h[3] not in ref133
        seeds133.add((h[1], h[2])); ref133[h[3]] = (h[10], np.frombuffer(body[a:a + b], '<f8').reshape(6, 60, 2)[:, :30], np.frombuffer(body[a + b:], '<f8'))
res = dict(mode='shard', seed=seed, run=str(run), windows=len(wins), rows=0, bitwise_equal_118_s0=0, keys_failed=[], identity_failed=[], windows_not_equal=[],
           gate_r=dict(over_1e3_rows=0, top_differs_rows=0, failing_rows=0, failing_windows=0, max_abs_m=0.0, max_score_diff=0.0), windows_gate_r=[], negatives={})
want = dict(seed=seed, checkpoint_sha256=weight, n0_sha256=entry, product='N1', amplitude=0.0, predictor='model', model='densetnt')
res['identity_failed'] += [f'{k} {m.get(k)!r} expected {v!r}' for k, v in want.items() if m.get(k) != v]
if (ms['seed'], ms['checkpoint_sha256'], ms['product'], ms['n0_sha256']) != (seed, weight, 'S0', entry):
    res['identity_failed'].append('118 S0 file is of another seed, weight or entry')
if seeds133 != {(seed, weight)} or len(ref133) != 5858:
    res['identity_failed'].append(f'133 S0 rows {sorted(seeds133)} {len(ref133)}')
timing = [json.loads(x) for x in (run / 'timing.jsonl').read_text().splitlines()]
if [t['window_id'] for t in timing if t['arm'] == 'window_setup'] != wins:
    res['keys_failed'].append('timing windows are not the shard list')
if {w for (w,) in db.execute('SELECT DISTINCT window_id FROM rows')} - set(wins):
    res['keys_failed'].append('rows of windows outside the shard')


def keys_ok(stored, r):
    return set(stored) == {f'N1:{o}:{q}' for o in range(1, len(r['roster'])) for q in range(len(r['outside']))}


def gate(stored, ref):
    top, xy, sc = ref; n = flips = fail = 0; worst = ws = 0.0
    for t, x, s in stored.values():
        d = float(np.abs(np.frombuffer(x, '<f8').reshape(6, 30, 2) - xy).max()); worst = max(worst, d); ws = max(ws, float(np.abs(np.frombuffer(s, '<f8') - sc).max()))
        n += d > 1e-3; flips += t != top; fail += d > 1e-3 or t != top
    return n, flips, fail, worst, ws


neg = False
for w in wins:
    stored = {r[0]: r[1:] for r in db.execute(Q, (w,))}
    if not keys_ok(stored, table[w]):
        res['keys_failed'].append([w, len(stored)]); continue
    if not stored:
        continue
    base = s0.execute("SELECT top_index, xy30, scores FROM rows WHERE window_id=? AND key='S0'", (w,)).fetchone()
    same = sum(v == base for v in stored.values())
    res['rows'] += len(stored); res['bitwise_equal_118_s0'] += same
    if same != len(stored):
        res['windows_not_equal'].append([w, len(stored) - same, len(stored)])
    n, flips, fail, worst, ws = gate(stored, ref133[w]); g = res['gate_r']
    g['over_1e3_rows'] += n; g['top_differs_rows'] += flips; g['failing_rows'] += fail; g['failing_windows'] += fail > 0
    g['max_abs_m'] = max(g['max_abs_m'], worst); g['max_score_diff'] = max(g['max_score_diff'], ws)
    if fail:
        res['windows_gate_r'].append([w, fail, len(stored), worst])
    if not neg:
        neg = True; k = sorted(stored)[0]; t, x, s = stored[k]
        less = {q: v for q, v in stored.items() if q != k}
        one = bytearray(x); one[0] ^= 1; bit = dict(stored); bit[k] = (t, bytes(one), s)
        far = dict(stored); far[k] = (t, (ref133[w][1] + 2e-3).tobytes(), s); near = dict(stored); near[k] = (t, ref133[w][1].tobytes(), s)
        ok = [not keys_ok(less, table[w]), sum(v == base for v in bit.values()) == same - (stored[k] == base), gate(far, ref133[w])[0] == gate(near, ref133[w])[0] + 1]
        res['negatives'] = dict(zip(('N1zero-missing-row', 'N1zero-one-byte', 'N1zero-row-moved-2e-3'), ['fails as required' if v else 'DID NOT FAIL' for v in ok]))
expected = sum((len(table[w]['roster']) - 1) * len(table[w]['outside']) for w in wins)
if res['rows'] != expected:
    res['keys_failed'].append(f'rows {res["rows"]} expected {expected}')
code = 2 if res['keys_failed'] or res['identity_failed'] else 3 if res['bitwise_equal_118_s0'] != res['rows'] else 4 if any(v == 'DID NOT FAIL' for v in res['negatives'].values()) or not neg else 0
res['result'] = 'PASS' if code == 0 else 'FAIL'
finish(res, out, code)
