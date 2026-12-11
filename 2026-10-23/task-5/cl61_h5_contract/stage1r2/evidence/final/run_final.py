"""Local side of the final read-only retrieval; unpacks fetched files under ./files/. No retry."""
import base64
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
if (HERE / 'SSH_EXIT.json').exists():
    raise SystemExit('already retrieved once')
script = (HERE / 'remote_final.py').read_bytes()
start = datetime.datetime.now(datetime.timezone.utc).isoformat()
cp = subprocess.run(SSH + [REMOTE], input=script, capture_output=True, timeout=1800)
(HERE / 'stdout.jsonl').write_bytes(cp.stdout)
(HERE / 'stderr.raw').write_bytes(cp.stderr)
(HERE / 'SSH_EXIT.json').write_text(json.dumps({
    'local_start_utc': start, 'local_end_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'exit_code': cp.returncode, 'stdout_sha256': hashlib.sha256(cp.stdout).hexdigest(), 'stderr_bytes': len(cp.stderr),
    'stdin_sha256': hashlib.sha256(script).hexdigest(), 'attempts': 1}, indent=2), encoding='utf-8')
for line in cp.stdout.decode('utf-8').splitlines():
    row = json.loads(line)
    if row['kind'] == 'file':
        data = base64.b64decode(row['b64'])
        assert hashlib.sha256(data).hexdigest() == row['sha256']
        sub = 'control' if row['root'].endswith('task_CL65_h5_batch0006_r2') else 'product'
        (HERE / 'files' / sub).mkdir(parents=True, exist_ok=True)
        (HERE / 'files' / sub / row['name']).write_bytes(data)
print(cp.returncode, len(cp.stdout), cp.stderr[:1000].decode('utf-8', 'replace'))
