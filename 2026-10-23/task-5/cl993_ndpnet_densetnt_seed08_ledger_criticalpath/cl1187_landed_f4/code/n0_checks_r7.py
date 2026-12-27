"""P, T, U checks of the N0 entry on a CPU stand-in (noise addendum 01 item 1), through the entry's own input builders.

Usage: python -B n0_checks.py --model densetnt|ndpnet --inputs NATIVE --windows FILE --scratch DIR --out FILE.json
No model forward, no labels. Each check also runs one negative control that must fail.
  P  zero amplitude: every N1/N1b draw input equals the S0 input; every N2 action input equals the unperturbed one.
  T  each registered amplitude: positions that should move equal an independent float64 computation from the raw
     values read before any change; everything else equals the unperturbed input; inputs unchanged after each draw.
  U  draw objects and displacements recomputed by separate code (vectorised stream, own enumeration) equal plan().
K is a separate step: n0_ledger.py --predictor marker, then n0_marker_readback.py.
r2 supersedes n0_checks.py (69cd553e): input fields are kept as SHA-256 digests, not bytes (the 7,472 N2 references
of the largest window held about 8 GB in r1, stopped at 23:57 on 12-07); the checks themselves are unchanged.
r3 = r2 run against n0_ledger_r2.py (the landed-displacement entry, 12-08); nothing else changed.
r4 supersedes n0_checks_r3.py (8a0083ec): the same checks run against n0_ledger_r3.py (64 KB SQLite pages); nothing else changed.
r5 supersedes n0_checks_r4.py (a3e004e8): the same checks run against n0_ledger_r4.py (N2 without O); nothing else changed.
r6 = r5 (2ae09dbb) + --deltas: the N1 / N1b amplitudes of check T (CL1187 section 2 item 2 runs 0.1 m first); the amplitude index of the stream is the registered one; nothing else changed.
r7 = r6 run against n0_ledger_r7.py (landed displacement kept as float64); nothing else changed.
"""
import argparse, gzip, hashlib, importlib.util, json, sys, time
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('n0_ledger_r7', HERE / 'n0_ledger_r7.py')
n0 = importlib.util.module_from_spec(spec); spec.loader.exec_module(n0)

ap = argparse.ArgumentParser()
ap.add_argument('--model', choices=['densetnt', 'ndpnet'], required=True)
ap.add_argument('--inputs', type=Path, required=True)
ap.add_argument('--windows', type=Path, required=True)
ap.add_argument('--scratch', type=Path, required=True)
ap.add_argument('--out', type=Path, required=True)
ap.add_argument('--deltas', default=','.join(f'{d:g}' for d in n0.DELTAS))
args = ap.parse_args()
deltas_T = tuple(float(x) for x in args.deltas.split(','))
assert deltas_T and set(deltas_T) <= set(n0.DELTAS)
assert n0.sha(args.inputs / 'windows.jsonl') == n0.WINDOWS_SHA
args.scratch.mkdir(parents=True, exist_ok=False)
path = n0.Dense(args, args.scratch) if args.model == 'densetnt' else n0.Ndp(args, args.scratch)
rows = [json.loads(x) for x in (args.inputs / 'windows.jsonl').read_text().splitlines()]
index = n0.window_indices(rows)
by_id = {r['window_id']: r for r in rows}
sample = [by_id[w.strip()] for w in args.windows.read_text().splitlines() if w.strip()]
result = dict(model=args.model, windows=[r['window_id'] for r in sample], n0_sha256=n0.sha(HERE / 'n0_ledger_r7.py'),
              checks_sha256=n0.sha(Path(__file__)), deltas_T=deltas_T, counts={}, failures=[], negatives={})


def fail(name, detail):
    result['failures'].append(dict(check=name, detail=str(detail)[:300]))


def h(b):
    return hashlib.sha256(b).digest()


def snapshot(ctx, roster, offsets):
    """The forward input as a SHA-256 digest per named field, built through the entry's own make_input."""
    if args.model == 'densetnt':
        cap = {}
        item = path.make_input(ctx, roster, offsets, capture=cap)
        out = {f'cap.{k}': h(np.asarray(v).tobytes()) for k, v in cap.items()}
        for k, v in item.items():
            if isinstance(v, np.ndarray):
                out[k] = h(f'{v.dtype}{v.shape}'.encode() + v.tobytes())
            elif k == 'polyline_spans':
                out[k] = h(json.dumps([(s.start, s.stop) for s in v]).encode())
            elif k == 'normalizer':
                out[k] = h(repr(sorted(vars(v).items())).encode())
            else:
                out[k] = h(repr(v).encode())
        return out, (cap, item)
    graph = path.make_input(ctx, roster, offsets)
    out = {}
    for store in graph.stores:
        name = getattr(store, '_key', None)
        for k, v in store.items():
            key = f'{name}.{k}'
            if not hasattr(v, 'numpy'):
                out[key] = h(repr(v).encode())
            elif name == 'agent':
                out[key] = h(f'{v.dtype}{tuple(v.shape)}'.encode() + v.numpy().tobytes())
            else:
                # map tensors: the record's own objects (target_graph update); identity here, bytes by map_digest
                out[key] = h(f'shared {v.data_ptr()} {v.dtype}{tuple(v.shape)}{v.stride()}'.encode())
    return out, graph


def map_digest(ctx):
    if args.model == 'densetnt':
        return None
    h = hashlib.sha256()
    for store_name, fields in sorted(ctx['base_record']['map'].items(), key=lambda x: str(x[0])):
        for k in sorted(fields):
            v = fields[k]
            h.update(f'{store_name}.{k}'.encode() + (v.numpy().tobytes() if hasattr(v, 'numpy') else repr(v).encode()))
    return h.hexdigest()


def differing(a, b):
    return sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))


def raw_xy(ctx):
    """Float64 copies of the raw positions, read before any change (independent of the entry's apply)."""
    if args.model == 'densetnt':
        return {t.id: np.asarray([(s.center_x, s.center_y) for s in t.states[:21]], np.float64) for t in ctx['scene'].tracks}
    rec = ctx['base_record']['agent']
    pos = rec['position'].numpy()[:, :21, :2].astype(np.float64)
    return {int(i): pos[k].copy() for k, i in enumerate(rec['id'].tolist())}


def valid_of(ctx):
    if args.model == 'densetnt':
        return {t.id: np.asarray([s.valid for s in t.states[:21]], bool) for t in ctx['scene'].tracks}
    return ctx['valid_raw']


def expected_moved(ctx, rx, valid, roster, offsets, swap=False):
    """Expected forward positions of each roster object under offsets (float32 grid of the model's input)."""
    out = {}
    for actor in roster:
        xy = rx[actor].copy()
        if actor in offsets:
            dx, dy = offsets[actor]
            if swap:
                dx, dy = dy, dx
            m = valid[actor]
            if args.model == 'densetnt':
                xy[m, 0] += dx; xy[m, 1] += dy
            else:
                xy[m, 0] = np.float64(np.float32(xy[m, 0])) + dx; xy[m, 1] = np.float64(np.float32(xy[m, 1])) + dy
        out[actor] = xy.astype(np.float32)
    return out


def check_T_one(ctx, rx, valid, roster, offsets, ref, swap=False, window=None):
    """True when the input built under offsets matches the independent expectation and the reference elsewhere.
    window: N2 offsets applied once to the window through the entry; offsets then names the roster's share of them."""
    if window is None:
        snap, obj = snapshot(ctx, roster, offsets)
    else:
        saved = path.apply(ctx, window)
        try:
            snap, obj = snapshot(ctx, roster, {})
        finally:
            path.restore(ctx, saved)
    exp = expected_moved(ctx, rx, valid, roster, offsets, swap)
    if args.model == 'densetnt':
        cap, item = obj
        world = np.stack([exp[a] for a in roster])
        norm = path.bridge.utils_cython.get_normalized(world.copy(), item['normalizer'])
        ok = np.array_equal(cap['states'][:, :, :2], norm)
        ref_cap = ref[1][0]
        ok &= np.array_equal(cap['states'][:, :, 2:], ref_cap['states'][:, :, 2:])
        ok &= np.array_equal(cap['valid'], ref_cap['valid']) and np.array_equal(cap['types'], ref_cap['types'])
        ref_item = ref[1][1]
        spans = item['polyline_spans']
        for k, actor in enumerate(roster):
            if actor not in offsets:
                ok &= np.array_equal(np.asarray(item['matrix'])[spans[k]], np.asarray(ref_item['matrix'])[spans[k]])
        start = spans[len(roster)].start if len(spans) > len(roster) else len(item['matrix'])
        ok &= np.array_equal(np.asarray(item['matrix'])[start:], np.asarray(ref_item['matrix'])[start:])
        for key in set(snap) | set(ref[0]):
            if key not in ('matrix', 'cap.states'):
                ok &= snap.get(key) == ref[0].get(key)
        return bool(ok)
    graph = obj
    ids = graph['agent'].id.tolist()
    pos = graph['agent'].position.numpy()
    ok = all(np.array_equal(pos[k, :21, :2], exp[a]) for k, a in enumerate(ids))
    ref_snap = ref[0]
    for key in set(snap) | set(ref_snap):
        if key.endswith('.position'):
            continue
        ok &= snap.get(key) == ref_snap.get(key)
    ref_pos = ref[1]['agent'].position.numpy()
    ok &=np.array_equal(pos[:, :, 2:], ref_pos[:, :, 2:]) and np.array_equal(pos[:, 21:], ref_pos[:, 21:])
    return bool(ok)


def u_independent(row, product, amplitude, wi, shift=0):
    """Separate enumeration: vectorised uniforms, own loops; returns [(key, [(actor, dx, dy), ...])]."""
    levels = n0.EPSILONS if product == 'N2' else n0.DELTAS
    amp_stream = amplitude if amplitude else 0.1
    seq = np.random.SeedSequence([20261117, {'N1': 1, 'N2': 2, 'N1b': 3}[product], levels.index(amp_stream) + shift, wi])
    base, outside = row['roster'], row['outside']
    n, L = len(base) - 1, len(outside)
    total = {'N1': n * L, 'N1b': n * n * L, 'N2': n + L}[product]
    u = np.random.Generator(np.random.PCG64(seq)).random(total)
    # element by element, so the comparison tests the stream and the enumeration, not two cos implementations
    dx = [amplitude * np.cos(2 * np.pi * x) for x in u]
    dy = [amplitude * np.sin(2 * np.pi * x) for x in u]
    out = []
    if product == 'N1':
        c = 0
        for o in range(1, n + 1):
            for q in range(L):
                out.append((f'N1:{o}:{q}', [(base[o], dx[c], dy[c])])); c += 1
    elif product == 'N1b':
        for q in range(n * L):
            out.append((f'N1b:{q}', [(base[o], dx[q * n + o - 1], dy[q * n + o - 1]) for o in range(1, n + 1)]))
    else:
        objs = base[1:] + outside
        out.append(('N2', [(a, dx[c], dy[c]) for c, a in enumerate(objs)]))
    return out


def u_production(row, product, amplitude, wi):
    w_off, items = n0.plan(row, product, amplitude, wi)
    if product == 'N2':
        return [('N2', [(a, d[0], d[1]) for a, d in w_off.items()])]
    return [(k, [(a, d[0], d[1]) for a, d in off.items()]) for k, _, _, _, off in items]


def same_u(a, b):
    if len(a) != len(b):
        return False
    for (ka, la), (kb, lb) in zip(a, b):
        if ka != kb or len(la) != len(lb):
            return False
        for (x1, dx1, dy1), (x2, dx2, dy2) in zip(la, lb):
            if x1 != x2 or np.float64(dx1).tobytes() != np.float64(dx2).tobytes() or np.float64(dy1).tobytes() != np.float64(dy2).tobytes():
                return False
    return True


t_start = time.time()
counts = result['counts']
for c in ('P_inputs', 'T_inputs', 'U_draws', 'digest_checks'):
    counts[c] = 0
neg = result['negatives']
for row in sample:
    wi = index[row['scenario_id']]
    raw = gzip.decompress((args.inputs / row['payload']).read_bytes())
    assert hashlib.sha256(raw).hexdigest() == row['payload_sha256']
    ctx = path.window(raw, row)
    start = path.digest(ctx)
    map_start = map_digest(ctx)
    rx, valid = raw_xy(ctx), valid_of(ctx)
    if args.model == 'ndpnet':
        # premise of the graph-row stage: each agent row holds float32(center_x, center_y) of its own track, all 21 frames
        tracks = {t.id: t for t in ctx['scene'].tracks}
        counts['premise_rows'] = counts.get('premise_rows', 0)
        for actor, xy in rx.items():
            src = np.asarray([(s.center_x, s.center_y) for s in tracks[actor].states[:21]], np.float64)
            counts['premise_rows'] += 1
            if not np.array_equal(xy, src.astype(np.float32).astype(np.float64)):
                fail('premise-row', (row['window_id'], actor))
    base = row['roster']
    ref_s0 = snapshot(ctx, base, {})
    # U: every product and registered amplitude (no inputs built)
    for product, levels in (('N1', n0.DELTAS), ('N1b', n0.DELTAS), ('N2', n0.EPSILONS)):
        for amp in levels:
            a, b = u_production(row, product, amp, wi), u_independent(row, product, amp, wi)
            counts['U_draws'] += len(a)
            if not same_u(a, b):
                fail('U', (row['window_id'], product, amp))
            if 'U' not in neg and len(a) and any(len(x[1]) for x in a):
                neg['U'] = 'fails as required' if not same_u(a, u_independent(row, product, amp, wi, shift=1)) else 'DID NOT FAIL'
    # P: zero amplitude, every N1/N1b draw and every N2 action
    for product in ('N1', 'N1b'):
        _, items = n0.plan(row, product, 0.0, wi)
        for key, roster, _, _, off in items:
            snap, _ = snapshot(ctx, roster, off)
            counts['P_inputs'] += 1
            d = differing(snap, ref_s0[0])
            if d:
                fail('P', (row['window_id'], key, d[:3]))
        if items and 'P' not in neg:
            key, roster, _, _, off = items[0]
            moved = {k: (1e-3, 0.0) for k in off}
            snap, _ = snapshot(ctx, roster, moved)
            neg['P'] = 'fails as required' if differing(snap, ref_s0[0]) else 'DID NOT FAIL'
    w_off, items = n0.plan(row, 'N2', 0.0, wi)
    refs = {key: snapshot(ctx, roster, {})[0] for key, roster, _, _, _ in items}
    saved = path.apply(ctx, w_off)
    try:
        for key, roster, _, _, _ in items:
            counts['P_inputs'] += 1
            d = differing(snapshot(ctx, roster, {})[0], refs[key])
            if d:
                fail('P', (row['window_id'], 'N2', key, d[:3]))
    finally:
        path.restore(ctx, saved)
    if items and 'P_N2' not in neg:
        key, roster = items[-1][0], items[-1][1]
        saved = path.apply(ctx, {a: (1e-3, 0.0) for a in w_off})
        try:
            neg['P_N2'] = 'fails as required' if differing(snapshot(ctx, roster, {})[0], refs[key]) else 'DID NOT FAIL'
        finally:
            path.restore(ctx, saved)
    # T: every registered amplitude, every draw / action
    for product, levels in (('N1', deltas_T), ('N1b', deltas_T)):
        for amp in levels:
            _, items = n0.plan(row, product, amp, wi)
            for key, roster, _, _, off in items:
                counts['T_inputs'] += 1
                if not check_T_one(ctx, rx, valid, roster, off, ref_s0):
                    fail('T', (row['window_id'], product, amp, key))
                if path.digest(ctx) != start:
                    fail('T-digest', (row['window_id'], product, amp, key))
                counts['digest_checks'] += 1
            if items and 'T' not in neg:
                key, roster, _, _, off = items[0]
                neg['T'] = 'fails as required' if not check_T_one(ctx, rx, valid, roster, off, ref_s0, swap=True) else 'DID NOT FAIL'
    for amp in n0.EPSILONS:
        w_off, items = n0.plan(row, 'N2', amp, wi)
        for key, roster, _, _, _ in items:
            ref = snapshot(ctx, roster, {})
            off = {a: w_off[a] for a in roster if a in w_off}
            counts['T_inputs'] += 1
            if not check_T_one(ctx, rx, valid, roster, off, ref, window=w_off):
                fail('T', (row['window_id'], 'N2', amp, key))
            if path.digest(ctx) != start:
                fail('T-digest', (row['window_id'], 'N2', amp, key))
            counts['digest_checks'] += 1
        if items and 'T_N2' not in neg:
            key, roster = items[-1][0], items[-1][1]
            off = {a: w_off[a] for a in roster if a in w_off}
            ref = snapshot(ctx, roster, {})
            neg['T_N2'] = 'fails as required' if not check_T_one(ctx, rx, valid, roster, off, ref, swap=True, window=w_off) else 'DID NOT FAIL'
    # negative for the window digest: one in-place change of a valid frame must change it
    if 'digest' not in neg:
        mover = next(a for a in base[1:] if valid[a].any())
        if args.model == 'densetnt':
            saved = path.apply(ctx, {mover: (1e-3, 0.0)})
            changed = path.digest(ctx) != start
            path.restore(ctx, saved)
        else:
            keep = ctx['base_record']['agent']['position'].clone()
            path.translate_rows(ctx['base_record']['agent']['position'], ctx['base_record']['agent']['id'].tolist(), {mover: (1e-3, 0.0)}, valid)
            changed = path.digest(ctx) != start
            ctx['base_record']['agent']['position'].copy_(keep)
        neg['digest'] = 'fails as required' if changed else 'DID NOT FAIL'
    if path.digest(ctx) != start:
        fail('window-digest', row['window_id'])
    if map_digest(ctx) != map_start:
        fail('map-digest', row['window_id'])
    print('WINDOW_DONE', row['window_id'], json.dumps(counts), len(result['failures']), 'failures', round(time.time() - t_start, 1), 's', flush=True)
result['seconds'] = round(time.time() - t_start, 1)
result['result'] = 'PASS' if not result['failures'] and all(v == 'fails as required' for v in neg.values()) and set(neg) == {'P', 'P_N2', 'T', 'T_N2', 'U', 'digest'} else 'FAIL'
args.out.write_text(json.dumps(result, indent=1))
print('N0_CHECKS', result['result'], json.dumps(result['counts']), json.dumps(neg), len(result['failures']), 'failures', result['seconds'], 's', flush=True)
