"""Rehearsal of P5X and P7 segment 2 on 241, CPU, invented scenes and a stand-in model only.
rehearse_p5x.py ROOT(new) CODE(with p5x, p7s2) CONFIG_DIR P5_CODE"""
import hashlib
import json
import pickle
import shutil
import subprocess
import sys
from pathlib import Path

import h5py
import numpy as np
import torch

ROOT, CODE, CONFIGS, P5 = (Path(x) for x in sys.argv[1:5])
ROOT.mkdir(parents=True)
P5_SHA = {'build_eval_wf_b.py': '794f404bfda400530e23646a07c64dab2604d28b1f19a20272959e960de5b452',
          'scalar_argsort.py': 'e434ec2915f2ec12d50f812f340ac9e3e4bb046afe07a825ea9245571907a206'}
CFG_SHA = '92b797b5eda0a185dc9159dc542ab64a5a84d4588fc4fd2d7068f777108ee03f'
ok = []


def check(name, good, note=''):
    ok.append(bool(good))
    print('CHECK %-42s %s %s' % (name, 'PASS' if good else 'FAIL', note), flush=True)


def sha(b):
    return hashlib.sha256(b).hexdigest()


# ---- invented scenes: (objects seen in 0..20, of them not valid at 20, objects seen only later)
SHAPES = {'9': (1, 0, 0), '10': (5, 1, 2), 'aa': (31, 2, 1), 'ab': (32, 3, 0), 'Z': (33, 2, 3), 'b7': (60, 9, 5), 'b': (200, 40, 8)}


def scene(key, future_seed, keep=None):
    """keep: only the ego and these objects, with unchanged values."""
    n, gone, late = SHAPES[key]
    tracks = {}
    for i in range(n + late):
        rng, fut = np.random.default_rng([11, n, i]), np.random.default_rng([future_seed, n, i])
        name = 'ego' if i == 0 else str(int(rng.integers(1, 10 ** 6)) * 1000 + i) + ('é' if i == 3 else '')
        pos = rng.uniform(-90, 90, 3) + np.array([3000., -2000., 10.]) + np.outer(np.arange(91), rng.uniform(-1, 1, 3) * [1, 1, 0])
        valid = np.ones(91, bool)
        if 0 < i < n - gone and i % 4 == 0:
            valid[:int(rng.integers(1, 12))] = False
        if n - gone <= i < n:
            valid[int(rng.integers(3, 20)):21] = False
        if i >= n:
            valid[:21] = False
        pos[21:] += fut.normal(size=(70, 3))
        valid[21:] &= fut.random(70) > .3
        state = dict(position=pos.astype(np.float32), length=np.full(91, 4.5, np.float32), width=np.full(91, 1.9, np.float32),
                     height=np.full(91, 1.5, np.float32), heading=(rng.uniform(-3, 3) + np.arange(91) * .01).astype(np.float32),
                     velocity=rng.normal(size=(91, 2)).astype(np.float32), valid=valid)
        if keep is None or i == 0 or name in keep:
            tracks[name] = dict(type='VEHICLE' if i == 0 else ('VEHICLE', 'PEDESTRIAN', 'CYCLIST')[i % 3], state=state, metadata={})
    lanes = {}
    for j in range(12):
        a = np.linspace(0, 80, 60)
        lanes['l%d' % j] = dict(type='LANE_SURFACE_STREET', polyline=np.stack([3000 + a * np.cos(j), -2000 + a * np.sin(j), 0 * a], 1).astype(np.float32),
                                left_neighbor=[], right_neighbor=[])
    return dict(id=key, version='x', length=91, tracks=tracks, map_features=lanes,
                dynamic_map_states={'l1': dict(type='TRAFFIC_LIGHT', lane='l1', stop_point=np.zeros(3), state=dict(object_state=['LANE_STATE_STOP'] * 91), metadata={})},
                metadata=dict(ts=np.arange(91) * .1 + 5, sdc_id='ego', scenario_id=key, dataset='waymo', object_summary={'x': 1}, map_center=np.zeros(3)))


def converted(tag, future_seed, only=None):
    """A converted tree and window list; only = (scene, object ids): one scene with the ego and those objects."""
    root = ROOT / tag
    keys = [only[0]] if only else list(SHAPES)
    for n, key in enumerate(keys):
        shard = root / 'converted' / ('shard%d' % (n % (1 if only else 2)))
        shard.mkdir(parents=True, exist_ok=True)
        f = shard / ('sd_%s.pkl' % key)
        f.write_bytes(pickle.dumps(scene(key, future_seed, only[1] if only else None)))
        with (shard / 'raw_identity.jsonl').open('a') as h:
            h.write(json.dumps(dict(scenario_id=key, converted_file=str(f), sdc_id='ego')) + '\n')
    raw = b''.join(json.dumps(dict(window_id=k, scenario_id=k)).encode() + b'\n' for k in keys)
    (root / 'WINDOWS.jsonl').write_bytes(raw)
    return dict(window_list=str(root / 'WINDOWS.jsonl'), window_list_sha256=sha(raw), window_count=len(keys), converted_root=str(root / 'converted'),
                converted_shard_count=1 if only else 2, config=str(P5 / 'builder_config.json'), config_sha256=CFG_SHA)


P5RUN = '''import importlib.util, sys
from pathlib import Path
sys.path.insert(0, sys.argv[3])
s = importlib.util.spec_from_file_location('b', sys.argv[3] + '/build_eval_wf_b.py')
b = importlib.util.module_from_spec(s)
s.loader.exec_module(b)
b.ALLOWED_WRITE_PREFIX = Path(sys.argv[4])
b.ACCESS_LOG = Path(sys.argv[4]) / 'P5_ACCESS.jsonl'
b.main(sys.argv)
'''
(ROOT / 'p5run.py').write_text(P5RUN)


def p5(tag, src):
    """The unchanged P5 builder on invented scenes: the stand-in for the sealed P5 cache."""
    root = ROOT / tag
    raw = json.dumps(dict(src, mode='build', output_dir=str(root / 'p5out'))).encode()
    (root / 'p5plan.json').write_bytes(raw)
    r = subprocess.run([sys.executable, '-B', '-s', str(ROOT / 'p5run.py'), str(root / 'p5plan.json'), sha(raw), str(P5), str(root)],
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, cwd=str(root))
    h5 = root / 'p5out/0.h5'
    if r.returncode or not h5.is_file():
        print(r.stdout.decode()[-2500:])
        raise SystemExit('stand-in P5 build failed')
    return str(h5), sha(h5.read_bytes())


def p5x(tag, src, h5, code=None, **over):
    raw = json.dumps(dict(dict(src, p5_code=str(P5), p5_code_sha256=P5_SHA, p5_cache=h5[0], p5_cache_sha256=h5[1], write_prefix=str(ROOT),
                               output_dir=str(ROOT / tag), min_free_disk_bytes=10 ** 9), **over)).encode()
    (ROOT / (tag + '.plan.json')).write_bytes(raw)
    r = subprocess.run([sys.executable, '-B', '-s', str((code or CODE / 'p5x') / 'build_candidates_wf.py'), str(ROOT / (tag + '.plan.json')), sha(raw)],
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, cwd=str(ROOT))
    return r.returncode, r.stdout.decode()


src = converted('a', 1)
h5 = p5('a', src)
rc, text = p5x('cache_a', src, h5)
check('b01_builds', rc == 0 and 'BUILD_DONE' in text, '' if rc == 0 else text[-1500:])
if rc:
    print('RESULT FAIL')
    sys.exit(1)
sys.path.insert(0, str(CODE / 'p7s2'))
from wfledger import history as H  # noqa: E402
receipt = json.loads((ROOT / 'cache_a/BUILD_RECEIPT.json').read_text())
index = H.load_cache_index(ROOT / 'cache_a', receipt['index_sha256'])
win = {r['key']['recording_id']: H.load_window(ROOT / 'cache_a', r) for r in index['windows']}
check('b02_ordinal_order', [r['key']['recording_id'] for r in index['windows']] == sorted(SHAPES, key=lambda s: s.encode()))
want, good = 0, True
for key, (n, gone, late) in SHAPES.items():               # the pool from the scene itself, without the builder
    sc = scene(key, 1)
    legal = {k for k, t in sc['tracks'].items() if t['state']['valid'][:21].any()}
    w = win[key]
    slots = {x for x in w.slot_ids if x}
    here = sc['tracks']['ego']['state']['position'][20, :2].astype(float)
    far = {k: (np.hypot(*(sc['tracks'][k]['state']['position'][20, :2] - here)) if sc['tracks'][k]['state']['valid'][20] else 1e10) for k in legal}
    nearest = len(legal) <= 32 or max(far[k] for k in slots) <= min(far[k] for k in w.candidate_ids) + 1e-3
    good &= len(legal) == n and slots | set(w.candidate_ids) == legal and not slots & set(w.candidate_ids) and len(slots) == min(32, n) and nearest
    m = len(w.candidate_ids)
    good &= len(w.actions) == 1 + w.occupancy + w.occupancy * m and m == max(0, n - 32)
    want += len(w.actions)
check('b03_pool_slots_candidates_and_counts', good and receipt['actions'] == want, 'actions %d' % want)
# candidate rows again from the unchanged P5 builder, in a scene holding the ego and that one object
key, same, names = 'b7', True, win['b7'].candidate_ids
picked = names[:6] + names[-6:]
for i, name in enumerate(picked):
    one = converted('one_%d' % i, 1, only=(key, {name}))
    with h5py.File(p5('one_%d' % i, one)[0], 'r') as h:
        at = names.index(name)
        same &= bool(h[key]['obj_trajs_mask'][1].any())
        for f in H.AGENT_FIELDS:
            same &= h[key][f][1].tobytes() == win[key].candidates[f][at].tobytes()
check('b04_rows_equal_native_single_object', same, '%d objects' % len(picked))
src2 = converted('a2', 2)
h52 = p5('a2', src2)
rc2, _ = p5x('cache_a2', src2, h52)
idx2 = json.loads((ROOT / 'cache_a2/INDEX.json').read_text())['windows'] if rc2 == 0 else []
pkl = lambda s: sorted(sha(f.read_bytes()) for f in Path(s['converted_root']).glob('*/*.pkl'))
check('b05_other_futures_same_cache', rc2 == 0 and not set(pkl(src)) & set(pkl(src2)) and idx2 == index['windows'])
check('b06_second_build_refused', p5x('cache_a', src, h5)[0] == 3)


def altered(tag, change):
    path = ROOT / (tag + '.h5')
    shutil.copyfile(h5[0], str(path))
    with h5py.File(str(path), 'r+') as h:
        change(h)
    return str(path), sha(path.read_bytes())


def bump(h):
    v = h['b7']['obj_trajs'][()]
    v[31, 20, 0] = np.nextafter(v[31, 20, 0], np.float32(1e9))
    h['b7']['obj_trajs'][...] = v


def road(h):
    v = h['b7']['map_polylines'][()]
    v[0, 0, 0] += np.float32(.01)
    h['b7']['map_polylines'][...] = v


def extra(h):
    h['b7']['center_gt_trajs'] = np.zeros((60, 4), np.float32)


for tag, h, over, why in (('b07_p5_agent_one_ulp', altered('p5_ulp', bump), {}, 'P5 record differs at obj_trajs of b7'),
                          ('b08_p5_map', altered('p5_map', road), {}, 'P5 record differs at map_polylines of b7'),
                          ('b09_p5_future_field', altered('p5_fut', extra), {}, 'P5 record has other fields'),
                          ('b10_p5_digest', (h5[0], '0' * 64), {}, 'digest differs'),
                          ('b11_p5_code_digest', h5, dict(p5_code_sha256=dict(P5_SHA, **{'scalar_argsort.py': '0' * 64})), 'P5 code differs'),
                          ('b12_disk_floor', h5, dict(min_free_disk_bytes=10 ** 18), 'free disk below'),
                          ('b13_window_digest', h5, dict(window_list_sha256='0' * 64), 'P1 window list digest')):
    rc, text = p5x(tag, src, h, **over)
    check(tag, rc != 0 and 'REFUSED' in text and why in text and not (ROOT / tag / 'INDEX.json').exists(), [x for x in text.splitlines() if x][-1][:90])
# faults planted in copies of the builder
LINE = 'order = [legal[i] for i in record[0][0]]'
for tag, old, new in (('m1_last_two_ids_swapped', LINE, LINE + '\n    if len(order) > 33:\n        order[-1], order[-2] = order[-2], order[-1]'),
                      ('m2_nearest_outside_pair_swapped', LINE, LINE + '\n    if len(order) > 33:\n        order[32], order[33] = order[33], order[32]'),
                      ('m3_ids_of_all_tracks', ' if row.sum() != 0]', ']'), ('m4_future_not_cleared', '        b.clear_future(scene)\n', '')):
    d = ROOT / ('code_' + tag)
    shutil.copytree(str(CODE / 'p5x'), str(d))
    text = (d / 'build_candidates_wf.py').read_text()
    assert text.count(old) == 1, tag
    (d / 'build_candidates_wf.py').write_text(text.replace(old, new))
    rc, text = p5x(tag, src, h5, code=d)
    check(tag, rc != 0 and 'REFUSED' in text, [x for x in text.splitlines() if 'REFUSED' in x][-1][:100] if 'REFUSED' in text else text[-200:])

# ---- segment 2 with a stand-in model whose output depends on the slot
MODEL = '''import torch
from unitraj.models.base_model.base_model import BaseModel


class Wayformer(BaseModel):
    def __init__(self, config):
        super().__init__()
        self.a = torch.nn.Linear(40, 6 * 60 * 5)
        self.m = torch.nn.Linear(40, 6)
        self.w = torch.nn.Parameter(torch.ones(1, 1, 32, 1))

    def _forward(self, h):
        b = h['ego_in'].shape[0]
        x = (h['agents_in'] * self.w).mean(dim=(1, 2))
        return dict(predicted_trajectory=self.a(x).view(b, 6, 60, 5), predicted_probability=self.m(x * .1))
'''


def put(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def landing(name, seed=7):
    files = ROOT / name / 'files'
    put(files / 'source/unitraj/models/base_model/base_model.py', b'import torch\n\n\nclass BaseModel(torch.nn.Module):\n    pass\n')
    put(files / 'source/unitraj/models/wayformer/wayformer.py', MODEL.encode())
    put(files / 'source/unitraj/configs/config.yaml', (CONFIGS / 'config.yaml').read_bytes())
    put(files / 'source/unitraj/configs/method/wayformer.yaml', (CONFIGS / 'wayformer.yaml').read_bytes())
    put(files / 'configs/run.json', b'{"stand_in": true}')
    torch.manual_seed(seed)
    state = {'a.weight': torch.randn(1800, 40), 'a.bias': torch.randn(1800), 'm.weight': torch.randn(6, 40), 'm.bias': torch.randn(6),
             'w': torch.linspace(.5, 1.5, 32).view(1, 1, 32, 1)}
    (files / 'checkpoint').mkdir()
    torch.save({'state_dict': state, 'cl89_meta': {'epoch_completed': 150}}, str(files / 'checkpoint/last.ckpt'))
    names = sorted(p.relative_to(files).as_posix() for p in files.rglob('*') if p.is_file())
    man = json.dumps(dict(seed=20261006, files=[dict(name=n, sha256=sha((files / n).read_bytes())) for n in names])).encode()
    put(ROOT / name / 'MANIFEST.json', man)
    by = {r['name']: r['sha256'] for r in json.loads(man)['files']}
    return dict(landing=str(ROOT / name), landing_manifest_sha256=sha(man), checkpoint='checkpoint/last.ckpt',
                checkpoint_sha256=by['checkpoint/last.ckpt'], config='configs/run.json', config_sha256=by['configs/run.json']), state


def program(name, tag, p):
    raw = json.dumps(dict(p, output=str(ROOT / 'sets' / tag))).encode()
    (ROOT / (tag + '.json')).write_bytes(raw)
    r = subprocess.run([sys.executable, '-B', '-s', str(CODE / 'p7s2' / name), str(ROOT / (tag + '.json')), sha(raw)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return r.returncode, r.stdout.decode(), ROOT / 'sets' / tag


good_p6, state = landing('landing')
common = dict(seed=20261006, device='cpu', windows=len(SHAPES), min_free_disk_bytes=10 ** 9)
rc, text, ref = program('ref_xy30.py', 'ref', dict(common, segment='reference', cache=h5[0], cache_sha256=h5[1], batch=128, **good_p6))
check('s00_reference_stand_in', rc == 0, text[-600:] if rc else '')
act = dict(common, segment='actions', action_cache=str(ROOT / 'cache_a'), action_cache_index_sha256=receipt['index_sha256'], reference=str(ref),
           reference_seal_sha256=sha((ref / 'SEAL.json').read_bytes()), **good_p6)
rc, text, out = program('action_ledger.py', 'actions', act)
check('s01_ledger_sealed', rc == 0 and (out / 'SEAL.json').is_file(), text[-1200:] if rc else '')
head = json.loads((out / 'HEADER.json').read_text())
kinds = {'S0': 7, 'D': sum(min(n, 32) - 1 for n, _, _ in SHAPES.values()), 'R': sum(31 * max(0, n - 32) for n, _, _ in SHAPES.values())}
check('s02_action_kinds', head['actions_by_kind'] == kinds and head['actions'] == want, json.dumps(kinds))
s0 = head['s0_against_segment_1']
check('s03_s0_against_reference', s0['windows'] == 7 and s0['max_abs_xy30_m'] < 1e-3 and s0['top1_changes'] == 0, json.dumps(s0))
# actions recomputed with plain numpy from the P5 file and the candidate rows; no wfledger action code
lead = {r['key']['recording_id']: r for r in json.loads((out / 'ledger/INDEX.json').read_text())['windows']}
worst, least, tested, rng = 0., 1e9, 0, np.random.default_rng(9)
weight = np.linspace(.5, 1.5, 32)[:, None, None]
with h5py.File(h5[0], 'r') as h:
    for key in SHAPES:
        data = np.load(str(out / 'ledger' / (lead[key]['window_id'] + '.npz')))
        rows = lead[key]['actions']
        s = np.concatenate([h[key]['obj_trajs'][()], h[key]['obj_trajs_mask'][()][..., None].astype(np.float32)], -1)
        for j in sorted(set(rng.integers(0, len(rows), 60).tolist()) | {0, len(rows) - 1}):
            a, x = rows[j], s.copy()
            if a['kind'] != 'S0':
                x = np.concatenate([np.delete(x, a['slot'], 0), np.zeros((1, 21, 40), np.float32)])
            if a['kind'] == 'R':
                c, at = win[key].candidates, win[key].candidate_ids.index(a['candidate_id'])
                x[31] = np.concatenate([c['obj_trajs'][at], c['obj_trajs_mask'][at][..., None]], -1)
            mean = (x.astype(np.float64) * weight).mean((0, 1))
            mine = (state['a.weight'].double().numpy() @ mean + state['a.bias'].double().numpy()).reshape(6, 60, 5)
            worst, tested = max(worst, float(np.abs(mine - data['trajectory'][j]).max())), tested + 1
            if j:
                least = min(least, float(np.abs(data['trajectory'][j] - data['trajectory'][0]).max()))
check('s04_independent_actions', worst < 5e-3 < least and tested > 200, 'max error %.2e, smallest action effect %.2e, %d actions' % (worst, least, tested))
other, _ = landing('landing_other', seed=8)
shutil.copytree(str(ROOT / 'cache_a'), str(ROOT / 'cache_bad'))
victim = sorted((ROOT / 'cache_bad').glob('*.npz'))[0]
raw = bytearray(victim.read_bytes())
raw[len(raw) // 2] ^= 1
victim.write_bytes(bytes(raw))
for tag, over, why in (('f1_other_weights_than_reference', other, 'another model identity'), ('f2_cache_byte', dict(action_cache=str(ROOT / 'cache_bad')), 'shard hash differs'),
                       ('f3_cache_index', dict(action_cache_index_sha256='0' * 64), 'JSON digest differs'), ('f4_window_count', dict(windows=8), 'window count differs'),
                       ('f5_reference_seal', dict(reference_seal_sha256='0' * 64), 'seal digest differs'), ('f6_disk', dict(min_free_disk_bytes=10 ** 18), 'free disk below')):
    rc, text, d = program('action_ledger.py', tag, dict(act, **over))
    message = json.loads((d / 'FAILED.json').read_text())['message']
    again = program('action_ledger.py', tag, dict(act, **over))
    check(tag, rc != 0 and why in message and not (d / 'SEAL.json').exists() and again[0] != 0 and 'FileExistsError' in again[1], message[:80])
for part in ('p5x', 'p7s2'):
    for f in sorted((CODE / part).rglob('*.py')):
        print('CODE', sha(f.read_bytes()), f.relative_to(CODE).as_posix())
print('RESULT', 'PASS' if all(ok) else 'FAIL', '%d/%d' % (sum(ok), len(ok)))
