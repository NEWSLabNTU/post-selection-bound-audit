nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
# Serial branch, step 1: stop the DenseTNT 20261007 trial writer by its own launch identity, then keep its partial
# output and runtime directory under $W/runtime/trial_20261007/ (same volume, plain renames).
# Signals exactly one process: the python writer that is the only child of the 07 supervisor recorded in
# runtime/full_densetnt_20261007/launch.json, after checking boot id, start ticks, command lines, seed and output.
# Never the 06 launch PID 631115 or writer 631116, never the co-tenant. The supervisor then records the exit code.
# Refuses (exit 1, nothing signalled) if any identity check fails.
python3 -B - <<'PY'
import datetime, json, os, signal, sqlite3, sys, time
from pathlib import Path

W = Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203')
SEED = 20261007
R = W / 'runtime/full_densetnt_20261007'
OUT = W / 'ledger_densetnt_20261007'
TRIAL = W / 'runtime/trial_20261007'
FORBIDDEN = {631115, 631116}
STOP_WAIT_S = 300


def now():
    return datetime.datetime.now().astimezone().isoformat()


def stat(pid):
    try:
        s = Path('/proc/%s/stat' % pid).read_text()
    except (FileNotFoundError, ProcessLookupError):
        return None
    rest = s[s.rindex(')') + 2:].split()
    return dict(state=rest[0], ppid=int(rest[1]), start_ticks=rest[19])


def cmdline(pid):
    try:
        return [x.decode() for x in Path('/proc/%s/cmdline' % pid).read_bytes().split(b'\0')[:-1]]
    except (FileNotFoundError, ProcessLookupError):
        return None


def arg_after(cmd, flag):
    return cmd[cmd.index(flag) + 1] if cmd and flag in cmd and cmd.index(flag) + 1 < len(cmd) else None


out = dict(script='stop07.sh', start=now())
checks = []


def need(name, observed, wanted):
    checks.append(dict(name=name, observed=observed, expected=wanted, ok=observed == wanted))


def refuse():
    out['checks'] = checks
    out['result'] = 'REFUSED: nothing signalled'
    print(json.dumps(out))
    sys.exit(1)


L = json.loads((R / 'launch.json').read_text())
out['launch'] = L
boot = Path('/proc/sys/kernel/random/boot_id').read_text().strip()
sup = int(L['pid'])
need('launch seed', L['seed'], SEED)
need('launch output', L['output'], str(OUT))
need('launch command', L['command'], ['bash', str(R / 'supervise.sh')])
need('supervisor pid outside the 06 set', sup in FORBIDDEN, False)
need('boot id', boot, L['boot'])
st = stat(sup)
need('supervisor start ticks', st and st['start_ticks'], L['start_ticks'])
need('supervisor command line', cmdline(sup), ['bash', str(R / 'supervise.sh')])
if not all(c['ok'] for c in checks):
    refuse()
kids = Path('/proc/%d/task/%d/children' % (sup, sup)).read_text().split()
need('supervisor children', len(kids), 1)
if not all(c['ok'] for c in checks):
    refuse()
w = int(kids[0])
cw = cmdline(w)
sw = stat(w)
out['writer'] = dict(pid=w, cmdline=cw, stat=sw)
need('writer pid outside the 06 set', w in FORBIDDEN, False)
need('writer parent', sw and sw['ppid'], sup)
need('writer runs the entry', bool(cw) and any(x.endswith('predict_ledger_133.py') for x in cw), True)
need('writer seed', arg_after(cw, '--seed'), str(SEED))
need('writer output', arg_after(cw, '--output'), str(OUT))
if not all(c['ok'] for c in checks):
    refuse()

# committed windows just before the signal (indexed point queries, as in read133.sh)
rows = [json.loads(x) for x in (W / 'native_v1/windows.jsonl').read_text().splitlines()]
ids = [r['window_id'] for r in rows]
prefix = [0]
for r in rows:
    prefix.append(prefix[-1] + r['actions'])
try:
    c = sqlite3.connect((OUT / 'predictions.sqlite').as_uri() + '?mode=ro', uri=True, timeout=30, isolation_level=None)
    lo, hi = 0, len(ids)
    while lo < hi:
        mid = (lo + hi) // 2
        if c.execute('select 1 from predictions where window_id=? limit 1', (ids[mid],)).fetchall():
            lo = mid + 1
        else:
            hi = mid
    c.close()
    out['before_signal'] = dict(time=now(), windows=lo, rows=prefix[lo])
except sqlite3.OperationalError as e:  # a lock held through a long window only costs this evidence line
    out['before_signal'] = dict(time=now(), error=str(e))

st2 = stat(w)
if not (st2 and st2['start_ticks'] == sw['start_ticks'] and st2['ppid'] == sup):
    need('writer unchanged just before the signal', False, True)
    refuse()
os.kill(w, signal.SIGTERM)
out['signal'] = dict(time=now(), pid=w, signal='SIGTERM')
t = time.monotonic()
while time.monotonic() - t < STOP_WAIT_S:
    s = stat(sup)
    gone = s is None or s['start_ticks'] != L['start_ticks']
    if gone and (R / 'finished_at.txt').exists():
        break
    time.sleep(1)
out['exit_code'] = (R / 'exit_code.txt').read_text().strip() if (R / 'exit_code.txt').exists() else None
out['finished_at'] = (R / 'finished_at.txt').read_text().strip() if (R / 'finished_at.txt').exists() else None
out['writer_alive_after'] = stat(w) is not None
if out['finished_at'] is None or out['writer_alive_after']:
    out['checks'] = checks
    out['result'] = 'STOP NOT CONFIRMED within %d s; nothing renamed' % STOP_WAIT_S
    print(json.dumps(out))
    sys.exit(2)
TRIAL.mkdir(exist_ok=False)
assert os.stat(str(OUT)).st_dev == os.stat(str(TRIAL)).st_dev == os.stat(str(R)).st_dev
os.rename(str(OUT), str(TRIAL / OUT.name))
os.rename(str(R), str(TRIAL / R.name))
out['renamed'] = {str(OUT): str(TRIAL / OUT.name), str(R): str(TRIAL / R.name)}
out['trial_listing'] = sorted(str(p.relative_to(TRIAL)) for p in TRIAL.glob('*/*'))
out['checks'] = checks
out['result'] = 'STOPPED AND KEPT'
out['end'] = now()
print(json.dumps(out))
PY
