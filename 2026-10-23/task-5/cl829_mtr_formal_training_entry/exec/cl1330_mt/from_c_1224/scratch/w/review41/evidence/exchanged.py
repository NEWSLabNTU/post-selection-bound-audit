"""Releases that exchange inputs, each given to the entry itself: does the label-free pass refuse? And one release bound to a planted window name."""
import copy, json, sys, time, types
from pathlib import Path
W = Path(__file__).resolve().parent
TOP = W.parents[1]
READY = TOP / 'run41/v2'
Q = W / 'snap/first_read_parent'
sys.modules['varied41'] = types.ModuleType('varied41')
sys.path[:0] = [str(Q / 'rehearsal'), str(Q / 'code')]
import run41
parts = json.loads((READY / 'varied_ppp/parts.json').read_bytes())
base = W / 'y'
base.mkdir(exist_ok=True)
hooks = Q / 'rehearsal/hooks41.py'
def go(name, **changes):
    k = 1
    while (base / ('%s_%02d' % (name, k))).exists(): k += 1
    here = base / ('%s_%02d' % (name, k)); here.mkdir()
    release, sha = run41.issue41.issue(here / 'issue', Q / 'code', parts, run=name, root=str(here / 'root'), rehearsal=dict(
        root=str(TOP), files='disk', module=dict(path=str(hooks), sha256=run41.H(hooks.read_bytes())), args=dict(faults={}, generated='none', note=str(here / 'opened_labels.txt'))), **changes)
    t = time.time()
    rc, said, err = run41.call(release, sha, 'prelabel')
    a = here / 'root/admin'
    words = [(x.get('state'), x.get('category'), x.get('kind'), x.get('where', [])[-1:]) for p in sorted(a.glob('prelabel*.out')) for x in map(json.loads, p.read_text().splitlines())] if a.exists() else said[-1:]
    print(name, 'rc', rc, 'access', len(list(a.glob('ACCESS*'))) if a.exists() else 0, '%.0f s' % (time.time() - t), *words, sep='\n   ')
L = parts['ledgers']
def led(f):
    x = copy.deepcopy(L); f(x); return x
def ex(a, b):
    def f(x): x[a[0]][a[1]], x[b[0]][b[1]] = x[b[0]][b[1]], x[a[0]][a[1]]
    return led(f)
go('O_and_O_CERT_of_07', ledgers=ex(('20261007', 'O'), ('20261007', 'O_CERT')))
go('F_and_C_of_07', ledgers=ex(('20261007', 'F'), ('20261007', 'C')))
go('C_of_07_and_08', ledgers=ex(('20261007', 'C'), ('20261008', 'C')))
go('F_of_07_and_08', ledgers=ex(('20261007', 'F'), ('20261008', 'F')))
go('O_of_07_and_08', ledgers=ex(('20261007', 'O'), ('20261008', 'O')))
lab = copy.deepcopy(parts['labels']); s = lab['seeds']; s['20261007'], s['20261008'] = s['20261008'], s['20261007']
go('labels_of_07_and_08', labels=lab)
print('done')
