"""PC stand-in for the S5 p01 end receipt (research 11, 2026-12-22).  No server, no real record.

Runs collect_end_s5.sh with Git Bash on the PC three-lane run runs/f4/L3 (same rec5/lanes5 code, invented data),
wraps the output as an ssh_log record in a local test folder, and checks that receive5.verify accepts it and refuses
each single-field violation with ValueError.  Expectations for the PC run come from its own start lines (pc-L3).
"""
import hashlib, json, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent            # l241/check
L241 = HERE.parent
PORT = L241.parent
L3 = PORT / 'runs/f4/L3'
BASH = r'C:\Program Files\Git\bin\bash.exe'
OUT = HERE / "receive5_cases_r2"
EMPTY = hashlib.sha256(b'').hexdigest()
sys.path.insert(0, str(L241))
import receive5 as rv


def sha(b):
    return hashlib.sha256(b).hexdigest()


script = (L241 / 'collect_end_s5.sh').read_bytes()
root_posix = '/' + str(L3)[0].lower() + str(L3)[2:].replace('\\', '/')
p = subprocess.run([BASH, str(L241 / 'collect_end_s5.sh'), root_posix], capture_output=True)
assert p.returncode == 0 and p.stderr == b'', (p.returncode, p.stderr[:300])
good = p.stdout.decode('utf-8').replace('\r\n', '\n')

pids = {}
for L in 'ABC':
    first = json.loads((L3 / 'admin' / (L + '.log.jsonl')).read_text().splitlines()[0])
    assert first['t'] == 'start'
    pids[L] = first['pid']
expect = dict(root=root_posix, context='pc-L3', attempt='PC-L3', pids=pids, request=sha(script))

if OUT.exists():
    shutil.rmtree(OUT)
n = [90000]


def record(text, request=None):
    n[0] += 1
    f = OUT / ('%d_10.4.42.241' % n[0])
    f.mkdir(parents=True)
    raw = text.encode('utf-8')
    (f / 'stdout.txt').write_bytes(raw)
    (f / 'stderr.txt').write_bytes(b'')
    (f / 'meta.json').write_text(json.dumps(dict(n=n[0], host='10.4.42.241', rc=0,
        request_sha256=request or sha(script), stdout_sha256=sha(raw), stderr_sha256=EMPTY)))
    return n[0], sha(raw)


def run(text, request=None, stdout=None):
    k, h = record(text, request)
    return rv.verify(k, stdout or h, log=OUT, expect=expect)


lines = good.splitlines()
print('collected lines', len(lines))
res = run(good)
print('good case accepted:', json.dumps(res, sort_keys=True)[:600])


def swap(pred, new):
    # r2: a selector sees the line index too, so a lane-bound selector picks only that lane's line
    hits = [i for i, x in enumerate(lines) if pred(x, i)]
    assert len(hits) == 1, ('case selects', len(hits))
    out = list(lines)
    if new is None:
        del out[hits[0]]
    else:
        out[hits[0]] = new(out[hits[0]])
    return '\n'.join(out) + '\n'


def jedit(prefix, **kw):
    def f(x):
        head, _, body = x.partition(prefix)
        d = json.loads(body)
        d.update(kw)
        return head + prefix + json.dumps(d, sort_keys=True, separators=(',', ':'))
    return f


lane_of = {}
cur = None
for i, x in enumerate(lines):
    if x.startswith('== LANE '):
        cur = x[-1]
    elif x.startswith(('USED', 'DONE', 'PKL', 'E9', 'PROC')):
        cur = None
    lane_of[i] = cur


def in_lane(L, pred):
    return lambda x, i, _L=L: lane_of[i] == _L and pred(x)


def anyline(pred):
    return lambda x, i: pred(x)


first_group_A = [x for i, x in enumerate(lines) if lane_of[i] == 'A' and '"t":"group"' in x][0]
cases = [
    ('A exit code 1', anyline(lambda x: x.startswith('EXIT ') and '"lane": "A"' in x), lambda x: x.replace('"rc": 0', '"rc": 1')),
    ('B state line written', in_lane('B', lambda x: x == 'STATE empty'),
     lambda x: 'STATE {"lane":"B","reason":"budget","state":"hold"}'),
    ('use record b07 missing', anyline(lambda x: x.startswith('USED b07 ')), None),
    ('use record b05 claims lane B', anyline(lambda x: x.startswith('USED b05 ')), jedit('USED b05 ', lane='B')),
    ('use record b11 other context', anyline(lambda x: x.startswith('USED b11 ')), jedit('USED b11 ', context='other')),
    ('packet b12 digest differs', anyline(lambda x: x.startswith('PKL b12 ')), lambda x: x[:-4] + '0000'),
    ('packet b03 record repeated', anyline(lambda x: x.startswith('DONE b03 ')), lambda x: x + '\n' + x),
    ('E9 digest differs from seal', anyline(lambda x: x.startswith('E9 ')), lambda x: x[:-4] + '0000'),
    ('E9 missing', anyline(lambda x: x.startswith('E9 ')), lambda x: 'E9 none'),
    ('a process still running', anyline(lambda x: x.startswith('PROC ')), lambda x: 'PROC 1'),
    ('A one group line missing', anyline(lambda x: x == first_group_A), None),
    ('C decision says stop', in_lane('C', lambda x: '"t":"decision"' in x), jedit('LOG ', choice='stop')),
    ('C held line', in_lane('C', lambda x: '"t":"closed"' in x),
     lambda x: 'LOG {"lane":"C","reason":"budget","t":"held"}\n' + x),
    ('B closed with 35 groups', in_lane('B', lambda x: '"t":"closed"' in x), jedit('LOG ', groups=35)),
    ('collection not ended', anyline(lambda x: x == 'END'), None),
]
ok = 0
for name, pred, new in cases:
    text = swap(pred, new)
    try:
        run(text)
    except ValueError as e:
        print('refused as expected:', name, '->', e)
        ok += 1
    else:
        print('NOT REFUSED:', name)
for name, kw in (('request digest differs', dict(request='0' * 64)), ('stdout digest differs', dict(stdout='1' * 64))):
    try:
        run(good, **kw)
    except ValueError as e:
        print('refused as expected:', name, '->', e)
        ok += 1
    else:
        print('NOT REFUSED:', name)
total = len(cases) + 2
print('cases', total, 'refused', ok)
print('RESULT:', 'PASS' if ok == total else 'FAIL')
