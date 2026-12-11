"""CL65 r2 read-only preflight (user-requested): SHA of the three UniTraj files the kalman_difficulty conclusion
rests on, under the root this run uses, against the local copies / v0.49 plan.json external_sources bindings.
Also confirms the r2 product/control/code paths do not exist. Writes nothing on the server. No retry."""
import datetime
import hashlib
import json
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
SSH = ['ssh', '-i', r'C:\Users\12254\.ssh\id_ed25519', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
       '-o', r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts', '-o', 'HostKeyAlgorithms=ssh-ed25519',
       '-o', 'ConnectTimeout=15', 'thsxw@10.4.42.243']
REMOTE = '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -'
ROOT = '/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch'
EXPECTED = {'unitraj/models/autobot/autobot.py': 'ab3e1f1ef9b6859536c90eb6d817a854dd25780f3cc9b27f86cf0c22cb24a431',
            'unitraj/models/base_model/base_model.py': '86ff41e6f2826fa075c4543ca590658ca7c0792dd1d7b20f5e3424c15fde2e65',
            'unitraj/datasets/common_utils.py': 'f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a'}
SCRIPT = r'''
import hashlib, json, os, subprocess
print(json.dumps({'kind': 'nvidia_smi', 'stdout': subprocess.run(['nvidia-smi'], capture_output=True, text=True).stdout}))
ROOT = %r
for rel in %r:
    p = os.path.join(ROOT, rel)
    data = open(p, 'rb').read()
    print(json.dumps({'kind': 'file', 'path': p, 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}))
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
for p in (P + '/data/h5/train-s02-batch-0006-autobot-full-r2', P + '/runtime/task_CL65_h5_batch0006_r2',
          P + '/code/task_CL65_h5_batch0006_r2'):
    print(json.dumps({'kind': 'absent_check', 'path': p, 'exists': os.path.lexists(p)}))
''' % (ROOT, sorted(EXPECTED))
if (HERE / 'SSH_EXIT.json').exists():
    raise SystemExit('already run once')
start = datetime.datetime.now(datetime.timezone.utc).isoformat()
cp = subprocess.run(SSH + [REMOTE], input=SCRIPT.encode(), capture_output=True, timeout=300)
(HERE / 'stdout.jsonl').write_bytes(cp.stdout)
(HERE / 'stderr.raw').write_bytes(cp.stderr)
rows = [json.loads(l) for l in cp.stdout.decode().splitlines()]
files = {r['path'][len(ROOT) + 1:]: r['sha256'] for r in rows if r['kind'] == 'file'}
match = {rel: files.get(rel) == sha for rel, sha in EXPECTED.items()}
absent = {r['path']: not r['exists'] for r in rows if r['kind'] == 'absent_check'}
result = {'local_start_utc': start, 'local_end_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
          'exit_code': cp.returncode, 'stderr_bytes': len(cp.stderr), 'stdin_sha256': hashlib.sha256(SCRIPT.encode()).hexdigest(),
          'observed': files, 'expected': EXPECTED, 'match': match, 'all_match': all(match.values()) and len(files) == 3,
          'paths_absent': absent, 'all_absent': all(absent.values()) and len(absent) == 3, 'attempts': 1}
(HERE / 'SSH_EXIT.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
print(json.dumps({k: result[k] for k in ('exit_code', 'observed', 'match', 'all_match', 'paths_absent', 'all_absent')}, indent=1))
