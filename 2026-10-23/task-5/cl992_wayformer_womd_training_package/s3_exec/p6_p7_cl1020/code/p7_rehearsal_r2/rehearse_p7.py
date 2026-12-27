"""P7 rehearsal on 241 with stand-ins only: rehearse_p7.py ROOT (new folder) CODE (p7 code) CONFIG_DIR REAL_CACHE REAL_SHA
No real checkpoint, no GPU, no process signalled.  The last case reads the real P5 cache (history and map only)."""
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

ROOT, CODE, CONFIGS, REAL, REAL_SHA = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4], sys.argv[5]
sys.path.insert(0, str(CODE))
import verify_seal  # noqa: E402
import waiter  # noqa: E402

GPU = 'GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'
MODEL = '''import torch
from unitraj.models.base_model.base_model import BaseModel


class Wayformer(BaseModel):
    def __init__(self, config):
        super().__init__()
        assert config['num_modes'] == 6 and config['past_len'] == 21 and config['tx_num_heads'] == 4
        self.a = torch.nn.Linear(40, 6 * 60 * 5)
        self.m = torch.nn.Linear(30, 6)

    def _forward(self, h):
        b = h['ego_in'].shape[0]
        x = self.a(h['agents_in'].mean(dim=(1, 2))) + self.a(h['ego_in'].mean(dim=1))
        return dict(predicted_trajectory=x.view(b, 6, 60, 5), predicted_probability=self.m(h['roads'].mean(dim=(1, 2))))
'''
ok = []


def check(name, good, note=''):
    ok.append(bool(good))
    print('CHECK %-44s %s %s' % (name, 'PASS' if good else 'FAIL', note), flush=True)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def put(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def landing(name, epoch=150, nan=False):
    """A stand-in P6 folder; returns the release parameters that name it."""
    root = ROOT / name
    files = root / 'files'
    put(files / 'source/unitraj/models/base_model/base_model.py', b'import torch\n\n\nclass BaseModel(torch.nn.Module):\n    pass\n')
    put(files / 'source/unitraj/models/wayformer/wayformer.py', MODEL.encode())
    put(files / 'source/unitraj/models/__init__.py', b'raise RuntimeError("package __init__ must not run")\n')
    put(files / 'source/unitraj/configs/config.yaml', (CONFIGS / 'config.yaml').read_bytes())
    put(files / 'source/unitraj/configs/method/wayformer.yaml', (CONFIGS / 'wayformer.yaml').read_bytes())
    put(files / 'configs/run.json', b'{"stand_in": true}')
    torch.manual_seed(7)
    state = {'a.weight': torch.randn(1800, 40), 'a.bias': torch.randn(1800), 'm.weight': torch.randn(6, 30), 'm.bias': torch.randn(6)}
    if nan:
        state['a.bias'][3] = float('nan')
    (files / 'checkpoint').mkdir()
    torch.save({'state_dict': state, 'cl89_meta': {'epoch_completed': epoch}}, str(files / 'checkpoint/last.ckpt'))
    names = sorted(p.relative_to(files).as_posix() for p in files.rglob('*') if p.is_file())
    man = json.dumps(dict(seed=20261006, files=[dict(name=n, sha256=sha((files / n).read_bytes())) for n in names])).encode()
    put(root / 'MANIFEST.json', man)
    by = {r['name']: r['sha256'] for r in json.loads(man)['files']}
    return dict(landing=str(root), landing_manifest_sha256=sha(man), checkpoint='checkpoint/last.ckpt',
                checkpoint_sha256=by['checkpoint/last.ckpt'], config='configs/run.json', config_sha256=by['configs/run.json']), state


def cache(name, ids, future=False):
    rng = np.random.default_rng(3)
    path = ROOT / name
    with h5py.File(str(path), 'x') as h:
        for k in ids:
            g = h.create_group(k)
            g['scenario_id'] = np.bytes_(k)
            g['obj_trajs'] = rng.normal(size=(32, 21, 39)).astype(np.float32)
            g['obj_trajs_mask'] = rng.random((32, 21)) > .2
            g['map_polylines'] = rng.normal(size=(384, 30, 29)).astype(np.float32)
            g['map_polylines_mask'] = rng.random((384, 30)) > .2
            g['track_index_to_predict'] = np.int64(0)
            if future:
                g['center_gt_trajs'] = np.zeros((60, 4), np.float32)
    return str(path), sha(path.read_bytes())


ROOT_READY = ROOT.mkdir(parents=True)
IDS = ['9', '10', 'b', 'a', 'Z', 'ab', 'a0', '0f3c'] + ['w%04x' % (i * 7919 % 65536) for i in range(292)]
GOOD, STATE = landing('landing_good')
CACHE, CACHE_SHA = cache('cache_small.h5', IDS)
OUTS = ROOT / 'outputs'
OUTS.mkdir()


def params(tag, base=GOOD, **over):
    return dict(dict(segment='reference', seed=20261006, device='cpu', output=str(OUTS / tag), cache=CACHE, cache_sha256=CACHE_SHA,
                     windows=len(IDS), batch=128, min_free_disk_bytes=10 ** 9, **base), **over)


OURS = {'rule': 'ours_absent_free', 'min_free_mib': 28000}


def scene(tag, exit_there=True, card='', free=30000, rule=None, allow=False, released=True, side=None, code=None, p=None, smi_rc=0, polls=4, seed=20261006):
    """Write one waiter situation; returns (config path, digest, work folder, card state file)."""
    d = ROOT / 'waiter' / tag
    (d / 'RELEASE').mkdir(parents=True)
    state = d / 'card.txt'
    state.write_text('%s|%d|%d' % (card, free, smi_rc))
    fake = d / 'nvidia-smi'
    fake.write_text('#!/bin/bash\nIFS="|" read p f rc < %s\n[ "$rc" = 0 ] || exit "$rc"\ncase "$*" in *pid,used_memory*) for x in $p; do echo "$x, 3706"; done;; *compute-apps*) for x in $p; do echo $x; done;; *) echo $f;; esac\n' % state)
    os.chmod(str(fake), 0o755)
    if exit_there:
        (d / 'FIT_EXIT.json').write_text('never opened')
        os.chmod(str(d / 'FIT_EXIT.json'), 0)
    rel = d / 'RELEASE/RELEASE.json'
    if released:
        raw = json.dumps(dict(release='stand-in', seed=seed, code_manifest_sha256=code or sha(waiter.code_manifest()),
                              card=rule or OURS, segments=[p or params(tag)])).encode()
        rel.write_bytes(raw)
        Path(str(rel) + '.sha256').write_text((side or sha(raw)) + '  RELEASE.json\n')
    cfg = json.dumps(dict(seed=20261006, gpu_uuid=GPU, fit_exit=str(d / 'FIT_EXIT.json'), release=str(rel), work=str(d / 'work'),
                          poll_seconds=0.2, max_polls=polls, nvidia_smi=str(fake), python=sys.executable, output_root=str(OUTS),
                          allow_no_process=allow, sample_seconds=0.5)).encode()
    (d / 'config.json').write_bytes(cfg)
    return d / 'config.json', sha(cfg), d / 'work', state


def start(s):
    return subprocess.run([sys.executable, '-B', '-s', str(CODE / 'waiter.py'), str(s[0]), s[1]], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)


def kinds(s):
    return [json.loads(x)['kind'] for x in (s[2] / 'events.jsonl').read_text().splitlines()]


for tag, kw in (('w01_nothing_there', dict(exit_there=False, released=False)),
                ('w02_exit_but_no_release', dict(released=False)),
                ('w03_release_but_no_exit', dict(exit_there=False)),
                ('w04_foreign_process_rule_no_process', dict(card='1', rule={'rule': 'no_process'}, allow=True)),
                ('w14_no_process_not_enabled', dict(rule={'rule': 'no_process'})),
                ('w05_our_process_rule_ours', dict(card=str(os.getpid()), rule=OURS)),
                ('w06_foreign_free_below', dict(card='1', free=27999, rule=OURS)),
                ('w07_sidecar_mismatch', dict(side='0' * 64)),
                ('w08_release_names_other_code', dict(code='0' * 64)),
                ('w09_release_other_seed', dict(seed=20261007)),
                ('w10_nvidia_smi_fails', dict(smi_rc=9)),
                ('w11_unknown_card_rule', dict(rule={'rule': 'any'})),
                ('w12_output_outside_p7', dict(p=params('x', output=str(ROOT / 'elsewhere')))),
                ('w13_vanished_pid_rule_ours', dict(card='4194303', rule=OURS))):
    s = scene(tag, **kw)
    r = start(s)
    check(tag + '_only_waits', r.returncode == 7 and 'launch' not in kinds(s) and not (OUTS / tag).exists())

s = scene('w20_empty_rule_no_process', polls=50, rule={'rule': 'no_process'}, allow=True)
r = start(s)
check('w20_launches_and_seals', r.returncode == 0 and kinds(s)[-2:] == ['segment_end', 'done'], '' if r.returncode == 0 else r.stdout.decode()[-600:])
out = OUTS / 'w20_empty_rule_no_process'
seal = sha((out / 'SEAL.json').read_bytes())
check('seal_verifies', verify_seal.verify(out, seal) is None)
before = {f.name: sha(f.read_bytes()) for f in out.iterdir()}
r = start(s)
check('same_waiter_again_refuses', r.returncode != 0 and b'FileExistsError' in r.stdout)
par = s[2] / 'params_00_reference.json'
r = subprocess.run([sys.executable, '-B', '-s', str(CODE / 'ref_xy30.py'), str(par), sha(par.read_bytes())], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
check('sealed_segment_again_refuses', r.returncode != 0 and b'FileExistsError' in r.stdout and before == {f.name: sha(f.read_bytes()) for f in out.iterdir()})

# the stored numbers against an independent calculation, through the stored order
rows = [json.loads(x) for x in (out / 'WINDOWS.jsonl').read_text().splitlines()]
expect = [b.decode() for b in sorted(k.encode('utf-8') for k in IDS)]
check('order_is_utf8_bytes_from_zero', [x['scenario_id'] for x in rows] == expect and [x['ordinal'] for x in rows] == list(range(len(IDS))), str(expect[:5]))
xy, pr, t1 = (np.load(str(out / n)) for n in ('xy30.npy', 'probability.npy', 'top1.npy'))
worst = 0.
with h5py.File(CACHE, 'r') as h:
    w = {k: v.double().numpy() for k, v in STATE.items()}
    for i in (0, 1, 127, 128, 299):
        g = h[expect[i]]
        ag = np.concatenate([g['obj_trajs'][()], g['obj_trajs_mask'][()][..., None]], -1).astype(np.float64)
        rd = np.concatenate([g['map_polylines'][()], g['map_polylines_mask'][()][..., None]], -1).astype(np.float64)
        t = (w['a.weight'] @ ag.mean((0, 1)) + w['a.bias'] + w['a.weight'] @ ag[0].mean(0) + w['a.bias']).reshape(6, 60, 5)
        z = w['m.weight'] @ rd.mean((0, 1)) + w['m.bias']
        q = np.exp(z - z.max()) / np.exp(z - z.max()).sum()
        worst = max(worst, np.abs(t[:, :30, :2] - xy[i]).max(), np.abs(q - pr[i]).max())
        worst = max(worst, 1. if int(q.argmax()) != t1[i] else 0.)
check('values_match_independent_calculation', worst < 1e-4, 'max %.2e' % worst)
head = json.loads((out / 'HEADER.json').read_text())
check('same_batches_again_identical', all(head['comparisons']['same_batches_again'][k] for k in ('identical_trajectory', 'identical_probability', 'identical_top1')))
check('one_window_pass_counted', head['comparisons']['one_window_per_batch']['windows'] == len(IDS), json.dumps(head['comparisons']['one_window_per_batch']))

# damaged copies of the sealed folder must fail
for tag, change in (('byte_changed', lambda d: (d / 'xy30.npy').write_bytes((d / 'xy30.npy').read_bytes()[:-1] + b'\x55')),
                    ('file_added', lambda d: (d / 'extra.txt').write_text('x')),
                    ('file_missing', lambda d: os.rename(str(d / 'top1.npy'), str(d.parent / 'moved_top1.npy'))),
                    ('seal_rewritten', lambda d: (d / 'SEAL.json').write_bytes((d / 'SEAL.json').read_bytes() + b' '))):
    d = ROOT / 'damaged' / tag
    d.parent.mkdir(exist_ok=True)
    shutil.copytree(str(out), str(d), copy_function=shutil.copyfile)
    check('seal_copy_intact_' + tag, verify_seal.verify(d, seal) is None)
    change(d)
    check('seal_refuses_' + tag, verify_seal.verify(d, seal) is not None, str(verify_seal.verify(d, seal))[:70])

s = scene('w21_foreign_present_rule_ours', card='1', free=28000, rule=OURS, polls=50)
r21 = start(s)
check('w21_launches_beside_foreign_process', r21.returncode == 0 and (OUTS / 'w21_foreign_present_rule_ours/SEAL.json').is_file())
check('two_runs_same_predictions', all((out / n).read_bytes() == (OUTS / 'w21_foreign_present_rule_ours' / n).read_bytes() for n in ('xy30.npy', 'probability.npy', 'top1.npy', 'WINDOWS.jsonl')))

smp = [json.loads(x) for x in (s[2] / 'samples_00.jsonl').read_text().splitlines()]
check('w21_samples_the_foreign_process', len(smp) >= 2 and all(x['processes'] == [{'pid': 1, 'user': 'root', 'used_mib': '3706'}] and x['free_mib'] == 28000 for x in smp), '%d samples' % len(smp))
dec = [json.loads(x) for x in (s[2] / 'decisions.jsonl').read_text().splitlines()]
check('w21_decisions', [x['result'] for x in dec] == ['holds, one more reading', 'launch'] and all(x['ours'] == 0 and x['free_mib'] == 28000 and x['time'] for x in dec))
for tag, want in (('w01_nothing_there', (0, 30000)), ('w05_our_process_rule_ours', (1, 30000)), ('w06_foreign_free_below', (0, 27999)), ('w10_nvidia_smi_fails', (None, None))):
    dec = [json.loads(x) for x in (ROOT / 'waiter' / tag / 'work/decisions.jsonl').read_text().splitlines()]
    check('one_line_per_decision_' + tag, len(dec) == 4 and all((x['ours'], x['free_mib'], x['result']) == want + ('wait',) for x in dec), json.dumps(dec[0])[:150])
s = scene('w22_busy_then_free', card='1', free=20000, polls=200)
threading.Timer(3, lambda: s[3].write_text('1|30000|0')).start()
r = start(s)
ev = [json.loads(x) for x in (s[2] / 'events.jsonl').read_text().splitlines()]
check('w22_waits_then_launches', r.returncode == 0 and [e['card_holds'] for e in ev if e['kind'] == 'state'] == [False, True])

# failures: recorded, not sealed, not run again
bad_epoch, _ = landing('landing_epoch149', epoch=149)
bad_nan, _ = landing('landing_nan', nan=True)
altered, _ = landing('landing_altered')
(Path(altered['landing']) / 'files/configs/run.json').write_bytes(b'{"stand_in": null}')
FUT, FUT_SHA = cache('cache_future.h5', IDS[:8], future=True)
for tag, p in (('f1_checkpoint_digest', params('f1_checkpoint_digest', checkpoint_sha256='0' * 64)),
               ('f2_epoch_149', params('f2_epoch_149', bad_epoch)), ('f3_nonfinite', params('f3_nonfinite', bad_nan)),
               ('f4_p6_file_altered', params('f4_p6_file_altered', altered)),
               ('f5_future_field', params('f5_future_field', cache=FUT, cache_sha256=FUT_SHA, windows=8)),
               ('f6_window_count', params('f6_window_count', windows=301)), ('f7_cache_digest', params('f7_cache_digest', cache_sha256='0' * 64)),
               ('f8_disk_floor', params('f8_disk_floor', min_free_disk_bytes=10 ** 18))):
    s = scene(tag, p=p, polls=50)
    r = start(s)
    d = OUTS / tag
    again = start(s)
    why = json.loads((d / 'FAILED.json').read_text())['message'] if (d / 'FAILED.json').is_file() else 'no FAILED.json'
    check(tag, r.returncode == 1 and not (d / 'SEAL.json').exists() and kinds(s)[-1] == 'stopped' and kinds(s).count('launch') == 1
          and json.loads((s[2] / 'EXIT.json').read_text())['status'] == 'failed' and again.returncode != 0 and b'FileExistsError' in again.stdout, why[:90])

# the CPU preflight: passes on the good stand-in, refuses a wrong epoch and an altered file
for tag, p, good in (('p1_preflight_good', params('unused1'), True), ('p2_preflight_epoch_149', params('unused2', bad_epoch), False),
                     ('p3_preflight_altered', params('unused3', altered), False)):
    raw = json.dumps(p).encode()
    (ROOT / (tag + '.json')).write_bytes(raw)
    r = subprocess.run([sys.executable, '-B', '-s', str(CODE / 'preflight_cpu.py'), str(ROOT / (tag + '.json')), sha(raw), '8'],
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    check(tag, (r.returncode == 0 and b'PREFLIGHT_PASS' in r.stdout and b'"repeat_identical": true' in r.stdout) == good
          and not Path(p['output']).exists(), '' if good and r.returncode == 0 else r.stdout.decode().strip().splitlines()[-1][:90])

# the real P5 cache, all windows, stand-in weights, CPU
t0 = time.time()
s = scene('full_real_cache', p=params('full_real_cache', cache=REAL, cache_sha256=REAL_SHA, windows=5858), polls=50)
r = start(s)
d = OUTS / 'full_real_cache'
check('full_real_cache', r.returncode == 0 and verify_seal.verify(d, sha((d / 'SEAL.json').read_bytes())) is None
      and len((d / 'WINDOWS.jsonl').read_text().splitlines()) == 5858, 'seconds %.0f' % (time.time() - t0))
if (d / 'HEADER.json').is_file():
    h = json.loads((d / 'HEADER.json').read_text())
    print('FULL', json.dumps(dict(seconds=h['seconds'], comparisons=h['comparisons'])), 'bytes', sum(f.stat().st_size for f in d.iterdir()))
print('CODE_MANIFEST_SHA256', sha(waiter.code_manifest()))
print('RESULT', 'PASS' if all(ok) else 'FAIL', '%d/%d' % (sum(ok), len(ok)))
