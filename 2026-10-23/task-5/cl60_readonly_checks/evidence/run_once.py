"""Single read-only SSH run for CL v0.60. SSH list copied from task_CL_v0_50_memory_compare_resume/deploy_once.py."""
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


def sha(b): return hashlib.sha256(b).hexdigest()


script = (HERE / 'remote_readonly_probe.py').read_bytes()
if (HERE / 'SSH_EXIT.json').exists():
    raise SystemExit('already executed once; no retry')
start = datetime.datetime.now(datetime.timezone.utc).isoformat()
(HERE / 'SSH_START.json').write_text(json.dumps({'local_start_utc': start, 'script_sha256': sha(script),
                                                 'remote_command': REMOTE, 'ssh_argv': SSH}, indent=2), encoding='utf-8')
cp = subprocess.run(SSH + [REMOTE], input=script, capture_output=True, timeout=900)
(HERE / 'stdout.jsonl').write_bytes(cp.stdout)
(HERE / 'stderr.raw').write_bytes(cp.stderr)
(HERE / 'SSH_EXIT.json').write_text(json.dumps({
    'local_start_utc': start, 'local_end_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'exit_code': cp.returncode, 'stdout_bytes': len(cp.stdout), 'stdout_sha256': sha(cp.stdout),
    'stderr_bytes': len(cp.stderr), 'stderr_sha256': sha(cp.stderr), 'script_sha256': sha(script),
    'attempts': 1}, indent=2), encoding='utf-8')
print(cp.returncode, len(cp.stdout), cp.stderr[:2000].decode('utf-8', 'replace'))
