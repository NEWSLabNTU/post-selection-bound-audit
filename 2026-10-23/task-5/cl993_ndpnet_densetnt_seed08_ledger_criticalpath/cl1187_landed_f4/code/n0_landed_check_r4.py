"""Check D of the N0 entry r2 (coordinator 12-08 item 2) on a CPU stand-in: each stored landed displacement equals
r2 supersedes n0_landed_check.py (d931e24f): the same check D run against n0_ledger_r3.py (64 KB SQLite pages); nothing else changed.
r3 supersedes n0_landed_check_r2.py (ee8e2f0a): the same check D run against n0_ledger_r4.py; the arm S0 holds no landed table, like main.
r4 supersedes n0_landed_check_r3.py: the same check D run against n0_ledger_r7.py, which stores dxy as float64; the negative control moves one value by one float64 spacing.
'coordinate written back minus original coordinate', both read from the model input itself.

Usage: python -B n0_landed_check.py --model densetnt|ndpnet --inputs NATIVE --windows FILE --run RUN --scratch DIR --out FILE.json
RUN is a run of n0_ledger_r7.py --predictor marker over the same windows (the real loop wrote the landed tables).
For every positive-amplitude arm and every draw (N1, N1b) or window (N2):
  the landed row exists and no other does; its objects are the plan's moved objects in plan order;
  for each object and frame, dxy == float64(perturbed model input) - float64(unperturbed model input), exactly,
  NaN exactly at frames not moved (raw ObjectState.valid false); roster members that are not moved are unchanged.
Zero-amplitude arms hold no landed rows. Model-input coordinates:
  DenseTNT: the float32 world xy array vector_input hands to utils_cython.get_normalized (scenario_to_m2i line 66),
            captured at that first call;
  NDPNet:   graph['agent'].position[:, :21, :2] of the graph make_input returns.
N2: every object is compared in every action whose roster holds it, and each must be met at least once.
Negative control (single field): one stored value moved by one float64 spacing must fail.
No model forward, no labels.
"""
import argparse, gzip, hashlib, importlib.util, json, sqlite3, time
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('n0_ledger_r7', HERE / 'n0_ledger_r7.py')
n0 = importlib.util.module_from_spec(spec); spec.loader.exec_module(n0)
H = n0.HISTORY

ap = argparse.ArgumentParser()
ap.add_argument('--model', choices=['densetnt', 'ndpnet'], required=True)
ap.add_argument('--inputs', type=Path, required=True)
ap.add_argument('--windows', type=Path, required=True)
ap.add_argument('--run', type=Path, required=True)
ap.add_argument('--scratch', type=Path, required=True)
ap.add_argument('--out', type=Path, required=True)
args = ap.parse_args()
assert n0.sha(args.inputs / 'windows.jsonl') == n0.WINDOWS_SHA
args.scratch.mkdir(parents=True, exist_ok=False)
dense = args.model == 'densetnt'
path = n0.Dense(args, args.scratch) if dense else n0.Ndp(args, args.scratch)
rows = [json.loads(x) for x in (args.inputs / 'windows.jsonl').read_text().splitlines()]
index = n0.window_indices(rows)
by_id = {r['window_id']: r for r in rows}
sample = [by_id[w.strip()] for w in args.windows.read_text().splitlines() if w.strip()]
receipt = json.loads((args.run / 'receipt.json').read_text())
result = dict(model=args.model, run=str(args.run), windows=[r['window_id'] for r in sample],
              n0_sha256=n0.sha(HERE / 'n0_ledger_r7.py'), run_n0_sha256=receipt['n0_sha256'],
              check_sha256=n0.sha(Path(__file__)), arms={}, counts=dict(records=0, values=0, nan_frames=0, unmoved_members=0,
              n2_object_meetings=0), failures=[], negatives={})
t_start = time.time()


def fail(*detail):
    result['failures'].append([str(x) for x in detail][:6])


def model_xy(ctx, roster, offsets):
    """Model-input world xy (float32 [21, 2]) per roster member, through the entry's own make_input."""
    if dense:
        u = path.bridge.utils_cython
        orig, cap = u.get_normalized, {}

        def grab(xy, *a, **k):
            if 'world' not in cap:
                cap['world'] = np.array(xy, copy=True)
            return orig(xy, *a, **k)
        u.get_normalized = grab
        try:
            path.make_input(ctx, roster, offsets)
        finally:
            u.get_normalized = orig
        w = cap['world']
        assert w.dtype == np.float32 and w.shape == (len(roster), H, 2), (w.dtype, w.shape)
        return {a: w[i] for i, a in enumerate(roster)}
    g = path.make_input(ctx, roster, offsets)
    pos = g['agent'].position.numpy()
    assert pos.dtype == np.float32
    return {a: pos[i, :H, :2].copy() for i, a in enumerate(g['agent'].id.tolist())}


def valid_of(ctx, actor):
    if dense:
        return np.flatnonzero([s.valid for s in ctx['tracks'][actor].states[:H]])
    return np.flatnonzero(ctx['valid_raw'][actor][:H])


def compare(ctx, objects, dxy, moved, pert, base, counts=None):
    """Failures for one landed row against one (perturbed, unperturbed) pair of model inputs."""
    bad = []
    if [int(a) for a in objects] != [int(a) for a in moved]:
        return [('objects', len(objects), len(moved))]
    for m, a in enumerate(objects):
        a = int(a)
        if a not in pert:
            continue
        f = valid_of(ctx, a)
        exp = np.full((H, 2), np.nan)
        exp[f] = pert[a][f].astype(np.float64) - base[a][f].astype(np.float64)
        if not np.array_equal(dxy[m].astype(np.float64), exp, equal_nan=True):
            bad.append(('dxy', a))
        if counts is not None:
            counts['values'] += int(np.isfinite(exp).sum()); counts['nan_frames'] += int((~np.isfinite(exp[:, 0])).sum())
    for a in pert:
        if a not in set(int(x) for x in objects) and not np.array_equal(pert[a], base[a]):
            bad.append(('unmoved member changed', a))
        elif counts is not None and a not in set(int(x) for x in objects):
            counts['unmoved_members'] += 1
    return bad


def negative(ctx, objects, dxy, moved, pert, base):
    """Single field: the first stored finite value of a met object moved by one float64 spacing."""
    for m, a in enumerate(objects):
        if int(a) in pert:
            fin = np.argwhere(np.isfinite(dxy[m]))
            if len(fin):
                t, c = fin[0]
                bad_dxy = dxy.copy()
                bad_dxy[m, t, c] = bad_dxy[m, t, c] + np.spacing(bad_dxy[m, t, c])
                return 'fails as required' if compare(ctx, objects, bad_dxy, moved, pert, base) else 'DID NOT FAIL'
    return None


arm_dbs = {}
for p in sorted(args.run.glob('*.sqlite')):
    db = sqlite3.connect(f'file:{p}?mode=ro', uri=True)
    meta = {k: json.loads(v) for k, v in db.execute('SELECT key, value FROM metadata')}
    if meta['product'] not in n0.UNPERTURBED:
        assert meta['n0_sha256'] == result['n0_sha256'], 'run was not written by this n0_ledger_r7.py'
        arm_dbs[p.stem] = (db, meta['product'], float(meta['amplitude']))
        result['arms'][p.stem] = dict(records=0, failures=0)
    else:
        db.close()

for row in sample:
    w = row['window_id']
    raw = gzip.decompress((args.inputs / row['payload']).read_bytes())
    assert hashlib.sha256(raw).hexdigest() == row['payload_sha256']
    ctx = path.window(raw, row)
    start = path.digest(ctx)
    for arm, (db, product, amp) in arm_dbs.items():
        nfail = len(result['failures'])
        landed = {k: (np.frombuffer(o, '<i8'), np.frombuffer(d, '<f8').reshape(-1, H, 2))
                  for k, o, d in db.execute('SELECT key, objects, dxy FROM landed WHERE window_id=?', (w,))}
        if amp == 0:
            if landed:
                fail('zero amplitude stored landed rows', arm, w, len(landed))
            continue
        window_offsets, items = n0.plan(row, product, amp, index[row['scenario_id']])
        if product == 'N2':
            if set(landed) != {'N2:window'}:
                fail('N2 key set', arm, w, sorted(landed)[:3]); continue
            objects, dxy = landed['N2:window']
            moved = list(window_offsets)
            base = {key: model_xy(ctx, roster, {}) for key, roster, _, _, _ in items}
            met = set()
            saved = path.apply(ctx, window_offsets)
            try:
                for key, roster, _, _, _ in items:
                    pert = model_xy(ctx, roster, {})
                    for b in compare(ctx, objects, dxy, moved, pert, base[key], result['counts']):
                        fail(arm, w, key, *b)
                    met |= set(pert) & set(moved)
                    result['counts']['n2_object_meetings'] += len(set(pert) & set(moved))
                    if 'single_field' not in result['negatives']:
                        neg = negative(ctx, objects, dxy, moved, pert, base[key])
                        if neg:
                            result['negatives']['single_field'] = neg
            finally:
                path.restore(ctx, saved)
            if met != set(moved):
                fail('N2 objects never met in a roster', arm, w, len(set(moved) - met))
            result['arms'][arm]['records'] += 1; result['counts']['records'] += 1
        else:
            expected = {key for key, _, _, _, offsets in items if offsets}
            if set(landed) != expected:
                fail('key set', arm, w, len(set(landed) - expected), len(expected - set(landed))); continue
            base = model_xy(ctx, row['roster'], {})
            for key, roster, _, _, offsets in items:
                assert roster == row['roster']
                objects, dxy = landed[key]
                pert = model_xy(ctx, roster, offsets)
                for b in compare(ctx, objects, dxy, list(offsets), pert, base, result['counts']):
                    fail(arm, w, key, *b)
                if 'single_field' not in result['negatives']:
                    neg = negative(ctx, objects, dxy, list(offsets), pert, base)
                    if neg:
                        result['negatives']['single_field'] = neg
                result['arms'][arm]['records'] += 1; result['counts']['records'] += 1
        result['arms'][arm]['failures'] += len(result['failures']) - nfail
    if path.digest(ctx) != start:
        fail('window inputs changed in place', w)
    print('WINDOW_DONE', w, json.dumps(result['counts']), len(result['failures']), 'failures', flush=True)

for db, _, _ in arm_dbs.values():
    db.close()
result['seconds'] = round(time.time() - t_start, 1)
ok = (not result['failures'] and result['counts']['records'] > 0 and result['counts']['values'] > 0
      and result['negatives'].get('single_field') == 'fails as required'
      and all(v['records'] > 0 for k, v in result['arms'].items() if arm_dbs[k][2] != 0))
result['result'] = 'PASS' if ok else 'FAIL'
args.out.write_text(json.dumps(result, indent=1))
print('N0_D', result['result'], json.dumps(result['counts']), json.dumps(result['negatives']), len(result['failures']), 'failures', flush=True)
