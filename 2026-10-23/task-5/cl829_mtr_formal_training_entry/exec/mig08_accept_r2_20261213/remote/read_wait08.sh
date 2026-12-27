nvidia-smi --query-gpu=index,memory.used,utilization.gpu,clocks.sm --format=csv
date -Is
/usr/bin/python3 -I -S -B - <<'PYEOF'
"""Where does the seed-08 training wait?  Read-only, 60 s, for CL1099 section 3 items (a) and (b).
 (a1) block-device wait of every thread of the main process and of its loader processes (/proc/<pid>/task/<tid>/stat field 42), before and after;
      the kernel only counts it when task_delayacct is 1, so that switch is printed: with 0 the field stays 0 and says nothing
 (a2) independent of that switch: 20 samples per second of every thread's state; D = waiting in the kernel, with the place (wchan)
 (b)  sizes of the 20 training files named in the configuration and how much of them is in the page cache (fincore: reads no data)
usage (142): python3 -I -S -B - < wait08.py"""
import collections
import glob
import json
import os
import subprocess
import time

CFG = '/tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008/MTR_NUPLAN_S20261008_CANDIDATE.json'
TIM, = glob.glob('/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261008-a0001/runs/*/timing_rank0.jsonl')
TCK = os.sysconf('SC_CLK_TCK')


def read(p):
    try:
        with open(p) as f:
            return f.read()
    except OSError:
        return ''


def stat(p):
    s = read(p)
    if not s:
        return None
    f = s[s.rindex(')') + 2:].split()
    return f[0], int(f[11]) + int(f[12]), int(f[39])


pids = [int(p) for p in subprocess.run(['pgrep', '-f', 'cl829-mtr-nuplan-s20261008/MTR_NUPLAN'], capture_output=True, text=True).stdout.split()]
ppid = {p: int(read('/proc/%d/stat' % p).rsplit(')', 1)[1].split()[1]) for p in pids}
main, = [p for p in pids if ppid[p] not in pids and 'train_entry.py' in read('/proc/%d/cmdline' % p)]
name = {p: 'main' if p == main else 'loader' for p in pids}
print('main', main, 'loaders', sorted(p for p in pids if p != main), 'task_delayacct', read('/proc/sys/kernel/task_delayacct').strip() or 'no such switch')


def snap():
    out = {}
    for p in pids:
        for t in os.listdir('/proc/%d/task' % p) if os.path.isdir('/proc/%d/task' % p) else []:
            s = stat('/proc/%d/task/%s/stat' % (p, t))
            if s:
                out[(p, int(t))] = s
    return out


def rows():
    return sum(1 for x in open(TIM) if x.endswith('\n'))


def disk():
    f, = [x.split() for x in open('/proc/diskstats') if x.split()[2] == 'sdc']
    return dict(reads=int(f[3]), read_sectors=int(f[5]), read_ms=int(f[6]), writes=int(f[7]), write_ms=int(f[10]), busy_ms=int(f[12]), flushes=int(f[18]) if len(f) > 18 else None)


n0, a, d0, psi0, t0 = rows(), snap(), disk(), read('/proc/pressure/io'), time.time()
state, where, k = collections.Counter(), collections.Counter(), 0
tids = sorted(a)
while time.time() - t0 < 60:
    u = time.time()
    k += 1
    for p, t in tids:
        s = stat('/proc/%d/task/%d/stat' % (p, t))
        if not s:
            continue
        who = 'main-thread' if t == main else name[p] + ('' if p == t else '-helper')
        state[(who, s[0])] += 1
        if s[0] == 'D':
            where[(who, read('/proc/%d/task/%d/wchan' % (p, t)).strip())] += 1
    time.sleep(max(0, 0.05 - (time.time() - u)))
n1, b, d1, t1 = rows(), snap(), disk(), time.time()
dt, n = t1 - t0, n1 - n0
print('seconds %.2f batches %d seconds_per_batch %.3f samples %d' % (dt, n, dt / max(n, 1), k))
tot = collections.defaultdict(lambda: [0.0, 0.0])
for key in b:
    if key in a:
        p, t = key
        who = 'main-thread' if t == main else name[p] + ('' if p == t else '-helper')
        tot[who][0] += (b[key][1] - a[key][1]) / TCK
        tot[who][1] += (b[key][2] - a[key][2]) / TCK
for who in sorted(tot):
    c, w = tot[who]
    print('(a1) %-14s cpu %.2f s (%.3f per batch)  block wait %.2f s (%.3f per batch)' % (who, c, c / max(n, 1), w, w / max(n, 1)))
for who in sorted({w for w, _ in state}):
    s = {x: round(state[(who, x)] * dt / k, 2) for w, x in state if w == who}
    print('(a2) %-14s thread-seconds by state %s  D per batch %.3f' % (who, json.dumps(s, sort_keys=True), s.get('D', 0) / max(n, 1)))
for (who, w), c in where.most_common(12):
    print('(a2) D place %-14s %-32s %.2f s' % (who, w, c * dt / k))
dd = {x: d1[x] - d0[x] if d0[x] is not None else None for x in d0}
print('disk sdc', json.dumps(dd), 'busy share %.3f' % (dd['busy_ms'] / 1000 / dt), 'KB per read %.1f' % (dd['read_sectors'] / 2 / max(dd['reads'], 1)))
print('io pressure before', psi0.replace('\n', ' | '), 'after', read('/proc/pressure/io').replace('\n', ' | '))
files = [r['h5_dir'] + '/0.h5' for r in json.load(open(CFG))['fields']['train_roots']['value']]
size = sum(os.stat(f).st_size for f in files)
r = subprocess.run(['fincore', '-b', '-n', '-r', '-o', 'res,size'] + files, capture_output=True, text=True)
res = [x.split() for x in r.stdout.splitlines()]
print('(b) training files', len(files), 'bytes', size, 'in page cache', sum(int(x[0]) for x in res), 'rc', r.returncode, r.stderr[:200])
m = dict(x.split(':', 1) for x in read('/proc/meminfo').splitlines())
print('(b) memory', {x: m[x].strip() for x in ('MemTotal', 'MemFree', 'Cached', 'Active(file)', 'Inactive(file)', 'Dirty')})
PYEOF
date -Is
