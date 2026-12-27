import json, os, subprocess, sys, time
from pathlib import Path
import mk
PY, H = sys.executable, Path(__file__).resolve().parent
(H / 'go_after.py').write_text(r'''"""go_after.py <world>: driver, but one temporary file in BASE is there when the state AFTER the removal lists the folder and gone when it is looked at."""
import os, sys
w = sys.argv[1]
import driver
m = driver.m; k, r0, n = m.kind, m.rest, [0]
p = m.long(m.BASE + '\\tmp_of_the_session.txt')
def rest():
    n[0] += 1
    if n[0] == 2: open(p, 'w').close()
    return r0()
def kind(q):
    if q == p and n[0] == 2: os.unlink(p)
    return k(q)
m.rest, m.kind = rest, kind
sys.exit(m.main(sys.argv[2:]))
''', 'utf-8')
def go(prog, w):
    return subprocess.run([PY, '-B', '-X', 'utf8', str(H / prog), str(w), 'delete', mk.SHA, str(w / 'words.txt')], capture_output=True, text=True, encoding='utf-8')
def show(t, w, r):
    print('##', t, '\n   exit', r.returncode); [print('   out', x[:200]) for x in r.stdout.splitlines()]; [print('   err', x[:260]) for x in r.stderr.splitlines()[-3:]]
    print('   receipt', [list(x) for x in mk.lines(w) or []], 'entries left', os.listdir(w / 'scratch/w'))
w = mk.make('G2_after', entries=2, folders=1, files=1); show('G2: a temporary file goes away between listing and look, after the removal', w, go('go_after.py', w))
# no hook at all: another process makes and removes small files in BASE all the time
(H / 'busy.py').write_text('''import os, sys, time
d, t = sys.argv[1], time.time()
print('go', flush=True)
while time.time() - t < 12:
    for i in range(30): open(os.path.join(d, 'tmp%03d' % i), 'w').close()
    for i in range(30): os.unlink(os.path.join(d, 'tmp%03d' % i))
''', 'utf-8')
from collections import Counter
c = Counter()
w = mk.make('G3_busy', entries=1, folders=1, files=1)
b = subprocess.Popen([PY, '-B', str(H / 'busy.py'), str(w / 'scratch')], stdout=subprocess.PIPE, text=True); b.stdout.readline()
t = time.time(); i = 0
while time.time() - t < 9:
    (w / 'consts.json').exists()
    r = go('driver.py', w); L = mk.lines(w); c[(r.returncode, 'receipt lines %s' % (None if L is None else len(L)), (r.stdout.splitlines() + r.stderr.splitlines()[-1:])[-1][:70])] += 1
    if L: 
        if len(L) == 2: print('   err', r.stderr.splitlines()[-1][:200])
        i += 1; os.rename(w / 'RECEIPT.jsonl', w / ('R%d.jsonl' % i))
        q = w / 'scratch/w/e00/run000/sub'; q.mkdir(parents=True); (q / 'f0000.bin').write_bytes(b'x' * 100)
b.wait(); print('## G3: another process makes and removes small files in BASE; outcomes', *c.items(), sep='\n   ')
