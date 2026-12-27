"""replay.py <live run folder> <seed> <out name>: from one LIVE run (HANDED written by the process of the read) every death is made by
copying: the first n events of the store logs, the records they name, the STATE files that stood then. last_state() of the program under
review is asked, and its hand-over is laid beside the state the live process had at that point."""
import json
import os
import shutil
import sys
from pathlib import Path
from types import SimpleNamespace as NS

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H / 'new/code'))
import common41 as c
import seed41
import staged_r10 as staged
from store41 import wire, sha

live, seed, name = Path(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
J = lambda p: json.loads(Path(p).read_bytes())
rel_path = next(live.glob('issue/issue_01/RELEASE.json'))
doc, relsha = J(rel_path), sha(rel_path.read_bytes())
final = J(live / 'root/admin' / ('HANDED_%d.json' % seed))
print('live HANDED closed:', final['closed'], 'acceptance', final['acceptance'], 'open', final['open'], 'failure', final['handed']['failure'])
states = sorted((live / 'root/admin').glob('STATE_%d_*.json' % seed))
root0, spare0 = Path(doc['root']), None if doc['spare_root'] == 'none' else Path(doc['spare_root']) / doc['run']
events = []
for disk, p in (('root', root0 / 'admin'), ('spare', spare0)):
    q = p and p / ('STORE_%d.jsonl' % seed)
    if q and q.exists():
        events += [(disk, l, json.loads(l)) for l in q.read_bytes().splitlines(True)]
home = {}
for b in (root0, spare0):
    for p in (b / ('records_%d' % seed)).glob('*/*') if b else ():
        home[p.name] = p
folders0 = [Path(f) for f in final['folders']]
base = H / 'replay' / name
base.mkdir(parents=True)
print('events', [(d, e['event'], e['arm']) for d, _, e in events])


def when(state):
    """number of events that stood before this STATE: everything it names is there."""
    h = J(state)['handed']
    names = set(h['receipts']) | set(h['unrecorded']) | ({'C'} if h['failure'] else set())
    return max(i for i, (_, _, e) in enumerate(events) if e['arm'] in names) + 1


stand = [(when(s), s) for s in states]
print('states stand after event', [(n, s.name) for n, s in stand])
first = next(i for i, (_, _, e) in enumerate(events) if e['event'] == 'sealed' and e['arm'].startswith('F_product')) + 1


def build(n, use, tag, cut=False, unsealed=None):
    at = base / tag
    (at / 'root/admin').mkdir(parents=True)
    d = dict(doc, root=str(at / 'root'), spare_root=str(at / 'spare') if spare0 else 'none')
    r = c.Run(NS(doc=d, sha=relsha))
    move = {}
    for f in folders0:
        spare = spare0 is not None and str(f).startswith(str(spare0))
        move[str(f)] = r.records(seed, spare) / f.name
    r.records(seed).mkdir()
    if spare0:
        r.records(seed, True).mkdir(parents=True)
    names = [e['arm'] for _, _, e in events[:n]]
    for i, f in enumerate(folders0):
        if i == 0 or any(home.get(a, Path('x/x')).parent == f for a in names):
            move[str(f)].mkdir()
    for disk, l, e in events[:n]:
        with open((r.admin if disk == 'root' else r.spare) / ('STORE_%d.jsonl' % seed), 'ab') as g:
            g.write(l)
        if e['event'] == 'sealed':
            shutil.copyfile(home[e['arm']], move[str(home[e['arm']].parent)] / e['arm'])
    shutil.copyfile(live / 'root/admin' / ('PRELABEL_%d.json' % seed), r.path('PRELABEL', seed))
    for s in use:
        x = J(s)
        (r.admin / s.name).write_bytes(wire(dict(x, folders=[str(move[f]) for f in x['folders']])))
    return r, move


def beside(tag, n, use):
    r, move = build(n, use, tag)
    try:
        x, k = seed41.last_state(r, seed)
    except Exception as e:
        print('%-18s REFUSED' % tag, type(e).__name__, e)
        return
    seed41.opens(x)
    asks = {a: x[a] for a in ('open', 'changed', 'unlogged', 'passed_over') if x.get(a)}
    done = [e for _, _, e in events[:n]]
    want = dict(receipts={e['arm']: e['sha256'] for e in done if e['event'] == 'sealed'},
                unrecorded={e['arm']: e['kind'] for e in done if e['event'] == 'failed' and e['arm'] != 'C'},
                failure=next((e['kind'] for e in done if e['event'] == 'failed' and e['arm'] == 'C'), None))
    note = []
    for a, w in want.items():
        if x['handed'][a] != w:
            g = x['handed'][a]
            note.append((a, g if a == 'failure' else sorted(set(map(str, g.items())) ^ set(map(str, w.items())))))
    if n == len(events):                                 # everything was sealed: the live hand-over is the measure
        y = {k: v for k, v in final.items()}
        y['folders'] = [str(move[f]) for f in y['folders']]
        for a in ('release', 'seed', 'handed', 'folders', 'unannotated', 'open'):
            if x[a] != y[a]:
                note.append(('LIVE differs in ' + a, x[a], y[a]))
    print('%-18s live state used %-5s asks %s item12 %s | differs: %s' % (tag, k is not None, asks, 'as live' if x['handed']['item12'] == final['handed']['item12'] else x['handed']['item12'], note))
    # the line given again: the same answer
    if k is None:
        c.whole(r.path('STATE', seed, 1 + max([seed41.number_of(p) for p in r.admin.glob('STATE_%d_*.json' % seed)], default=0)), wire(x))
        y, k2 = seed41.last_state(r, seed)
        print('%-18s   given again: %s' % ('', 'the same' if y == x and k2 else ('DIFFERENT', k2, y)))


for n in range(first, len(events) + 1):
    past = [s for m, s in stand if m <= n]
    if len(past) == 0 or n < len(events):
        beside('n%02d' % n, n, past)
    if n in [m for m, _ in stand]:                       # died just before the STATE of this point was written
        beside('n%02d_before' % n, n, [s for m, s in stand if m < n])
        beside('n%02d_with' % n, n, past)
