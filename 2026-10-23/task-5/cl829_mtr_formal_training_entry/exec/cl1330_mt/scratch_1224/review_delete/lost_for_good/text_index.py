"""text_index.tsv: every text-like file of the listed folders: digest, bytes, path on C:, one path on D: with the same content, own row in the manifest or not."""
import os, re
from collections import Counter, defaultdict
from pathlib import Path
import common_lost as K
TEXT = ('.py', '.sh', '.md', '.txt', '.diff', '.patch', '.tsv', '.csv', '.cmd', '.bat', '.ps1', '.js', '.log', '.yaml', '.yml', '.toml', '.command', '.html')
man = {x.split('\t')[4].split('scratchpad/')[-1] for x in (Path(K.R) / 'from_c_1224/MANIFEST.tsv').read_text('utf-8').split('\n')[1:] if x}
size = {x[0]: x[1] for x in K.rows('inv_c.tsv')}
D, C = defaultdict(list), {}
for l in (K.H / 'digests.tsv').read_text('utf-8', 'surrogatepass').split('\n'):
    if l:
        h, p = l.split('\t', 1)
        if p.startswith(K.R): D[h].append(p[len(K.R) + 1:].replace('\\', '/'))
        else: C[p] = h
def best(v): return sorted(v, key=lambda p: (p.startswith('scratch_122'), not p.startswith('from_c'), len(p), p))[0]
n = Counter(); rows = []
for p, h in C.items():
    if p.lower().endswith(TEXT) and K.ent(p):
        q = p[len(K.S) + 1:].replace('\\', '/'); own = q in man
        rows.append((q, h, size[p], best(D[h]), own)); top = '/'.join(q.split('/')[:2])
        if re.search(r'review|_rev\d', top): n[top, own] += 1
with open(K.H / 'text_index.tsv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('sha256\tbytes\tpath on C: below the scratch folder\ta file on D: below the task folder with the same content\town row in MANIFEST.tsv\n')
    for q, h, b, d, own in sorted(rows): f.write('%s\t%d\t%s\t%s\t%s\n' % (h, b, q, d, 'yes' if own else 'no'))
print('rows', len(rows), 'with own row', sum(r[4] for r in rows))
for t in sorted({k[0] for k in n}): print(t, 'own row', n[t, True], 'none', n[t, False])
for q, h, b, d, own in rows:
    if re.fullmatch(r'w/review41h/[^/]+\.(py|sh)', q) or re.fullmatch(r'w/review26/c_break/pkg/records/[^/]+', q): print(own, q, '->', d)
