"""One rehearsal of my own. Usage: drive.py <name> <json: faults, mine, own, answers, spare, after, step>
after: list of what to do when the entry has ended: 'line' = the same line once more; 'order' = order for the close, then the line"""
import hashlib, json, os, subprocess, sys, time
from pathlib import Path
M = Path(__file__).resolve().parent
Q = M / os.environ.get('PKG', 'pkg')
S = M.parents[1]
sys.path[:0] = [str(Q / 'rehearsal'), str(Q / 'code')]
import issue41
from store41 import wire
H, J = lambda b: hashlib.sha256(b).hexdigest(), lambda p: json.loads(Path(p).read_bytes())
name, a = sys.argv[1], json.loads(sys.argv[2])
k = 1
while (M / 'runs' / ('%s_%02d' % (name, k))).exists():
    k += 1
here = M / 'runs' / ('%s_%02d' % (name, k))
here.mkdir(mode=0o700)
hooks, note, more = M / 'hooksC.py', here / 'opened_labels.txt', {}
if a.get('spare'):
    (here / 'spare').mkdir()
    more = dict(spare_root=str(here / 'spare'))
s = 'seed_20261006'
release, sha = issue41.issue(here / 'issue', Q / 'code', J(S / 'run41/v2/varied_ppp/parts.json'), root=str(here / 'root'), run='r' + str(k), poll_seconds=.2, rehearsal=dict(
    root=str(S), files='disk', module=dict(path=str(hooks), sha256=H(hooks.read_bytes())),
    args=dict(faults={s: a.get('faults', [])}, generated='none', note=str(note), mine={s: a.get('mine', [])}, own={s: a.get('own', [])}, hooks41=str(Q / 'rehearsal/hooks41.py'),
              hooks24=str(Q / 'records/hooks24.py'), hooks26=str(Q / 'records/hooks26.py'))), **more)
root, admin = here / 'root', here / 'root/admin'
handed = admin / 'HANDED_20261006.json'
kept = {}


def records():
    return {p.relative_to(root).as_posix(): H(p.read_bytes())[:12] for p in (root / 'records_20261006').rglob('*') if p.is_file()} if (root / 'records_20261006').exists() else {}


def entry(step, answers=()):
    global kept
    p = subprocess.Popen([sys.executable, '-B', '-s', str(Q / 'code/parent41.py'), str(release), sha, step], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    while p.poll() is None:
        for h, action in zip(sorted(admin.glob('HOLD_*.json')) if admin.exists() else (), answers):
            o = root / 'orders' / h.name.replace('HOLD', 'ORDER')
            if not o.exists():
                try:
                    x = J(h)
                except ValueError:
                    continue
                now = records()
                changed = [k for k in kept if now.get(k) != kept[k]]
                kept = now
                print('HOLD', h.name[14:16], {k: x[k] for k in x if k in ('state', 'allowed', 'fault', 'differs', 'open', 'rc', 'unrecorded')}, 'folders', [Path(f).name for f in x['folders']], '->', action,
                      '| sealed before and now other:', changed, flush=True)
                (root / 'orders/part').write_bytes(wire(dict(seed=20261006, hold=H(h.read_bytes()), action=action, by='rehearsal')))
                os.replace(root / 'orders/part', o)
        time.sleep(.1)
    out, err = p.communicate()
    if err:
        print('stderr', err[-800:])
    print('exit of the entry', p.returncode, [(x.get('step'), x['state'], x.get('category')) for x in map(json.loads, out.splitlines())][-2:])
    return p.returncode


def look(what):
    st = sorted(admin.glob('STATE_20261006_*.json'))
    if st:
        x = J(st[-1])
        print(what, 'last', st[-1].name, {k: x.get(k) for k in ('open', 'changed', 'differs', 'unlogged', 'passed_over')}, [Path(f).name for f in x['folders']], 'C' in x['handed']['receipts'], x['handed']['failure'])
    if handed.exists():
        x = J(handed)
        print(what, 'HANDED', {k: x.get(k) for k in ('acceptance', 'open', 'differs')}, 'judged', x['judged'] != 'none', [Path(f).name for f in x['folders']], sorted(x['handed']['receipts']))
        where = {p.name: H(p.read_bytes()) for f in x['folders'] for p in Path(f).iterdir() if '.' not in p.name}
        print('      receipts = files:', where == x['handed']['receipts'])
    outs = sorted(admin.glob('20261006_*.out'))
    if outs:
        for l in outs[-1].read_text().splitlines()[-3:]:
            print('      said', l[:420])


step = a.get('step', '20261006')
if entry('prelabel'):
    sys.exit('prelabel')
entry(step, a.get('answers', []))
look('after')
for what in a.get('after', []):
    if what == 'order':
        (root / 'orders/ORDER_20261006_close.json').write_bytes(wire(dict(seed=20261006, hold=H(sorted(admin.glob('STATE_20261006_*.json'))[-1].read_bytes()), action='accept', by='rehearsal')))
    print('--', what)
    entry(step)
    look(what)
now = records()
print('records seen at a HOLD and other now:', [k for k in kept if now.get(k) != kept[k]])
for c in sorted(admin.glob('CHECK_20261006_*.json')):
    x = J(c)
    print(c.name, x['rc'], [Path(f).name for f in x['folders']], x['out'].splitlines()[-1:], [l for l in x['out'].splitlines() if l.startswith(('REFUSED', 'C:')) or 'F_decision' in l][:4])
print('label files opened', note.read_text().split() if False else len(note.read_text().splitlines()), 'different', len(set(note.read_text().splitlines())))
if (here / 'own.jsonl').exists():
    print((here / 'own.jsonl').read_text())
print('folder', here)
