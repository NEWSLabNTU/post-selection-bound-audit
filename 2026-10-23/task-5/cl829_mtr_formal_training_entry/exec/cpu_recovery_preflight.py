"""Read-only preflight via the same wrapper and interpreter as the CPU stages."""
import contextlib
import hashlib
import importlib.util
import json
import sys

from run_durable_cpu_job import DiscardConsole, HERE, HOSTS, PYTHONS, ROOTS, T5, WRAPPERS


REMOTE = r'''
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
'''


def main():
    host, = sys.argv[1:]
    nodes = {'241': 'newslab-server-241', '243': 'newslab-server243'}
    old_paths = {'241': 'womd_attribution_completed_241', '243': 'nuplan_membership_completed_243'}
    stored = HERE / 'records' / old_paths[host] / 'source_exit.json'
    sha = hashlib.sha256(stored.read_bytes()).hexdigest()
    directory = HERE / 'records' / ('cpu_recovery_preflight_' + host)
    directory.mkdir()
    request = directory / 'request_source.sh'
    command = ("nvidia-smi || exit $?\n"
               "env CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 "
               f"nice -n 19 ionice -c3 {PYTHONS[host]} -I -B - {host} {ROOTS[host]} {nodes[host]} {PYTHONS[host]} {sha}"
               " <<'CL829_PREFLIGHT'\n" + REMOTE + "\nCL829_PREFLIGHT\n")
    with request.open('x', encoding='utf-8', newline='\n') as out:
        out.write(command)
    relative, expected = WRAPPERS[host]
    wrapper_file = T5 / relative
    if hashlib.sha256(wrapper_file.read_bytes()).hexdigest() != expected:
        raise ValueError('Wrapper identity differs')
    module_spec = importlib.util.spec_from_file_location('cl829_preflight_wrapper', wrapper_file)
    wrapper = importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(wrapper)
    wrapper.LOG = directory / 'ssh_log'
    sys.argv = [str(wrapper_file), HOSTS[host], '--script', str(request), '--timeout', '75']
    with contextlib.redirect_stdout(DiscardConsole()), contextlib.redirect_stderr(DiscardConsole()):
        result = wrapper.main()
    log = wrapper.LOG / ('0001_' + HOSTS[host])
    print((log / 'stderr.txt').read_text(encoding='utf-8'), end='')
    for line in (log / 'stdout.txt').read_text(encoding='utf-8').splitlines():
        if 'EXPECTED' in line or line.startswith(('PREFLIGHT ', 'CPU_RECOVERY_PREFLIGHT_PASS ')):
            print(line)
    meta = json.loads((log / 'meta.json').read_bytes())
    if result or meta['rc'] != 0:
        raise RuntimeError('CPU preflight did not pass')


if __name__ == '__main__':
    main()
