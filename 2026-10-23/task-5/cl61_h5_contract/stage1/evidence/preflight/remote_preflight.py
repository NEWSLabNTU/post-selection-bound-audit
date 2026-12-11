"""CL62 stage-1 read-only preflight (stdin to python -B -I -S -). Writes no server file.
Collects the SHAs/paths the stage-1 plan binds, the ledger status (RPC 'status', read-only),
user-manager lingering, and the absence of the product / control / code directories."""
import hashlib
import json
import os
import subprocess
import sys
import time

P = '/mnt/disk1/thsxw/unitraj_av2_v1'
B6 = P + '/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0006'
E = P + '/code/task_D_batch6_recovery_v0_5/E'


def emit(kind, **kw):
    sys.stdout.write(json.dumps({'kind': kind, 't_ns': time.time_ns(), **kw}, default=str) + '\n')
    sys.stdout.flush()


def run(argv):
    cp = subprocess.run(argv, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=120)
    return {'argv': argv, 'returncode': cp.returncode, 'stdout': cp.stdout, 'stderr': cp.stderr}


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def info(path):
    try:
        s = os.lstat(path)
        return {'path': path, 'exists': True, 'bytes': s.st_size, 'sha256': sha(path) if os.path.isfile(path) else None}
    except FileNotFoundError:
        return {'path': path, 'exists': False}


emit('nvidia_smi', **run(['nvidia-smi']))
emit('python', executable=sys.executable, version=sys.version)
user = run(['id', '-un'])['stdout'].strip()
emit('login', show_user=run(['loginctl', 'show-user', user]), sessions=run(['loginctl', 'list-sessions', '--no-legend']),
     logind_conf=[l for l in open('/etc/systemd/logind.conf').read().splitlines() if 'KillUser' in l or 'Linger' in l],
     linger_file=os.path.exists('/var/lib/systemd/linger/' + user),
     user_manager=run(['systemctl', '--user', 'is-system-running']))
plan_raw = open(B6 + '/e_runtime_plan.json', 'rb').read()
plan = json.loads(plan_raw)
batch = [b for b in plan['batches'] if b['batch_id'] == 'train-s02-batch-0006'][0]
emit('sample_runtime_plan', sha256=hashlib.sha256(plan_raw).hexdigest(), python=plan['python'], unitraj=plan['unitraj'],
     read_config=plan['read_config'], code_sha256=plan['code_sha256'], ledger_config=plan['ledger_config'],
     a_targets=batch['a_targets'], scene_manifest=batch['scene_manifest'], conversion_binding=batch['conversion_binding'],
     dataset_mapping=batch['dataset_mapping'], scenario_root=batch['scenario_root'], batch_index=batch['batch_index'])
paths = [B6 + '/scenes/index/' + n for n in ('scene_manifest.json', 'conversion_binding.json', 'dataset_mapping.pkl',
                                            'production_manifest.json')]
paths += [B6 + '/recovered_index.result.json', B6 + '/autobot_sample/0.h5', B6 + '/autobot_sample/file_list.pkl',
          plan['read_config']['path'], batch['a_targets']['path']]
paths += [E + '/' + n for n in ('run_dynamic_autobot_sample.py', 'corrected_target_gate.py', 'frozen_sample_expectations.py',
                                'reservation_semantics_v1.py', 'native_h5_ledger_adapter.py', 'ledger_client.py',
                                'external_approval_contract.py')]
root = plan['unitraj']['root']
paths += [root + '/unitraj/datasets/base_dataset.py', root + '/unitraj/datasets/autobot_dataset.py',
          P + '/code/task_C_cross_stage_ledger_v1_2/cross_stage_ledger.py',
          P + '/code/task_D_batch6_recovery_v0_5/C/cross_stage_ledger.py',
          P + '/configs/task_C_cross_stage_ledger_v1_0/production.json']
emit('bindings', files=[info(p) for p in paths])
emit('absent_checks', paths=[info(p) for p in (P + '/data/h5/train-s02-batch-0006-autobot-full',
                                               P + '/runtime/task_CL62_h5_batch0006',
                                               P + '/code/task_CL62_h5_batch0006')])
sys.path.insert(0, E)
from ledger_client import LedgerClient  # socket-only client, no SQLite import
cfg = json.load(open(P + '/configs/task_C_cross_stage_ledger_v1_0/production.json'))
status = LedgerClient(cfg['endpoint']).status()
emit('ledger_status', status=status, non_terminal=[r for r in status['reservations'] if r['state'] not in ('COMMITTED', 'CLOSED_RESIDUAL')])
v = os.statvfs(P)
emit('statvfs', free=v.f_bavail * v.f_frsize)
emit('done')
