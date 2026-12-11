"""CL v0.83.2 C-2 local read-only observer (derived from cl75_driver_v4/stage_c/poll_c.py 45132082; same rules).
Every INTERVAL s (>= 1800) one short read-only SSH reads the v4.1 driver's /proc state (pid and start_ticks from the
launch record evidence/launch/attempt_NN/stdout.jsonl), progress.jsonl, for every batch_end line the BATCH_RECEIPT's
measured block, the driver log tail and stderr size, the ledger by RPC `status` only (non-terminal rows and this run's
tokens), the product listings of the C-2 batches and the dev-v1 residual listing (to see it untouched); writes
evidence/polls/poll_NNN.json.  Exits as soon as progress.jsonl has more lines than BASELINE, the driver is gone, or
LIMIT_H hours have passed.  Sends no signal, writes nothing on the server, retries nothing.
Changed against poll_c.py: the launch record path, the config name, the product filter (batches 2-5, 1 and the dev-v1
residual instead of every *-autobot-full except 6-8).
v0.83.2: the launch record is the stdout of the one launch attempt (launch is one-shot; exactly one attempt dir).
argv: [interval_s] [limit_hours] [baseline_lines] [now]"""
import datetime
import json
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
EV = HERE / 'evidence'
POLLS = EV / 'polls'
SSH = ['ssh', '-i', r'C:\Users\12254\.ssh\id_ed25519', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
       '-o', r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts', '-o', 'HostKeyAlgorithms=ssh-ed25519',
       '-o', 'ConnectTimeout=15', 'thsxw@10.4.42.243']
REMOTE = '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -'
INTERVAL = int(sys.argv[1]) if len(sys.argv) > 1 else 1800
LIMIT_H = float(sys.argv[2]) if len(sys.argv) > 2 else 6.0
BASELINE = int(sys.argv[3]) if len(sys.argv) > 3 else 0
assert INTERVAL >= 1800
POLL = r'''
import json, os, socket, subprocess, time
C = '/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial'
H5 = '/mnt/disk1/thsxw/unitraj_av2_v1/data/h5'
WATCH = ('train-s02-batch-0002-autobot-full', 'train-s02-batch-0003-autobot-full', 'train-s02-batch-0004-autobot-full',
         'train-s02-batch-0005-autobot-full', 'train-s02-batch-0001-autobot-full', 'dev-v1-autobot-full')
out = {'t_ns': time.time_ns()}
out['nvidia_smi'] = subprocess.run(['nvidia-smi'], capture_output=True, text=True).stdout[-1500:]
out['date'] = subprocess.run(['date', '+%Y-%m-%dT%H:%M:%S %Z %z'], capture_output=True, text=True).stdout.strip()
pid = DRIVER_PID
try:
    raw = open('/proc/%d/stat' % pid).read(); rest = raw[raw.rfind(')') + 2:].split()
    out['driver'] = {'alive': int(rest[19]) == START_TICKS, 'state': rest[0], 'ppid': int(rest[1]), 'sid': int(rest[3])}
except OSError:
    out['driver'] = {'alive': False}
prog = C + '/progress.jsonl'
out['progress'] = [json.loads(l) for l in open(prog).read().splitlines()] if os.path.exists(prog) else []
out['measured'] = {}
for p in out['progress']:
    try:
        rx = json.load(open(p['receipt_path']))
        out['measured'][p['batch_id']] = {'measured': rx.get('measured'), 'status': rx.get('status'),
                                          'verification_status': rx.get('verification_status'), 'status_label': rx.get('status_label'),
                                          'ledger_state': rx.get('ledger_state'), 'ledger_errors': rx.get('ledger_errors'),
                                          'failure': rx.get('failure'), 'hold_error': rx.get('hold_error')}
    except Exception as exc:
        out['measured'][p['batch_id']] = {'error': repr(exc)}
logs = sorted(n for n in os.listdir(C) if n.startswith('driver-run-train-s02-batch-0002-') and n.endswith('.stdout.log'))
if logs:
    lines = open(os.path.join(C, logs[-1]), 'rb').read().decode('utf-8', 'replace').splitlines()
    out['driver_log'] = {'name': logs[-1], 'lines': len(lines), 'last': lines[-1][-2000:] if lines else None,
                         'non_heartbeat_tail': [l[-1500:] for l in lines if '"heartbeat"' not in l and '"supervisor_line"' not in l][-12:]}
errs = sorted(n for n in os.listdir(C) if n.startswith('driver-run-train-s02-batch-0002-') and n.endswith('.stderr.log'))
out['driver_stderr'] = {n: {'bytes': os.path.getsize(os.path.join(C, n)),
                            'tail': open(os.path.join(C, n), 'rb').read()[-3000:].decode('utf-8', 'replace')} for n in errs}
out['control_listing'] = sorted(os.listdir(C))
out['products'] = {}
for n in WATCH:
    d = os.path.join(H5, n)
    if os.path.isdir(d):
        out['products'][n] = sorted((f, os.path.getsize(os.path.join(d, f))) for f in os.listdir(d))
try:
    cfg = json.load(open(C + '/serial_config_c2_v4_1.json'))
    ep = cfg['endpoint']
    s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM); s.settimeout(60); s.connect(ep['path'])
    s.sendall(b'{"op": "status"}\n')
    resp = json.loads(s.makefile('rb').readline(64 * 1024 * 1024)); s.close()
    res = (resp.get('result') or {}).get('reservations') or []
    toks = {p.get('token') for p in out['progress']}
    out['ledger'] = {'ok': resp.get('ok'), 'non_terminal': [r for r in res if r.get('state') in ('ACTIVE', 'HELD')],
                     'run_tokens': [r for r in res if r.get('token') in toks],
                     'inflight_unwritten_bytes': (resp.get('result') or {}).get('inflight_unwritten_bytes'),
                     'autobot_h5': ((resp.get('result') or {}).get('stages') or {}).get('autobot_h5')}
except Exception as exc:
    out['ledger'] = {'ok': False, 'error': repr(exc)}
print(json.dumps(out))
'''


def launch_record():
    """driver_started row of the one launch attempt (launch is one-shot, so exactly one attempt dir)."""
    dirs = sorted(p for p in (EV / 'launch').glob('attempt_*') if p.is_dir())
    assert len(dirs) == 1, 'expected exactly one launch attempt, found %s' % [d.name for d in dirs]
    rows = [json.loads(l) for l in (dirs[0] / 'stdout.jsonl').read_text(encoding='utf-8').splitlines() if l.startswith('{')]
    return next(r for r in rows if r['kind'] == 'driver_started')


def main():
    started = launch_record()
    script = POLL.replace('DRIVER_PID', str(started['pid'])).replace('START_TICKS', str(started['stat']['start_ticks']))
    POLLS.mkdir(parents=True, exist_ok=True)
    n = len(list(POLLS.glob('poll_*.json')))
    t0 = time.time()
    first = 'now' not in sys.argv[4:]
    if not first:
        done = sorted(POLLS.glob('poll_*.json'))
        last_ok = max((json.loads(p.read_text(encoding='utf-8'))['local_utc'] for p in done
                       if json.loads(p.read_text(encoding='utf-8')).get('result')), default=None)
        age = (datetime.datetime.now(datetime.timezone.utc) - datetime.datetime.fromisoformat(last_ok)).total_seconds() if last_ok else None
        assert age is None or age >= INTERVAL, 'last successful poll only %s s ago' % age
    while time.time() - t0 < LIMIT_H * 3600:
        if first:
            time.sleep(INTERVAL)
        first = True
        n += 1
        t = datetime.datetime.now(datetime.timezone.utc).isoformat()
        try:
            cp = subprocess.run(SSH + [REMOTE], input=script.encode(), capture_output=True, timeout=300)
            res = json.loads(cp.stdout) if cp.returncode == 0 and cp.stdout.strip() else None
            row = {'poll': n, 'local_utc': t, 'exit_code': cp.returncode, 'stderr': cp.stderr.decode('utf-8', 'replace')[-1000:],
                   'result': res}
        except Exception as exc:
            row = {'poll': n, 'local_utc': t, 'error': repr(exc), 'result': None}
        (POLLS / ('poll_%03d.json' % n)).write_text(json.dumps(row, indent=1, ensure_ascii=False), encoding='utf-8')
        res = row['result']
        if res is None:
            continue
        lines = len(res['progress'])
        if lines > BASELINE or not res['driver']['alive']:
            print(json.dumps({'poll': n, 'server_date': res.get('date'), 'progress_lines': lines, 'driver_alive': res['driver']['alive'],
                              'new': res['progress'][BASELINE:], 'measured': {b: res['measured'].get(b) for b in
                                                                              [p['batch_id'] for p in res['progress'][BASELINE:]]}},
                             ensure_ascii=False))
            return
    print(json.dumps({'poll': n, 'limit_reached_hours': LIMIT_H}))


if __name__ == '__main__':
    main()
