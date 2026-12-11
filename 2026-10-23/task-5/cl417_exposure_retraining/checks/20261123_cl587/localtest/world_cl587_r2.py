"""CL587 local test: one case of mx_replication_241.sh inside its own user, mount and PID namespace (WSL only; nothing runs on 241).

Started by wsl_run_cl587.sh as root of a new user namespace, after the driver put private tmpfs at /home, /mnt, /tmp, /var/tmp, /dev/shm and
/run, made / read-only and bound the harness read-only at /mnt/harness.  This script builds synthetic run folders of M_X at the three WD paths
the script reads (step and exposure rows, events, sample manifest, lineage, pickled stand-in checkpoints), a stand-in interpreter at the env's
python path (a venv over /usr/bin/python3 that sees the system numpy, with a stand-in torch whose load() unpickles and whose Tensor class lives
in module torch), and a stand-in nvidia-smi; makes every tmpfs read-only; then pipes the script's exact bytes into bash --noprofile --norc -s,
as ssh_log.py delivers them, and prints one OBS line.  No process imitates a daemon, a watcher or the entry.

r2: runs mx_replication_241_r2.sh with the cases of cases_cl587_r2.json; adds v2_ck_unloadable_epoch (that checkpoint file holds bytes that
are not a pickle).  Supersedes world_cl587.py, which stays.

usage: python3 -I -B world_cl587_r2.py CASE   (inside the namespace)   |   python3 -I -B world_cl587_r2.py --list"""
import hashlib, json, os, pickle, subprocess, sys

HARNESS = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HARNESS, 'cases_cl587_r2.json'), encoding='utf-8') as f:
    CASES = json.load(f)['cases']
if sys.argv[1] == '--list':
    print('\n'.join(c['name'] for c in CASES))
    sys.exit(0)
case = [c for c in CASES if c['name'] == sys.argv[1]][0]
H = '/home/thsxw/cl417_exposure'
ENVDIR = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128'
SITE = ENVDIR + '/lib/python3.10/site-packages'
RUNS = {'v1': (H + '/mx/runtime', 'cl417-mx-s20261007-v1', 10, [1, 2]),
        'b1': (H + '/smoke/mx_b1/runtime', 'cl417-mx-smokeb1-s20261007-v1', 3, []),
        'v2': (H + '/mx_r2/runtime', 'cl417-mx-s20261007-v2', 15, [1, 2, 3])}
TORCH_STUB = '''import pickle
__version__ = '0.0-standin-cl587'


class Tensor:
    def __init__(self, arr):
        self._a = arr

    def detach(self):
        return self

    def cpu(self):
        return self

    def contiguous(self):
        return self

    def numpy(self):
        return self._a

    @property
    def dtype(self):
        return 'torch.' + str(self._a.dtype)

    @property
    def shape(self):
        return tuple(self._a.shape)


def load(path, map_location=None, weights_only=None):
    with open(path, 'rb') as f:
        return pickle.load(f)
'''


def put(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'xb') as f:
        f.write(data if isinstance(data, bytes) else data.encode())


put(ENVDIR + '/pyvenv.cfg', 'home = /usr/bin\ninclude-system-site-packages = true\nversion = 3.10.12\n')
os.makedirs(ENVDIR + '/bin')
os.symlink('/usr/bin/python3', ENVDIR + '/bin/python')
put(SITE + '/torch/__init__.py', TORCH_STUB)
put('/mnt/fakebin/nvidia-smi', '#!/bin/bash\necho "| NVIDIA-SMI stand-in for the CL587 local test |"\n')
os.chmod('/mnt/fakebin/nvidia-smi', 0o755)
sys.path.insert(0, SITE)
import numpy as np  # noqa: E402  (system numpy, as the stand-in venv sees it)
import torch  # noqa: E402  (the stand-in above)


def step_row(i):
    return {'epoch': i // 4 + 1, 'batch_idx': i % 4, 'global_step': i + 1, 'loss_dtype': 'float32', 'loss_hex': '%08x' % (0x3f000000 + i),
            'lr_hex': ['0x1.0624dd2f1a9fcp-10'], 'scheduler_states': [{'last_epoch': i // 4, '_step_count': i // 4 + 1}], 'indices_count': 4}


def exposure_row(i):
    return {'epoch': i // 4 + 1, 'batch_idx': i % 4, 'global_step': i + 1, 'indices': [4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3]}


def checkpoint(e, tag, rid, name):
    w = np.arange(6, dtype=np.float32) * e
    if tag == 'v2' and case.get('v2_ck_tensor_change_epoch') == e:
        w = w + np.float32(1e-7)
    meta = {'binding_config_sha256': 'b' * 64, 'manifest_sha256': 'd' * 64, 'source_sha256': 'c' * 64, 'seed': 20261007,
            'run_id': tag + '-run', 'branch_id': 'b-' + tag, 'root_id': rid, 'checkpoint_name': name,
            'resume_origin': None if tag == 'v1' else {'epoch': 0}, 'epoch_completed': e, 'at_epoch_boundary': True, 'global_step': 4 * e,
            'lr_hex': ['0x1p-10']}
    if tag == 'v2' and case.get('v2_ck_binding_change_epoch') == e:
        meta['binding_config_sha256'] = '9' * 64
    return {'state_dict': {'w': torch.Tensor(w)},
            'optimizer_states': [{'state': {0: {'exp_avg': torch.Tensor(np.full(6, 0.5 * e, dtype=np.float32)),
                                                'step': torch.Tensor(np.array(4.0 * e, dtype=np.float32))}},
                                  'param_groups': [{'lr': 0.001, 'betas': (0.9, 0.999), 'params': [0]}]}],
            'lr_schedulers': [{'last_epoch': e, 'milestones': {10: 1}}], 'epoch': e - 1, 'global_step': 4 * e,
            'cl89_rng': {'python': (3, tuple(range(5)), None), 'numpy': ('MT19937', np.arange(6, dtype=np.uint32), 0, 0, 0.0),
                         'torch': torch.Tensor(np.zeros(8, dtype=np.uint8)), 'loader_generator': torch.Tensor(np.ones(8, dtype=np.uint8))},
            'cl89_meta': meta, 'pytorch-lightning_version': '2.6.6', 'loops': {'fit_loop': {'epoch_progress': {'total': {'ready': e}}}},
            'callbacks': {}}


for tag, (wd, rid, nrows, epochs) in RUNS.items():
    if tag == 'v1' and case.get('no_v1'):
        continue
    root = '%s/%s' % (wd, rid)
    run = '%s/runs/%s' % (root, hashlib.sha256(tag.encode()).hexdigest()[:32])
    steps = [step_row(i) for i in range(nrows)]
    expo = [exposure_row(i) for i in range(nrows)]
    seeded = {'kind': 'seeded', 'seed': 20261007, 'python_state_sha256': 'a' * 64, 'numpy_state_sha256': '1' * 64, 'torch_state_sha256': '2' * 64}
    if tag == 'v1':
        if 'v1_step_change_row' in case:
            steps[case['v1_step_change_row']]['loss_hex'] = 'ffffffff'
        if 'v1_exposure_change_row' in case:
            expo[case['v1_exposure_change_row']]['indices'][0] += 1000
        if 'v1_seeded_change' in case:
            seeded[case['v1_seeded_change']] = '0' * 64
    tail = '{"epoch": 3, "batch_idx": 2' if tag == 'v1' else ''
    put(run + '/step_log_rank0.jsonl', ''.join(json.dumps(r) + '\n' for r in steps) + tail)
    put(run + '/exposure_rank0.jsonl', ''.join(json.dumps(r) + '\n' for r in expo) + tail)
    events = [{'kind': 'run_start_marker', 'tag': tag}, seeded,
              {'kind': 'dataset_built', 'manifest_sha256': 'd' * 64, 'samples': 60},
              {'kind': 'shuffle_trace', 'numpy_state_before_build': 'e' * 64,
               'calls': [{'caller': 'base_dataset.py:528', 'length': 60, 'before': 'e' * 64, 'after': 'f' * 64}], 'problems': []},
              {'kind': 'sampler_record', 'tag': tag}]
    put(run + '/run_events.jsonl', ''.join(json.dumps(r) + '\n' for r in events))
    put(run + '/sample_manifest.jsonl', ''.join(json.dumps({'record_key': 'k%d' % i}) + '\n' for i in range(5)))
    lineage = [{'kind': 'run_start', 'run_id': tag + '-run', 'root_id': rid}]
    for e in epochs:
        name = 'epoch=%03d-b-%s.ckpt' % (e, tag)
        path = '%s/checkpoints/%s' % (root, name)
        data = pickle.dumps(checkpoint(e, tag, rid, name))
        if tag == 'v2' and case.get('v2_ck_unloadable_epoch') == e:
            data = b'not a pickle: stand-in for a checkpoint that cannot be loaded\n'
        put(path, data)
        lineage.append({'kind': 'checkpoint_complete', 'run_id': tag + '-run', 'root_id': rid, 'branch_id': 'b-' + tag, 'epoch': e,
                        'global_step': 4 * e, 'checkpoint_path': path, 'checkpoint_sha256': hashlib.sha256(data).hexdigest()})
    put(root + '/RUN_LINEAGE.jsonl', ''.join(json.dumps(r) + '\n' for r in lineage))

for m in ('/home', '/mnt', '/tmp', '/var/tmp', '/dev/shm', '/run'):
    subprocess.run(['/usr/bin/mount', '-o', 'remount,bind,ro', m], check=True)
mounts = [ln.split()[1] + ':' + ln.split()[3].split(',')[0] for ln in open('/proc/self/mounts')
          if ln.split()[1] in ('/', '/home', '/mnt', '/tmp', '/var/tmp', '/dev/shm', '/run', '/mnt/harness')]
with open(os.path.join(HARNESS, 'mx_replication_241_r2.sh'), 'rb') as f:
    script = f.read()
env = {'PATH': '/mnt/fakebin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin', 'HOME': '/home/thsxw', 'LANG': 'C.UTF-8', 'SHELL': '/bin/bash'}
r = subprocess.run(['/bin/bash', '--noprofile', '--norc', '-s'], input=script, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env,
                   cwd='/home/thsxw', timeout=300)
print('OBS ' + json.dumps({'case': case['name'], 'rc': r.returncode, 'stdout': r.stdout.decode('utf-8', 'replace'),
                           'stderr': r.stderr.decode('utf-8', 'replace'), 'mounts_in_order': mounts}, sort_keys=True), flush=True)
