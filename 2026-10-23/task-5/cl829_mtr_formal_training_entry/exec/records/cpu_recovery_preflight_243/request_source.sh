nvidia-smi || exit $?
env CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 nice -n 19 ionice -c3 /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - 243 /mnt/disk1/thsxw/mtr_formal_243 newslab-server243 /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python 3d2d7edf47af241da656099b5d43110d00fb054b926b3ba71515a8e0fd831f68 <<'CL829_PREFLIGHT'

import hashlib, json, os, subprocess, sys
from datetime import datetime
from pathlib import Path
import h5py, numpy, sklearn
from sklearn.cluster import KMeans
from threadpoolctl import threadpool_info

host, root, node, interpreter, exit_sha = sys.argv[1:]
root = Path(root)
def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1048576), b''):
            h.update(block)
    return h.hexdigest()

jobs = ('womd_membership_prepare_v1', 'womd_membership_full_v1') if host == '241' else ()
jobs += ('cluster_prepare_v1', 'cluster_extract_v1', 'cluster_fit_a_v1', 'cluster_fit_b_v1',
         'cluster_compare_v1', 'cluster_explicit_fit_a_v1', 'cluster_explicit_fit_b_v1', 'cluster_compare_explicit_v1')
targets = [root / 'cluster_v1', *(root / 'jobs' / tag for tag in jobs)]
if host == '241':
    targets += [root / 'membership_build_v1', root / 'membership_v1']
control = root / 'cpu_transport_retry_control_v1'
old = control / 'exit.json'
status = json.loads(old.read_bytes())
fuser = subprocess.run(['fuser', str(control / 'stdout.txt')], capture_output=True)
expected = [(os.uname().nodename, node), (sys.executable, interpreter), (str(root.resolve(strict=True)), str(root)),
            (os.environ.get('CUDA_VISIBLE_DEVICES'), ''), (os.nice(0), 19),
            (subprocess.check_output(['ionice', '-p', str(os.getpid())], text=True).strip(), 'idle'),
            (sys.dont_write_bytecode, True), (sys.flags.isolated, 1), (sklearn.__version__, '1.7.2'),
            (numpy.__version__, '2.2.6'), (sha(old), exit_sha), (status['exit_code'], 0),
            (fuser.returncode, 1), (bool(fuser.stdout or fuser.stderr), False),
            ([str(path) for path in targets if os.path.lexists(path)], []),
            ([item['num_threads'] for item in threadpool_info() if item['num_threads'] != 1], [])]
if os.path.lexists(root / 'jobs') and (root / 'jobs').resolve(strict=True) != root / 'jobs':
    raise ValueError('Jobs path resolves outside its exact location')
if host == '241':
    expected += [(sha(Path('/home/thsxw/cl722_supp06_20261129/training_identity_disclosure/summary.json')),
                  '99d19184db1967d98183e1f8f1772b08b1f676e081663fd8488281ac41238544')]
else:
    expected += [(sha(root / 'nuplan_membership_spec.json'), '0d06f58ae729b21299c19cac499536c949c51dd654bb0cd9ba7944cd6d57fb55'),
                 (sha(root / 'membership_transport_retry_v1/complete.json'), 'dacd43f8364519de8e523c821d0ec30175559fd736b4ed3342f6a07084862bbe')]
for observed, wanted in expected:
    print('PREFLIGHT', json.dumps({'observed': observed, 'expected': wanted}), flush=True)
    if observed != wanted:
        raise ValueError('Preflight mismatch')
print('CPU_RECOVERY_PREFLIGHT_PASS', json.dumps({'host': host, 'time': datetime.now().astimezone().isoformat(),
      'h5py': h5py.__version__, 'kmeans': KMeans(n_clusters=64).get_params(),
      'pools': threadpool_info(), 'free_bytes': os.statvfs(root).f_bavail * os.statvfs(root).f_frsize}), flush=True)

CL829_PREFLIGHT
