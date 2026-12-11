"""CL v0.88.1 C-2R local read-only observer (derived from CL v0.83.4 poll_c2.py 543a7eb7).  Every INTERVAL s (>= 1800) one
short read-only SSH reads the driver's /proc state (pid and start_ticks from the one launch record of this version),
progress.jsonl (whole file, so the 15-line prefix can be checked), for every line after the baseline the BATCH_RECEIPT
bound by that line (read in full, SHA compared), the driver log tail, the ledger by RPC `status` only, the product listings
of the plan and of the two residuals, and the memory background; writes evidence/polls/poll_NNN.json.
Rules (approval note v0.88 item 2):
  * the first 15 lines must stay byte-equal to the baseline c892f9af...; a longer file is normal, its whole-file SHA is not compared;
  * every line from the 16th on is judged, none is filtered: its run_tag must be this run's (driver log `driver_start`);
    another run_tag, a repeated batch or another order than 0003 -> 0004 -> 0005 -> 0001 is reported and polling stops;
  * progress lines carry no output_root: each line is crossed with its receipt (path + SHA): run_tag, batch_id, token in
    both; the 0003 line: reserve task_id and mkdir path are the new identity, the token is not the old 611e9a08.
Stops, in every case after the report, nothing retried, nothing signalled: a line not COMMITTED, a contradiction, the
driver gone, the time limit, an SSH failure.  A new COMMITTED line also ends the call (call again with the new baseline).
The memory readings are background: a failed read is recorded and changes no judgement.
argv: [interval_s] [limit_hours] [baseline_lines] [now]"""
import datetime
import hashlib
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
PLAN = ('train-s02-batch-0003', 'train-s02-batch-0004', 'train-s02-batch-0005', 'train-s02-batch-0001')
BASE_LINES, BASE_SHA, BASE_SIZE = 15, 'c892f9afc9099a1efbe1c1e218d54883a36ecfd09ba6eb677ced3b27a841898c', 17451
OLD_TOKEN = '611e9a08aea748da82d08b5ffd6a941d'
NEW_0003 = {'task_id': 'cl88-train-s02-batch-0003-autobot-full-r2',
            'output_root': '/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full-r2'}
POLL = r'''
import hashlib, json, os, socket, subprocess, time
C = '/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial'
H5 = '/mnt/disk1/thsxw/unitraj_av2_v1/data/h5'
WATCH = ('train-s02-batch-0003-autobot-full-r2', 'train-s02-batch-0004-autobot-full', 'train-s02-batch-0005-autobot-full',
         'train-s02-batch-0001-autobot-full', 'train-s02-batch-0003-autobot-full', 'dev-v1-autobot-full')
BASELINE_LINES = 15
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
data = open(prog, 'rb').read()
lines = data.split(b'\n')
prefix = b''.join(l + b'\n' for l in lines[:BASELINE_LINES])
out['progress_bytes'] = len(data)
out['progress_line_count'] = data.count(b'\n')
out['progress_ends_with_newline'] = data.endswith(b'\n')
out['prefix'] = {'lines': BASELINE_LINES, 'bytes': len(prefix), 'sha256': hashlib.sha256(prefix).hexdigest()}
out['new_lines'] = [l.decode('utf-8', 'replace') for l in lines[BASELINE_LINES:] if l]
out['receipts'] = {}
for i, text in enumerate(out['new_lines']):
    try:
        p = json.loads(text)
        raw = open(p['receipt_path'], 'rb').read()
        rx = json.loads(raw)
        steps = {s['step']: s for s in rx.get('steps', [])}
        out['receipts'][str(i)] = {'sha256': hashlib.sha256(raw).hexdigest(), 'batch_id': rx.get('batch_id'), 'token': rx.get('token'),
                                   'run_tag': (rx.get('serial') or {}).get('run_tag'), 'status': rx.get('status'),
                                   'reserve_task_id': ((steps.get('reserve') or {}).get('result') or {}).get('task_id'),
                                   'mkdir_path': (steps.get('mkdir') or {}).get('path'), 'measured': rx.get('measured'),
                                   'verification_status': rx.get('verification_status'), 'status_label': rx.get('status_label'),
                                   'ledger_state': rx.get('ledger_state'), 'ledger_errors': rx.get('ledger_errors'),
                                   'failure': rx.get('failure'), 'hold_error': rx.get('hold_error')}
    except Exception as exc:
        out['receipts'][str(i)] = {'error': repr(exc)}
logs = sorted(n for n in os.listdir(C) if n.startswith('driver-run-train-s02-batch-0003-') and n.endswith('.stdout.log'))
if logs:
    text = open(os.path.join(C, logs[-1]), 'rb').read().decode('utf-8', 'replace').splitlines()
    out['driver_log'] = {'name': logs[-1], 'lines': len(text), 'last': text[-1][-2000:] if text else None,
                         'non_heartbeat_tail': [l[-1500:] for l in text if '"heartbeat"' not in l and '"supervisor_line"' not in l][-12:]}
    for l in text:
        if '"driver_start"' in l:
            try:
                out['run_tag'] = json.loads(l).get('run_tag')
            except ValueError:
                pass
            break
errs = sorted(n for n in os.listdir(C) if n.startswith('driver-run-train-s02-batch-0003-') and n.endswith('.stderr.log'))
out['driver_stderr'] = {n: {'bytes': os.path.getsize(os.path.join(C, n)),
                            'tail': open(os.path.join(C, n), 'rb').read()[-3000:].decode('utf-8', 'replace')} for n in errs}
out['control_listing'] = sorted(os.listdir(C))
out['products'] = {}
for n in WATCH:
    d = os.path.join(H5, n)
    if os.path.isdir(d):
        out['products'][n] = sorted((f, os.path.getsize(os.path.join(d, f))) for f in os.listdir(d))
try:
    cfg = json.load(open(C + '/serial_config_c2r_v4_1.json'))
    ep = cfg['endpoint']
    s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM); s.settimeout(60); s.connect(ep['path'])
    s.sendall(b'{"op": "status"}\n')
    resp = json.loads(s.makefile('rb').readline(64 * 1024 * 1024)); s.close()
    res = (resp.get('result') or {}).get('reservations') or []
    toks = {json.loads(t).get('token') for t in out['new_lines']} | {'611e9a08aea748da82d08b5ffd6a941d'}
    out['ledger'] = {'ok': resp.get('ok'), 'non_terminal': [r for r in res if r.get('state') in ('ACTIVE', 'HELD')],
                     'run_tokens': [r for r in res if r.get('token') in toks],
                     'inflight_unwritten_bytes': (resp.get('result') or {}).get('inflight_unwritten_bytes'),
                     'autobot_h5': ((resp.get('result') or {}).get('stages') or {}).get('autobot_h5')}
except Exception as exc:
    out['ledger'] = {'ok': False, 'error': repr(exc)}
mem = {'note': 'background only, not a criterion; averages are a snapshot, total= and Total are cumulative'}
def guarded(name, fn):
    try:
        mem[name] = fn()
    except Exception as exc:
        mem[name] = {'read_error': repr(exc)}
uid = os.getuid()
def oom():
    text = subprocess.run(['oomctl', 'dump'], capture_output=True, text=True, timeout=60).stdout
    kept, keep = [], True
    for line in text.splitlines():
        s = line.strip()
        if s.startswith('Path:'):
            keep = ('user@%d.service' % uid) in s
        elif line and not line.startswith('\t'):
            keep = True
        if keep:
            kept.append(line)
    return kept
guarded('oomctl', oom)
guarded('user_service_memory_pressure', lambda: open('/sys/fs/cgroup/user.slice/user-%d.slice/user@%d.service/memory.pressure' % (uid, uid)).read())
guarded('host_memory_pressure', lambda: open('/proc/pressure/memory').read())
guarded('meminfo', lambda: {k: v.strip() for k, v in (l.split(':', 1) for l in open('/proc/meminfo') if ':' in l) if k in ('MemAvailable', 'SwapTotal', 'SwapFree')})
out['memory'] = mem
print(json.dumps(out))
'''


def judge(res, baseline):
    """The judgement of one reading: {'problems': [...], 'new': [...], 'not_committed': [...]}.  Problems stop polling."""
    p = []
    pre = res.get('prefix') or {}
    if (pre.get('sha256'), pre.get('bytes'), pre.get('lines')) != (BASE_SHA, BASE_SIZE, BASE_LINES):
        p.append('the first 15 lines of progress.jsonl differ from the baseline: %s' % pre)
    if res.get('progress_ends_with_newline') is not True:
        p.append('progress.jsonl does not end with a full line')
    new, not_committed = [], []
    for i, text in enumerate(res.get('new_lines') or []):
        try:
            row = json.loads(text)
        except ValueError:
            p.append('line %d is not JSON' % (16 + i))
            continue
        new.append(row)
        bid = row.get('batch_id')
        if i >= len(PLAN) or bid != PLAN[i]:
            p.append('line %d is %r: repeated batch or another order than %s' % (16 + i, bid, list(PLAN)))
        if not res.get('run_tag') or row.get('run_tag') != res.get('run_tag'):
            p.append('line %d has run_tag %r, this run is %r: reported, not filtered' % (16 + i, row.get('run_tag'), res.get('run_tag')))
        rx = (res.get('receipts') or {}).get(str(i)) or {}
        if rx.get('sha256') != row.get('receipt_sha256'):
            p.append('line %d: receipt SHA %r, the line binds %r (%s)' % (16 + i, rx.get('sha256'), row.get('receipt_sha256'), rx.get('error')))
        else:
            for key in ('batch_id', 'token', 'run_tag', 'status'):
                if key == 'batch_id' and row.get('status') == 'STOPPED_BEFORE_RESERVE' and rx.get(key) is None:
                    continue  # the driver writes no batch_id into a receipt that stopped before reserve (run_entry L1323, L1334)
                if rx.get(key) != row.get(key):
                    p.append('line %d: %s in the receipt %r, in the line %r' % (16 + i, key, rx.get(key), row.get(key)))
        if row.get('token') == OLD_TOKEN:
            p.append('line %d carries the old token 611e9a08' % (16 + i))
        if bid == PLAN[0] and row.get('token') is not None and (rx.get('reserve_task_id'), rx.get('mkdir_path')) != (NEW_0003['task_id'], NEW_0003['output_root']):
            p.append('line %d: 0003 receipt identity %r / %r is not the new one' % (16 + i, rx.get('reserve_task_id'), rx.get('mkdir_path')))
        if row.get('status') != 'COMMITTED':
            not_committed.append({'batch_id': bid, 'status': row.get('status'), 'failure': row.get('failure'), 'status_label': row.get('status_label')})
    return {'problems': p, 'new': new, 'not_committed': not_committed, 'new_since_baseline': new[max(baseline - BASE_LINES, 0):]}


def launch_record(ev=None):
    """driver_started row of the one launch attempt of this version."""
    dirs = sorted(p for p in ((ev or EV) / 'launch').glob('attempt_*') if p.is_dir())
    assert len(dirs) == 1, 'expected exactly one launch attempt of this version, found %s' % [d.name for d in dirs]
    rows = [json.loads(l) for l in (dirs[0] / 'stdout.jsonl').read_text(encoding='utf-8').splitlines() if l.startswith('{')]
    return next(r for r in rows if r['kind'] == 'driver_started')


def poll_once(script, n, polls, ssh=None):
    t = datetime.datetime.now(datetime.timezone.utc).isoformat()
    try:
        cp = (ssh or subprocess.run)(SSH + [REMOTE], input=script.encode(), capture_output=True, timeout=300)
        res = json.loads(cp.stdout) if cp.returncode == 0 and cp.stdout.strip() else None
        row = {'poll': n, 'local_utc': t, 'exit_code': cp.returncode, 'stderr': cp.stderr.decode('utf-8', 'replace')[-1000:], 'result': res}
    except Exception as exc:
        row = {'poll': n, 'local_utc': t, 'error': repr(exc), 'result': None}
    (polls / ('poll_%03d.json' % n)).write_text(json.dumps(row, indent=1, ensure_ascii=False), encoding='utf-8')
    return row


def decide(row, baseline):
    """(stop?, report).  Every stop reports; nothing is retried."""
    res = row['result']
    if res is None:
        return True, {'poll': row['poll'], 'stop': 'ssh or output failure', 'exit_code': row.get('exit_code'), 'error': row.get('error')}
    j = judge(res, baseline)
    report = {'poll': row['poll'], 'server_date': res.get('date'), 'progress_lines': res.get('progress_line_count'), 'driver_alive': res['driver']['alive'],
              'run_tag': res.get('run_tag'), 'problems': j['problems'], 'not_committed': j['not_committed'], 'new': j['new_since_baseline'],
              'receipts': res.get('receipts'), 'memory_background': res.get('memory')}
    if j['problems']:
        return True, dict(report, stop='contradiction')
    if j['not_committed']:
        return True, dict(report, stop='a line is not COMMITTED')
    if not res['driver']['alive']:
        return True, dict(report, stop='driver gone')
    if res.get('progress_line_count', 0) > baseline:
        return True, dict(report, stop='new COMMITTED line(s)')
    return False, report


def main(argv=None, ev=None, ssh=None, sleep=time.sleep, clock=time.time):
    argv = sys.argv if argv is None else argv
    interval = int(argv[1]) if len(argv) > 1 else 1800
    limit_h = float(argv[2]) if len(argv) > 2 else 6.0
    baseline = int(argv[3]) if len(argv) > 3 else BASE_LINES
    assert interval >= 1800 and baseline >= BASE_LINES
    ev = ev or EV
    polls = ev / 'polls'
    started = launch_record(ev)
    script = POLL.replace('DRIVER_PID', str(started['pid'])).replace('START_TICKS', str(started['stat']['start_ticks']))
    polls.mkdir(parents=True, exist_ok=True)
    n = len(list(polls.glob('poll_*.json')))
    t0 = clock()
    first = 'now' not in argv[4:]
    if not first:
        done = [json.loads(p.read_text(encoding='utf-8')) for p in sorted(polls.glob('poll_*.json'))]
        last = max((r['local_utc'] for r in done if r.get('result')), default=None)
        age = (datetime.datetime.now(datetime.timezone.utc) - datetime.datetime.fromisoformat(last)).total_seconds() if last else None
        assert age is None or age >= interval, 'last successful poll only %s s ago' % age
    while clock() - t0 < limit_h * 3600:
        if first:
            sleep(interval)
        first = True
        n += 1
        stop, report = decide(poll_once(script, n, polls, ssh), baseline)
        if stop:
            print(json.dumps(report, ensure_ascii=False))
            return report
    report = {'poll': n, 'stop': 'limit reached', 'limit_reached_hours': limit_h}
    print(json.dumps(report))
    return report


if __name__ == '__main__':
    main()
