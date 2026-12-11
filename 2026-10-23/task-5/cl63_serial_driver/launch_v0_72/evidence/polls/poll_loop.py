"""CL v0.72 local read-only observer.  Every INTERVAL s (>= 1800 by the v0.72 prompt) one short read-only SSH reads
progress.jsonl, the driver's /proc state, the driver log tail and listings; writes poll_NN.json here.  It exits (so
the session is woken to report) as soon as progress.jsonl has more lines than at its start, the driver is gone, or
LIMIT_H hours have passed.  Sends no signal, writes nothing on the server, retries nothing.
argv: [interval_s] [limit_hours]"""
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
LIMIT_H = float(sys.argv[2]) if len(sys.argv) > 2 else 6.0
assert INTERVAL >= 1800
POLL = r'''
import json, os, subprocess, time
C = '/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL72_h5_serial'
out = {'t_ns': time.time_ns()}
out['nvidia_smi'] = subprocess.run(['nvidia-smi'], capture_output=True, text=True).stdout[-1200:]
pid = DRIVER_PID
try:
    raw = open('/proc/%d/stat' % pid).read(); rest = raw[raw.rfind(')') + 2:].split()
    out['driver'] = {'alive': int(rest[19]) == START_TICKS, 'state': rest[0], 'ppid': int(rest[1]), 'sid': int(rest[3])}
except OSError:
    out['driver'] = {'alive': False}
prog = C + '/progress.jsonl'
out['progress'] = [json.loads(l) for l in open(prog).read().splitlines()] if os.path.exists(prog) else []
logs = sorted(n for n in os.listdir(C) if n.startswith('driver-') and n.endswith('.stdout.log'))
if logs:
    lines = open(os.path.join(C, logs[-1]), 'rb').read().decode('utf-8', 'replace').splitlines()
    out['driver_log'] = {'name': logs[-1], 'lines': len(lines), 'last': lines[-1][-2000:] if lines else None,
                         'non_heartbeat_tail': [l[-1500:] for l in lines if '"heartbeat"' not in l][-10:]}
errs = sorted(n for n in os.listdir(C) if n.startswith('driver-') and n.endswith('.stderr.log'))
out['driver_stderr_bytes'] = {n: os.path.getsize(os.path.join(C, n)) for n in errs}
out['control_listing'] = sorted(os.listdir(C))
batches = []
for b in sorted(os.listdir(C)):
    d = os.path.join(C, b)
    if os.path.isdir(d):
        for r in sorted(os.listdir(d)):
            batches.append([b, r, sorted(os.listdir(os.path.join(d, r)))])
out['batch_dirs'] = batches[-3:]
h5 = '/mnt/disk1/thsxw/unitraj_av2_v1/data/h5'
out['products'] = {}
for n in sorted(os.listdir(h5)):
    if n.endswith('-autobot-full') and not n.startswith('train-s02-batch-0006'):
        d = os.path.join(h5, n)
        out['products'][n] = sorted((f, os.path.getsize(os.path.join(d, f))) for f in os.listdir(d))
print(json.dumps(out))
'''


def main():
    launch = [json.loads(l) for l in (HERE.parent / 'launch/stdout.jsonl').read_text(encoding='utf-8').splitlines() if l.startswith('{')]
    started = next(r for r in launch if r['kind'] == 'driver_started')
    script = POLL.replace('DRIVER_PID', str(started['pid'])).replace('START_TICKS', str(started['stat']['start_ticks']))
    n = len(list(HERE.glob('poll_*.json')))
    baseline = None
    t0 = time.time()
    while time.time() - t0 < LIMIT_H * 3600:
        time.sleep(INTERVAL)
        n += 1
        t = datetime.datetime.now(datetime.timezone.utc).isoformat()
        try:
            cp = subprocess.run(SSH + [REMOTE], input=script.encode(), capture_output=True, timeout=300)
            res = json.loads(cp.stdout) if cp.returncode == 0 and cp.stdout.strip() else None
            row = {'poll': n, 'local_utc': t, 'exit_code': cp.returncode, 'stderr': cp.stderr.decode('utf-8', 'replace')[-1000:],
                   'result': res}
        except Exception as exc:
            row = {'poll': n, 'local_utc': t, 'error': repr(exc), 'result': None}
        (HERE / ('poll_%03d.json' % n)).write_text(json.dumps(row, indent=1), encoding='utf-8')
        res = row['result']
        if res is None:
            continue
        lines = len(res['progress'])
        if baseline is None:
            baseline = int(sys.argv[3]) if len(sys.argv) > 3 else lines
        if lines > baseline or not res['driver']['alive']:
            print(json.dumps({'poll': n, 'progress_lines': lines, 'driver_alive': res['driver']['alive'],
                              'last_progress': res['progress'][-1] if res['progress'] else None}))
            return
    print(json.dumps({'poll': n, 'limit_reached_hours': LIMIT_H}))


if __name__ == '__main__':
    main()
