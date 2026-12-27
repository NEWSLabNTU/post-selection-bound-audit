"""Which text-like files of my scratch folder on C: have a content that my task folder on D: does not have. Reads both; writes only_c.tsv: digest, bytes, copies, first path."""
import os, sys, time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
H = Path(__file__).resolve().parent
S = 'C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad'
M = str(H.parent)
TEXT = {'.py', '.sh', '.md', '.txt', '.diff', '.patch', '.tsv', '.csv', '.cmd', '.bat', '.ps1', '.js', '.log', '.yaml', '.yml', '.toml', '.command', '.html'}
def walk(root, skip=()):
    todo = [root]
    while todo:
        for e in os.scandir(todo.pop()):
            if e.is_symlink() or e.is_junction():
                continue
            if e.is_dir(follow_symlinks=False):
                if e.name not in skip: todo.append(e.path)
            elif os.path.splitext(e.name)[1].lower() in TEXT:
                yield e.path, e.stat().st_size
def dig(x):
    p, b = x
    with open(p, 'rb') as f: return sha256(f.read()).hexdigest(), b, p
t = time.time()
c = [x for x in walk(S) if x[1]]
sizes = {b for _, b in c}
d = [x for x in walk(M, ('scratch_1224',)) if x[1] in sizes]
print('text-like on C', len(c), 'on D of a like size', len(d), '%.0f s' % (time.time() - t), flush=True)
with ThreadPoolExecutor(12) as x:
    have = {h for h, _, _ in x.map(dig, d)}
    mine = defaultdict(list)
    for h, b, p in x.map(dig, c): mine[h].append((p.replace('\\', '/')[len(S) + 1:], b))
only = {h: v for h, v in mine.items() if h not in have}
with open(H / 'only_c.tsv', 'w', encoding='utf-8', newline='\n') as f:
    for h, v in sorted(only.items(), key=lambda z: min(z[1])):
        v.sort(key=lambda z: (z[0].count('/'), z[0])); f.write('%s\t%d\t%d\t%s\n' % (h, v[0][1], len(v), v[0][0]))
print('contents on C', len(mine), 'not on D', len(only), 'MB %.1f' % (sum(v[0][1] for v in only.values()) / 1e6), '%.0f s' % (time.time() - t))
g = defaultdict(lambda: [0, 0])
for v in only.values():
    q = v[0][0].split('/'); k = '/'.join(q[:2]) if q[0] == 'w' else q[0]
    g[k][0] += 1; g[k][1] += v[0][1]
for k, (n, b) in sorted(g.items(), key=lambda z: -z[1][0])[:70]: print('%6d %9.1f KB  %s' % (n, b / 1e3, k))
