"""Single read-only SSH run for CL v0.61 stage 0 (1.3 / 1.4 / old HELD root). No retry."""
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
INDEX = Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_D_v0_7_first_batch_limited_plan'
             r'\morning_readback_v0_1\results\batch_index.json')


def sha(b): return hashlib.sha256(b).hexdigest()


if (HERE / 'SSH_EXIT.json').exists():
    raise SystemExit('already executed once; no retry')
raw_index = INDEX.read_bytes()
assert sha(raw_index) == '062ad7d36c087175406615e4b3169a6de340beb159382199dff8dceeb3176843'
index = json.loads(raw_index)
first = [{'path': a['path'], 'sha256': a['sha256']} for a in index['artifacts'] if '/scenarios/' in a['path']]
assert len(first) == 1416
request = {'first_batch': first, 'batch_index_sha256': sha(raw_index)}
script = ('REQUEST = ' + json.dumps(request) + '\n').encode() + (HERE / 'remote_readonly_pass.py').read_bytes()
(HERE / 'stdin.py').write_bytes(script)
start = datetime.datetime.now(datetime.timezone.utc).isoformat()
(HERE / 'SSH_START.json').write_text(json.dumps({'local_start_utc': start, 'stdin_sha256': sha(script),
                                                 'remote_command': REMOTE}, indent=2), encoding='utf-8')
with open(HERE / 'stdout.jsonl', 'wb') as out, open(HERE / 'stderr.raw', 'wb') as err:
    cp = subprocess.run(SSH + [REMOTE], input=script, stdout=out, stderr=err, timeout=5400)
data = (HERE / 'stdout.jsonl').read_bytes()
(HERE / 'SSH_EXIT.json').write_text(json.dumps({
    'local_start_utc': start, 'local_end_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'exit_code': cp.returncode, 'stdout_bytes': len(data), 'stdout_sha256': sha(data),
    'stderr_bytes': (HERE / 'stderr.raw').stat().st_size, 'stdin_sha256': sha(script), 'attempts': 1}, indent=2),
    encoding='utf-8')
print(cp.returncode, len(data))
