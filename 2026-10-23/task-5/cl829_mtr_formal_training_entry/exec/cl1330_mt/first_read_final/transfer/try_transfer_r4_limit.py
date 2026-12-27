"""The two halves of the transfer on made-up ledgers on the PC, with a shell in place of ssh. Must pass: complete copy with a break in between, a broken
piece fetched again. Must fail: one byte changed on the way, one file missing, one file too many, a wrong pin, too little room. Usage: try_transfer.py <new folder>"""
import hashlib
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
import time
from pathlib import Path
X, D = Path(__file__).resolve().parent, Path(sys.argv[1]).resolve()
D.mkdir(parents=True)
GIT = 'C:/Program Files/Git'
sha = lambda b: hashlib.sha256(b).hexdigest()
px = lambda p: '/' + str(p)[0].lower() + str(p)[2:].replace('\\', '/')
bad = 0


def check(what, observed, expected):
    global bad
    bad += observed != expected
    print('ok  ' if observed == expected else 'FAIL', what, '\n       observed', observed, '\n       expected', expected, flush=True)


def ledger(at, n, order):
    at.mkdir(parents=True)
    root = at / 'ledger' if order else at
    (root / 'w').mkdir(parents=True)
    rows = []
    for i in range(n):
        b = os.urandom(20000 + i)
        name = 'w/%s.npz' % sha(b'%d' % i)[:24]
        (root / name).write_bytes(b)
        rows.append(dict(file=name, sha256=sha(b)))
    (root / 'LEDGER.jsonl').write_bytes(b''.join((json.dumps(r) + '\n').encode() for r in rows))
    for k in ('HEADER.json', 'RUN_IDENTITY.json', 'READBACK.json'):
        (root / k).write_bytes(os.urandom(500))
    pins = {k: sha((root / k).read_bytes()) for k in ('HEADER.json', 'RUN_IDENTITY.json', 'READBACK.json', 'LEDGER.jsonl')}
    closed = {}
    if order:
        (at / 'CLOSED').write_bytes(b'closed\n')
        (at / 'TAIL.json').write_bytes(b'{}\n')
        (at / 'produce_TMPDIR').mkdir()
        (at / 'produce_TMPDIR/x').write_bytes(b'not wanted')
        closed = {'CLOSED': sha(b'closed\n')}
    return pins, closed


def plan(case, free=1):
    d = D / case
    items = []
    for name, order in (('07_O', True), ('07_F', False)):
        pins, closed = ledger(d / 'on139' / name, 40, order)
        items.append(dict(name=name, source=px(d / 'on139' / name), inner='ledger' if order else '', pins=pins, closed=closed, windows=40, files=0))
    for k in ('at133', 'at241'):
        (d / k).mkdir()
    for a, b in (('pull133.py', 'at133'), ('receive241_r4.py', 'at241')):
        (d / b / a).write_bytes((X / a).read_bytes())
    (d / 'at241' / 'LIMIT').write_text('30')
    p = dict(test=1, mount=str(d), shared=str(d / 'shared'), home=str(d / 'home'), remote=[GIT + '/usr/bin/bash.exe', '-c'], ionice='', piece_bytes=200000, tries=2, pause_s=1,
             poll_s=.2, wait_s=12, keep_free_bytes=free, ledgers=items)
    return d, p


def run(d, p, both=True):
    (d / 'plan.json').write_text(json.dumps(p))
    e = dict(os.environ, PATH=os.environ['PATH'] + ';' + GIT.replace('/', '\\') + '\\usr\\bin')
    a = [subprocess.Popen([sys.executable, '-B', str(d / k / n), str(d / 'plan.json')], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=e)
         for k, n in ((('at133', 'pull133.py'), ('at241', 'receive241_r4.py')) if both else (('at241', 'receive241_r4.py'),))]
    out = [x.communicate(timeout=100)[0].decode('utf-8', 'replace') for x in a]
    for k, o in zip(('a', 'b'), out):
        (d / ('log_%s_%d.txt' % (k, time.time_ns()))).write_text(o)
    return [x.returncode for x in a], out


verdicts = lambda d: {p.name.split('.')[0].rsplit('_', 1)[0] if 'REFUSED' in p.name else p.stem: json.loads(p.read_bytes())['accepted'] for p in sorted((d / 'home/admin').glob('*D_*.json'))}

d, p = plan('whole')
(d / 'at133/STOP').write_text('')
(d / 'at241/STOP').write_text('')
check('STOP before anything', run(d, p)[0], [0, 0])
for k in ('at133', 'at241'):
    (d / k / 'STOP').rename(d / k / 'STOP_away')
rc, out = run(d, p)
check('whole way', (rc, verdicts(d)), ([0, 0], {'ACCEPTED_07_F': True, 'ACCEPTED_07_O': True}))
z = json.loads((d / 'home/admin/ACCEPTED_07_O.json').read_bytes())
check('what has no digest on record is named; the scratch folders stay behind', (z['without_a_digest_on_record'], (d / 'home/07_O/produce_TMPDIR').exists(), z['windows']), (['TAIL.json'], False, 40))
check('given again: nothing is done twice', (run(d, p)[0], len(list((d / 'home/admin').glob('*.came.json')))), ([0, 0], len(list((d / 'shared/markers').glob('07_?.0*.json')))))


CASES = (('byte', 'a byte changed on the Lab Drive', 8), ('extra', 'a file too many here', 8), ('missing', 'a file lost on 139 before the list', 8), ('pin', 'a wrong pin', 8), ('room', 'too little room', 7))


def one(z):
    case, act, rc_want = z
    d, p = plan(case, free=1 << 60 if case == 'room' else 1)
    if case == 'missing':
        next((d / 'on139/07_F/w').iterdir()).rename(d / 'lost.npz')
    if case == 'pin':
        p['ledgers'][1]['pins']['HEADER.json'] = '0' * 64
    (d / 'plan.json').write_text(json.dumps(p))
    r = subprocess.run([sys.executable, '-B', str(d / 'at133/pull133.py'), str(d / 'plan.json')], capture_output=True, timeout=100)
    if case == 'byte':
        q = sorted((d / 'shared/07_F/w').iterdir())[7]
        b = bytearray(q.read_bytes())
        b[100] ^= 1
        q.write_bytes(b)
    if case == 'extra':
        (d / 'home/07_F/w').mkdir(parents=True)
        (d / 'home/07_F/w/foreign.npz').write_bytes(b'1')
    try:
        rc, out = run(d, p, both=False)
        res = rc[0], verdicts(d).get('ACCEPTED_07_F')
    except Exception as e:
        res = type(e).__name__, None
    why = [json.loads(q.read_bytes()).get('why') for q in (d / 'home/admin').glob('REFUSED_*')]
    return act + ' is refused', (*res, why), (rc_want, None, dict(missing=['missing'], room=[]).get(case, [None]))


with ThreadPoolExecutor(5) as pool:
    for z in pool.map(one, CASES):
        check(*z)
print('failed=%d' % bad)
sys.exit(bool(bad))
