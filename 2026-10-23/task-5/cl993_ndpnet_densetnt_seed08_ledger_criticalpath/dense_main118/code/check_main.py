"""CL1167 section 3, label-free alternative: checks one shard of the DenseTNT main-ledger rewrite on 118 (entry r4, arm main:0). CPU, read-only on every input, no labels.
Usage: python -B check_main.py <densetnt|ndpnet> <seed> <run dir> <shard windows file> <118 S0_0.sqlite> <windows.jsonl> <entry sha> <weight sha> <out.json, new>
  KEYS      each window of the list holds exactly S0, D:i, R:i:j, O:i enumerated here from the window table; no other window; timing.jsonl lists the windows in order
  IDENTITY  model, seed, weight, entry, window table, product main, amplitude 0, real predictor; the S0 file is of the same seed, weight and entry
  VALUES    6 x 30 x 2 and 6 float64, all finite, top_index the first largest score
  SELF      the S0 row of each window bitwise equal to the 118 S0 row already accepted (CL1076); 118 DenseTNT rows have repeated bitwise in every run so far
Prints counts, the shard's row digest and file digest. Exit 0; 2 keys or identity; 3 an S0 row not bitwise equal; 4 a negative control did not fail; 5 values."""
import hashlib, json, sqlite3, sys
from pathlib import Path
import numpy as np

model, seed, run, wfile, s0_path, table_path, entry, weight, out = sys.argv[1], int(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4]), *sys.argv[5:10]
raw = Path(table_path).read_bytes(); table = {r['window_id']: r for r in map(json.loads, raw.decode().splitlines())}; table_sha = hashlib.sha256(raw).hexdigest()
wins = wfile.read_text().split(); ro = lambda p: sqlite3.connect(f'file:{Path(p).as_posix()}?mode=ro', uri=True)
meta = lambda db: {k: json.loads(v) for k, v in db.execute('SELECT key, value FROM metadata')}


def keys(r):
    n, L = len(r['roster']) - 1, len(r['outside'])
    return {'S0'} | {f'{a}:{i}' for a in 'DO' for i in range(1, n + 1)} | {f'R:{i}:{j}' for i in range(1, n + 1) for j in range(L)}


def value_ok(row):
    t, x, s = row
    if len(x) != 2880 or len(s) != 48:
        return False
    x, s = np.frombuffer(x, '<f8'), np.frombuffer(s, '<f8'); return bool(np.isfinite(x).all() and np.isfinite(s).all() and t == int(s.argmax()))


db, s0 = ro(run / 'main_0.sqlite'), ro(s0_path); m, ms = meta(db), meta(s0)
want = dict(model=model, seed=seed, checkpoint_sha256=weight, n0_sha256=entry, product='main', amplitude=0.0, predictor='model', action_table_sha256=table_sha)
res = dict(seed=seed, run=str(run), windows=len(wins), rows=0, by_type=dict(S0=0, D=0, R=0, O=0), s0_bitwise_equal=0, keys_failed=[], values_failed=0, s0_not_equal=[], identity_failed=[f'{k} {m.get(k)!r}' for k, v in want.items() if m.get(k) != v])
if (ms['model'], ms['seed'], ms['checkpoint_sha256'], ms['product'], ms['n0_sha256']) != (model, seed, weight, 'S0', entry):
    res['identity_failed'].append('the 118 S0 file is of another model, seed, weight or entry')
if [t['window_id'] for t in map(json.loads, (run / 'timing.jsonl').read_text().splitlines()) if t['arm'] == 'window_setup'] != wins:
    res['keys_failed'].append('windows done are not the list')
if {w for (w,) in db.execute('SELECT DISTINCT window_id FROM rows')} != set(wins):
    res['keys_failed'].append('windows in the file are not the list')
h, neg = hashlib.sha256(), None
for w in wins:
    got = {k: (t, x, s) for k, t, x, s in db.execute('SELECT key, top_index, xy30, scores FROM rows WHERE window_id=? ORDER BY key', (w,))}
    if set(got) != keys(table[w]):
        res['keys_failed'].append([w, len(got)]); continue
    for k, v in got.items():
        res['rows'] += 1; res['by_type'][k.split(':')[0]] += 1; res['values_failed'] += not value_ok(v); h.update(f'{w}|{k}|{v[0]}|'.encode()); h.update(v[1]); h.update(v[2])
    ref = s0.execute("SELECT top_index, xy30, scores FROM rows WHERE window_id=? AND key='S0'", (w,)).fetchone(); same = got['S0'] == ref; res['s0_bitwise_equal'] += same
    if not same:
        res['s0_not_equal'].append(w)
    if neg is None and len(got) > 1:
        t, x, s = got['S0']; bit = bytearray(x); bit[0] ^= 1; nan = np.frombuffer(x, '<f8').copy(); nan[7] = np.nan; less = set(got) - {sorted(got)[0]}
        neg = dict(key_dropped=less != keys(table[w]), one_bit=(t, bytes(bit), s) != got['S0'], not_finite=not value_ok((t, nan.tobytes(), s)), other_choice=not value_ok(((t + 1) % 6, x, s)), other_seed=m['seed'] != seed + 1)
res['negatives'] = {k: 'fails as required' if v else 'DID NOT FAIL' for k, v in (neg or {}).items()}
code = 2 if res['keys_failed'] or res['identity_failed'] else 5 if res['values_failed'] else 3 if res['s0_bitwise_equal'] != len(wins) else 4 if not neg or not all(neg.values()) else 0
f = hashlib.sha256()
with (run / 'main_0.sqlite').open('rb') as g:
    while b := g.read(8 << 20):
        f.update(b)
res.update(rows_sha256=h.hexdigest(), file_sha256=f.hexdigest(), file_bytes=(run / 'main_0.sqlite').stat().st_size, exit=code, script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
with open(out, 'x') as g:
    g.write(json.dumps(res, indent=1))
print('CHECK_MAIN', json.dumps({k: v for k, v in res.items() if k != 's0_not_equal'}), flush=True); sys.exit(code)
