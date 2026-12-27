"""Made-up inputs, ledgers, tables and labels of the MTR WOMD first read in the real file format. Test only; no study data goes in or out.
The windows are those of ../first_read_fields made40/38/35.window() and certificate(), kind 'raw', two windows with 33 outside candidates; no
value is drawn again. build() writes them, Made.rows() gives the same windows in memory, as a reader of the files must see them.
Guaranteed: trajectories, probabilities and histories are the float32 of the made values, y is the made float64; order paths are the made ones
(raw path 0 of the deletion, which is therefore the most probable one there); tensor digests are those of the inputs that belong to each row; two
builds with the same arguments have the same bytes in every file.
Different from the made windows, because one input set serves three seeds and has to agree with itself:
  - the stage list (history_valid_frames) is that of the first seed for all seeds, and the masks of the other objects have that many last frames;
    their tracks stay zero, as made, except for a number in column 3 that tells the fed inputs apart. Ranks count from one. In window 6 two neighbours and the two candidates change places in the list,
    so that a reader has to go by identity.
  - FEWER: these windows (no candidates) lose neighbours: slots, rows, objects, masks. The last window has no neighbour and no annotation.
  - ONE: one window per outer fold loses its second candidate. With 33 candidates in two windows only, the training windows without the folds of
    both would all have the same number of candidates; that column is then constant but for rounding, and the two fits of the registered
    program part (seen on d.window() itself, records/makeup41/const1_before.txt and tau1.txt).
Not real: names and digests of programs and models, the seven entries of 'frame', map, center object; READBACK holds only what cl1311 bound_arm
reads. The certificate of 06 is written as one run, not as merged parts."""
import hashlib
import json
import os
import sys
from io import BytesIO
from pathlib import Path
from types import SimpleNamespace as NS

for t in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS'):
    os.environ[t] = '1'
Q = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Q / 'code'))
# fit29 is a package without __init__, looked up again at every import: load it whole from Q/code before made30.py puts other folders in front.
from fit29 import cl247_core, independent, main, native
path = list(sys.path)
sys.path.insert(0, 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
import made40 as d
sys.path[:] = path
import numpy as np

SEEDS = d.SEEDS
LARGE = 2                                                # windows with 33 outside candidates
FEWER = {d.n - 3: 5, d.n - 1: 0}                         # window: neighbours that stay
MOVED = 6
ONE = {max(i for i in range(LARGE, d.n - 3) if independent.fold(d.ids[i]) == f and i not in (MOVED, *d.FEW)) for f in range(5)}
EXTRA = ((0, 'z000'), (7, 'a000'), (8, 'z001'), (d.n + 3, 'b000'))    # place in the stage list: a scene that is not in the roster
PLACES = 32
MODEL = ('checkpoint_sha256', 'entry_sha256', 'anchors_sha256', 'mtr_source_sha256', 'nms_source_sha256', 'run_config_sha256')
MAIN_CODE = ('womd_throughput_gpu0.py', 'entry.py', 'editor.py', 'mtr_adapter.py')
ROLE = dict(F=('formal', 128), C=('certificate', 1), O=('formal', 128), O_CERT=('certificate', 1))
FRAME = dict(anchor=20, dt_s=.1, future=30, history=21, origin='center object at the anchor', unit='m', x='heading of the center object')
PRODUCER = 'made-up windows, makeup41.py'
AGENT = ('obj_trajs', 'obj_trajs_mask', 'obj_trajs_pos', 'obj_trajs_last_pos')

H = lambda b: hashlib.sha256(b).hexdigest()
word = lambda *x: H(' '.join(map(str, x)).encode())      # a made-up digest
canon = lambda x: json.dumps(x, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()
wire = lambda x: (json.dumps(x, allow_nan=False, sort_keys=True, separators=(',', ':')) + '\n').encode()
shard = lambda sid: 'w/' + H(sid.encode())[:24] + '.npz'


def need(ok):
    if not ok:
        raise ValueError('made-up set')


def put(p, b):
    with p.open('xb') as f:
        need(f.write(b) == len(b))
    return H(b)


def npz(arrays):
    b = BytesIO()
    np.savez(b, **arrays)
    return b.getvalue()


def agents(objects, places, mark):
    """Zero tracks (as made), a number per object in column 3 (length, read by no feature), masks with the last history_valid_frames frames."""
    x, seen = np.zeros((places, 21, 39), np.float32), np.zeros((places, 21), bool)
    for j, o in enumerate(objects):
        x[j, :, 3] = mark + j
        seen[j, 21 - o['history_valid_frames']:] = o['current_valid']
    return x, seen


def positions(name, x, seen):
    pos = x[:, :, :3].copy()
    return {name + '_obj_trajs': x, name + '_obj_trajs_mask': seen, name + '_obj_trajs_pos': pos, name + '_obj_trajs_last_pos': pos[:, 20].copy()}


class Made:
    """The set in memory. fixed[i]: what the three seeds share; rows(seed): the windows of one seed."""

    def __init__(self, kinds=(), gates='ppp'):
        need(len(gates) == 3 and set(gates) <= {'p', 'r'})
        self.gates = gates
        keep = d.made35.window, d.made35.certificate     # change() replaces them for the whole process
        try:
            self.window, self.certificate, _ = d.change(tuple(kinds))
        finally:
            d.made35.window, d.made35.certificate = keep
        names = list(d.ids)
        for k, sid in EXTRA:
            names.insert(k, sid)
        lexical = {k: j for j, k in enumerate(sorted(names, key=lambda x: x.encode('utf-8')))}
        self.stage = [None if x in d.ids else self.scene(j, x, *self.other(j)) for j, x in enumerate(names)]
        self.fixed = []
        for i, sid in enumerate(d.ids):
            f = self.common(i, names.index(sid))
            f.lexical, self.stage[f.superset_index] = lexical[sid], f.row
            self.fixed.append(f)

    @staticmethod
    def scene(place, sid, context, outside, ego=d.SLOTS[0]):
        items = [dict(x, rank=j) for j, x in enumerate(context + outside, 1)]
        return dict(superset_index=place, scenario_id=sid, sdc_id=ego, N=len(items), context=items[:len(context)], outside=items[len(context):])

    @staticmethod
    def other(j):
        rng = np.random.default_rng([41, j])
        x = [d.obj('e%02d' % k, k, rng) for k in range(4)]
        x[3].update(current_valid=False, current_distance=None)
        return x, []

    def common(self, i, place):
        m, _, _, _, _ = self.window(SEEDS[0], i, LARGE, True)
        k = min(d.occupied(m), FEWER.get(i, 31))
        need(k == 31 or not m.outs)
        slots, outs = list(m.slots[:k + 1]) + [None] * (31 - k), list(m.outs)[:1 if i in ONE else None]
        inside, outside = list(m.stage['context'][:k]), list(m.stage['outside'][:len(outs)])
        keep = [j for j, t in enumerate(m.physical) if t[1] <= k and t[2] < len(outs)]
        need([m.physical[j] for j in keep] == native.menu(slots, outs))
        if i == MOVED:
            inside[3:5], outside[:2] = inside[4:2:-1], outside[1::-1]
        row = self.scene(place, m.sid, inside, outside)
        by = {x['track_id']: x for x in row['context'] + row['outside']}
        stage = dict(row, context=[by[x] for x in slots[1:k + 1]], outside=[by[x] for x in outs], L=len(outs), context_occupancy=k)
        h, seen = agents(stage['context'], PLACES - 1, 1)
        h, seen = np.concatenate([np.zeros((1, 21, 39), np.float32), h]), np.concatenate([np.asarray(m.history['s0_obj_trajs_mask'][:1], bool), seen])
        need(not m.history['s0_obj_trajs'][1:].any())
        h[0] = m.history['s0_obj_trajs'][0]
        arrays = dict(positions('s0', h, seen), **positions('cand', *agents(stage['outside'], len(outs), PLACES)))
        return NS(sid=m.sid, ego=m.ego, superset_index=place, slots=slots, outs=outs, k=k, menu=native.menu(slots, outs), keep=keep, row=row, stage=stage, arrays=arrays,
                  chosen=frozenset(m.selected_ids) & set(by))

    def rows(self, seed):
        """m, F, C, O, O_CERT, y, cv, order paths. m and cv as from the files, cv by the gate's rule."""
        for i, f in enumerate(self.fixed):
            m, raw, y, _, o = self.window(seed, i, LARGE, self.gates[SEEDS.index(seed)] == 'p')
            need(m.sid == f.sid)
            F, C = (ledger(x, f.menu, f.keep) for x in (raw, self.certificate(seed, i, raw)))
            h = dict(s0_obj_trajs=f.arrays['s0_obj_trajs'], s0_obj_trajs_mask=f.arrays['s0_obj_trajs_mask'])
            meta = NS(sid=f.sid, ego=f.ego, superset_index=f.superset_index, lexical=f.lexical, slots=f.slots, outs=f.outs, physical=f.menu, stage=f.stage,
                      objects=f.stage, selected_ids=f.chosen, history=h)
            yield NS(i=i, m=meta, F=F, C=C, O=order(F, f.k, o), O_CERT=order(C, f.k, o), y=y, order=o[:f.k],
                     cv=d.gate_cv(h['s0_obj_trajs'][0, :, :2].astype(float), h['s0_obj_trajs_mask'][0]))


def ledger(raw, menu, keep):
    n = len(menu)
    p, q, k = raw['probs'][keep].astype(np.float32), np.array(raw['traj'][keep], np.float32), np.array(raw['kept_ids'][keep], np.int64)
    top = p.argmax(1).astype(np.int16)
    need(np.array_equal(top, raw['top1'][keep]))
    return dict(traj=q, probs=p, kept_ids=k, kept_traj=q[np.arange(n)[:, None], k], top1=top, a_type=np.array([t[0] for t in menu], np.int8),
                o_slot=np.array([t[1] for t in menu], np.int16), i_index=np.array([t[2] for t in menu], np.int32))


def order(a, k, paths):
    """One row per neighbour: the deletion of that neighbour, its path 0 set to the made order path and made the most probable one."""
    p, q, six, r = a['probs'][1:k + 1].copy(), a['traj'][1:k + 1].copy(), a['kept_ids'][1:k + 1], np.arange(k)
    win = p.argmax(1)
    p[r, 0], p[r, win] = p[r, win], p[r, 0]
    q[:, 0] = paths[:k]
    return dict(traj=q, probs=p, kept_ids=six, kept_traj=q[r[:, None], six], top1=p.argmax(1).astype(np.int16), a_type=np.full(k, 3, np.int8),
                o_slot=np.arange(1, k + 1, dtype=np.int16), i_index=np.full(k, -1, np.int32))


def fed(f, places):
    """Digest of one fed input: rows of s0, then of the candidates, then an empty one."""
    h = hashlib.sha256()
    for name in AGENT:
        a, b = f.arrays['s0_' + name], f.arrays['cand_' + name]
        x = np.concatenate([a, b, np.zeros_like(a[:1])])[places]
        h.update(name.encode() + str(x.dtype).encode() + str(x.shape).encode())
        h.update(x.tobytes())
    return h.hexdigest()


def permuted(f):
    """Per row of F the places its slots are filled from, and per row of O."""
    nil, every = PLACES + len(f.outs), range(PLACES)
    main = [[s for s in every if s != o or not kind] + ([] if not kind else [PLACES + j if kind == 2 else nil]) for kind, o, j, _, _ in f.menu]
    return main, [[s for s in range(f.k + 1) if s != o] + [o] + list(range(f.k + 1, PLACES)) for o in range(1, f.k + 1)]


def groups(n, size):
    return [min(size, n - k) for k in range(0, n, size)]


def program(kind, seed):
    s = str(seed)[-2:]
    names = MAIN_CODE + (('production_s%s.py' % s, 'pair139.py') if kind == 'main' else ('worker.py', 'highest_order.py', 'original.py'))
    return {k: word('program', k, s if k.startswith('production') else '') for k in names}


def build(folder, *, seeds=SEEDS, kinds=(), gates='ppp'):
    folder = Path(folder).resolve()
    folder.mkdir(parents=True)
    made = Made(kinds, gates)
    inputs = folder / 'inputs'
    (inputs / 'w').mkdir(parents=True)
    items, chosen, about = [], [], []
    for i, f in enumerate(made.fixed):
        rng = np.random.default_rng([41, 41, i])
        window = dict(w_center_objects_world=rng.normal(size=10).astype(np.float32), w_map_center=rng.normal(size=3).astype(np.float32),
                      w_track_index_to_predict=np.array(0, np.int64))
        lines = dict(w_map_polylines=np.zeros((768, 20, 29), np.float32), w_map_polylines_mask=np.zeros((768, 20), bool),
                     w_map_polylines_center=np.zeros((768, 3), np.float32))
        meta = dict(window_id=f.sid, target_id=f.ego, slot_ids=f.slots, cand_ids=f.outs, noise_window_index=1000 + i, center_objects_type=1, dataset_name='womd', frame=FRAME)
        pin = put(inputs / shard(f.sid), npz(dict(f.arrays, **lines, w_track_index_to_predict=window['w_track_index_to_predict'],
                                                  w_center_objects_world=window['w_center_objects_world'], w_map_center=window['w_map_center'])))
        items.append(dict(file=shard(f.sid), meta=meta, sha256=pin))
        chosen.append(dict(window_id=f.sid, superset_index=f.superset_index, npz_sha256=pin, n_actions=len(f.menu), n_valid=f.k + 1, L_mtr=len(f.outs),
                           noise_window_index=1000 + i, formal_batches=groups(len(f.menu), 128), n1_tries=1))
        names, sides = f.slots + f.outs + [None], {}
        for arm, places in zip(('main', 'order'), permuted(f)):
            after = [[names[s] for s in x] for x in places]
            sides[arm] = dict(meta, n_actions=len(places), post_ids=after, post_ids_sha256=[H(canon(x)) for x in after], tensor_sha256=[fed(f, x) for x in places],
                              fixed_window_fields_sha256=H(b''.join(x.tobytes() for x in (*lines.values(), *window.values()))), input_sha256=pin)
        sides['order']['order_object_ids'] = f.slots[1:f.k + 1]
        about.append((sides, window))
    counts = [len(items), sum(s['n_actions'] for s in chosen), sum(s['n_valid'] - 1 for s in chosen)]
    whole = [s for s in chosen if s['L_mtr']]
    text = dict(input=('INPUT.json', wire(dict(version='mtr-history-membership-1', producer=PRODUCER, windows=items))),
                selection=('SELECTION.json', wire(dict(rule='made-up: every window', formal_action_target=counts[1], prefix_windows=counts[0], prefix_actions=counts[1],
                                                       prefix_tail_batches=sum(s['n_actions'] % 128 > 0 for s in chosen), prefix_n1_tries=len(chosen),
                                                       prefix_windows_with_candidates=len(whole), skipped_in_prefix=0, windows=chosen))),
                stage=('stage.jsonl', b''.join(map(wire, made.stage))))
    pins = {k: put(inputs / n, b) for k, (n, b) in text.items()}
    for k in ('tables', 'labels'):
        (folder / k).mkdir()
    ledgers, tables, labels = {}, {}, {}
    for seed in seeds:
        roots = {arm: folder / 'ledgers' / str(seed) / arm for arm in ROLE}
        for r in roots.values():
            (r / 'w').mkdir(parents=True)
        model = dict({k: word(k, seed if k in ('checkpoint_sha256', 'run_config_sha256') else '') for k in MODEL}, seed=seed, epoch=40, matmul_precision='highest',
                     run_identity='made-up-mtr-womd-s%d' % seed, checkpoint='/made-up/%d/epoch_40.ckpt' % seed, torch='2.11.0+cu128')
        journal, ys = {arm: [] for arm in ROLE}, []
        for r in made.rows(seed):
            sides, window = about[r.i]
            for arm, (role, size) in ROLE.items():
                side = sides['order' if arm[0] == 'O' else 'main']
                side = dict(side, batches=groups(side['n_actions'], size), seed=seed, packing=role, checkpoint_sha256=model['checkpoint_sha256'])
                b = npz(dict(side_json=np.frombuffer(canon(side), dtype=np.uint8), **getattr(r, arm), **window))
                journal[arm].append(dict(window_id=r.m.sid, file=shard(r.m.sid), sha256=put(roots[arm] / shard(r.m.sid), b), n_actions=side['n_actions']))
            ys.append(r.y)
        entry = ledgers[str(seed)] = dict(checkpoint_sha256=model['checkpoint_sha256'])
        for arm, (role, size) in ROLE.items():
            main = arm[0] != 'O'
            code = program('main' if main else 'order', seed)
            head = dict(version='mtr-query-ledger-1', packing=role, batch_size=size, model=model, frame=FRAME, cache_header_sha256=pins['input'],
                        window_order=[x['window_id'] for x in journal[arm]], code=code, input_producer=PRODUCER, scientific_ledger=False)
            run = dict(model=model, launch_code=code, input_sha256=pins['input'], selection_sha256=pins['selection'], s4b=dict(verdict='pass'), started_utc='2026-12-23T00:00:00Z',
                       training_entry=dict(made_up=True), training_record=dict(made_up=True))
            if main:
                run.update(bound_formal_pins=entry['F']['pins'] if arm == 'C' else None, tf32=[False, False], torch=model['torch'])
            else:
                head.update(ledger='order comparison', action_types={'3': 'occupied context object moved to last occupied slot'})
                run.update(certificate_of=entry['O']['pins'] if arm == 'O_CERT' else None, host='made-up', host_check=word('host check', seed, arm), resumed_with_windows=0)
            back = dict(model=model, packing=role, labels_read=False, windows=[dict(window_id=x['window_id'], actions=x['n_actions'], batches=groups(x['n_actions'], size))
                                                                               for x in journal[arm]])
            files = {'HEADER.json': wire(head), 'RUN_IDENTITY.json': wire(run), 'LEDGER.jsonl': b''.join(map(wire, journal[arm])), 'READBACK.json': wire(back)}
            if (seed, arm) == (SEEDS[1], 'C'):
                del files['READBACK.json']
            got = {k: put(roots[arm] / k, b) for k, b in files.items()}
            entry[arm] = {'root': str(roots[arm]), 'pins': got, 'receipt' if main else 'closed': word('receipt', seed, arm, *sorted(got.values()))}
        place = lambda name, b: dict(path=str(folder / name), sha256=put(folder / name, b))
        tables[str(seed)] = dict(kind='made-up', fit=place('tables/%d.json' % seed, wire(dict(cuts=(np.arange(1, 10) * .5).tolist(), values=np.full((10, 30, 2), .007).tolist()))))
        # One pair of files per seed, as labels41.MadeUp takes them: the made truth differs between the seeds.
        labels[str(seed)] = dict(truth=place('labels/%d.npz' % seed, npz(dict(ids=np.array(d.ids), y=np.stack(ys), valid=np.ones((len(ys), 30), bool)))),
                                 annotations=place('labels/%d_annotations.json' % seed, wire({f.sid: dict(selected=sorted(f.chosen), unresolved=int(i == 3))
                                                                                             for i, f in enumerate(made.fixed) if i < d.n - 1})))
    return dict(inputs=dict({k: dict(path=str(inputs / text[k][0]), sha256=h) for k, h in pins.items()}, npz_root=str(inputs)), ledgers=ledgers, tables=tables,
                labels=dict(kind='made-up', seeds=labels), counts=counts)
