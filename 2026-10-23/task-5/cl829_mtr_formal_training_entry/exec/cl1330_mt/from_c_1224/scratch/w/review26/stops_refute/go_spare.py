"""go.py <package folder name> <run name> <json: faults, own, answers, after>. after: 'line' or 'order'"""
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

B = Path(__file__).resolve().parent
Q, W = B / sys.argv[1], B.parents[1]
sys.path[:0] = [str(Q / 'rehearsal'), str(Q / 'code')]
import issue41
from store41 import wire
H, J = lambda b: hashlib.sha256(b).hexdigest(), lambda p: json.loads(Path(p).read_bytes())
name, a, s, k = sys.argv[2], json.loads(sys.argv[3]), 'seed_20261006', 1
while (B / 'runs' / ('%s_%02d' % (name, k))).exists():
    k += 1
here = B / 'runs' / ('%s_%02d' % (name, k))
here.mkdir(mode=0o700)
(here / 'spare').mkdir(mode=0o700)
hooks, note = B / 'myhooks.py', here / 'labels_opened.txt'
release, sha = issue41.issue(here / 'issue', Q / 'code', J(W / 'run41/v2/varied_ppp/parts.json'), root=str(here / 'root'), run='x', poll_seconds=.2, **(dict(spare_root=str(here / 'spare')) if a.get('spare') else {}), rehearsal=dict(
    root=str(W), files='disk', module=dict(path=str(hooks), sha256=H(hooks.read_bytes())),
    args=dict(faults={s: a.get('faults', [])}, own={s: a.get('own', [])}, generated='none', note=str(note), hooks41=str(Q / 'rehearsal/hooks41.py'))))
root = here / 'root'
admin, handed = root / 'admin', root / 'admin/HANDED_20261006.json'


def entry(step, answers=()):
    p = subprocess.Popen([sys.executable, '-B', '-s', str(Q / 'code/parent41.py'), str(release), sha, step], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    while p.poll() is None:
        for h, word in zip(sorted(admin.glob('HOLD_*.json')) if admin.exists() else (), answers):
            o = root / 'orders' / h.name.replace('HOLD', 'ORDER')
            if not o.exists():
                try:
                    x = J(h)
                except (ValueError, OSError):
                    continue
                f = x.get('fault')
                print('HOLD', h.stem[-2:], x['state'], 'allowed', x['allowed'], 'fault', {k: f[k] for k in ('kind', 'category')} | {'last': f['where'][-3:]} if type(f) is dict else f,
                      {k: x[k] for k in ('differs', 'open', 'rc') if k in x}, [Path(q).name for q in x['folders']], '->', word, flush=True)
                (root / 'orders/part').write_bytes(wire(dict(seed=20261006, hold=H(h.read_bytes()), action=word, by='rehearsal')))
                os.replace(root / 'orders/part', o)
        time.sleep(.1)
    out, err = p.communicate()
    print('entry', step, 'exit', p.returncode, err[-600:].decode() if err else '')
    return p.returncode


def look():
    st = sorted(admin.glob('STATE_20261006_*.json'))
    if st:
        x = J(st[-1])
        print('  last', st[-1].stem[-8:], {k: x[k] for k in ('open', 'changed', 'differs') if k in x}, [Path(f).name for f in x['folders']], 'failure', x['handed']['failure'])
    if handed.exists():
        x = J(handed)
        print('  HANDED', {k: x.get(k) for k in ('acceptance', 'open', 'differs')}, 'judged', 'none' if x['judged'] == 'none' else 'by a person', [Path(f).name for f in x['folders']], 'C' in x['handed']['receipts'], 'F', x['handed']['receipts']['F'][:12],
              'F_decision' in x['handed']['receipts'])
    for l in sorted(admin.glob('20261006_*.out'))[-1].read_text().splitlines()[-2:]:
        print('  said', {k: v for k, v in json.loads(l).items() if k not in ('at', 'seed', 'step', 'hold', 'peak_mb', 'seconds')})


if entry('prelabel'):
    sys.exit('prelabel')
entry('20261006', a.get('answers', []))
look()
for w in a.get('after', []):
    if w == 'order':
        (root / 'orders/ORDER_20261006_close.json').write_bytes(wire(dict(seed=20261006, hold=H(max(admin.glob('STATE_20261006_*.json'), key=lambda p: int(p.stem.split('_')[2])).read_bytes()), action='accept', by='rehearsal')))
    print('--', w)
    entry('20261006')
    look()
for f in sorted((root / 'records_20261006').iterdir()):
    print(f.name, {p.name: H(p.read_bytes())[:12] for p in sorted(f.iterdir())} if f.name.startswith('stage') else sorted(p.name for p in f.iterdir()))
for c in sorted(admin.glob('CHECK_20261006_*.json')):
    x = J(c)
    print(c.stem, x['rc'], [Path(f).name for f in x['folders']], x['out'].splitlines()[-1:], [l for l in x['out'].splitlines() if 'F_decision' in l][:2])
print('label files opened', note.read_text().count('\n'), 'different', len(set(note.read_text().splitlines())))
if (here / 'own.jsonl').exists():
    print((here / 'own.jsonl').read_text().strip())
