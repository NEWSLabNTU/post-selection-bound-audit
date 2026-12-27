"""CL1147 item B (and the start check of A): the zero arms main:0, N1:0, N2:0 of entry r4 against each other. CPU, read-only, no labels.
r2 of the 12-11 checker check_zero_arms.py (e2c1d7f0): entry r4 leaves the order control O out of N2, so N2 is compared on the
main keys without O; several runs (parts) are read together; readings also split by the size of the difference.

Usage: python -B check_zero_arms_r2.py <windows.jsonl> <out.json, new> <run dir>=<windows file> [...]
  KEYS  main_0 holds the action keys of each window, N2_0 the same without O, N1_0 the keys N1:o:q; S0_0, when present, one row S0
  V     each N2_0 row against the main_0 row with the same key;  R each N1_0 row against the main_0 S0 row of its window
        readings: rows, bitwise equal, largest coordinate and score difference, rows with another first choice, rows over 1e-5 and 1e-3 m
Negative controls on in-memory copies: one bit changed in one V row; one R row moved by 2e-3 m; one key dropped.
Exit 0 keys good and negative controls fail as required; 2 keys; 4 a negative control did not fail. Readings never change it.
"""
import hashlib, json, sqlite3, sys
from pathlib import Path
import numpy as np

rows = {r['window_id']: r for r in (json.loads(x) for x in Path(sys.argv[1]).read_text().splitlines())}
pairs = [tuple(Path(q) for q in a.split('=')) for a in sys.argv[3:]]


def keys(r):
    n, L = len(r['roster']) - 1, len(r['outside'])
    v = ['S0'] + [f'D:{i}' for i in range(1, n + 1)] + [f'R:{i}:{j}' for i in range(1, n + 1) for j in range(L)]
    return set(v + [f'O:{i}' for i in range(1, n + 1)]), set(v), {f'N1:{o}:{q}' for o in range(1, n + 1) for q in range(L)}


def tally(t, stored, ref):
    for k, (top, xy, sc) in stored.items():
        rt, rx, rs = ref(k); d = float(np.abs(np.frombuffer(xy, '<f8') - np.frombuffer(rx, '<f8')).max()); e = float(np.abs(np.frombuffer(sc, '<f8') - np.frombuffer(rs, '<f8')).max())
        t['rows'] += 1; t['bitwise_equal'] += (top, xy, sc) == (rt, rx, rs); t['top_differs'] += top != rt; t['over_1e5'] += d > 1e-5; t['over_1e3'] += d > 1e-3
        t['max_abs_xy_m'] = max(t['max_abs_xy_m'], d); t['max_abs_score'] = max(t['max_abs_score'], e)
    return t


def zero():
    return dict(rows=0, bitwise_equal=0, top_differs=0, over_1e5=0, over_1e3=0, max_abs_xy_m=0.0, max_abs_score=0.0)


res = dict(keys_failed=[], windows=0, main_rows=0, V=zero(), R=zero(), negatives={}, weights=set(), entries=set())
for run, wfile in pairs:
    wins = wfile.read_text().split(); done = [json.loads(x)['window_id'] for x in (run / 'timing.jsonl').read_text().splitlines() if '"window_setup"' in x]
    if done != wins:
        res['keys_failed'].append([str(run), 'windows done are not the list'])
    db = {}
    for a in ('main_0', 'N1_0', 'N2_0', 'S0_0'):
        if (run / f'{a}.sqlite').exists():
            db[a] = sqlite3.connect(f'file:{(run / (a + ".sqlite")).as_posix()}?mode=ro', uri=True)
            meta = {k: json.loads(v) for k, v in db[a].execute("SELECT key, value FROM metadata")}; res['weights'].add(meta['checkpoint_sha256']); res['entries'].add(meta['n0_sha256'])
    for w in wins:
        got = {a: {k: (t, x, s) for k, t, x, s in d.execute('SELECT key, top_index, xy30, scores FROM rows WHERE window_id=?', (w,))} for a, d in db.items()}
        km, kv, kr = keys(rows[w]); m, v, r = got['main_0'], got['N2_0'], got['N1_0']
        if set(m) != km or set(v) != kv or set(r) != kr or ('S0_0' in got and set(got['S0_0']) != {'S0'}):
            res['keys_failed'].append([w, len(m), len(v), len(r)]); continue
        res['windows'] += 1; res['main_rows'] += len(m)
        tally(res['V'], v, m.__getitem__); tally(res['R'], r, lambda k: m['S0'])
        if 'V_one_bit' not in res['negatives']:
            t, x, s = m['S0']; one = bytearray(x); one[0] ^= 1
            ok = tally(zero(), {'S0': (t, x, s)}, m.__getitem__)['bitwise_equal'] == 1 and tally(zero(), {'S0': (t, bytes(one), s)}, m.__getitem__)['bitwise_equal'] == 0
            far = tally(zero(), {'S0': (t, (np.frombuffer(x, '<f8') + 2e-3).tobytes(), s)}, m.__getitem__)['over_1e3'] == 1
            less = dict(v); del less['S0']
            res['negatives'] = {k: 'fails as required' if b else 'DID NOT FAIL' for k, b in (('V_one_bit', ok), ('R_moved_2e-3', far), ('key_dropped', set(less) != kv))}
code = 2 if res['keys_failed'] or len(res['weights']) != 1 or len(res['entries']) != 1 else 4 if not res['negatives'] or 'DID NOT FAIL' in res['negatives'].values() else 0
res.update(weights=sorted(res['weights']), entries=sorted(res['entries']), exit=code, script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
with Path(sys.argv[2]).open('x') as f:
    f.write(json.dumps(res, indent=1))
print('ZERO_ARMS', json.dumps(res), flush=True)
sys.exit(code)
