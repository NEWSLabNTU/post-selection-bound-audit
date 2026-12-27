"""Shared by my drivers. The programs under review are run from their own folder, unchanged; data are the ready sets, read only."""
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

ME = Path(__file__).resolve().parent
Q = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent').resolve()
V2 = ME.parent.parent / 'run41' / 'v2'
sys.path[:0] = [str(Q / 'rehearsal'), str(Q / 'code'), str(Q.parent / 'first_read_fields')]
import common41 as c
import issue41
import parent41
import run41
from store41 import wire

J = lambda p: json.loads(Path(p).read_bytes())
H = lambda b: hashlib.sha256(b).hexdigest()
parts = J(V2 / 'varied_ppp' / 'parts.json')


def new(name):
    k = 1
    while (ME / 'runs' / ('%s_%02d' % (name, k))).exists():
        k += 1
    p = ME / 'runs' / ('%s_%02d' % (name, k))
    p.mkdir(parents=True)
    return p


def issue(here, faults=None, parts=parts, **changes):
    (here / 'notes').mkdir(exist_ok=True)
    changes.setdefault('root', str(here / 'root'))
    changes.setdefault('run', 'r')
    m = ME / 'faults.py'
    return issue41.issue(here / 'issue', Q / 'code', parts, rehearsal=lambda x: dict(
        x, module=dict(path=str(m), sha256=H(m.read_bytes())), args=dict(here=str(here), note=str(here / 'opened.txt'), faults=faults or {})), **changes)


def prelabelled(path, sha):
    """Root made by parent41.prepare(); the three receipts of an accepted earlier run on the same set, with this release's digest."""
    rel = c.release(path, sha)
    r = parent41.prepare(rel, str(Path(path).resolve()))
    for s in c.SEEDS:
        x = J(V2 / 'plain_02/root/admin' / ('PRELABEL_%d.json' % s))
        x['release'] = sha
        parent41.put(r.path('PRELABEL', s), wire(x))
    return r


def call(path, sha, step):
    rc, said, err = run41.call(path, sha, step)
    print('$ parent41.py %s/RELEASE.json %s.. %s  -> exit %s' % (Path(path).parent.name, sha[:8], step, rc))
    for x in said:
        print('    ', json.dumps({k: v for k, v in x.items() if k not in ('at', 'where', 'pid', 'kind', 'order')}))
    if err:
        print('     stderr', err[-600:])
    return rc, said


def order(root, seed, k, action, by='reviewer'):
    h = root / 'admin' / ('HOLD_%s_%02d.json' % (seed, k))
    t = root / 'orders' / ('ORDER_%s_%02d.json' % (seed, k))
    t.write_bytes(wire(dict(seed=int(seed), hold=H(h.read_bytes()), action=action, by=by)))


def until(p, seconds=60, alive=None):
    t = time.time()
    while not Path(p).exists():
        assert time.time() - t < seconds, str(p)
        time.sleep(.05)


def said(root, name):
    p = root / 'admin' / name
    for line in p.read_text('utf-8').splitlines():
        x = json.loads(line)
        print('     %s:' % name, json.dumps({k: v for k, v in x.items() if k not in ('at', 'where', 'order')}))


def listing(root, pattern='*'):
    print('     admin:', ' '.join(sorted(p.name for p in (root / 'admin').glob(pattern))))


def opened(here):
    p = here / 'opened.txt'
    x = [l.split(' ', 2) for l in p.read_text().splitlines()] if p.exists() else []
    print('     label files opened:', len(x), '| by', len({a for a, *_ in x}), 'process(es) |', [Path(z).name for _, _, z in x])
    return x
