"""two.py <live run with two stages> : deaths made from it by copying, folder by folder; and <run with a finish that sealed nothing>."""
import shutil, sys
from pathlib import Path
from types import SimpleNamespace as NS
H = Path(__file__).resolve().parent
sys.path.insert(0, str(H / 'new/code'))
import json
import common41 as c, seed41
from store41 import wire, sha
J = lambda p: json.loads(Path(p).read_bytes())
live, name, seed = Path(sys.argv[1]), sys.argv[2], 20261006
doc, relsha = J(live / 'issue/issue_01/RELEASE.json'), sha((live / 'issue/issue_01/RELEASE.json').read_bytes())
final = J(live / 'root/admin/HANDED_20261006.json')
R0, spare0 = live / 'root/records_20261006', live / 'spare'
lines = (live / 'root/admin/STORE_20261006.jsonl').read_bytes().splitlines(True)
if spare0.exists():
    for p in spare0.glob('*/STORE_20261006.jsonl'):
        lines += [b'S' + l for l in p.read_bytes().splitlines(True)]
order = [R0 / n for n in sorted((p.name for p in R0.glob('stage_*')))] + sorted([p for p in R0.glob('finish_*')] + [p for p in spare0.glob('*/records_20261006/finish_*')], key=lambda p: p.name)
ev, at = [], -1
for l in lines:
    e = json.loads(l.lstrip(b'S'))
    if e['arm'] == 'F':
        at += 1
    f = order[at]
    if e['event'] == 'sealed' and not (f / e['arm']).exists() or e['event'] == 'failed' and not (f / (e['arm'] + '.unsealed')).exists():
        f = next(g for g in order[at + 1:] if (g / (e['arm'] if e['event'] == 'sealed' else e['arm'] + '.unsealed')).exists())
    ev.append((l, e, f))
print(name, 'live acceptance', final['acceptance'], 'folders', [Path(f).name for f in final['folders']], 'unrecorded', final['handed']['unrecorded'], 'open', final['open'])
states = sorted((live / 'root/admin').glob('STATE_20261006_*.json'))
print([(i + 1, e['event'], e['arm'], f.name) for i, (_, e, f) in enumerate(ev)])
print('states', [(s.name, len(J(s)['handed']['receipts']), sorted(J(s)['handed']['unrecorded'])) for s in states])
for n in range(2, len(ev) + 1):
    for k in range(len(states) + 1):
        if any(not set(J(s)['handed']['receipts']) <= {e['arm'] for _, e, _ in ev[:n] if e['event'] == 'sealed'} or not set(J(s)['handed']['unrecorded']) <= {e['arm'] for _, e, _ in ev[:n]} for s in states[:k]):
            break
        if k and n < 9:
            break
        w = H / 'replay' / name / ('n%02d_%d' % (n, k))
        (w / 'root/admin').mkdir(parents=True)
        d = dict(doc, root=str(w / 'root'), spare_root=str(w / 'spare') if spare0.exists() else 'none')
        r = c.Run(NS(doc=d, sha=relsha))
        r.records(seed).mkdir()
        if r.spare:
            r.records(seed, True).mkdir(parents=True)
        move = {str(f): r.records(seed, str(f).startswith(str(spare0))) / f.name for f in order}
        for l, e, f in ev[:n]:
            move[str(f)].mkdir(exist_ok=True)
            with open((r.spare if l[:1] == b'S' else r.admin) / 'STORE_20261006.jsonl', 'ab') as g:
                g.write(l.lstrip(b'S'))
            a = e['arm'] if e['event'] == 'sealed' else e['arm'] + '.unsealed'
            shutil.copyfile(f / a, move[str(f)] / a)
        shutil.copyfile(live / 'root/admin/PRELABEL_20261006.json', r.path('PRELABEL', seed))
        for s in states[:k]:
            x = J(s)
            (r.admin / s.name).write_bytes(wire(dict(x, folders=[str(move[str(Path(f))]) for f in x['folders']])))
        try:
            x, num = seed41.last_state(r, seed)
            seed41.opens(x)
        except Exception as e:
            print(n, k, 'REFUSED', type(e).__name__, e)
            continue
        asks = {a: x[a] for a in ('open', 'changed', 'unlogged', 'passed_over') if x.get(a)}
        more = ''
        if n == len(ev):
            more = {a: (x['handed'][a], final['handed'][a]) for a in final['handed'] if x['handed'][a] != final['handed'][a]}
        print(n, 'states', k, 'live used', num is not None, 'folders', [Path(f).name for f in x['folders']], asks, 'unrecorded', x['handed']['unrecorded'], 'failure', x['handed']['failure'], 'against live', more)
