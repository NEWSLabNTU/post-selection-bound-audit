"""Rehearsal of the later P7 segments on 241: CPU, invented windows and a stand-in model only, no real checkpoint, no GPU.
rehearse_p7g.py ROOT(new) CODE(p7g) CONFIG_DIR CODE_OF_THE_INPUT_GATES(p7f) HANDOVER(folder)"""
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

ROOT, CODE, CONFIGS, OLD, HAND = (Path(x) for x in sys.argv[1:6])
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
INDEX = H.save_cache(ROOT / 'action_cache', [WIN[k] for k in ORDER],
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
        gap, p = torch.zeros(60, 1), self.m(x * .1)
        if b == SIZE:
            gap[FROM:TO] = GAP
            p = p.roll(ROLL, 1)
        return dict(predicted_trajectory=self.a(x).view(b, 6, 60, 5) + gap, predicted_probability=p)
'''


def landing(name, seed=7, gap=0., size=0, steps=(0, 60), roll=0, config='configs/run.json'):
    """A stand-in P6 folder; with gap, batches of exactly `size` rows come out shifted: an invented batch effect."""
    files = ROOT / name / 'files'
    put(files / 'source/unitraj/models/base_model/base_model.py', b'import torch\n\n\nclass BaseModel(torch.nn.Module):\n    pass\n')
    put(files / 'source/unitraj/models/wayformer/wayformer.py', MODEL.replace('GAP', repr(gap)).replace('SIZE', str(size)).replace('FROM', str(steps[0])).replace('TO', str(steps[1])).replace('ROLL', str(roll)).encode())
    put(files / 'source/unitraj/configs/config.yaml', (CONFIGS / 'config.yaml').read_bytes())
    put(files / 'source/unitraj/configs/method/wayformer.yaml', (CONFIGS / 'wayformer.yaml').read_bytes())
    put(files / config, b'{"stand_in": true}')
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
                checkpoint_sha256=by['checkpoint/last.ckpt'], config=config, config_sha256=by[config]), state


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
CACHE = dict(windows=7, min_free_disk_bytes=10 ** 9, action_cache=str(ROOT / 'action_cache'), action_cache_index_sha256=INDEX)


def reference(tag, p6):
    return program('ref_xy30.py', tag, dict(REF, **p6))


def actions(tag, p6, ref, **over):
    return program('action_ledger.py', tag, dict(dict(CACHE, segment='actions', seed=20261006, device='cpu', reference=str(ref),
                                                      reference_seal_sha256=seal(ref), **p6), **over))


# ---- segment 2 and its R gate
ref = must('a00_reference', reference('ref', P6))
import waiter  # noqa: E402
sys.path.insert(0, str(HAND))
GPU = 'GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'
real, _ = landing('p6/s06', config='configs/womd-s20261006-v1-application-corrected.json')
card = ROOT / 'card.txt'
card.write_text('1|27535|0\n')
fake = ROOT / 'nvidia-smi'
fake.write_text('#!/bin/bash\nIFS="|" read p f rc < %s\ncase "$*" in *compute-apps*) for x in $p; do echo $x; done;; *) echo $f;; esac\n' % card)
os.chmod(str(fake), 0o755)
session = 'wfp7_rehearsal_g%s_' % ROOT.parent.name[-2:] + 's%s'
def until(test, seconds=300):
    end = time.monotonic() + seconds
    while not test() and time.monotonic() < end:
        time.sleep(.1)
    return test()


# ---- segment 1 under the other allocator: the first waiter is locked out, the new one starts once
import make_seg1x_release as X  # noqa: E402
FIRST = HAND.parent / 'p7'


def switch(tag, fit, launched=False):
    """A root with the first waiter armed as on 241; then the switch script."""
    r = ROOT / tag
    shutil.copytree(str(FIRST), str(r / 'code_s06'))
    (r / 'RELEASE').mkdir()
    (r / 'sets').mkdir()
    man = b''.join(('%s  %s\n' % (sha(f.read_bytes()), f.relative_to(r / 'code_s06').as_posix())).encode() for f in sorted((r / 'code_s06').rglob('*.py')))
    (r / 'code_s06/CODE_MANIFEST.sha256').write_bytes(man)
    if fit:
        (r / 'FIT.json').write_text('x')
    p = dict(REF, output=str(r / 'sets/s06_reference_xy30'), **real)
    rel = dict(release='first', seed=20261006, code_manifest_sha256=sha(man), card=dict(rule='ours_absent_free', min_free_mib=27536), segments=[p])
    raw = json.dumps(rel).encode()
    (r / 'RELEASE/RELEASE_P7_S06.json').write_bytes(raw)
    (r / 'RELEASE/RELEASE_P7_S06.json.sha256').write_text(sha(raw) + '  RELEASE_P7_S06.json\n')
    cfg = dict(seed=20261006, gpu_uuid=GPU, fit_exit=str(r / 'FIT.json'), release=str(r / 'RELEASE/RELEASE_P7_S06.json'), work=str(r / 'waiter_s06'), poll_seconds=1, max_polls=300,
               nvidia_smi=str(fake), python=sys.executable, output_root=str(r / 'sets'))
    (r / 'first.json').write_text(json.dumps(cfg))
    first = subprocess.Popen([sys.executable, '-B', '-s', str(r / 'code_s06/waiter.py'), str(r / 'first.json'), sha((r / 'first.json').read_bytes())], stdout=subprocess.DEVNULL)
    until(lambda: (r / 'waiter_s06/events.jsonl').is_file() and len((r / 'waiter_s06/events.jsonl').read_text().splitlines()) > 1)
    if launched:
        until(lambda: 'launch' in (r / 'waiter_s06/events.jsonl').read_text())
    site = dict(root=str(r), python=sys.executable, poll_seconds=1, settle_seconds=6, session=session % tag, manifest=sha(man), old_waiter='waiter_s06')
    files = X.build(rel, cfg, 22800, site)
    for n, b in files.items():
        (ROOT / (tag + '_' + n)).write_bytes(b)
    got = subprocess.run(['bash', str(ROOT / (tag + '_switch_241.sh'))], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return r, first, got.returncode, got.stdout.decode()


def kinds(path):
    return [json.loads(x)['kind'] for x in path.read_text().splitlines()]


card.write_text('1|22799|0\n')
r, first, rc, text = switch('seg1a', fit=False)
check('s01_switch_places_and_arms', rc == 0 and 'STOP' not in text and 'PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True' in text, text[-700:] if rc or 'STOP' in text else '')
(r / 'FIT.json').write_text('x')
time.sleep(5)
check('s02_one_mib_below_waits', 'launch' not in kinds(r / 'waiter_s06_x/events.jsonl'))
card.write_text('1|32000|0\n')                           # now both thresholds hold: only the new waiter may start
until(lambda: (r / 'waiter_s06_x/EXIT.json').is_file())
time.sleep(5)
check('s03_new_waiter_sealed_segment_1', read(r / 'waiter_s06_x/EXIT.json')['status'] == 'completed' and (r / 'sets/s06_reference_xy30/SEAL.json').is_file())
check('s04_first_waiter_never_started', 'launch' not in kinds(r / 'waiter_s06/events.jsonl') and first.poll() is None)
os.rename(str(r / 'RELEASE/RELEASE_P7_S06.json.first_waiter'), str(r / 'RELEASE/RELEASE_P7_S06.json'))
os.rename(str(r / 'RELEASE/RELEASE_P7_S06.json.sha256.first_waiter'), str(r / 'RELEASE/RELEASE_P7_S06.json.sha256'))
before = seal(r / 'sets/s06_reference_xy30')
until(lambda: first.poll() is not None, 60)
check('s05_second_lock_the_output_folder', first.poll() == 1 and seal(r / 'sets/s06_reference_xy30') == before)
r, first, rc, text = switch('seg1b', fit=True, launched=True)               # the first waiter is already running segment 1
check('s06_switch_refuses_after_a_launch', rc == 2 and 'STOP' in text and not (r / 'waiter_s06_x').exists(), text[-160:].replace(chr(10), ' '))
check('s07_the_first_waiter_then_finishes_alone', first.wait(300) == 0 and (r / 'sets/s06_reference_xy30/SEAL.json').is_file())
r, first, rc, text = switch('seg1c', fit=True)               # either the first waiter launched before the move, or it never does: one set in both cases
new = (r / 'waiter_s06_x').exists()
until(lambda: (r / ('waiter_s06_x' if new else 'waiter_s06') / 'EXIT.json').is_file())
check('s08_one_waiter_only_whatever_the_moment', ('launch' in kinds(r / 'waiter_s06/events.jsonl')) != new and (rc == 0) == new and (r / 'sets/s06_reference_xy30/SEAL.json').is_file(),
      'rc %d, new waiter %s' % (rc, new))
for f in sorted(FIRST.rglob('*.py')):
    print('CODE', sha(f.read_bytes()), f.relative_to(FIRST).as_posix())
print('RESULT', 'PASS' if all(ok) else 'FAIL', '%d/%d' % (sum(ok), len(ok)))
