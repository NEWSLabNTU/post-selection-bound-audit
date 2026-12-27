"""Item B of approval CL1158: one lstat for each of the 5,867 scene files the registered release names.  No scene file is
opened and no folder is listed; the preflight's audit hook stands over the evaluation folder the whole time.
lstat, not stat: a path that is itself a link shows up as a link (and is reported) instead of as its target.
usage: /usr/bin/python3 -I -S -B b_states.py OWN_EMPTY_FOLDER OUT_JSON"""
import datetime
import hashlib
import json
import os
import stat
import sys

OWN, OUT = sys.argv[1:]
FROM = '/home/thsxw/cl436_womd_reader/formal_dev35_evo20/'
REL, REL_SHA = FROM + 'bindings/RELEASE.json', '6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588'
N = 5867
CONVERTED = '/mnt/evo/thsxw/womd_eval/formal_v1/converted'
TRAP = os.path.join(os.path.realpath(OWN), 'trap')                       # a stand-in folder that shows the hook works
GUARD = {'paths': [os.path.realpath(CONVERTED), TRAP], 'refused': []}
TZ = datetime.timezone(datetime.timedelta(hours=8))


def hook(event, args):                                                   # the hook of preflight_b_r3.py, unchanged
    if event in ('open', 'os.listdir', 'os.scandir') and args and isinstance(args[0], (str, bytes)):
        p = os.path.realpath(os.fsdecode(args[0]))
        if any(p == q or p.startswith(q + os.sep) for q in GUARD['paths']):
            GUARD['refused'].append(event)
            raise PermissionError('preflight guard')


def when(t):
    return datetime.datetime.fromtimestamp(t, TZ).isoformat(timespec='seconds')


def judge(paths, want, start):
    """-> facts; good only if the number is right and every path is a regular file last touched before start"""
    r = {'paths': len(paths), 'distinct': len(set(paths)), 'regular': 0, 'not_regular': [], 'not_there': [], 'late': [], 'bytes': 0, 'smallest': None, 'newest_ctime': 0.0, 'newest_mtime': 0.0}
    h, inodes = hashlib.sha256(), set()
    for p in sorted(paths):
        try:
            s = os.lstat(p)
        except OSError as e:
            r['not_there'].append([p, type(e).__name__])
            continue
        if not stat.S_ISREG(s.st_mode):
            r['not_regular'].append(p)
            continue
        r['regular'] += 1
        inodes.add((s.st_dev, s.st_ino))
        r['bytes'] += s.st_size
        r['smallest'] = s.st_size if r['smallest'] is None else min(r['smallest'], s.st_size)
        r['newest_ctime'], r['newest_mtime'] = max(r['newest_ctime'], s.st_ctime), max(r['newest_mtime'], s.st_mtime)
        h.update(('%s\0%d\0%d\0%d\n' % (p, s.st_size, s.st_mtime_ns, s.st_ctime_ns)).encode())
        if max(s.st_ctime, s.st_mtime) >= start:
            r['late'].append([p, when(s.st_ctime), when(s.st_mtime)])
    r['distinct_inodes'], r['states_sha256'] = len(inodes), h.hexdigest()
    r['newest_ctime'], r['newest_mtime'] = when(r['newest_ctime']), when(r['newest_mtime'])
    r['good'] = r['paths'] == r['distinct'] == r['regular'] == r['distinct_inodes'] == want and not r['late'] and r['smallest'] > 0
    return r


sys.addaudithook(hook)
t = []
for s in ('20261006', '20261007', '20261008'):
    with open(FROM + 'history/' + s + '.jsonl', encoding='utf-8') as f:
        t.append(datetime.datetime.fromisoformat(json.loads(f.readline())['time']).timestamp())
START = min(t)
with open(REL, 'rb') as f:
    raw = f.read()
bound = hashlib.sha256(raw).hexdigest() == REL_SHA
loc = json.loads(raw)['locators']
paths = [v['path'] for v in loc.values()]
below = sum(p.startswith(CONVERTED + '/') for p in paths)
print('first start of the registered read | expected 2026-12-06T00:07:31+08:00 | observed', when(START))
print('registered release is the bound one | expected True | observed', bound)
print('paths below the evaluation folder | expected', N, '| observed', below)
r = judge(paths, N, START)
for k, v in r.items():
    print('   %-16s %s' % (k, json.dumps(v if not isinstance(v, list) else {'count': len(v), 'first': v[:20]})))
print('regular files, late files | expected', N, '0 | observed', r['regular'], len(r['late']))
refused = list(GUARD['refused'])
print('hook refusals during the whole reading | expected 0 | observed', len(refused))

fresh = os.path.join(OWN, 'fresh.pkl')                                   # the cases that must fail, own files only
with open(fresh, 'x') as f:
    f.write('made now')
neg = {'one file made just now in place of one scene': judge(paths[1:] + [fresh], N, START), 'one path fewer': judge(paths[1:], N, START), 'one path that is not there': judge(paths[1:] + [os.path.join(OWN, 'absent.pkl')], N, START)}
said = {k: [v['good'], v['paths'], [x[0] for x in v['late']], len(v['not_there'])] for k, v in neg.items()}
want = {'one file made just now in place of one scene': [False, N, [fresh], 0], 'one path fewer': [False, N - 1, [], 0], 'one path that is not there': [False, N, [], 1]}
for k in neg:
    print('must fail:', k, '| expected', want[k], '| observed', said[k])
os.mkdir(TRAP)
trapped = []
for act in (lambda: open(os.path.join(TRAP, 'x'), 'rb'), lambda: os.listdir(TRAP), lambda: os.scandir(TRAP)):
    try:
        act()
        trapped.append('went through')
    except PermissionError as e:
        trapped.append(str(e))
print('must fail: hook on a stand-in folder, one open and two listings | expected 3 refusals | observed', trapped)
ok = when(START) == '2026-12-06T00:07:31+08:00' and bound and below == N and r['good'] and refused == [] and said == want and trapped == ['preflight guard'] * 3
with open(OUT, 'x', encoding='utf-8') as f:
    json.dump({'start': when(START), 'facts': r, 'refusals': refused, 'negatives': said, 'hook_on_stand_in': trapped, 'good': ok}, f, indent=1)
print('B', 'PASS' if ok else 'STOP AND REPORT')
sys.exit(0 if ok else 1)
