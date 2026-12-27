"""40 rows of the manifest drawn at random (seed 1224): both sides read and hashed. Then the shape of every row, the sizes and that no path stands twice; then all rows, D: and C:."""
import collections, os, random
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import common_lost as K
D = K.R + '\\from_c_1224'
b = open(D + '\\MANIFEST.tsv', 'rb').read(); print('manifest', sha256(b).hexdigest())
r = [x.split('\t') for x in b.decode('utf-8').split('\n')[1:] if x]
print('rows', len(r), 'columns', collections.Counter(map(len, r)), 'equal', collections.Counter(x[5] for x in r), 'last byte', b[-1:])
print('paths twice', len(r) - len({x[3].lower() for x in r}), 'letters outside of ASCII', sum(not x[3].isascii() for x in r))
def h(p):
    with open(K.L(p.replace('/', '\\')), 'rb') as f: d = f.read()
    return sha256(d).hexdigest(), len(d)
def one(x):
    try: a = h(D + '\\' + x[3])
    except OSError as e: a = (type(e).__name__, -1)
    try: c = h(x[4])
    except OSError as e: c = (type(e).__name__, -1)
    return x, a, c
random.seed(1224); s = random.sample(r, 40)
bad = [z for z in map(one, s) if not (z[1] == z[2] == (z[0][0], int(z[0][1])))]
print('sample 40, not equal on both sides', len(bad), bad)
with ThreadPoolExecutor(6) as x: al = list(x.map(one, r))
bad = [z for z in al if not (z[1] == z[2] == (z[0][0], int(z[0][1])))]
print('all rows, not equal on both sides', len(bad)); [print('  ', z) for z in bad[:20]]
on = {os.path.normcase(p[0]) for p in K.rows('inv_d.tsv') if p[0].startswith(D + '\\')}
rows = {os.path.normcase(D + '\\' + x[3]) for x in r}
print('files on D without a row', [p for p in on - rows][:5], 'rows without a file', [p for p in rows - on][:5])
g = collections.Counter(); v = collections.Counter()
for x in r:
    e = K.ent(x[4].replace('/', '\\')) if 'scratchpad' in x[4] else None
    g['session' if x[3].startswith('session') else e or 'outside of the list'] += 1
print(g.most_common(60))
print('copies > 1', sum(int(x[2]) > 1 for x in r))
print('session', collections.Counter(os.path.splitext(x[3])[1] for x in r if x[3].startswith('session')), 'MB %.1f' % (sum(int(x[1]) for x in r if x[3].startswith('session')) / 1e6))
