"""One extra read-only check requested by the user (does not change the poller's rhythm): nvidia-smi, the
driver's /proc state (same start_ticks identity as the poller), and whether D_PARENT_RECEIPT.json exists.
Opens no product or ledger file, writes nothing on the server, sends no signal. Runs once; no retry."""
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
SCRIPT = r'''
import json, os, subprocess, time
C = '/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL65_h5_batch0006_r2'
out = {'t_ns': time.time_ns(), 'nvidia_smi': subprocess.run(['nvidia-smi'], capture_output=True, text=True).stdout}
try:
    raw = open('/proc/%d/stat' % DRIVER_PID).read(); rest = raw[raw.rfind(')') + 2:].split()
    out['driver'] = {'pid': DRIVER_PID, 'alive': int(rest[19]) == START_TICKS, 'state': rest[0], 'ppid': int(rest[1]),
                     'start_ticks': int(rest[19])}
except OSError as exc:
    out['driver'] = {'pid': DRIVER_PID, 'alive': False, 'error': repr(exc)}
out['receipt_exists'] = os.path.exists(C + '/D_PARENT_RECEIPT.json')
print(json.dumps(out))
'''
if (HERE / 'SSH_EXIT.json').exists():
    raise SystemExit('already run once')
launch = [json.loads(l) for l in (HERE.parents[1] / 'launch/stdout.jsonl').read_text(encoding='utf-8').splitlines()]
started = next(r for r in launch if r['kind'] == 'driver_started')
script = SCRIPT.replace('DRIVER_PID', str(started['pid'])).replace('START_TICKS', str(started['stat']['start_ticks']))
start = datetime.datetime.now(datetime.timezone.utc).isoformat()
cp = subprocess.run(SSH + [REMOTE], input=script.encode(), capture_output=True, timeout=120)
(HERE / 'stdout.json').write_bytes(cp.stdout)
(HERE / 'stderr.raw').write_bytes(cp.stderr)
result = {'local_start_utc': start, 'local_end_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
          'exit_code': cp.returncode, 'stderr_bytes': len(cp.stderr), 'stdin_sha256': hashlib.sha256(script.encode()).hexdigest(),
          'attempts': 1}
(HERE / 'SSH_EXIT.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
res = json.loads(cp.stdout) if cp.returncode == 0 and cp.stdout.strip() else {}
print(json.dumps({**result, 'server_t_ns': res.get('t_ns'), 'driver': res.get('driver'),
                  'receipt_exists': res.get('receipt_exists')}, indent=1))
