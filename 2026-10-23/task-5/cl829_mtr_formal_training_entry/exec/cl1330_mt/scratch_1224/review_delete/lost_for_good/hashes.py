"""SHA-256 of small files on both sides, 48 s at a time, continued by the next call. Reads only."""
import os, sys, time
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import common_lost as K
t = time.time()
def small(x): return 0 < x[1] < 3e6 and not x[0].lower().endswith(('.npz', '.npy', '.pyc')) and (os.path.splitext(x[0])[1] or x[1] < 60000)
c = [x[0] for x in K.rows('inv_c.tsv') if small(x)]
sz = {x[1] for x in K.rows('inv_c.tsv') if small(x)}
d = [x[0] for x in K.rows('inv_d.tsv') if x[1] in sz and '\\review_delete\\' not in x[0]]
f = K.H / 'digests.tsv'
have = {l.split('\t', 1)[1] for l in f.read_text('utf-8', 'surrogatepass').split('\n') if l} if f.exists() else set()
todo = [p for p in c + d if p not in have]
print('to do', len(todo), 'of', len(c) + len(d))
def one(p):
    if time.time() - t > 48: return None
    try:
        with open(K.L(p), 'rb') as g: return sha256(g.read()).hexdigest(), p
    except OSError as e: return 'ERR ' + type(e).__name__, p
n = 0
with ThreadPoolExecutor(6) as x, open(f, 'a', encoding='utf-8', errors='surrogatepass', newline='\n') as g:
    for r in x.map(one, todo, chunksize=1):
        if r: g.write('%s\t%s\n' % r); n += 1
print('done', n, 'left', len(todo) - n, '%.0f s' % (time.time() - t))
