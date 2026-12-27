"""labels41.Converted against the two native routes, on made-up scenes only.
Route A, the input of MTR: cl722 history_only() and unique_prediction(), then the native class, as supp06_womd_eval_history_241.py runs them.
Route B, the truth of Wayformer: the native class on the whole scene, as native_provider.py:47-54 runs it.
The scenes are written once as converted pickles. Route A gives the npz, INPUT, SELECTION and the stage list; ledger41.Source reads those as it will
read the real ones; seed41.Truth asks the source. Then one thing at a time is made wrong.
Native code is executed unchanged from the bytes with the digests below. torch and scipy are only named there on this path (Dataset is a
base class; interp1d belongs to maps, and these scenes have none); on 241 the real modules can take their place.
native/ holds copies of these files, named *_py.txt so that nothing imports them.
Usage: labels_try42.py <new folder>"""
import ast
import copy
import contextlib
import hashlib
import io
import json
import math
import pickle
import struct
import sys
import time
import types
from collections import defaultdict
from pathlib import Path
from types import SimpleNamespace as NS

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / 'code'), str(HERE.parent / 'watch')]
import numpy as np

import labels41 as L
import ledger41
import look41
import seed41
from fit29 import native as menus
from store41 import Refused, sha, wire

BOUND = HERE / 'native'
PINS = {BOUND / 'base_dataset_py.txt': 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3',
        BOUND / 'common_utils_py.txt': 'f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a',
        BOUND / 'types_py.txt': 'ba69838632f0068e486619a5f692c7cf04c2ae57b5d4d17261163fed2a36d850',
        BOUND / 'supp06_womd_eval_history_241_py.txt': '24ff71a599389fcc0452d0fc3687867c17f2c5ab973620ccc7cba0c624073486'}
LAUNCH = BOUND / 'womd_launch_sh.txt'            # carries mtr_read_config.json, digest below
CONFIG = 'c8e7364b1697ada463f8ee00d7bd51bff5cf018209d8f77e44aa5635edb8f97b'
SEED = 20261006
AGENT = ('obj_trajs', 'obj_trajs_mask', 'obj_trajs_pos', 'obj_trajs_last_pos')
KIND = {1: 'VEHICLE', 2: 'PEDESTRIAN', 3: 'CYCLIST'}


class Config(dict):
    __getattr__ = dict.__getitem__


def source(path):
    b = path.read_bytes()
    assert hashlib.sha256(b).hexdigest() == PINS[path], path.name
    return b.decode('utf-8')


def picked(path, names, env):
    """These definitions of the file, unchanged, in env."""
    body = [n for n in ast.parse(source(path)).body if isinstance(n, (ast.FunctionDef, ast.ClassDef)) and n.name in names]
    assert len(body) == len(names)
    exec(compile(ast.Module(body=body, type_ignores=[]), str(path), 'exec'), env)
    return env


def native():
    util = picked(BOUND / 'common_utils_py.txt', ('get_polyline_dir', 'interpolate_polyline', 'generate_mask', 'rotate_points_along_z', 'find_true_segments'), dict(np=np, math=math))
    tables = {}
    for n in ast.parse(source(BOUND / 'types_py.txt')).body:
        if isinstance(n, ast.Assign) and n.targets[0].id in ('object_type', 'polyline_type'):
            tables[n.targets[0].id] = {(k.attr if isinstance(k, ast.Attribute) else ast.literal_eval(k)): ast.literal_eval(v) for k, v in zip(n.value.keys, n.value.values)}
    env = dict(util, np=np, Dataset=object, lru_cache=lambda *a, **k: (lambda f: f), common_utils=NS(**util), object_type=defaultdict(int, tables['object_type']),
               polyline_type=defaultdict(int, tables['polyline_type']), MetaDriveType=NS(VEHICLE='VEHICLE'))
    cls = picked(BOUND / 'base_dataset_py.txt', ('BaseDataset',), env)['BaseDataset']
    text = LAUNCH.read_bytes().decode('utf-8').replace('\r\n', '\n').split("<<'SUPP06_MTR_READ_CONFIG_JSON'\n")[1].split('SUPP06_MTR_READ_CONFIG_JSON\n')[0]
    assert sha(text.encode()) == CONFIG
    route = picked(BOUND / 'supp06_womd_eval_history_241_py.txt', ('history_only', 'unique_prediction'), {})
    ds = object.__new__(cls)
    ds.config, ds.starting_frame, ds.is_validation = Config(json.loads(text), only_train_on_ego=True), 0, True
    return ds, route


def named(ds, scene, sample, places):
    """The names of the rows of a sample, from the locals of get_agent_data(), as run_raw_window.process_once() takes them."""
    got = {}

    def trace(frame, event, arg):
        if frame.f_code.co_name == 'get_agent_data' and event == 'return':
            got.update({k: np.array(frame.f_locals[k]) for k in ('valid_past_mask', 'topk_idxs')})
        return trace
    old = ds.config['max_num_agents']
    ds.config['max_num_agents'] = places
    try:
        x = ds.preprocess(copy.deepcopy(scene))
        sys.settrace(trace)
        again, = ds.process(x)
    finally:
        sys.settrace(None)
        ds.config['max_num_agents'] = old
    ids = np.asarray(x['track_infos']['object_id'])[got['valid_past_mask']][got['topk_idxs'][0].reshape(-1)].tolist()
    assert sample is None or all(np.array_equal(again[f], sample[f]) for f in AGENT)
    return ids, again


def scene(i, objects, moves, dtype, pace=(3, 15)):
    """A converted scene: world coordinates, metres, seconds, ids as text, the ego not first. T = 91."""
    rng = np.random.default_rng([41, 3, i])
    t, tracks = np.arange(91) * .1, {}
    ego = str(1000 + 7 * i)
    ids = [str(int(k)) for k in rng.choice(np.arange(1, 900), objects, replace=False)]
    ids.insert(min(2, objects), ego)
    home = rng.uniform(-8000, 8000, 2)
    for j, k in enumerate(ids):
        h0, v, w = rng.uniform(-math.pi, math.pi), rng.uniform(*(pace if k == ego else (3, 15))) if moves or k != ego else 0., rng.uniform(-.2, .2)
        h = h0 + w * t * (v > 0)
        speed = np.stack([v * np.cos(h), v * np.sin(h)], -1)
        xy = home + (0 if k == ego else rng.normal(0, 25, 2)) + np.cumsum(speed, 0) * .1
        valid = np.ones(91, bool)
        if k != ego and j % 3 == 0:
            valid[:int(rng.integers(1, 21))] = False
        state = dict(position=np.concatenate([xy, np.full((91, 1), 3. + j)], -1), length=np.full(91, 4.6), width=np.full(91, 1.9), height=np.full(91, 1.6), heading=h, velocity=speed)
        state = {a: np.where(valid.reshape((-1,) + (1,) * (b.ndim - 1)), b, 0).astype(dtype) for a, b in state.items()}
        tracks[k] = dict(type=KIND[1 if k == ego else 1 + j % 3], state=dict(state, valid=valid), metadata=dict(track_length=91, object_id=k))
    return dict(id='made%04d' % i, version='made-up', length=91, tracks=tracks, map_features={}, dynamic_map_states={},
                metadata=dict(scenario_id='made%04d' % i, sdc_id=ego, dataset='waymo', ts=t.astype(np.float32), track_length=91))


def put(path, b):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('xb') as f:
        f.write(b)
    return dict(path=str(path), sha256=sha(b))


def inputs(folder, ds, route, scenes):
    """What the builder and build_womd_inputs_r2.py leave, from route A; the stage rows from the same masks."""
    items, chosen, stage = [], [], []
    for i, s in enumerate(scenes):
        sid, ego = s['id'], s['metadata']['sdc_id']
        fed = pickle.loads(pickle.dumps(s))
        route['history_only'](fed)
        every, full = named(ds, fed, None, len(s['tracks']))
        ids, _ = named(ds, fed, None, 32)
        sample = route['unique_prediction'](ds, fed, sid, ego)
        assert ids == every[:32] and all(np.array_equal(sample[f][:len(ids)], full[f][:len(ids)]) for f in AGENT)
        slots, outs = ids + [None] * (32 - len(ids)), sorted(every[32:], key=str.encode)
        at = {k: j for j, k in enumerate(every)}
        cand = {f: full[f][[at[k] for k in outs]] if outs else np.zeros((0,) + full[f].shape[1:], full[f].dtype) for f in AGENT}
        b = {'s0_' + f: sample[f] for f in AGENT} | {'cand_' + f: cand[f] for f in AGENT} | {'w_center_objects_world': sample['center_objects_world'], 'w_map_center': sample['map_center']}
        blob = io.BytesIO()
        np.savez(blob, **b)
        name = ledger41.shard(sid)
        pin = put(folder / name, blob.getvalue())['sha256']
        n = len(menus.menu(tuple(slots), tuple(outs)))
        about = [dict(track_id=k, rank=j, object_type=s['tracks'][k]['type'], history_valid_frames=int(full['obj_trajs_mask'][at[k]].sum()), current_valid=bool(full['obj_trajs_mask'][at[k], 20]),
                      current_distance=float(np.linalg.norm(full['obj_trajs'][at[k], 20, :2]))) for j, k in enumerate((*ids[1:], *outs), 1)]
        stage.append(dict(superset_index=i, scenario_id=sid, sdc_id=ego, N=len(about), context=about[:len(ids) - 1], outside=about[len(ids) - 1:]))
        items.append(dict(file=name, sha256=pin, meta=dict(window_id=sid, target_id=ego, slot_ids=slots, cand_ids=outs)))
        chosen.append(dict(window_id=sid, superset_index=i, npz_sha256=pin, n_actions=n, n_valid=len(ids), L_mtr=len(outs)))
    counts = [len(items), sum(x['n_actions'] for x in chosen), sum(x['n_valid'] - 1 for x in chosen)]
    return dict(input=put(folder / 'INPUT.json', wire(dict(windows=items))), selection=put(folder / 'SELECTION.json', wire(dict(windows=chosen))),
                stage=put(folder / 'stage.jsonl', b''.join(map(wire, stage))), npz_root=str(folder)), counts


def kept(s):
    """The bytes of a scene whose converter kept its dictionary class; the class is gone when they are read."""
    name = 'metadrive.scenario.scenario_description'
    module = types.ModuleType(name)
    module.ScenarioDescription = type('ScenarioDescription', (dict,), dict(__module__=name))
    sys.modules.update({name: module, 'metadrive': types.ModuleType('metadrive'), 'metadrive.scenario': types.ModuleType('metadrive.scenario')})
    try:
        return pickle.dumps(module.ScenarioDescription(s), protocol=pickle.HIGHEST_PROTOCOL)
    finally:
        for k in (name, 'metadrive', 'metadrive.scenario'):
            del sys.modules[k]


PROTO = b'''"""Made-up stand-in for the generated module: the message is JSON here. 241 has the generated one and google.protobuf."""
import json
from types import SimpleNamespace


class CausalLabels:
    scenario_id, labeler_results = '', ()

    def ParseFromString(self, data):
        d = json.loads(data)
        self.scenario_id, self.labeler_results = d['id'], [SimpleNamespace(causal_agent_ids=x) for x in d['labelers']]
'''


def framed(messages):
    return b''.join(struct.pack('<Q', len(m)) + bytes(4) + m + bytes(4) for m in messages)


def labels(folder, scenes, asked=None, spare=()):
    """The converted files, the bindings in the form of the issued RELEASE.json, the annotations. asked: other scenes under the same names."""
    root, loc, count, said, expected = folder / 'converted', {}, {}, [], {}
    for i, s in enumerate(scenes):
        sid, ego = s['id'], s['metadata']['sdc_id']
        x = put(root / ('%05d' % (i % 2)) / ('sd_%s.pkl' % sid), (kept if i == 2 else lambda x: pickle.dumps(x, protocol=pickle.HIGHEST_PROTOCOL))(s if asked is None else asked[i]))
        loc[sid] = dict(x, scenario_id=sid, sdc_id=ego)
        count[sid] = {k: 1 for k in s['tracks']}
        others = [k for k in s['tracks'] if k != ego]
        if i != 1 and others:                            # windows 1 and 6 have no annotation, window 2 an empty one
            said.append(json.dumps(dict(id=sid, labelers=[] if i == 2 else [others[:2], [' 0%s ' % others[0], 'x-1', '999999']])).encode())
            expected[sid] = dict(selected=set() if i == 2 else set(others[:2]), unresolved=0 if i == 2 else 2)
    said.append(json.dumps(dict(id='elsewhere', labelers=[['1']])).encode())
    tf, proto = put(folder / 'made_causal_labels.tfrecord', framed(said)), put(folder / 'proto' / 'causal_labels_pb2.py', PROTO)
    b = put(folder / 'RELEASE.json', wire(dict(locators=loc, annotations=dict(tf, proto_dir=str(folder / 'proto'), track_id_counts=count))))
    return dict(kind='womd-converted', converted_root=str(root), bindings=b, annotations=tf, proto=proto), expected


def reader(inputs, counts):
    src = ledger41.Source(ledger41.Files(), inputs, {}, counts, 'latest_consecutive_pair')
    src.roster()
    src.histories()
    return src


def truth(folder, src, entry):
    """seed41.Truth on this source, with nothing but its own needs around it."""
    (folder / 'admin').mkdir(parents=True)
    doc = dict(labels=entry, expires_ns=time.time_ns() + 10 ** 15, run='made', kind='made', ledgers={str(SEED): dict(F=0, C=0, O=0, O_CERT=0)}, access_log=dict(path='made'),
               science=dict(annotation_absent='no_label_rows'))
    r = NS(rel=NS(mode='made-up', free=False, doc=doc, sha='0' * 64), doc=doc, path=lambda kind, seed: folder / 'admin' / ('%s_%d.jsonl' % (kind, seed)))
    return seed41.Truth(r, src, SEED)


CASES = []


def case(name, want):
    def add(f):
        CASES.append((name, want, f))
        return f
    return add


def turned(s, degrees):
    st = s['tracks'][s['metadata']['sdc_id']]['state']
    st['heading'] = st['heading'] + np.asarray(math.radians(degrees), st['heading'].dtype)


def rolled(s, by):
    for t in s['tracks'].values():
        t['state'] = {k: np.roll(v, by, axis=0) for k, v in t['state'].items()}


def one(i, change):
    """The label source finds window i changed; the model was fed the scene as it was."""
    def make(scenes):
        out = [pickle.loads(pickle.dumps(s)) for s in scenes]
        change(out[i], out)
        return out
    return make


case('ego heading of the file turned by 1 degree, moving', 'label_frame')(one(0, lambda s, a: turned(s, 1)))
case('ego heading of the file turned by 1 degree, standing', 'label_frame')(one(3, lambda s, a: turned(s, 1)))
case('ego heading of the file turned by 1 degree, standing and alone', 'label_frame')(one(6, lambda s, a: turned(s, 1)))
case('states one frame late', 'label_frame')(one(0, lambda s, a: rolled(s, 1)))
case('states one frame early', 'label_frame')(one(0, lambda s, a: rolled(s, -1)))
case('times one frame late', 'label_time')(one(0, lambda s, a: s['metadata'].update(ts=s['metadata']['ts'] + np.float32(.1))))
case('a scene of 80 frames', 'label_time')(one(0, lambda s, a: [t.update(state={k: v[:80] for k, v in t['state'].items()}) for t in s['tracks'].values()]))
case('one future frame of the ego invalid', 'label_window')(one(4, lambda s, a: s['tracks'][s['metadata']['sdc_id']]['state']['valid'].__setitem__(35, False)))


@case('two scenes exchanged under their own names', 'label_scene')
def swapped(scenes):
    return [scenes[1], scenes[0], *scenes[2:]]


@case('another scene under this name and this ego', 'label_frame')
def disguised(scenes):
    out = [pickle.loads(pickle.dumps(s)) for s in scenes]
    a, b = out[0], out[1]
    a['tracks'] = {**{k: v for k, v in a['tracks'].items() if k != a['metadata']['sdc_id']}, a['metadata']['sdc_id']: b['tracks'][b['metadata']['sdc_id']]}
    return out


@case('two neighbours exchanged under their names', 'label_frame')
def neighbours(scenes):
    out = [pickle.loads(pickle.dumps(s)) for s in scenes]
    s = out[0]
    k, m = [x for x in s['tracks'] if x != s['metadata']['sdc_id']][:2]
    s['tracks'][k], s['tracks'][m] = s['tracks'][m], s['tracks'][k]
    return out


def outcome(f):
    try:
        return f()
    except Refused as e:
        return str(e)


def main(folder):
    folder.mkdir(parents=True)
    ds, route = native()
    bad = 0

    def say(ok, name, got):
        nonlocal bad
        bad += not ok
        print('%-6s %-62s %s' % ('ok' if ok else 'WRONG', name, got), flush=True)
    scenes = [scene(i, n, i not in (3, 6), d) for i, (n, d) in enumerate([(12, np.float32), (12, np.float32), (5, np.float64), (9, np.float32), (409, np.float32), (45, np.float64), (0, np.float32)])]
    with contextlib.redirect_stdout(io.StringIO()):      # 'empty HDMap', once per scene
        inp, counts = inputs(folder / 'inputs', ds, route, scenes)
    src = reader(inp, counts)
    entry, expected = labels(folder / 'right', scenes)

    # the right one, through seed41.Truth
    t = truth(folder / 'run_right', src, entry)
    y = t.take()
    say(t.source.fit == dict(windows=len(scenes), to_the_bit=len(scenes), largest=0., past_off_the_grid=0, future_off_the_grid=0, read_again=0), 'histories of the source and of the MTR input', t.source.fit)
    far, half, whole, same = 0., 0, 0, 0
    for i, s in enumerate(scenes):
        with contextlib.redirect_stdout(io.StringIO()):
            o, = ds.process(ds.preprocess(pickle.loads(pickle.dumps(s))))
        gt, mask = np.asarray(o['center_gt_trajs']), np.asarray(o['center_gt_trajs_mask'])
        same += np.array_equal(np.array(gt[:30, :2], np.float64), y[i]) and bool(mask[:30].all())
        whole += all(np.array_equal(o[f], src.history[i][f == 'obj_trajs_mask']) for f in ('obj_trajs', 'obj_trajs_mask')) and np.array_equal(o['center_objects_world'], src.center[i])
        st = s['tracks'][s['metadata']['sdc_id']]['state']                   # written apart: complex numbers, no matrix
        p = st['position'].astype(float) @ np.array([1, 1j, 0])
        z = (p[21:51] - p[20]) * np.exp(-1j * float(st['heading'][20]))
        far = max(far, float(np.abs(z - (y[i][:, 0] + 1j * y[i][:, 1])).max()))
        half += len(s['tracks']) > 32
    say(same == len(scenes), 'truth of the source and of the Wayformer route, to the bit', '%d of %d' % (same, len(scenes)))
    say(whole == len(scenes), 'history of the whole scene and of the zeroed one, to the bit', '%d of %d, %d with more than 32 objects' % (whole, len(scenes), half))
    say(far < 1e-3, 'truth against a formula written apart, largest distance in m', '%.2e' % far)
    say([None if a is None else set(a) for a in t.selected] == [expected[s['id']]['selected'] if s['id'] in expected else None for s in scenes], 'annotated ids', 'absent: %d' % t.unannotated)
    say(t.source.fit['windows'] == len(scenes) and outcome(lambda: list(t.source.scan(t.source.asked))) == 'label_source_consumed', 'a second scan', 'label_source_consumed')

    big = max(range(len(scenes)), key=lambda i: len(scenes[i]['tracks']))
    at = time.perf_counter()
    t.source.window(t.source.asked[big])
    say(True, 'one window of %d tracks, %d bytes' % (len(scenes[big]['tracks']), Path(t.source.scenes[scenes[big]['id']]['path']).stat().st_size), '%.0f ms' % (1e3 * (time.perf_counter() - at)))

    # a wrong file under a right digest
    for k, (name, want, make) in enumerate(CASES):
        entry_k, _ = labels(folder / ('wrong_%02d' % k), scenes, make(scenes))
        t = truth(folder / ('run_wrong_%02d' % k), src, entry_k)
        got = outcome(t.take)
        say(got == want and t.opened, name, got)

    # what the Wayformer route gives out is given out here too, and counted
    def steps(at, by):
        return one(0, lambda s, a: s['metadata'].update(ts=np.where(np.arange(91) > at, s['metadata']['ts'] + np.float32(by), s['metadata']['ts'])))
    for name, make in (('one step of 0.2 s right behind the anchor', steps(20, .1)), ('one step of 0.16 s at frame 45', steps(44, .06)), ('a time that is no number at frame 40', steps(39, np.nan))):
        k = name.replace(' ', '_')
        t = truth(folder / ('run_' + k), src, labels(folder / k, scenes, make(scenes))[0])
        got = outcome(t.take)
        say(not isinstance(got, str) and all(np.array_equal(a, b) for a, b in zip(got, y)) and t.source.fit['future_off_the_grid'] == 1, 'given out and counted: ' + name, t.source.fit)
    # a scene with a hole in its past: the model was fed that time, the file has it, the Wayformer route scores it
    holed = one(5, lambda s, a: s['metadata'].update(ts=np.where(np.arange(91) > 8, s['metadata']['ts'] + np.float32(.1), s['metadata']['ts']).astype(np.float32)))(scenes)
    with contextlib.redirect_stdout(io.StringIO()):
        inp_h, counts_h = inputs(folder / 'inputs_hole', ds, route, holed)
        o, = ds.process(ds.preprocess(pickle.loads(pickle.dumps(holed[5]))))
    src_h = reader(inp_h, counts_h)
    t = truth(folder / 'run_hole', src_h, labels(folder / 'hole', holed)[0])
    got = outcome(t.take)
    say(not isinstance(got, str) and np.array_equal(np.array(o['center_gt_trajs'][:30, :2], np.float64), got[5]) and (t.source.fit['past_off_the_grid'], t.source.fit['future_off_the_grid'], t.source.fit['to_the_bit']) == (1, 0, 7),
        'a hole of one step in the past, in the input and in the file: given out as by the Wayformer route, counted', got if isinstance(got, str) else t.source.fit)
    t = truth(folder / 'run_hole_not_fed', src, labels(folder / 'hole_not_fed', scenes, holed)[0])
    got = outcome(t.take)
    say(got == 'label_time', 'the same hole in the file alone', got)
    entry_k, _ = labels(folder / 'two_wrong', scenes, one(0, lambda s, a: (turned(s, 1), turned(a[3], 1), a[4]['metadata'].update(sdc_id='5')))(scenes))
    t = truth(folder / 'run_two_wrong', src, entry_k)
    got = outcome(t.take)
    say(got == 'label_frame' and t.scanned is None and sorted((w.split(',')[0], n) for w, n in t.source.wrong.items()) == [('label_frame', 2), ('label_scene', 1)] and 'line 0' not in str(t.source.wrong),
        'three windows refused: none given out, counted by word and line', t.source.wrong)

    def three(s, a):
        turned(s, 1)
        for i in (1, 4):
            a[i]['tracks'][a[i]['metadata']['sdc_id']]['state']['valid'][35] = False
    t = truth(folder / 'run_two_invalid', src, labels(folder / 'two_invalid', scenes, one(5, three)(scenes))[0])
    got = outcome(t.take)
    say(got == 'label_window' and t.scanned is None and sorted((w.split(',')[0], n) for w, n in t.source.wrong.items()) == [('label_frame', 1), ('label_window', 2)] and t.source.fit['windows'] == len(scenes) - 1,
        'two windows with a future frame that is not valid, a third turned: all three counted', (t.source.wrong, t.source.fit['windows']))

    # a fault of the disk on one file: n times, then gone
    told = []

    def disk(n, word='file_unreadable', kind=Refused, pauses=None, end='.pkl'):
        t = truth(folder / ('run_disk_%s_%s_%s%s' % (n, word, pauses, '' if end == '.pkl' else '_notes')), src, entry)
        L.Converted.PAUSE_S, left, get = 0., [n], src.files.get

        def broken(path, pin):
            if left[0] and (path == end or end == '.pkl' and path.endswith(end) and scenes[2]['id'] in path):
                left[0] -= 1
                raise kind(word)
            return get(path, pin)
        src.files.get = broken
        try:
            if pauses is not None:
                init = L.Converted.__init__
                L.Converted.__init__ = lambda self, *a: (init(self, *a), setattr(self, 'pauses', pauses))[0]
            got = outcome(t.take)
        finally:
            del src.files.get
            L.Converted.PAUSE_S = 3.
            if pauses is not None:
                L.Converted.__init__ = init
        x = [json.loads(b) for b in t.r.path('ACCESS', SEED).read_bytes().splitlines()][1:]
        n = t.source.fit['read_again']
        told.append([(b['state'], b['read_again']) for b in x] == [('a label file is asked for again', k + 1) for k in range(n)] + [('label files read' if not isinstance(got, str) else 'label files not read to the end', n)])
        return got if isinstance(got, str) else all(np.array_equal(a, b) for a, b in zip(got, y)), t.source.fit['read_again'], left[0]
    for name, got, want in (('unreadable twice', disk(2), (True, 2, 0)), ('no memory once', disk(1, 'made-up', MemoryError), (True, 1, 0)), ('unreadable ten times', disk(10), ('file_unreadable', 9, 0)),
                            ('another digest once', disk(1, 'file_digest'), ('file_digest', 0, 0)), ('unreadable, no pause left', disk(5, pauses=3), ('file_unreadable', 3, 1))):
        say(got == want, 'a scene file: ' + name, got)
    got = disk(2, end=entry['annotations']['path'])
    say(got == (True, 2, 0), 'the annotation file, behind all scenes: unreadable twice', got)
    say(told == [True] * 6, 'each asking again is one line behind the access record, then one for the end, also of a refused source', told)

    # what the file system saw is what is noted: also of the annotation file, asked for once more by a stage ordered again
    def orders(name, takes, bad=0, word='file_unreadable', parse=0, torn=False, dies=0):
        t = truth(folder / ('run_orders_' + name), src, entry)
        L.Converted.PAUSE_S, left, get, seen, framed = 0., [bad, parse], src.files.get, [], L.framed
        note, path = entry['annotations']['path'], t.r.path('ACCESS', SEED)

        class Gone(BaseException):
            pass

        def broken(p, pin):
            if p == note or p.endswith('.pkl'):
                seen.append(p)
                if dies and seen.count(note) == dies:
                    raise Gone
                if p == note and left[0]:
                    left[0] -= 1
                    if torn and left[0] == 1:
                        with open(path, 'ab') as f:
                            f.write(b'{"at":"cut off')
                    raise Refused(word)
            return get(p, pin)

        def lacking(data):
            if left[1]:
                left[1] -= 1
                raise MemoryError('made-up')
            return framed(data)
        src.files.get, L.framed, out = broken, lacking, []
        try:
            for _ in range(takes):
                try:
                    out.append(outcome(t.take))
                except MemoryError:
                    out.append('MemoryError')
                except Gone:
                    out.append('gone')
        finally:
            del src.files.get
            L.Converted.PAUSE_S, L.framed = 3., framed
        rows = look41.rows(path)
        return [x if isinstance(x, str) else all(np.array_equal(a, b) for a, b in zip(x, y)) for x in out], len(seen) - len(set(seen)), rows[-1].get('state', 'no line'), rows[-1].get('read_again', 'no number'), len(rows) - 1
    ends = 'label files read'
    for name, kw, want in (('unreadable ten times, then ordered again', dict(takes=2, bad=10), (['file_unreadable', True], 10, ends, 10, 12)),
                           ('unreadable twenty times, ordered again twice', dict(takes=3, bad=20), (['file_unreadable'] * 2 + [True], 20, ends, 20, 23)),
                           ('another digest once, then ordered again', dict(takes=2, bad=1, word='file_digest'), (['file_digest', True], 1, ends, 1, 3)),
                           ('no memory while it is parsed, then ordered again', dict(takes=2, parse=1), (['MemoryError', True], 1, ends, 1, 3)),
                           ('a note cut off by a full disk', dict(takes=1, bad=2, torn=True), ([True], 2, ends, 2, 3)),
                           ('the process goes at the third asking', dict(takes=1, bad=2, dies=3), (['gone'], 2, 'label files not read to the end', 2, 3))):
        got = orders(name.replace(' ', '_').replace(',', ''), **kw)
        say(got == want, 'the annotation file, asked for and noted: ' + name, got)

    # no memory behind the reading of the bytes: while a scene is unpickled, while its tracks are stacked, while the thirty steps are turned
    def memory(place, n):
        t = truth(folder / ('run_memory_%s_%d' % (place, n)), src, entry)
        L.Converted.PAUSE_S, left = 0., [n]
        home, name = dict(load=(L.Scene, 'find_class'), states=(L, 'states'), turn=(L, 'centred'))[place]
        right = getattr(home, name)

        def broken(*x):
            if left[0] and (place != 'turn' or x[0].shape[1] != 21):
                left[0] -= 1
                raise MemoryError('made-up')
            return right(*x)
        setattr(home, name, broken)
        try:
            got = outcome(t.take)
        except MemoryError:
            got = 'MemoryError'
        finally:
            setattr(home, name, right)
            L.Converted.PAUSE_S = 3.
        return got if isinstance(got, str) else all(np.array_equal(a, b) for a, b in zip(got, y)), t.source.fit['read_again'], t.source.fit['windows'], left[0]
    for place, n, want in (('load', 1, (True, 1, len(scenes), 0)), ('states', 2, (True, 2, len(scenes), 0)), ('turn', 1, (True, 1, len(scenes), 0)), ('states', 10, ('MemoryError', 9, 0, 0))):
        got = memory(place, n)
        say(got == want, 'no memory %d times: %s' % (n, place), got)

    # a wrong program
    right = {k: getattr(L.Converted, k) for k in ('window', 'annotations', 'scan')}
    turn = L.centred

    def programme(name, want, late=False, **new):
        for k, f in new.items():
            setattr(L if k == 'centred' else L.Converted, k, f)
        try:
            t = truth(folder / ('run_' + name.replace(' ', '_')), src, entry)
            got = outcome(t.take)
            if late and not isinstance(got, str):
                got = 'found by route B' if any(not np.array_equal(a, b) for a, b in zip(got, y)) else 'not found'
        finally:
            L.centred = turn
            for k, f in right.items():
                setattr(L.Converted, k, f)
        say(got == want, 'program: ' + name, got if isinstance(got, str) else 'given out')

    def shifted(self, r):
        x = turn
        L.centred = lambda a, c: np.concatenate([x(a, c)[:, :1], x(a, c)[:, :-1]], 1) if a.shape[1] == 60 else x(a, c)
        v, z = right['window'](self, r)
        L.centred = x
        return np.ones(30, bool), z

    def crossed(self, rows):
        a = list(right['scan'](self, rows))
        yield from [a[1], a[0], *a[2:]]
    c1 = lambda c: np.concatenate([c[:, :6], c[:, 6:7] + c.dtype.type(math.radians(1)), c[:, 7:]], 1)
    programme('axes turned by 1 degree', 'label_frame', centred=lambda x, c: turn(x, c1(c)))
    programme('axes turned by 1 degree for the future only', 'found by route B', True, centred=lambda x, c: turn(x, c1(c) if x.shape[1] == 60 else c))
    programme('future one frame late', 'found by route B', True, window=shifted)
    programme('two rows exchanged', 'label_window', scan=crossed)
    programme('ids as numbers', 'annotation_form', annotations=lambda self, ids: {k: dict(v, selected={int(x) for x in v['selected']}) for k, v in right['annotations'](self, ids).items()})

    # before the access record
    def early(name, want, change, src=src):
        e = change(json.loads(json.dumps(entry)))
        t = truth(folder / ('run_early_' + name.replace(' ', '_')), src, e)
        got = outcome(t.take)
        say(got == want and not t.opened and not list((folder / ('run_early_' + name.replace(' ', '_')) / 'admin').iterdir()), 'before the access record: ' + name, got)

    def bound(change):
        def make(e):
            d = json.loads(Path(e['bindings']['path']).read_bytes())
            change(d)
            return dict(e, bindings=put(folder / 'bound' / ('%s.json' % sha(wire(d))[:12]), wire(d)))
        return make
    first, second = scenes[0]['id'], scenes[1]['id']
    early('a window without a locator', 'label_bindings', bound(lambda d: d['locators'].pop(first)))
    early('two windows on one file', 'label_bindings', bound(lambda d: d['locators'][first].update(path=d['locators'][second]['path'])))
    early('another ego', 'label_bindings', bound(lambda d: d['locators'][first].update(sdc_id='5')))
    early('a file that is not there', 'label_source_absent', bound(lambda d: d['locators'][first].update(path=d['locators'][first]['path'].replace('sd_', 'no_'))))
    early('ego counted twice', 'label_bindings', bound(lambda d: d['annotations']['track_id_counts'][first].update({scenes[0]['metadata']['sdc_id']: 2})))
    early('an object of a slot without a count', 'label_bindings', bound(lambda d: d['annotations']['track_id_counts'][first].pop(next(k for k in scenes[0]['tracks'] if k != scenes[0]['metadata']['sdc_id']))))
    for name, change in (('the ego as a number', lambda d: d['locators'][first].update(sdc_id=int(d['locators'][first]['sdc_id']))), ('a slash behind the folder of the program', lambda d: d['annotations'].update(proto_dir=d['annotations']['proto_dir'] + '/'))):
        t = truth(folder / ('run_form_' + name.replace(' ', '_')), src, bound(change)(json.loads(json.dumps(entry))))
        got = outcome(t.take)
        say(not isinstance(got, str), 'another form of the bindings is taken: ' + name, got if isinstance(got, str) else 'given out')
    early('annotations of another digest', 'label_bindings', lambda e: dict(e, annotations=dict(e['annotations'], sha256=sha(b'x'))))
    early('a message program that does not run', 'label_proto', lambda e: dict(e, proto=put(folder / 'right' / 'proto' / 'broken_pb2.py', b'import google.protobuf_absent\n')))
    other = copy.copy(src)
    h, seen = src.history[0]
    h = h.copy()
    a = np.arctan2(h[:, :, 33], h[:, :, 34]) + math.radians(1)
    h[:, :, 33], h[:, :, 34] = np.sin(a), np.cos(a)
    other.history = [(h, seen), *src.history[1:]]
    early('an MTR input that does not look along the ego', 'label_frame', lambda e: e, other)
    print('wrong:', bad)
    return bad


if __name__ == '__main__':
    sys.exit(main(Path(sys.argv[1])) > 0)
