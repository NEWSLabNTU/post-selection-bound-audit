nvidia-smi --query-gpu=uuid,memory.total,memory.free,memory.used,utilization.gpu --format=csv,noheader
# Read-only progress reading of the DenseTNT 20261008 ledger on 133 (derived from dense07 read133.sh; seed lists only).
# r2 (CL1017-09), supersedes read08.sh: runtime, writer --output, ledger and free space under /var/tmp/thsxw_dense08_root_20261211.
# Usage (stdin to bash -s): read133.sh solo|both <cap_seconds>
# Counts committed rows WITHOUT a full-table scan: the entry commits whole windows in windows.jsonl order
# (predict_ledger_133.py lines 56, 66, 112), so committed rows = prefix sum of 'actions' over the committed windows,
# found with indexed point queries (each holds the SQLite read lock for milliseconds; the writers commit with
# Python's default 5 s busy timeout). Then waits for each ledger's next window commit (boundary) up to the cap,
# so the rate between two readings is not blurred by window granularity (largest window 7,472 actions).
# Writes nothing on 133; sends no signal; leaves no process.
python3 -B - "$@" <<'PY'
import datetime, json, os, sqlite3, subprocess, sys, time
from pathlib import Path

W = Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203')
N = Path('/var/tmp/thsxw_dense08_root_20261211')
GPU = 'GPU-d009f623-6933-aef3-659f-46d609b322b8'
MODE, CAP = sys.argv[1], float(sys.argv[2])
assert MODE in ('solo', 'both') and 0 < CAP <= 3600, (MODE, CAP)
SEEDS = [20261008] if MODE == 'solo' else [20261008]
T0 = time.monotonic()
DEADLINE = T0 + CAP


def now():
    return datetime.datetime.now().astimezone().isoformat()


out = dict(script='read08_root.sh', mode=MODE, cap_seconds=CAP, start=now(), python=sys.version.split()[0])
rows = [json.loads(x) for x in (W / 'native_v1/windows.jsonl').read_text().splitlines()]
ids = [r['window_id'] for r in rows]
prefix = [0]
for r in rows:
    prefix.append(prefix[-1] + r['actions'])
assert len(ids) == len(set(ids)) == 5858 and prefix[-1] == 3299254, (len(ids), prefix[-1])
boot = Path('/proc/sys/kernel/random/boot_id').read_text().strip()
out['boot'] = boot
HZ = os.sysconf('SC_CLK_TCK')


def stat(pid):
    try:
        s = Path('/proc/%s/stat' % pid).read_text()
    except (FileNotFoundError, ProcessLookupError):
        return None
    rest = s[s.rindex(')') + 2:].split()  # rest[i] is field i+3 of proc(5)
    return dict(state=rest[0], ppid=int(rest[1]), utime=int(rest[11]), stime=int(rest[12]),
                start_ticks=rest[19], rss_pages=int(rest[21]))


def cmdline(pid):
    try:
        return [x.decode() for x in Path('/proc/%s/cmdline' % pid).read_bytes().split(b'\0')[:-1]]
    except (FileNotFoundError, ProcessLookupError):
        return None


def arg_after(cmd, flag):
    return cmd[cmd.index(flag) + 1] if cmd and flag in cmd and cmd.index(flag) + 1 < len(cmd) else None


def identity(seed):
    r = N / ('runtime/full_densetnt_%d' % seed)
    d = dict(runtime=str(r), runtime_exists=r.exists(), output_exists=(N / ('ledger_densetnt_%d' % seed)).exists())
    for name in ('exit_code.txt', 'finished_at.txt'):
        d[name] = (r / name).read_text().strip() if (r / name).exists() else None
    if not (r / 'launch.json').exists():
        return d, None
    L = json.loads((r / 'launch.json').read_text())
    d['launch'] = L
    st = stat(L['pid'])
    d['supervisor_live'] = bool(st and st['start_ticks'] == L['start_ticks'] and boot == L['boot'])
    writer = None
    if d['supervisor_live']:
        kids = Path('/proc/%d/task/%d/children' % (L['pid'], L['pid'])).read_text().split()
        d['children'] = kids
        for k in kids:
            c = cmdline(k)
            if c and 'predict_ledger_133.py' in ' '.join(c) and arg_after(c, '--seed') == str(seed) \
                    and arg_after(c, '--output') == str(N / ('ledger_densetnt_%d' % seed)):
                writer = int(k)
                d['writer_pid'], d['writer_cmdline'] = writer, c
    return d, writer


ledgers = {}
writers = {}
for seed in [20261008]:
    ledgers[seed], w = identity(seed)
    if w:
        writers[seed] = w

# CPU ticks of each live writer over the same short interval
a = {s: stat(p) for s, p in writers.items()}
ta = time.monotonic()
time.sleep(5)
b = {s: stat(p) for s, p in writers.items()}
tb = time.monotonic()
for s in writers:
    if a[s] and b[s]:
        ticks = (b[s]['utime'] + b[s]['stime']) - (a[s]['utime'] + a[s]['stime'])
        ledgers[s]['cpu'] = dict(ticks_a=[a[s]['utime'], a[s]['stime']], ticks_b=[b[s]['utime'], b[s]['stime']],
                                 interval_s=tb - ta, hz=HZ, cores=ticks / HZ / (tb - ta), rss_pages=b[s]['rss_pages'],
                                 state=b[s]['state'])


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True)
    return dict(rc=p.returncode, stdout=p.stdout, stderr=p.stderr[-500:])


out['gpu'] = run(['nvidia-smi', '--query-gpu=uuid,memory.total,memory.free,memory.used,utilization.gpu',
                  '--format=csv,noheader,nounits'])
out['gpu_apps'] = run(['nvidia-smi', '--query-compute-apps=gpu_uuid,pid,used_memory', '--format=csv,noheader,nounits'])
out['pmon'] = run(['nvidia-smi', 'pmon', '-c', '3', '-s', 'um'])
out['loadavg'] = Path('/proc/loadavg').read_text().strip()
v = os.statvfs(str(N))
out['available_bytes'] = v.f_bavail * v.f_frsize
v = os.statvfs(str(W))
out['available_bytes_p5plus'] = v.f_bavail * v.f_frsize
out['gpu_uuid_expected'] = GPU

lock_waits = []


def q(c, sql, args):
    while True:
        t = time.monotonic()
        try:
            res = c.execute(sql, args).fetchall()
            if time.monotonic() - t > 1:
                lock_waits.append(round(time.monotonic() - t, 3))
            return res
        except sqlite3.OperationalError as e:
            if 'locked' not in str(e) or time.monotonic() > DEADLINE + 120:
                raise
            lock_waits.append('locked after %.1f s; retry' % (time.monotonic() - t))


def present(c, i):
    return bool(q(c, 'select 1 from predictions where window_id=? limit 1', (ids[i],)))


def committed(c):
    for attempt in range(5):
        lo, hi = 0, len(ids)
        while lo < hi:
            mid = (lo + hi) // 2
            if present(c, mid):
                lo = mid + 1
            else:
                hi = mid
        k = lo
        n_last = q(c, 'select count(*) from predictions where window_id=?', (ids[k - 1],))[0][0] if k else 0
        if k and n_last != rows[k - 1]['actions']:
            raise AssertionError('last committed window incomplete: k=%d rows=%d actions=%d'
                                 % (k, n_last, rows[k - 1]['actions']))
        if k == len(ids) or not present(c, k):
            return k
    raise AssertionError('window count moved during five searches')


conns = {}
for seed in SEEDS:
    p = N / ('ledger_densetnt_%d' % seed) / 'predictions.sqlite'
    ledgers[seed]['sqlite'] = str(p)
    # a ledger launched moments ago may not have its database or tables yet: wait for them up to the cap
    first_absent = None
    while time.monotonic() < DEADLINE:
        if p.exists():
            c = sqlite3.connect(p.as_uri() + '?mode=ro', uri=True, timeout=30, isolation_level=None)
            try:
                q(c, 'select 1 from predictions limit 0', ())
                break
            except sqlite3.OperationalError as e:
                c.close()
                if 'no such table' not in str(e):
                    raise
        first_absent = first_absent or now()
        time.sleep(1)
    else:
        ledgers[seed]['sqlite_exists'] = False
        continue
    ledgers[seed]['sqlite_exists'] = True
    ledgers[seed]['waited_for_tables_since'] = first_absent
    conns[seed] = c
    t = now()
    k = committed(c)
    ledgers[seed]['snapshot'] = dict(time=t, done=now(), windows=k, rows=prefix[k])

# Wait for each ledger's next window commit, up to the cap
pending = {s: ledgers[s]['snapshot']['windows'] for s in conns if ledgers[s]['snapshot']['windows'] < len(ids)}
last_absent = {s: now() for s in pending}
while pending and time.monotonic() < DEADLINE:
    for s in list(pending):
        k0 = pending[s]
        before = now()
        if present(conns[s], k0):
            seen = now()
            k = committed(conns[s])
            ledgers[s]['boundary'] = dict(seen=seen, last_absent_query_start=last_absent[s], windows=k, rows=prefix[k])
            del pending[s]
        else:
            last_absent[s] = before
    if pending:
        time.sleep(1)
for s in pending:
    ledgers[s]['boundary'] = None
for s, c in conns.items():
    ledgers[s]['sqlite_bytes'] = (N / ('ledger_densetnt_%d' % s) / 'predictions.sqlite').stat().st_size
    c.close()
out['lock_waits'] = lock_waits
out['ledgers'] = {str(k): v for k, v in ledgers.items()}
out['end'] = now()
print(json.dumps(out))
PY
