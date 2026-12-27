"""CL1175 section 3 item 4: checks one shard of the DenseTNT zero-amplitude N2 arm on 118 (entry r6, --equal-to the 118 main-ledger shard). CPU, read-only on every input, no labels.
Usage: python -B check_n2.py <seed> <run dir> <shard windows file> <main run dir> <windows.jsonl> <folder of shared_actions.py> <r6 sha> <r4 sha> <weight sha> <out.json, new>
  KEYS      windows done are the list, in order; per window: rows counted equal + rows stored = all actions without O, stored keys are among them
  IDENTITY  model, seed, weight, entry, window table, product N2, amplitude 0, O left out; the main file is of the same seed and weight, entry r4, product main, and is the file the run compared with
  EQUAL     the digest the run wrote over the equal rows as it computed them = the digest recomputed here from the main file (key, top_index, xy30, scores, production order): bitwise equality shown without trusting the run's own comparison
  VALUES    stored rows: 6 x 30 x 2 and 6 float64, finite, top_index the first largest score
  GATE V    a reading: rows not bitwise equal (the stored ones), their windows, largest difference, first choices that changed. It does not change the exit code; the job logs it.
Exit 0 all checks hold; 2 keys or identity; 3 a digest of equal rows is not the main file's; 4 a negative control did not fail; 5 values."""
import hashlib, json, sqlite3, sys
from pathlib import Path
import numpy as np

seed, run, wfile, mainrun, table_path, acts, r6, r4, weight, out = int(sys.argv[1]), *(Path(x) for x in sys.argv[2:7]), *sys.argv[7:11]
sys.path.insert(0, str(acts)); from shared_actions import actions  # noqa: E402
raw = table_path.read_bytes(); table = {r['window_id']: r for r in map(json.loads, raw.decode().splitlines())}; wins = wfile.read_text().split()
ro = lambda p: sqlite3.connect(f'file:{Path(p).as_posix()}?mode=ro', uri=True); meta = lambda db: {k: json.loads(v) for k, v in db.execute('SELECT key, value FROM metadata')}
db, mdb = ro(run / 'N2_0.sqlite'), ro(mainrun / 'main_0.sqlite'); m, mm = meta(db), meta(mdb)
identity = lambda m, mm, seed, weight: [k for k, ok in dict(model=m['model'] == mm['model'] == 'densetnt', seed=m['seed'] == mm['seed'] == seed, weight=m['checkpoint_sha256'] == mm['checkpoint_sha256'] == weight, entry=m['n0_sha256'] == r6 and mm['n0_sha256'] == r4,
                product=(m['product'], m['amplitude'], mm['product'], mm['amplitude']) == ('N2', 0.0, 'main', 0.0), predictor=m['predictor'] == mm['predictor'] == 'model', o_left_out=m.get('excluded_actions') == 'O',
                table=m['action_table_sha256'] == mm['action_table_sha256'] == hashlib.sha256(raw).hexdigest(), compared_file=m['equal_to'] == dict(file=str(mainrun / 'main_0.sqlite'), entry=r4, bytes=(mainrun / 'main_0.sqlite').stat().st_size)).items() if not ok]
def value_ok(t, x, s):
    if len(x) != 2880 or len(s) != 48: return False
    x, s = np.frombuffer(x, '<f8'), np.frombuffer(s, '<f8'); return bool(np.isfinite(x).all() and np.isfinite(s).all() and t == int(s.argmax()))
def digest(keys, rows):
    h = hashlib.sha256()
    for k in keys: t, x, s = rows[k]; h.update(f'{k}|{t}|'.encode()); h.update(x); h.update(s)
    return h.hexdigest()
res = dict(seed=seed, run=str(run), main_run=str(mainrun), windows=len(wins), rows=0, equal_rows=0, stored_rows=0, keys_failed=[], identity_failed=identity(m, mm, seed, weight), digest_failed=[], values_failed=0, gate_v=dict(rows_not_equal=0, windows_not_equal=[], first_choice_differs=0, max_m=0.0, max_score=0.0))
eq = {w: (n, h) for w, n, h in db.execute('SELECT window_id, rows, sha256 FROM equal')}; stored = {}
for w, k, t, x, s in db.execute('SELECT window_id, key, top_index, xy30, scores FROM rows'): stored.setdefault(w, {})[k] = (t, x, s)
if [t['window_id'] for t in map(json.loads, (run / 'timing.jsonl').read_text().splitlines()) if t['arm'] == 'window_setup'] != wins or set(eq) != set(wins) or not set(stored) <= set(wins): res['keys_failed'].append('windows done are not the list')
neg, g = None, res['gate_v']
for w in wins:
    if w not in eq: continue
    want = [k for k, *_ in actions(table[w]) if not k.startswith('O:')]; off = stored.get(w, {}); n, h = eq[w]; res['rows'] += len(want); res['equal_rows'] += n; res['stored_rows'] += len(off)
    if n + len(off) != len(want) or not set(off) <= set(want): res['keys_failed'].append([w, n, len(off), len(want)]); continue
    base = {k: (t, x, s) for k, t, x, s in mdb.execute('SELECT key, top_index, xy30, scores FROM rows WHERE window_id=?', (w,))}; same = [k for k in want if k not in off]
    if not set(want) <= set(base) or digest(same, base) != h: res['digest_failed'].append(w)
    for k, (t, x, s) in off.items():
        res['values_failed'] += not value_ok(t, x, s); b = base[k]; d = float(np.abs(np.frombuffer(x, '<f8') - np.frombuffer(b[1], '<f8')).max()); g['rows_not_equal'] += 1; g['first_choice_differs'] += t != b[0]; g['max_m'] = max(g['max_m'], d); g['max_score'] = max(g['max_score'], float(np.abs(np.frombuffer(s, '<f8') - np.frombuffer(b[2], '<f8')).max()))
    if off: g['windows_not_equal'].append(w)
    if neg is None and len(same) > 2:
        t, x, s = base[same[1]]; bit = bytearray(x); bit[700] ^= 1; bit2 = bytearray(s); bit2[0] ^= 1; far = lambda v: digest(same, {**base, same[1]: v}) != h
        neg = dict(one_bit_of_a_path=far((t, bytes(bit), s)), one_bit_of_a_score=far((t, x, bytes(bit2))), other_first_choice=far(((t + 1) % 6, x, s)), row_missing=digest(same[1:], base) != h, two_rows_exchanged=digest(same, {**base, same[0]: base[same[1]], same[1]: base[same[0]]}) != h or base[same[0]] == base[same[1]],
                   not_finite=not value_ok(t, np.full(360, np.nan).tobytes(), s), other_seed=bool(identity(m, mm, seed + 1, weight)), other_weight=bool(identity(m, mm, seed, 'x')), main_of_another_seed=bool(identity(m, {**mm, 'seed': seed + 1}, seed, weight)))
res['negatives'] = {k: 'fails as required' if v else 'DID NOT FAIL' for k, v in (neg or {}).items()}
code = 2 if res['keys_failed'] or res['identity_failed'] else 3 if res['digest_failed'] else 5 if res['values_failed'] else 4 if not neg or not all(neg.values()) else 0
f = run / 'N2_0.sqlite'; res.update(file_sha256=hashlib.sha256(f.read_bytes()).hexdigest(), file_bytes=f.stat().st_size, equal_list_sha256=hashlib.sha256(''.join(f'{w} {n} {h}\n' for w, (n, h) in sorted(eq.items())).encode()).hexdigest(), exit=code, script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
with open(out, 'x') as o: o.write(json.dumps(res, indent=1))
print('CHECK_N2', json.dumps(res), flush=True); sys.exit(code)
