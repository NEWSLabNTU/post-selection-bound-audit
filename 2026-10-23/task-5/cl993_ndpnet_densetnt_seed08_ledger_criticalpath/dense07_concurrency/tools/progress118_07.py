"""Read-only progress of DenseTNT 20261007 training on 118, at the user's request (12-07 09:08).

Usage: python -B progress118_07.py <record name>

On 118 it runs nvidia-smi first, then reads only inside serial_20261006_20261007 (READ scope of the dispatch):
formal_20261007.log (epoch lines: JSON with 'epoch' and 'seconds', as status_once_20261204.sh parsed them),
the tail of formal_supervisor.log, stat of formal_20261007/last.pt, existence of formal_20261007.complete.json,
and this account's processes whose command line names the serial folder or train_seed.py. It writes nothing on
118, opens no file for writing, sends no signal. The record keeps PC clocks, script digest, command and raw output.
Locally it prints epochs done and two end estimates (mean of all epochs, mean of the last 3), each an estimate
that assumes the measured epoch times hold.
"""
import datetime
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
sys.path.insert(0, str(T5 / 'cl820_labdrive_loader/exec'))
from transport import ssh  # noqa: E402

TOTAL_EPOCHS = 30  # dispatch property 1: epoch 30, 727,320 updates
BODY = r'''nvidia-smi --query-gpu=index,uuid,memory.used,memory.total,utilization.gpu --format=csv,noheader
python3 -B - <<'PY'
import datetime, json, os, subprocess
from pathlib import Path
D = Path('/home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007')
def mt(p):
    return datetime.datetime.fromtimestamp(p.stat().st_mtime).astimezone().isoformat()
out = {'server_time': datetime.datetime.now().astimezone().isoformat()}
log = D / 'formal_20261007.log'
epochs, last_lines = [], []
with log.open(errors='replace') as f:
    for line in f:
        last_lines = (last_lines + [line.rstrip()[:400]])[-4:]
        try:
            r = json.loads(line)
        except ValueError:
            continue
        if isinstance(r, dict) and 'epoch' in r and 'seconds' in r:
            epochs.append(r)
out['log'] = {'path': str(log), 'bytes': log.stat().st_size, 'mtime': mt(log), 'epochs': epochs, 'last_lines': last_lines}
w = D / 'formal_20261007/last.pt'
out['last_pt'] = {'bytes': w.stat().st_size, 'mtime': mt(w)} if w.exists() else 'ABSENT'
c = D / 'formal_20261007.complete.json'
out['complete_json'] = c.read_text()[:4000] if c.exists() else 'ABSENT'
s = D / 'formal_supervisor.log'
out['supervisor_tail'] = s.read_text(errors='replace')[-2500:] if s.exists() else 'ABSENT'
ps = subprocess.check_output(['ps', '-u', 'thsxw', '-o', 'pid,ppid,etime,pcpu,args'], text=True).splitlines()
out['processes'] = [ps[0]] + [l[:300] for l in ps[1:] if str(D) in l or 'train_seed.py' in l]
print('PROGRESS ' + json.dumps(out))
PY
'''


def now():
    return datetime.datetime.now().astimezone()


name = sys.argv[1]
record = (HERE.parent / 'records' / name).open('x', encoding='utf-8', buffering=1)


def log(*parts):
    line = ' '.join(str(p) for p in parts)
    print(line, file=record)
    print(line, flush=True)


log('PC_START', now().isoformat(), 'script_sha256', hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
cmd = ssh('118', ['bash', '--noprofile', '--norc', '-s'])
log('COMMAND', json.dumps(cmd))
r = subprocess.run(cmd, input=BODY.encode(), capture_output=True, timeout=120)
pc_end = now()
stdout = r.stdout.decode('utf-8', 'replace')
log('STDOUT', stdout)
log('STDERR', r.stderr.decode('utf-8', 'replace'))
log('SSH_EXIT', r.returncode, 'PC_END', pc_end.isoformat())
lines = [x for x in stdout.splitlines() if x.startswith('PROGRESS ')]
if r.returncode != 0 or len(lines) != 1:
    log('RESULT NO_READING')
    raise SystemExit(1)
p = json.loads(lines[0][len('PROGRESS '):])
ep = p['log']['epochs']
log('SERVER_TIME', p['server_time'], 'LOG_MTIME', p['log']['mtime'], 'LOG_BYTES', p['log']['bytes'])
log('EPOCHS_DONE', len(ep), 'of', TOTAL_EPOCHS)
for e in ep[-3:]:
    log('EPOCH_RECORD', json.dumps(e))
log('LAST_PT', json.dumps(p['last_pt']))
log('COMPLETE_JSON', p['complete_json'] if p['complete_json'] == 'ABSENT' else 'PRESENT ' + p['complete_json'])
for line in p['processes']:
    log('PROC', line)
log('LOG_LAST_LINES', json.dumps(p['log']['last_lines'], ensure_ascii=False))
log('SUPERVISOR_TAIL', json.dumps(p['supervisor_tail'][-800:], ensure_ascii=False))
left = TOTAL_EPOCHS - len(ep)
if ep and left > 0:
    secs = [float(e['seconds']) for e in ep]
    base = datetime.datetime.fromisoformat(p['log']['mtime'])
    log('ESTIMATE_BASIS', 'end of the last finished epoch taken as the log mtime only if the log stopped growing; '
        'otherwise the time since the last epoch line counts toward the current epoch')
    since = (datetime.datetime.fromisoformat(p['server_time']) - base).total_seconds()
    for lab, m in (('mean_all', sum(secs) / len(secs)), ('mean_last3', sum(secs[-3:]) / len(secs[-3:]))):
        log(f'ESTIMATE {lab}: {m / 3600:.4f} h/epoch; {left} epochs left ~ {left * m / 3600:.2f} h after the end of '
            f'epoch {len(ep)}; log mtime {base.isoformat(timespec="minutes")}, server now '
            f'{p["server_time"][:16]} ({since / 60:.0f} min after log mtime)')
