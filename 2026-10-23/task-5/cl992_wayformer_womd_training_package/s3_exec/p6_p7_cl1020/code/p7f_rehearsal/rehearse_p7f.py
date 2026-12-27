"""Rehearsal of the later P7 segments on 241: CPU, invented windows and a stand-in model only, no real checkpoint, no GPU.
rehearse_p7f.py ROOT(new) CODE(p7f) CONFIG_DIR"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

import h5py
import numpy as np
import torch

ROOT, CODE, CONFIGS = (Path(x) for x in sys.argv[1:4])
ROOT.mkdir(parents=True)
sys.path.insert(0, str(CODE))
from wfledger import history as H  # noqa: E402
ok = []


def check(name, good, note=''):
    ok.append(bool(good))
    print('CHECK %-46s %s %s' % (name, 'PASS' if good else 'FAIL', note), flush=True)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def put(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


# ---- invented windows: occupied non-ego slots, objects beyond the 32 slots
SHAPES = {'9': (0, 0), '10': (5, 0), 'aa': (31, 0), 'ab': (31, 1), 'Z': (31, 6), 'b7': (31, 13), 'b': (31, 40)}
ORDER = sorted(SHAPES, key=lambda s: s.encode())


def window(key):
    k, m = SHAPES[key]
    rng = np.random.default_rng([5, k, m])

    def rows(n, first):
        near = (np.arange(n) + first) * 1.7
        data = rng.normal(size=(n, 21, 39)).astype(np.float32)
        angle = rng.uniform(0, 6.28, n)
        data[:, :, 0], data[:, :, 1] = (near * np.cos(angle))[:, None], (near * np.sin(angle))[:, None]
        mask = np.ones((n, 21), bool)
        mask[1:, :9] = rng.random((max(n - 1, 0), 9)) > .4
        data[~mask] = 0
        pos = rng.normal(size=(n, 21, 3)).astype(np.float32)
        pos[..., :2] = data[..., :2]
        return dict(obj_trajs=data, obj_trajs_mask=mask, obj_trajs_pos=pos, obj_trajs_last_pos=pos[:, -1].copy())

    s0 = rows(k + 1, 0)
    s0 = {f: np.concatenate([v, np.zeros((31 - k,) + v.shape[1:], v.dtype)]) for f, v in s0.items()}
    maps = dict(map_polylines=rng.normal(size=(384, 30, 29)).astype(np.float32), map_polylines_mask=rng.random((384, 30)) > .2,
                track_index_to_predict=np.array(0, np.int64))
    slots = ('ego', *('n%02d' % i for i in range(k)), *([None] * (31 - k)))
    return H.Window(dict(recording_id=key, anchor_us=7, center_id='ego'), key, 'original', slots, tuple('x%03d' % i for i in range(m)), s0, rows(m, 32), maps)


WIN = {k: window(k) for k in ORDER}
INDEX = H.save_cache(ROOT / 'cache', [WIN[k] for k in ORDER],
                     dict.fromkeys(('h5_sha256', 'window_manifest_sha256', 'projection_sha256', 'source_sha256'), 'a' * 64))
with h5py.File(str(ROOT / 'p5.h5'), 'x') as h:
    for key, w in WIN.items():
        g = h.create_group(key)
        g['scenario_id'] = np.bytes_(key)
        for f in ('obj_trajs', 'obj_trajs_mask'):
            g[f] = w.s0[f]
        for f, v in w.maps.items():
            g[f] = v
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
        gap = GAP if b == SIZE else 0.
        return dict(predicted_trajectory=self.a(x).view(b, 6, 60, 5) + gap, predicted_probability=self.m(x * .1))
'''


def landing(name, seed=7, gap=0., size=0):
    """A stand-in P6 folder; with gap, batches of exactly `size` rows come out shifted: an invented batch effect."""
    files = ROOT / name / 'files'
    put(files / 'source/unitraj/models/base_model/base_model.py', b'import torch\n\n\nclass BaseModel(torch.nn.Module):\n    pass\n')
    put(files / 'source/unitraj/models/wayformer/wayformer.py', MODEL.replace('GAP', repr(gap)).replace('SIZE', str(size)).encode())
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


SETS = ROOT / 'sets'


def program(name, tag, p, code=CODE):
    raw = json.dumps(dict(p, output=str(SETS / tag))).encode()
    (ROOT / (tag + '.json')).write_bytes(raw)
    t0 = time.monotonic()
    r = subprocess.run([sys.executable, '-B', '-s', str(code / name), str(ROOT / (tag + '.json')), sha(raw)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if r.returncode == 0:
        print('RAN %s %.1f s' % (tag, time.monotonic() - t0), flush=True)
    return r.returncode, r.stdout.decode(), SETS / tag


def refused(tag, got, why):
    rc, text, d = got
    message = json.loads((d / 'FAILED.json').read_text())['message'] if (d / 'FAILED.json').is_file() else text[-300:]
    check(tag, rc != 0 and why in message and not (d / 'SEAL.json').exists(), message[:110].replace('\n', ' '))


def must(tag, got):
    check(tag, got[0] == 0 and (got[2] / 'SEAL.json').is_file(), got[1][-1500:] if got[0] else '')
    if got[0]:
        print('RESULT FAIL')
        sys.exit(1)
    return got[2]


def seal(d):
    return sha((d / 'SEAL.json').read_bytes())


def read(path):
    return json.loads(Path(path).read_text())


P6, STATE = landing('landing')
REF = dict(segment='reference', seed=20261006, device='cpu', windows=7, min_free_disk_bytes=10 ** 9, cache=str(ROOT / 'p5.h5'),
           cache_sha256=sha((ROOT / 'p5.h5').read_bytes()), batch=128)
CACHE = dict(windows=7, min_free_disk_bytes=10 ** 9, action_cache=str(ROOT / 'cache'), action_cache_index_sha256=INDEX)


def reference(tag, p6):
    return program('ref_xy30.py', tag, dict(REF, **p6))


def actions(tag, p6, ref, **over):
    return program('action_ledger.py', tag, dict(dict(CACHE, segment='actions', seed=20261006, device='cpu', reference=str(ref),
                                                      reference_seal_sha256=seal(ref), **p6), **over))


# ---- segment 2 and its R gate
ref = must('a00_reference', reference('ref', P6))
led = must('a01_ledger_sealed', actions('actions', P6, ref))
s0 = read(led / 'S0_COMPARISON.json')
check('a02_gate_passed', s0['passed'] and s0['result']['windows'] == 7 and s0['windows_above_investigate'] == 0, json.dumps(s0['result']))


def copy_resealed(source, tag, files, change):
    """A copy of a sealed folder with altered files and a seal that matches them: only the content can be wrong."""
    d = SETS / tag
    shutil.copytree(str(source), str(d), copy_function=shutil.copyfile)
    for name in files:
        change(d / name)
    doc = read(d / 'SEAL.json')
    for name in doc['files']:
        doc['files'][name] = dict(bytes=(d / name).stat().st_size, sha256=sha((d / name).read_bytes()))
    (d / 'SEAL.json').write_text(json.dumps(doc))
    return d


def bump(tag, by, step):
    def change(path):
        a = np.load(str(path))
        a[3, 5, step, 1] += np.float32(by)
        np.save(str(path), a)
    return copy_resealed(ref, tag, ['trajectory_full.npy'], change)


def other_top1(path):
    a = np.load(str(path))
    a[2] = (a[2] + 1) % 6
    np.save(str(path), a)


ref_2mm = bump('ref_2mm', 2e-3, 7)
refused('a03_xy_above_1e-3', actions('a03', P6, ref_2mm), 'R gate')
refused('a04_xy_above_1e-3_after_step_30', actions('a04', P6, bump('ref_late', 2e-3, 45)), 'R gate')
refused('a05_top1', actions('a05', P6, copy_resealed(ref, 'ref_top1', ['top1.npy'], other_top1)), 'Top-1 changes 1')
check('a06_failed_gate_keeps_its_evidence', read(SETS / 'a05/S0_COMPARISON.json')['passed'] is False)
d = must('a07_between_the_limits_is_sealed', actions('a07', P6, bump('ref_02mm', 2e-4, 7)))
s0 = read(d / 'S0_COMPARISON.json')
found = s0['investigation'][0]
check('a08_changed_reference_is_not_called_batch', s0['windows_above_investigate'] == 1 and found['ledger_batch_reproduces']
      and not found['segment_1_batch_reproduces'] and not found['batch_is_the_cause'])
p6b, _ = landing('landing_gap7', gap=2e-4, size=7)
d = must('a09_batch_effect_is_sealed', actions('a09', p6b, must('a09_reference', reference('ref_gap7', p6b))))
s0 = read(d / 'S0_COMPARISON.json')
check('a10_batch_effect_is_named', s0['windows_above_investigate'] == 7 and all(x['batch_is_the_cause'] for x in s0['investigation']))

# ---- input gates
INP = dict(CACHE, segment='input_gates', workers=3)
gate = must('i01_input_gates', program('noise_wf.py', 'inputs', INP))


def total(f):
    return sum(f(*SHAPES[x]) for x in ORDER)


KL, K2L, N2, U2 = total(lambda k, m: k * m), total(lambda k, m: k * k * m), total(lambda k, m: 1 + k + k * m), total(lambda k, m: k + m)
got = read(gate / 'HEADER.json')['counts']
check('i02_counts_by_hand', got['T_rows'] == 8 * KL + 2 * N2 == got['K_rows'] and got['U_vectors'] == 4 * KL + 4 * K2L + 2 * U2
      and got['P_rows'] == 2 * KL + N2 and got['windows'] == 7 and got['windows_without_outside_objects'] == 3, json.dumps(got))


def broken(tag, old, new, file='noise_wf.py'):
    d = ROOT / ('code_' + tag)
    shutil.copytree(str(CODE), str(d))
    text = (d / file).read_text()
    assert old in text, (tag, old)
    (d / file).write_text(text.replace(old, new))
    return d


DRAW = 'draw = Draws(window, method, a, ordinal)'
F32 = '''G = pinned()
import cl807_forward  # noqa


def shift32(fields, j, delta):
    if delta is not None:
        m = fields['obj_trajs_mask'][j].astype(bool)
        for f in ('obj_trajs', 'obj_trajs_pos'):
            fields[f][j][m, 0:2] += np.float32(delta)
        fields['obj_trajs_last_pos'][j][0:2] += np.float32(delta)


cl807_forward.shift_row = shift32
'''
CL286, GATES = 'cl286_noise_controls_execution/stageB/code/cl286_forward.py', 'cl807_wayformer_noise_production/code/cl807_gates.py'
for tag, why, change in (
        ('i10_ordinal_off_by_one', 'vector bytes differ', (DRAW, 'draw = Draws(window, method, a, ordinal + 1)')),
        ('i11_next_amplitude', 'vector bytes differ', (DRAW, 'draw = Draws(window, method, (a + 1) % len(AMPS[method]), ordinal)')),
        ('i12_displacement_rounded_to_float32', 'bytes differ for obj_trajs', ('G = pinned()\n', F32)),
        ('i13_stored_rows_reversed', 'K markers differ', ("seen = back['trajectory'][:,", "seen = back['trajectory'][::-1,")),
        ('i14_zero_set_is_not_zero', 'bytes differ', ('method, 0, ordinal, zero=True', 'method, 0, ordinal, zero=False')),
        ('i15_cl286_byte', 'freeze bytes differ', ('ROOT_SEED = 20261117', 'ROOT_SEED = 20261118', CL286)),
        ('i16_cl807_gates_byte', 'CL807 file differs', ('U vector bytes differ', 'U vector bytes differ.', GATES))):
    refused(tag, program('noise_wf.py', tag, INP, broken(tag, *change)), why)
refused('i17_window_count', program('noise_wf.py', 'i17', dict(INP, windows=8)), 'window count differs')

# ---- zero gates
MOD = dict(CACHE, seed=20261006, device='cpu', ledger=str(led), ledger_seal_sha256=seal(led), input_gates=str(gate), input_gates_seal_sha256=seal(gate), **P6)
ZERO = dict(MOD, segment='zero_gates')
zero = must('z01_zero_gates', program('noise_wf.py', 'zero', ZERO))
z = read(zero / 'HEADER.json')
check('z02_counts_by_hand', z['R']['rows'] == KL and z['R']['windows'] == 4 and z['V'] == dict(rows=N2, windows=7) and z['R']['top1_changes'] == 0, json.dumps(z['R']))
other, _ = landing('landing_other', seed=8)
refused('z10_other_weights', program('noise_wf.py', 'z10', dict(ZERO, **other)), 'not the one of the ledger')
refused('z11_gates_of_other_code', program('noise_wf.py', 'z11', ZERO, broken('z11', 'usage: noise_wf', 'Usage: noise_wf')), 'other code')
refused('z12_ledger_seal', program('noise_wf.py', 'z12', dict(ZERO, ledger_seal_sha256='0' * 64)), 'seal digest differs')
for tag, gap in (('z20_2e-4_is_investigated', 2e-4), ('z21_2e-3_is_refused', 2e-3)):       # 58 rows = the last N1 batch with 6 outside objects
    p, _ = landing('landing_' + tag, gap=gap, size=58)
    led2 = must(tag + '_ledger', actions('led_' + tag, p, must(tag + '_reference', reference('ref_' + tag, p))))
    got = program('noise_wf.py', tag, dict(ZERO, ledger=str(led2), ledger_seal_sha256=seal(led2), **p))
    if gap < 1e-3:
        z = read(must(tag, got) / 'HEADER.json')
        check(tag + '_count', z['R']['windows_investigated'] == 1 and 1e-4 < z['R']['max_abs_xy_m'] < 1e-3, json.dumps(z['R']))
    else:
        refused(tag, got, 'R numerical gate')
BACK = "            back = decode_predictions(encode_predictions(heads['N2'], meta, arrays), heads['N2'], meta)"
flip = broken('z23', BACK, "            arrays['trajectory'][-1, 5, 59, 4] = np.nextafter(arrays['trajectory'][-1, 5, 59, 4], np.float32(9e9))\n" + BACK)
g3 = must('z22_input_gates_of_the_faulty_copy', program('noise_wf.py', 'inputs_z23', INP, flip))
refused('z23_one_value_by_one_ulp', program('noise_wf.py', 'z23', dict(ZERO, input_gates=str(g3), input_gates_seal_sha256=seal(g3)), flip),
        'trajectory differs from the formal ledger')

# ---- positive sets, all ten
POS = dict(MOD, segment='positive', zero_gates=str(zero), zero_gates_seal_sha256=seal(zero))
AMP = dict(N1=(.1, .3, 1., 3.), N1b=(.1, .3, 1., 3.), N2=(.01, .1))
EXP = dict(N1=1, N1b=3, N2=2)
made = {}
for m in AMP:
    for a in range(len(AMP[m])):
        tag = 'pos_%s_a%d' % (m, a)
        made[m, a] = must(tag, program('noise_wf.py', tag, dict(POS, method=m, amplitude_index=a)))
heads = {x: read(d / 'HEADER.json') for x, d in made.items()}
check('p02_rows_by_hand', len(made) == 10 and all(heads[m, a]['rows'] == (N2 if m == 'N2' else KL) and heads[m, a]['windows_with_rows'] == (7 if m == 'N2' else 4)
                                                  and heads[m, a]['set']['amplitude_m'] == AMP[m][a] for m, a in made))
d = made['N1b', 3]
files = [line.split('  ') for line in (d / 'FILES.sha256').read_text().splitlines()]
check('p03_every_file_listed', {n for _, n in files} | {'FILES.sha256', 'SEAL.json'} == {f.relative_to(d).as_posix() for f in d.rglob('*') if f.is_file()}
      and all(sha((d / n).read_bytes()) == s for s, n in files))
# stored predictions again from the window with plain numpy: own stream, own shift, own model arithmetic, no CL286/CL807 code
W, B = STATE['a.weight'].double().numpy(), STATE['a.bias'].double().numpy()
SLOT = np.linspace(.5, 1.5, 32)[:, None, None]
worst, least, tested, pick = 0., 1e9, 0, np.random.default_rng(2)


def forward(obj, mask):
    x = np.concatenate([obj, mask[..., None]], -1).astype(np.float64)
    return (W @ (x * SLOT).mean((0, 1)) + B).reshape(6, 60, 5)


def moved(obj, mask, delta):
    out = obj.copy()
    out[mask, :2] = (obj[mask, :2].astype(np.float64) + delta).astype(np.float32)
    return out


for (m, a), d in made.items():
    for key in ('Z', 'b'):
        w, (k, n) = WIN[key], SHAPES[key]
        data = np.load(str(d / 'share' / (w.identity + '.npz')))['trajectory']
        u = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261117, EXP[m], a, ORDER.index(key)]))).random(dict(N1=k * n, N1b=k * n * k, N2=k + n)[m])
        shift = AMP[m][a] * np.stack([np.cos(2 * np.pi * u), np.sin(2 * np.pi * u)], 1)
        for q in sorted({0, 127, 128, len(data) - 1} | set(pick.integers(0, len(data), 8).tolist())):
            obj, mask = w.s0['obj_trajs'].copy(), w.s0['obj_trajs_mask'].copy()
            if m == 'N1':
                s = 1 + q // n
                obj[s] = moved(obj[s], mask[s], shift[q])
            elif m == 'N1b':
                for s in range(1, 32):
                    obj[s] = moved(obj[s], mask[s], shift[q * 31 + s - 1])
            else:
                for s in range(1, 32):
                    obj[s] = moved(obj[s], mask[s], shift[s - 1])
                if q:
                    s = q if q <= 31 else 1 + (q - 32) // n
                    obj, mask = np.delete(obj, s, 0), np.delete(mask, s, 0)
                    last, seen = np.zeros((21, 39), np.float32), np.zeros(21, bool)
                    if q > 31:
                        c = (q - 32) % n
                        seen = w.candidates['obj_trajs_mask'][c]
                        last = moved(w.candidates['obj_trajs'][c], seen, shift[31 + c])
                    obj, mask = np.concatenate([obj, last[None]]), np.concatenate([mask, seen[None]])
            mine, plain = forward(obj, mask), forward(w.s0['obj_trajs'], w.s0['obj_trajs_mask'])
            if m != 'N2':
                mine, plain = mine[:, :30, :2], plain[:, :30, :2]
            worst, tested = max(worst, float(np.abs(mine - data[q]).max())), tested + 1
            least = min(least, float(np.abs(mine - plain).max()) / AMP[m][a])
check('p04_independent_rows', worst < 2e-5 and least > 1e-3 and tested >= 200, 'max error %.2e over %d rows; smallest effect per metre of amplitude %.2e' % (worst, tested, least))
one, every = (np.load(str(made[m, 0] / 'share' / (WIN['b'].identity + '.npz')))['trajectory'] for m in ('N1', 'N1b'))
check('p05_N1_and_N1b_differ', one.shape == every.shape == (31 * 40, 6, 30, 2) and not (one == every).all(axis=(1, 2, 3)).any())
FIRST = dict(POS, method='N1', amplitude_index=0)
refused('p10_zero_gate_seal', program('noise_wf.py', 'p10', dict(FIRST, zero_gates_seal_sha256='0' * 64)), 'seal digest differs')
refused('p11_unregistered_amplitude', program('noise_wf.py', 'p11', dict(POS, method='N2', amplitude_index=2)), 'not a registered')
refused('p12_disk', program('noise_wf.py', 'p12', dict(FIRST, min_free_disk_bytes=10 ** 18)), 'free disk below')
refused('p13_input_gates_in_place_of_zero_gates', program('noise_wf.py', 'p13', dict(FIRST, zero_gates=str(gate), zero_gates_seal_sha256=seal(gate))), 'another binding')
again = program('noise_wf.py', 'pos_N1_a0', FIRST)
check('p14_same_folder_again', again[0] != 0 and 'FileExistsError' in again[1])


def other_input(path):
    lines = path.read_text().splitlines()
    row = json.loads(lines[-1])
    row['input_sha256']['N1_a0'] = '0' * 64
    path.write_text('\n'.join(lines[:-1] + [json.dumps(row)]) + '\n')


g4 = copy_resealed(gate, 'inputs_altered', ['WINDOWS.jsonl'], other_input)
refused('p15_inputs_not_those_of_the_gate', program('noise_wf.py', 'p15', dict(FIRST, input_gates=str(g4), input_gates_seal_sha256=seal(g4))), 'inputs are not those')

# ---- waiter: one release, four segments
import waiter  # noqa: E402
GPU = 'GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'


def scene(tag, segments, free=30000, polls=60):
    d = ROOT / 'waiter' / tag
    (d / 'RELEASE').mkdir(parents=True)
    state = d / 'card.txt'
    state.write_text('|%d|0\n' % free)
    fake = d / 'nvidia-smi'
    fake.write_text('#!/bin/bash\nIFS="|" read p f rc < %s\ncase "$*" in *compute-apps*) for x in $p; do echo $x; done;; *) echo $f;; esac\n' % state)
    os.chmod(str(fake), 0o755)
    (d / 'FIT_EXIT.json').write_text('never opened')
    raw = json.dumps(dict(release='stand-in', seed=20261006, code_manifest_sha256=sha(waiter.code_manifest()),
                          card={'rule': 'ours_absent_free', 'min_free_mib': 27536}, segments=segments)).encode()
    rel = d / 'RELEASE/R.json'
    rel.write_bytes(raw)
    Path(str(rel) + '.sha256').write_text(sha(raw) + '  R.json\n')
    cfg = json.dumps(dict(seed=20261006, gpu_uuid=GPU, fit_exit=str(d / 'FIT_EXIT.json'), release=str(rel), work=str(d / 'work'), poll_seconds=.5, max_polls=polls,
                          nvidia_smi=str(fake), python=sys.executable, output_root=str(SETS), allow_no_process=False, sample_seconds=2)).encode()
    (d / 'config.json').write_bytes(cfg)
    return d, [sys.executable, '-B', '-s', str(CODE / 'waiter.py'), str(d / 'config.json'), sha(cfg)]


def chain(tag, **first):
    a = dict(CACHE, segment='actions', seed=20261006, device='cpu', reference=str(ref), reference_seal_sha256=seal(ref), output=str(SETS / (tag + '_s0')), **P6)
    m = dict(MOD, ledger=a['output'], ledger_seal_sha256='SEAL_OF_SEGMENT_0')
    z = dict(m, segment='zero_gates', output=str(SETS / (tag + '_s1')))
    q = dict(m, segment='positive', zero_gates=z['output'], zero_gates_seal_sha256='SEAL_OF_SEGMENT_1')
    return [dict(a, **first), z, dict(q, method='N1', amplitude_index=0, output=str(SETS / (tag + '_s2'))),
            dict(q, method='N2', amplitude_index=0, output=str(SETS / (tag + '_s3')))]


def events(d):
    return [json.loads(x) for x in (d / 'work/events.jsonl').read_text().splitlines()]


def run(cmd):
    r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return r.returncode, r.stdout.decode()


def take_and_free(d):
    """Another user's process takes the card while segment 1 runs and shrinks 5 s after that segment has ended."""
    until = time.monotonic() + 300
    while not (d / 'work/params_01_zero_gates.json').exists() and time.monotonic() < until:
        time.sleep(.2)
    (d / 'card.txt').write_text('1|9000|0\n')
    while [e['kind'] for e in events(d)].count('segment_end') < 2 and time.monotonic() < until:
        time.sleep(.2)
    time.sleep(5)
    (d / 'card.txt').write_text('1|27536|0\n')


d, cmd = scene('w01', chain('w01'))
helper = threading.Thread(target=take_and_free, args=(d,), daemon=True)
helper.start()
rc, text = run(cmd)
helper.join(400)
ev = events(d)
ends = [i for i, e in enumerate(ev) if e['kind'] == 'segment_end']
check('w01_chain_of_four', rc == 0 and len(ends) == 4 and all((SETS / ('w01_s%d' % i) / 'SEAL.json').is_file() for i in range(4)), '' if rc == 0 else text[-900:])
between = [e['card_holds'] for e in ev[ends[1]:ends[2]] if e['kind'] == 'state'] if len(ends) > 2 else []
check('w02_card_taken_between_segments_waits', between == [False, True], str(between))
if rc == 0:
    s = [seal(SETS / ('w01_s%d' % i)) for i in range(2)]
    later = {'ledger_seal_sha256': s[0], 'zero_gates_seal_sha256': s[1]}
    check('w03_filled_digests', [e['filled'] for e in ev if e['kind'] == 'segment_start'] == [{}, {'ledger_seal_sha256': s[0]}, later, later])
    a, b = ([np.load(str(f))['trajectory'].tobytes() for f in sorted((x / 'share').glob('*.npz'))] for x in (SETS / 'w01_s2', made['N1', 0]))
    check('w04_same_predictions_as_the_direct_run', len(a) == 4 and a == b)
d, cmd = scene('w10', chain('w10')[1:], polls=4)
rc, text = run(cmd)
check('w10_seal_of_a_later_segment_is_no_release', rc == 7 and 'launch' not in [e['kind'] for e in events(d)] and 'does not come before' in events(d)[1]['release'])
d, cmd = scene('w11', chain('w11', reference=str(ref_2mm), reference_seal_sha256=seal(ref_2mm)))
rc, text = run(cmd)
rc2, text2 = run(cmd)
check('w11_failed_gate_stops_the_chain', rc == 1 and events(d)[-1]['kind'] == 'stopped' and not (SETS / 'w11_s1').exists() and rc2 != 0 and 'FileExistsError' in text2)
d, cmd = scene('w12', chain('w12'), free=27535, polls=4)
rc, text = run(cmd)
check('w12_one_mib_below_only_waits', rc == 7 and not (SETS / 'w12_s0').exists())
for f in sorted(CODE.rglob('*.py')):
    print('CODE', sha(f.read_bytes()), f.relative_to(CODE).as_posix())
print('RESULT', 'PASS' if all(ok) else 'FAIL', '%d/%d' % (sum(ok), len(ok)))
