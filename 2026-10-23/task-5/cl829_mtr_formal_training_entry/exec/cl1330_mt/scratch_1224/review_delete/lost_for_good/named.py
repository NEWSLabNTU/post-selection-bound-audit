"""Which files and folders of the list are named, absolutely or by a relative path, in the review results (session record copied to D:), in the *.md of the review folders and in the delivery folders, and have a content that D: does not have."""
import json, os, re
from collections import Counter, defaultdict
from pathlib import Path
import common_lost as K
R = Path(K.R); F = R / 'from_c_1224'
src = sorted((F / 'session').rglob('*.json')) + sorted((F / 'session').rglob('*.jsonl')) + sorted((F / 'scratch').rglob('*.md'))
src += [p for d in ('first_read_fields', 'first_read_parent', 'first_read_final') for p in sorted((R / d).glob('*.md')) + sorted((R / d).glob('*.txt'))]
only = {}
for l in (K.H / 'only.tsv').read_text('utf-8', 'surrogatepass').split('\n'):
    if l: h, b, n, p = l.split('\t'); only[p.replace('\\', '/')] = (h, int(b), int(n))
allc = [x[0][len(K.S) + 1:].replace('\\', '/') for x in K.rows('inv_c.tsv') if K.ent(x[0])]
dig = {}
for l in (K.H / 'digests.tsv').read_text('utf-8', 'surrogatepass').split('\n'):
    if l:
        h, p = l.split('\t', 1)
        if p.startswith(K.S): dig[p[len(K.S) + 1:].replace('\\', '/')] = h
lost = {v[0] for v in only.values()}
bytail = defaultdict(list)
for p in allc:
    q = p.split('/')
    for n in range(2, min(len(q), 9) + 1): bytail['/'.join(q[-n:]).lower()].append(p)
dirs = defaultdict(set)
for p in allc:
    q = p.split('/')[:-1]
    for i in range(1, len(q) + 1):
        for n in range(2, min(i, 8) + 1): dirs['/'.join(q[i - n:i]).lower()].add('/'.join(q[:i]))
pat = re.compile(r'[A-Za-z0-9_.,=+%~$:{}*-]+(?:/+[A-Za-z0-9_.,=+%~$:{}*-]+)+')
files, fold = defaultdict(Counter), defaultdict(Counter)
for s in src:
    t = s.read_text('utf-8', 'replace').replace('\\\\', '/').replace('\\', '/')
    for m in set(pat.findall(t)):
        m = re.sub('/+', '/', m).strip('.,:').lower()
        q = m.split('/')
        if 'scratchpad' in q: q = q[q.index('scratchpad') + 1:]
        for i in range(len(q) - 1):
            k = '/'.join(q[i:])
            if k in bytail and len(bytail[k]) <= 3:
                for p in bytail[k]: files[p][s.name] += 1
                break
            if k in dirs and len(dirs[k]) <= 2:
                for p in dirs[k]: fold[p][s.name] += 1
                break
print('sources', len(src), 'files named', len(files), 'folders named', len(fold))
x = [(p, c) for p, c in files.items() if dig.get(p) in lost]
print('named files whose content is not on D', len(x))
for p, c in sorted(x, key=lambda z: z[0]): print('  F', os.path.getsize(K.L(K.S + '\\' + p.replace('/', '\\'))), p, dict(c.most_common(2)))
n = [(p, c) for p, c in files.items() if p not in dig]
print('named files that were not hashed (big, npz)', len(n))
for p, c in sorted(n, key=lambda z: z[0])[:60]: print('  B', os.path.getsize(K.L(K.S + '\\' + p.replace('/', '\\'))), p, dict(c.most_common(2)))
with open(K.H / 'named_folders.txt', 'w', encoding='utf-8') as f:
    for p, c in sorted(fold.items()): f.write('%s\t%s\n' % (p, dict(c.most_common(3))))
