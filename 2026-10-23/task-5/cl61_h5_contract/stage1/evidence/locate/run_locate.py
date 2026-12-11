"""Local side of the single read-only localisation SSH (user-approved 2026-10-27). No retry."""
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
    raise SystemExit('already run once')
ver = json.loads((HERE.parent / 'final/files/product/verification.json').read_text(encoding='utf-8'))
script = ('import json\nREF = json.loads(%r)\n' % json.dumps(ver['reference_signature'])).encode() + (HERE / 'remote_locate.py').read_bytes()
start = datetime.datetime.now(datetime.timezone.utc).isoformat()
cp = subprocess.run(SSH + [REMOTE], input=script, capture_output=True, timeout=3600)
(HERE / 'stdout.jsonl').write_bytes(cp.stdout)
(HERE / 'stderr.raw').write_bytes(cp.stderr)
(HERE / 'SSH_EXIT.json').write_text(json.dumps({
    'local_start_utc': start, 'local_end_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'exit_code': cp.returncode, 'stdin_sha256': hashlib.sha256(script).hexdigest(),
    'stdout_sha256': hashlib.sha256(cp.stdout).hexdigest(), 'stderr_bytes': len(cp.stderr), 'attempts': 1}, indent=2),
    encoding='utf-8')
print(cp.returncode, len(cp.stdout), cp.stderr[:1500].decode('utf-8', 'replace'))
