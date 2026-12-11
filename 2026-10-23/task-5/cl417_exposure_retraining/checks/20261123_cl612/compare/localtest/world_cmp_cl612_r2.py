"""r2 (supersedes world_cmp_cl612.py, which stays with its record cmp_local_01): reads cases_cmp_cl612_r2.json; more run options for the
review's cases (records/review_01, judges F1-F4, F9): rid (the identity folder's name), dup_rows (epochs that get a second
checkpoint_complete row whose file is absent), extra_identity (a second identity folder with an epoch-1 row whose file is absent),
events_garbage (a complete run_events line that is not JSON), gs_extra (added to every lineage row's global_step).  Read r2 for r1 below.

CL612 local test: one case of cmp_v3v2_cl612_241.sh or cmp_smoke_cl612_241.sh inside its own user, mount and PID namespace (WSL only;
nothing runs on 241).  The method and stand-ins are those of world_cl587_r2.py / world_compare_cl602.py: synthetic run folders at the WD
paths the script reads (step and exposure rows, events, sample manifest, lineage, pickled stand-in checkpoints), a stand-in interpreter at
the env's python path (a venv over /usr/bin/python3 seeing the system numpy, with a stand-in torch whose load() unpickles), a stand-in
nvidia-smi; every tmpfs read-only; the script's exact bytes piped into bash --noprofile --norc -s; one OBS line.

usage: python3 -I -B world_cmp_cl612.py CASE   (inside the namespace)   |   python3 -I -B world_cmp_cl612.py --list"""
import hashlib, json, os, pickle, subprocess, sys

HARNESS = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HARNESS, 'cases_cmp_cl612_r2.json'), encoding='utf-8') as f:  # r2
    CASES = json.load(f)['cases']
if sys.argv[1] == '--list':
    print('\n'.join(c['name'] for c in CASES))
    sys.exit(0)
case = [c for c in CASES if c['name'] == sys.argv[1]][0]
H = '/home/thsxw/cl417_exposure'
ENVDIR = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128'
SITE = ENVDIR + '/lib/python3.10/site-packages'
PER_EPOCH = 4137
PLACES = {'v3': (H + '/mx_r3/runtime', 'cl417-mx-s20261007-v3', 'a' * 64), 'v2': (H + '/mx_r2/runtime', 'cl417-mx-s20261007-v2', 'b' * 64),
          'b2': (H + '/smoke/my_r3_b2/runtime', 'cl417-my-smokeb2-s20261007-v3', 'a' * 64),
          'b3': (H + '/smoke/my_r3_b3/runtime', 'cl417-my-smokeb3-s20261007-v3', 'a' * 64),
          'my': (H + '/my_r3/runtime', 'cl417-my-s20261007-v3', 'b' * 64)}
SCRIPT = {'v3v2': 'cmp_v3v2_cl612_241.sh', 'smoke': 'cmp_smoke_cl612_241.sh'}[case['script']]
TORCH_STUB = '''import pickle
__version__ = '0.0-standin-cl612'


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
put('/mnt/fakebin/nvidia-smi', '#!/bin/bash\necho "| NVIDIA-SMI stand-in for the CL612 local test |"\n')
os.chmod('/mnt/fakebin/nvidia-smi', 0o755)
sys.path.insert(0, SITE)
import numpy as np  # noqa: E402
import torch  # noqa: E402


def step_row(i):
    return {'epoch': i // PER_EPOCH + 1, 'batch_idx': i % PER_EPOCH, 'global_step': i + 1, 'loss_dtype': 'float32', 'loss_hex': '%08x' % (0x3f000000 + i),
            'lr_hex': ['0x1.0624dd2f1a9fcp-10'], 'scheduler_states': [{'last_epoch': i // PER_EPOCH, '_step_count': i // PER_EPOCH + 1}], 'indices_count': 128}


def exposure_row(i):
    return {'epoch': i // PER_EPOCH + 1, 'batch_idx': i % PER_EPOCH, 'global_step': i, 'rank': 0, 'indices': [4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3]}


def checkpoint(e, tag, rid, name, binding, change):
    meta = {'binding_config_sha256': binding, 'manifest_sha256': 'd' * 64, 'source_sha256': 'c' * 64, 'seed': 20261007,
            'run_id': tag + '-run', 'branch_id': 'b-' + tag, 'root_id': rid, 'checkpoint_name': name, 'resume_origin': None,
            'epoch_completed': e, 'at_epoch_boundary': True, 'global_step': PER_EPOCH * e, 'lightning_current_epoch': e - 1,
            'scheduler_last_epoch': [e], 'lr_hex': ['0x1p-10']}
    meta.update(change or {})
    return {'state_dict': {'w': torch.Tensor(np.arange(6, dtype=np.float32) * e)},
            'optimizer_states': [{'state': {0: {'exp_avg': torch.Tensor(np.full(6, 0.5 * e, dtype=np.float32)),
                                                'step': torch.Tensor(np.array(float(PER_EPOCH * e), dtype=np.float32))}},
                                  'param_groups': [{'lr': 0.00075, 'betas': (0.9, 0.999), 'params': [0]}]}],
            'lr_schedulers': [{'last_epoch': e, 'milestones': {10: 1}}], 'epoch': e - 1, 'global_step': PER_EPOCH * e,
            'cl89_rng': {'python': (3, tuple(range(5)), None), 'numpy': ('MT19937', np.arange(6, dtype=np.uint32), 0, 0, 0.0),
                         'torch': torch.Tensor(np.zeros(8, dtype=np.uint8)), 'loader_generator': torch.Tensor(np.ones(8, dtype=np.uint8)),
                         'cuda': [torch.Tensor(np.full(8, 2, dtype=np.uint8))]},
            'cl89_meta': meta, 'pytorch-lightning_version': '2.6.6', 'loops': {'fit_loop': {'epoch_progress': {'total': {'ready': e}}}},
            'callbacks': {}}


for tag, spec in case['runs'].items():
    wd, rid, binding = PLACES[tag]
    rid = spec.get('rid', rid)  # r2
    root = '%s/%s' % (wd, rid)
    if spec.get('extra_identity'):  # r2: a second identity folder in the same runtime
        other = '%s/%s' % (wd, spec['extra_identity'])
        put(other + '/RUN_LINEAGE.jsonl', json.dumps({'kind': 'run_start', 'run_id': 'other-run', 'root_id': spec['extra_identity']}) + '\n' +
            json.dumps({'kind': 'checkpoint_complete', 'run_id': 'other-run', 'root_id': spec['extra_identity'], 'branch_id': 'b-other', 'epoch': 1,
                        'global_step': PER_EPOCH, 'checkpoint_path': other + '/checkpoints/absent.ckpt', 'checkpoint_sha256': '0' * 64}) + '\n')
    if spec.get('no_runs'):
        os.makedirs(root)
        continue
    run = '%s/runs/%s' % (root, hashlib.sha256(tag.encode()).hexdigest()[:32])
    steps = [step_row(i) for i in range(spec['rows'])]
    expo = [exposure_row(i) for i in range(spec['rows'])]
    if 'step_change_row' in spec:
        steps[spec['step_change_row']]['loss_hex'] = 'ffffffff'
    end = '{"epoch": 9, "batch_idx": 1' if spec.get('tail') else ''
    put(run + '/step_log_rank0.jsonl', ''.join(json.dumps(r) + '\n' for r in steps) + end)
    put(run + '/exposure_rank0.jsonl', ''.join(json.dumps(r) + '\n' for r in expo) + end)
    events = [{'kind': 'seeded', 'seed': 20261007, 'python_state_sha256': 'a' * 64, 'numpy_state_sha256': '1' * 64, 'torch_state_sha256': '2' * 64},
              {'kind': 'dataset_built', 'manifest_sha256': 'd' * 64, 'samples': 529498},
              {'kind': 'shuffle_trace', 'numpy_state_before_build': 'e' * 64,
               'calls': [{'caller': 'base_dataset.py:528', 'length': 60, 'before': 'e' * 64, 'after': 'f' * 64}], 'problems': []}]
    if tag in ('v3', 'my'):
        events.append({'kind': 'initial_state_recorded', 'param_bytes_sha256': '5' * 64})
    put(run + '/run_events.jsonl', ''.join(json.dumps(r) + '\n' for r in events) + ('not json\n' if spec.get('events_garbage') else ''))  # r2
    put(run + '/sample_manifest.jsonl', ''.join(json.dumps({'record_key': 'k%d' % i}) + '\n' for i in range(5)))
    lineage = [{'kind': 'run_start', 'run_id': tag + '-run', 'root_id': rid}]
    rows_for = spec.get('lineage_rows', spec['ckpt'])
    for e in spec['ckpt']:
        name = 'epoch=%03d-b-%s.ckpt' % (e, tag)
        path = '%s/checkpoints/%s' % (root, name)
        data = pickle.dumps(checkpoint(e, tag, rid, name, binding, (spec.get('meta_change') or {}).get(str(e))))
        recorded = hashlib.sha256(data).hexdigest()
        if spec.get('tamper_file_epoch') == e:
            data = data + b'\x00'
        put(path, data)
        if e in rows_for:
            lineage.append({'kind': 'checkpoint_complete', 'run_id': tag + '-run', 'root_id': rid, 'branch_id': 'b-' + tag, 'epoch': e,
                            'global_step': PER_EPOCH * e + spec.get('gs_extra', 0), 'checkpoint_path': path, 'checkpoint_sha256': recorded})
        if e in spec.get('dup_rows', []):  # r2: registered twice, the second file absent
            lineage.append({'kind': 'checkpoint_complete', 'run_id': tag + '-run', 'root_id': rid, 'branch_id': 'b-' + tag, 'epoch': e,
                            'global_step': PER_EPOCH * e, 'checkpoint_path': path + '.second', 'checkpoint_sha256': '0' * 64})
    put(root + '/RUN_LINEAGE.jsonl', ''.join(json.dumps(r) + '\n' for r in lineage))

for m in ('/home', '/mnt', '/tmp', '/var/tmp', '/dev/shm', '/run'):
    subprocess.run(['/usr/bin/mount', '-o', 'remount,bind,ro', m], check=True)
mounts = [ln.split()[1] + ':' + ln.split()[3].split(',')[0] for ln in open('/proc/self/mounts')
          if ln.split()[1] in ('/', '/home', '/mnt', '/tmp', '/var/tmp', '/dev/shm', '/run', '/mnt/harness')]
with open(os.path.join(HARNESS, SCRIPT), 'rb') as f:
    script = f.read()
env = {'PATH': '/mnt/fakebin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin', 'HOME': '/home/thsxw', 'LANG': 'C.UTF-8', 'SHELL': '/bin/bash'}
r = subprocess.run(['/bin/bash', '--noprofile', '--norc', '-s'], input=script, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env,
                   cwd='/home/thsxw', timeout=600)
print('OBS ' + json.dumps({'case': case['name'], 'script': SCRIPT, 'rc': r.returncode, 'stdout': r.stdout.decode('utf-8', 'replace'),
                           'stderr': r.stderr.decode('utf-8', 'replace'), 'mounts_in_order': mounts}, sort_keys=True), flush=True)
