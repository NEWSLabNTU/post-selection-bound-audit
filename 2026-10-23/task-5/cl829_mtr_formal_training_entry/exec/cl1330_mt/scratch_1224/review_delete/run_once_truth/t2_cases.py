import os, subprocess, sys, time, json, threading, shutil
from pathlib import Path
import mk
PY, H = sys.executable, Path(__file__).resolve().parent
def run(w, *a, sha=mk.SHA, words=None, timeout=100):
    r = subprocess.run([PY, '-B', '-X', 'utf8', str(H / 'driver.py'), str(w), *(a or ('delete', sha, str(words or w / 'words.txt')))], capture_output=True, text=True, encoding='utf-8', timeout=timeout)
    return r.returncode, r.stdout.strip().splitlines(), r.stderr.strip().splitlines()
def hold(p, s, share):
    h = subprocess.Popen([PY, '-B', str(H / 'hold.py'), str(p), str(s), share], stdout=subprocess.PIPE, text=True); print('   holder:', h.stdout.readline().strip()); return h
def there(w):
    b = w / 'scratch/w'; return sum(len(d) + len(f) for _, d, f in os.walk(b))
def show(t, w, r):
    print('##', t); print('   exit', r[0]); [print('   out ', x[:400]) for x in r[1]]; [print('   err ', x[:300]) for x in r[2][-3:]]
    L = mk.lines(w); print('   receipt', None if L is None else [list(x) for x in L]); 
    if L and 'removed' in L[-1]: print('   last', json.dumps(L[-1], ensure_ascii=False)[:900])
    print('   still there below w:', there(w))
want = set(sys.argv[1:])
def on(x): return not want or x in want
if on('A'):   # a file held for 1.5 s by a reader that does not share deletion
    w = mk.make('A_lock', entries=3, folders=2, files=2); f = w / 'scratch/w/e01/run000/sub/f0001.bin'
    h = hold(f, 1.5, 'read'); show('check while a file is held', w, run(w, 'check')); 
    show('A: delete while one file is held for 1.5 s', w, run(w)); h.wait(); time.sleep(.2)
    print('   the holder is gone, once more:'); show('A2 second call', w, run(w))
if on('B'):   # a folder held with no sharing when the removal comes to it
    w = mk.make('B_dir', entries=3, folders=2, files=2)
    sys.argv = ['driver.py', str(w)]; import driver; m = driver.m
    c = m.check; hs = []
    def later():
        r = c(); hs.append(hold(w / 'scratch/w/e00/run001/sub', 1.5, 'none')); return r
    m.check = later
    import io, contextlib; o = io.StringIO()
    with contextlib.redirect_stdout(o): rc = m.main(['delete', mk.SHA, str(w / 'words.txt')])
    show('B: a folder held without sharing during the removal', w, (rc, o.getvalue().splitlines(), [])); hs[0].wait()
if on('C'):   # indexer handle that shares everything on file, subfolder
    w = mk.make('C_share', entries=2, folders=2, files=2)
    h = [hold(w / 'scratch/w/e00/run001/sub', 4, 'all'), hold(w / 'scratch/w/e00/run000/sub/f0001.bin', 4, 'all'), hold(w / 'scratch/w/e01', 4, 'all')]
    show('C: folder, file and entry held, all sharing', w, run(w)); [x.wait() for x in h]
if on('D'):   # words
    w = mk.make('D_words', entries=1, folders=1, files=1); (w / 'no.txt').write_text('C 盘先不删。', 'utf-8')
    show('D: the words say not to', w, run(w, words=w / 'no.txt'))
    w = mk.make('D_bom', entries=1, folders=1, files=1); (w / 'bom.txt').write_bytes(b'\xef\xbb\xbf\r\n')
    show('D2: an empty file with a byte order mark', w, run(w, words=w / 'bom.txt'))
    w = mk.make('D_sha', entries=1, folders=1, files=1)
    show('D3: SHA-256 as Get-FileHash writes it', w, run(w, sha=mk.SHA.upper()))
if on('E'):   # one file of a live session in BASE while it runs
    w = mk.make('E_live', entries=3, folders=20, files=10)
    p = subprocess.Popen([PY, '-B', '-X', 'utf8', str(H / 'driver.py'), str(w), 'delete', mk.SHA, str(w / 'words.txt')], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding='utf-8')
    while not (w / 'RECEIPT.jsonl').exists(): time.sleep(.005)
    (w / 'scratch/note_of_the_session.log').write_text('x'); (w / 'scratch/w/e02/run000/sub/new_result.txt').write_text('made during the run')
    o, e = p.communicate(); show('E: the session writes one log beside, and one file inside the last entry', w, (p.returncode, o.splitlines(), e.splitlines()))
    print('   new_result.txt named in the receipt:', 'new_result' in (w / 'RECEIPT.jsonl').read_text('utf-8'), 'there:', (w / 'scratch/w/e02/run000/sub/new_result.txt').exists(), '| the log named:', 'note_of' in (w / 'RECEIPT.jsonl').read_text('utf-8'))
if on('F'):   # killed in the middle
    w = mk.make('F_kill', entries=4, folders=25, files=15)
    p = subprocess.Popen([PY, '-B', '-X', 'utf8', str(H / 'driver.py'), str(w), 'delete', mk.SHA, str(w / 'words.txt')], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding='utf-8')
    while not (w / 'RECEIPT.jsonl').exists() or len((w / 'RECEIPT.jsonl').read_bytes().splitlines()) < 2: time.sleep(.002)
    time.sleep(.08); p.kill(); o, e = p.communicate(); show('F: killed in the second entry', w, (p.returncode, o.splitlines(), e.splitlines()))
    print('   receipt lines after the first:', mk.lines(w)[1:]); print('   entry by entry left:', [sum(len(f) for _, _, f in os.walk(w / 'scratch/w' / ('e%02d' % i))) for i in range(4)], 'of 375')
    show('F2: called again', w, run(w)); os.rename(w / 'RECEIPT.jsonl', w / 'RECEIPT_1.jsonl'); show('F3: called again with the receipt set aside', w, run(w))
if on('G'):   # temp files that come and go in BASE when the state afterwards is taken
    w = mk.make('G_after', entries=2, folders=1, files=1)
    sys.argv = ['driver.py', str(w)]; import driver; import importlib; m = driver.m
    c = json.loads((w / 'consts.json').read_text('utf-8')); m.BASE, m.KEPT, m.KEPT_SHA, m.RECEIPT, m.ENTRIES = c['BASE'], c['KEPT'], c['KEPT_SHA'], c['RECEIPT'], [tuple(e) for e in c['ENTRIES']]
    (w / 'go.py').write_text('''import sys
sys.argv = ['driver.py', sys.argv[1]]
sys.path.insert(0, %r)
import driver, os
m, k, n = driver.m, driver.m.kind, [0]
p = m.long(m.BASE + r'\\\\tmp_of_the_session.txt')
def rest(r=m.rest):
    n[0] += 1
    if n[0] == 2: open(p, 'w').close()
    return r()
def kind(q):
    if q == p: os.unlink(p)
    return k(q)
m.rest, m.kind = rest, kind
sys.exit(m.main(['delete', %r, %r]))
''' % (str(H), mk.SHA, str(w / 'words.txt')), 'utf-8')
    r = subprocess.run([PY, '-B', '-X', 'utf8', str(w / 'go.py'), str(w)], capture_output=True, text=True, encoding='utf-8')
    show('G: a temporary file in BASE goes away between the listing and the look, in the state AFTER the removal', w, (r.returncode, r.stdout.splitlines(), r.stderr.splitlines()))
