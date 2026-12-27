"""Own check, nothing taken from the finding's scripts: fresh list of the task folder on D: (size -> paths), then for folders and files named in the findings: which contents on C: have no equal content on D:.
Reads only. Usage: own1.py > own1.txt"""
import os, stat, sys, time
from collections import defaultdict, Counter
from hashlib import sha256
R = r'D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt'
S = r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad'
HERE = os.path.dirname(os.path.abspath(__file__))
L = lambda p: p if p.startswith('\\\\?\\') else '\\\\?\\' + p
def walk(base):
    todo = [L(base)]
    while todo:
        x = todo.pop()
        try: it = list(os.scandir(x))
        except OSError as e: print('passed over', x[4:], type(e).__name__); continue
        if 1:
            for e in it:
                try: s = e.stat(follow_symlinks=False)
                except OSError: continue
                if s.st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT: continue
                if e.is_dir(follow_symlinks=False): todo.append(e.path)
                else: yield e.path, s.st_size
def dig(p):
    h = sha256()
    with open(L(p), 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()
t = time.time()
D = defaultdict(list)
for p, b in walk(R):
    if p.startswith(L(HERE)): continue
    D[b].append(p)
print('D: files', sum(map(len, D.values())), 'seconds %.0f' % (time.time() - t))
dd = {}
def on_d(p, b):
    h = dig(p)
    for q in D.get(b, ()):
        if q not in dd: dd[q] = dig(q)
        if dd[q] == h: return h, q
    return h, None
def group(rel, big=5_000_000):
    base = S + '\\' + rel.replace('/', '\\')
    if not os.path.exists(L(base)): print('%-60s NOT THERE' % rel); return
    it = [(L(base), os.path.getsize(L(base)))] if os.path.isfile(L(base)) else list(walk(base))
    n = miss = mb = skipped = 0; seen = set(); names = []
    for p, b in it:
        if b > big: skipped += 1; continue
        if b == 0: continue
        n += 1
        h, q = on_d(p, b)
        if q is None and h not in seen: seen.add(h); miss += 1; mb += b; names.append((p[len(L(base)) + 1:] or p.split('\\')[-1], b))
    print('%-60s files %5d (above 5 MB %d) distinct contents not on D %4d %.3f MB' % (rel, n, skipped, miss, mb / 1e6))
    return names
for x in sys.stdin.read().split('\n'):
    if not x.strip(): continue
    show = x.startswith('+'); r = group(x.lstrip('+').strip())
    if show and r:
        for a, b in r[:60]: print('      ', b, a)
print('seconds %.0f' % (time.time() - t))
