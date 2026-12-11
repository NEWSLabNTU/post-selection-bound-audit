"""Local read-only observer: one short read-only SSH every INTERVAL seconds (>= 10 min) until the driver's
receipt exists, the driver is gone, or 10.5 h have passed since launch. Sends no signal, retries nothing."""
import datetime
import json
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
SSH = ['ssh', '-i', r'C:\Users\12254\.ssh\id_ed25519', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
       '-o', r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts', '-o', 'HostKeyAlgorithms=ssh-ed25519',
       '-o', 'ConnectTimeout=15', 'thsxw@10.4.42.243']
REMOTE = '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -'
INTERVAL = int(sys.argv[1]) if len(sys.argv) > 1 else 1800
assert INTERVAL >= 600
LIMIT = 10.5 * 3600
POLL = r'''
import json, os, subprocess, time
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
C = P + '/runtime/task_CL65_h5_batch0006_r2'
O = P + '/data/h5/train-s02-batch-0006-autobot-full-r2'
out = {'t_ns': time.time_ns()}
out['nvidia_smi'] = subprocess.run(['nvidia-smi'], capture_output=True, text=True).stdout[-1500:]
pid = DRIVER_PID
try:
    raw = open('/proc/%d/stat' % pid).read(); rest = raw[raw.rfind(')') + 2:].split()
    out['driver'] = {'alive': int(rest[19]) == START_TICKS, 'state': rest[0], 'ppid': int(rest[1])}
except OSError:
    out['driver'] = {'alive': False}
log = C + '/driver.stdout.log'
data = open(log, 'rb').read() if os.path.exists(log) else b''
lines = data.decode('utf-8', 'replace').splitlines()
out['driver_log'] = {'bytes': len(data), 'lines': len(lines), 'non_heartbeat_tail': [l for l in lines if 'heartbeat' not in l][-12:],
                     'last_line': lines[-1] if lines else None}
out['driver_stderr_bytes'] = os.path.getsize(C + '/driver.stderr.log') if os.path.exists(C + '/driver.stderr.log') else None
out['receipt_exists'] = os.path.exists(C + '/D_PARENT_RECEIPT.json')
out['control_listing'] = sorted((n, os.path.getsize(os.path.join(C, n))) for n in os.listdir(C)) if os.path.isdir(C) else None
out['product_listing'] = sorted((n, os.path.getsize(os.path.join(O, n))) for n in os.listdir(O)) if os.path.isdir(O) else None
print(json.dumps(out))
'''


def main():
    launch = [json.loads(l) for l in (HERE.parent / 'launch/stdout.jsonl').read_text(encoding='utf-8').splitlines()]
    started = next(r for r in launch if r['kind'] == 'driver_started')
    script = POLL.replace('DRIVER_PID', str(started['pid'])).replace('START_TICKS', str(started['stat']['start_ticks']))
    t_launch = started['t_ns'] / 1e9
    n = len(list(HERE.glob('poll_*.json')))
    while True:
        time.sleep(INTERVAL)
        n += 1
        t = datetime.datetime.now(datetime.timezone.utc).isoformat()
        try:
            cp = subprocess.run(SSH + [REMOTE], input=script.encode(), capture_output=True, timeout=300)
            row = {'poll': n, 'local_utc': t, 'exit_code': cp.returncode, 'stderr': cp.stderr.decode('utf-8', 'replace')[-1000:],
                   'result': json.loads(cp.stdout) if cp.returncode == 0 and cp.stdout.strip() else None}
        except Exception as exc:
            row = {'poll': n, 'local_utc': t, 'error': repr(exc), 'result': None}
        (HERE / ('poll_%02d.json' % n)).write_text(json.dumps(row, indent=1), encoding='utf-8')
        res = row['result'] or {}
        print(json.dumps({'poll': n, 'driver': res.get('driver'), 'receipt': res.get('receipt_exists'),
                          'last': (res.get('driver_log') or {}).get('last_line', '')[:300]}), flush=True)
        if res.get('receipt_exists') or res.get('driver', {}).get('alive') is False or time.time() - t_launch > LIMIT:
            break


if __name__ == '__main__':
    main()
