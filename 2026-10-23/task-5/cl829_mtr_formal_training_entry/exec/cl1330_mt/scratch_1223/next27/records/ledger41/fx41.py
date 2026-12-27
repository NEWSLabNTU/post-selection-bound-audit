"""Made-up windows and ledgers in the recorded file format, for the tests of ledger41.py only. No study file is read."""
import copy
import io
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'code'))
from fit29 import native
from store41 import sha, wire

SHAPES = [(0, 0), (5, 0), (31, 2), (31, 33)]             # neighbours, candidates; the small windows first
NAMES = ['scene-m', 'scene-b', 'scene-z', 'scene-a']
CODE = {'entry.py': sha(b'entry'), 'editor.py': sha(b'editor')}
FRAME = dict(zip('abcdefg', [30, 64, 6, 'x', 'y', 'ego', 10]))
KINDS = ('VEHICLE', 'PEDESTRIAN', 'CYCLIST')


def name(w):
    return 'w/' + sha(w.encode())[:24] + '.npz'


def npz(**arrays):
    b = io.BytesIO()
    np.savez(b, **arrays)
    return b.getvalue()


def unpack(b):
    with np.load(io.BytesIO(b)) as z:
        return {k: z[k] for k in z.files}


def text(side):
    return np.frombuffer(json.dumps(side, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode(), np.uint8)


def digest_json(x):
    return sha(json.dumps(x, ensure_ascii=False, separators=(',', ':'), sort_keys=True).encode())


def track(rng, seen, ego=False):
    h = np.zeros((21, 39))
    t = .1 * (np.arange(21) - 20)
    v = rng.normal(size=2) * 5
    p = (np.zeros(2) if ego else rng.normal(size=2) * 30) + t[:, None] * v + rng.normal(size=2) * t[:, None] ** 2
    h[:, :2] = p
    h[:, 6 + rng.integers(3)] = 1
    h[:, 33], h[:, 34] = np.sin(t), np.cos(t)
    h[:, 35:37] = v
    h[~seen] = 0
    return h.astype(np.float32)


def masks(rng, k):
    """Of k tracks: most complete, some with gaps, some not current, some with one frame only."""
    m = np.ones((k, 21), bool)
    for i in range(k):
        r = rng.random()
        if r < .4:
            m[i] = rng.random(21) < .7
            m[i, rng.integers(21)] = True
        elif r < .5:
            m[i] = False
            m[i, rng.integers(21)] = True
    return m


def window(rng, w, n, L, k):
    slots = [w + '-ego'] + ['%s-n%02d' % (w, i) for i in range(n)] + [None] * (31 - n)
    outs = ['%s-c%03d' % (w, i) for i in rng.permutation(L)]
    seen, cand = np.zeros((32, 21), bool), masks(rng, L)
    seen[:n + 1] = masks(rng, n + 1)
    seen[0] = True
    if k == 0:
        seen[0, :20] = False                             # one frame: neither rule gives a velocity
    if k == 1:
        seen[0, 19] = False                              # the two rules differ
    h = np.stack([track(rng, m, i == 0) for i, m in enumerate(seen)])
    c = np.stack([track(rng, m) for m in cand]) if L else np.zeros((0, 21, 39), np.float32)
    arrays = dict(s0_obj_trajs=h, s0_obj_trajs_mask=seen, s0_obj_trajs_pos=h[..., :3], s0_obj_trajs_last_pos=h[:, 20, :3], cand_obj_trajs=c,
                  cand_obj_trajs_mask=cand, cand_obj_trajs_pos=c[..., :3], cand_obj_trajs_last_pos=c[:, 20, :3],
                  w_map_polylines=np.zeros((8, 20, 29), np.float32), w_map_polylines_mask=np.zeros((8, 20), bool),
                  w_map_polylines_center=np.zeros((8, 3), np.float32), w_track_index_to_predict=np.int64(0),
                  w_center_objects_world=np.zeros(10, np.float32), w_map_center=np.zeros(3, np.float32))
    meta = dict(cand_ids=outs, center_objects_type=1, dataset_name='womd', frame=FRAME, noise_window_index=k, slot_ids=slots,
                target_id=slots[0], window_id=w)
    # The stage row in its own order: ranks run over a permutation of the objects.
    objects = [(slots[i + 1], h[i + 1], seen[i + 1]) for i in range(n)] + [(outs[i], c[i], cand[i]) for i in range(L)]
    near = [objects[i] for i in rng.permutation(n + L)]
    rows = [dict(track_id=o, rank=r, history_valid_frames=int(m.sum()), current_valid=bool(m[20]), object_type=KINDS[r % 3],
                 current_distance=float(np.hypot(*map(float, t[20, :2]))) if m[20] else None) for r, (o, t, m) in enumerate(near, 1)]
    stage = dict(scenario_id=w, sdc_id=slots[0], N=n + L, context=rows[:n], outside=rows[n:])
    return meta, arrays, stage


def forecast(rng, menu, kind=None):
    na = len(menu)
    q = rng.normal(size=(na, 64, 30, 2)).astype(np.float32)
    p = rng.random((na, 64))
    p = (p / p.sum(1, keepdims=True)).astype(np.float32)
    k = np.argsort(rng.random((na, 64)), axis=1)[:, :6].astype(np.int64)
    return dict(traj=q, probs=p, kept_ids=k, kept_traj=q[np.arange(na)[:, None], k], top1=p.argmax(1).astype(np.int16),
                a_type=np.array([t[0] for t in menu], np.int8), o_slot=np.array([t[1] for t in menu], np.int16),
                i_index=np.array([t[2] for t in menu], np.int32))


def sides(meta, item, seed, role, ck, menu, order):
    n, slots, outs = len(menu), meta['slot_ids'], meta['cand_ids']
    size = 128 if role == 'formal' else 1
    side = dict(meta, input_sha256=item['sha256'], seed=seed, packing=role, checkpoint_sha256=ck, n_actions=n,
                batches=[min(size, n - i) for i in range(0, n, size)], tensor_sha256=[sha(b'%d' % i) for i in range(n)],
                fixed_window_fields_sha256=sha(meta['window_id'].encode()))
    if order:
        return dict(side, order_object_ids=[s for s in slots[1:] if s is not None])
    posts = []
    for kind, o, i, *_ in menu:
        after = list(slots)
        if kind:
            after.pop(o)
            after.append(outs[i] if kind == 2 else None)
        posts.append(after)
    return dict(side, post_ids=posts, post_ids_sha256=[digest_json(x) for x in posts])


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return dict(path=str(path), sha256=sha(data))


def pins(root, spec, seed, arm):
    names = ['HEADER.json', 'RUN_IDENTITY.json', 'LEDGER.jsonl'] + ['READBACK.json'] * ((seed, arm) != (20261007, 'C'))
    return {n: sha((root / n).read_bytes()) for n in names}


def build(root, shapes=SHAPES, names=NAMES, seeds=(20261006, 20261007), arms=('F', 'C', 'O', 'O_CERT'), keep=None):
    """inputs, ledgers, counts; keep: dict that receives the arrays written, by (seed, arm, window)."""
    rng = np.random.default_rng(41)
    root = Path(root)
    items, chosen, stage, metas = [], [], [], []
    extra = 0
    for k, (w, (n, L)) in enumerate(zip(names, shapes)):
        if k in (0, 2):                                  # scenes that are not in the roster
            stage.append(dict(scenario_id='scene-%s' % 'ky'[extra], sdc_id='e', N=0, context=[], outside=[], superset_index=len(stage)))
            extra += 1
        meta, arrays, row = window(rng, w, n, L, k)
        data = npz(**arrays)
        save(root / 'inputs' / name(w), data)
        items.append(dict(file=name(w), meta=meta, sha256=sha(data)))
        na = 1 + n + n * L
        chosen.append(dict(L_mtr=L, formal_batches=[min(128, na - i) for i in range(0, na, 128)], n1_tries=1, n_actions=na, n_valid=n + 1,
                           noise_window_index=k, npz_sha256=sha(data), superset_index=len(stage), window_id=w))
        stage.append(dict(row, superset_index=len(stage)))
        metas.append(meta)
        if keep is not None:
            keep['history', k] = arrays
    stage.append(dict(scenario_id='scene-c', sdc_id='e', N=0, context=[], outside=[], superset_index=len(stage)))
    inputs = dict(input=save(root / 'inputs/INPUT.json', wire(dict(producer='made up', version='mtr-history-membership-1', windows=items))),
                  selection=save(root / 'inputs/SELECTION.json', wire(dict(rule='all', windows=chosen))),
                  stage=save(root / 'stage.jsonl', b''.join(map(wire, stage))), npz_root=str(root / 'inputs'))
    counts = [len(items), sum(s['n_actions'] for s in chosen), sum(s['n_valid'] - 1 for s in chosen)]
    ledgers = {}
    for seed in seeds:
        ck = sha(b'checkpoint %d' % seed)
        ledgers[str(seed)] = dict(checkpoint_sha256=ck)
        for a, arm in enumerate(('F', 'C', 'O', 'O_CERT')):
            role, order = ('formal', 'certificate')[a % 2], a > 1
            folder = root / str(seed) / arm
            model = dict(seed=seed, epoch=40, checkpoint_sha256=ck, checkpoint='/x', matmul_precision='highest', run_identity='made-%d' % seed)
            rows = []
            for k, (item, meta) in enumerate(zip(items, metas)):
                menu = native.menu(meta['slot_ids'], meta['cand_ids'])
                if order:
                    menu = [(3, i, -1) for i in range(1, sum(s is not None for s in meta['slot_ids']))]
                h = sha(b'not written')
                if arm in arms:
                    out = forecast(np.random.default_rng([seed, a, k]), menu)
                    if not order:
                        out.update(w_center_objects_world=np.zeros(10, np.float32), w_map_center=np.zeros(3, np.float32), w_track_index_to_predict=np.int64(0))
                    data = npz(side_json=text(sides(meta, item, seed, role, ck, menu, order)), **out)
                    h = save(folder / item['file'], data)['sha256']
                    if keep is not None:
                        keep[seed, arm, k] = out
                rows.append(dict(window_id=meta['window_id'], file=item['file'], sha256=h, n_actions=len(menu)))
            head = dict(version='mtr-query-ledger-1', packing=role, batch_size=(128, 1)[a % 2], model=model, frame=FRAME, code=CODE,
                        cache_header_sha256=inputs['input']['sha256'], window_order=[r['window_id'] for r in rows], input_producer='made up')
            run = dict(model=model, launch_code=CODE, input_sha256=inputs['input']['sha256'], selection_sha256=inputs['selection']['sha256'],
                       s4b=dict(verdict='pass'))
            save(folder / 'HEADER.json', wire(head))
            save(folder / 'RUN_IDENTITY.json', wire(run))
            save(folder / 'LEDGER.jsonl', b''.join(map(wire, rows)))
            save(folder / 'READBACK.json', wire(dict(labels_read=False)))
            ledgers[str(seed)][arm] = dict(root=str(folder), pins=pins(folder, None, seed, arm), **{'closed' if order else 'receipt': sha(arm.encode())})
    return dict(inputs=inputs, ledgers=ledgers, counts=counts)


def varied_ledger(d, folder, seed, arm, head=None, run=None, rows=None, shards=None, small=2):
    """A copy of one ledger with changed texts and shards, every digest made to agree again. Only the first windows are copied."""
    d = copy.deepcopy(d)
    spec = d['ledgers'][str(seed)][arm]
    old, new = Path(spec['root']), Path(folder)
    z = [json.loads((old / 'HEADER.json').read_bytes()), json.loads((old / 'RUN_IDENTITY.json').read_bytes()),
         [json.loads(x) for x in (old / 'LEDGER.jsonl').read_bytes().splitlines()]]
    for i in range(small):
        b = (old / z[2][i]['file']).read_bytes()
        if shards and i in shards:
            b = shards[i](b)
            z[2][i]['sha256'] = sha(b)
        save(new / z[2][i]['file'], b)
    for k, f in enumerate((head, run, rows)):
        if f:
            z[k] = f(z[k]) or z[k]
    save(new / 'HEADER.json', wire(z[0]))
    save(new / 'RUN_IDENTITY.json', wire(z[1]))
    save(new / 'LEDGER.jsonl', b''.join(map(wire, z[2])))
    save(new / 'READBACK.json', (old / 'READBACK.json').read_bytes())
    d['ledgers'][str(seed)][arm] = dict(spec, root=str(new), pins=pins(new, None, seed, arm))
    return d


def varied_inputs(d, folder, items=None, chosen=None, stage=None, npzs=None):
    """The same for the three lists and the history files."""
    d = copy.deepcopy(d)
    old, new = Path(d['inputs']['npz_root']), Path(folder)
    a = json.loads((old / 'INPUT.json').read_bytes())
    b = json.loads((old / 'SELECTION.json').read_bytes())
    c = [json.loads(x) for x in Path(d['inputs']['stage']['path']).read_bytes().splitlines()]
    for i, x in enumerate(a['windows']):
        data = (old / x['file']).read_bytes()
        if npzs and i in npzs:
            data = npzs[i](data)
            x['sha256'] = b['windows'][i]['npz_sha256'] = sha(data)
        save(new / x['file'], data)
    for z, f in ((a['windows'], items), (b['windows'], chosen), (c, stage)):
        if f:
            f(z)
    d['inputs'] = dict(input=save(new / 'INPUT.json', wire(a)), selection=save(new / 'SELECTION.json', wire(b)),
                       stage=save(new / 'stage.jsonl', b''.join(map(wire, c))), npz_root=str(new))
    return d
