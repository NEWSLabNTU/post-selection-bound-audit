"""Local side of the single CL65 r2 launch SSH. No retry."""
import base64
import datetime
import hashlib
import json
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
S1 = HERE.parents[1]
S0_CODE = S1.parent / 'stage0' / 'code'
R2_FILES = ('stage1_driver.py', 'supervisor.py', 'verify_full_h5.py')
SSH = ['ssh', '-i', r'C:\Users\12254\.ssh\id_ed25519', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
       '-o', r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts', '-o', 'HostKeyAlgorithms=ssh-ed25519',
       '-o', 'ConnectTimeout=15', 'thsxw@10.4.42.243']
REMOTE = '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -'


def sha(b): return hashlib.sha256(b).hexdigest()


if (HERE / 'SSH_EXIT.json').exists():
    raise SystemExit('already launched once; no retry')
cfg_raw = (S1 / 'evidence/config/stage1r2_config.json').read_bytes()
cfg = json.loads(cfg_raw)
files = {}
for name, digest in cfg['code_sha256'].items():
    path = (S1 / 'code' / name) if name in R2_FILES else (S0_CODE / name)
    data = path.read_bytes()
    assert sha(data) == digest, name
    files[name] = {'b64': base64.b64encode(data).decode(), 'sha256': digest}
payload = {'code_dir': cfg['code_dir'], 'control_dir': cfg['control_dir'], 'output_root': cfg['output_root'],
           'python': cfg['python'], 'code_files': files, 'config': {'b64': base64.b64encode(cfg_raw).decode(), 'sha256': sha(cfg_raw)}}
script = ('PAYLOAD = %s\n' % json.dumps(payload)).encode() + (HERE / 'remote_launch.py').read_bytes()
(HERE / 'stdin.sha256').write_text(sha(script))
start = datetime.datetime.now(datetime.timezone.utc).isoformat()
cp = subprocess.run(SSH + [REMOTE], input=script, capture_output=True, timeout=300)
(HERE / 'stdout.jsonl').write_bytes(cp.stdout)
(HERE / 'stderr.raw').write_bytes(cp.stderr)
(HERE / 'SSH_EXIT.json').write_text(json.dumps({
    'local_start_utc': start, 'local_end_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'exit_code': cp.returncode, 'stdin_sha256': sha(script), 'stdout_sha256': sha(cp.stdout),
    'stderr_bytes': len(cp.stderr), 'config_sha256': sha(cfg_raw), 'attempts': 1}, indent=2), encoding='utf-8')
print(cp.returncode)
for line in cp.stdout.decode('utf-8', 'replace').splitlines():
    row = json.loads(line)
    if row['kind'] != 'nvidia_smi':
        print(json.dumps(row)[:3000])
print(cp.stderr.decode('utf-8', 'replace')[:2000])
