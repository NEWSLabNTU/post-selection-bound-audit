"""1: for the reviewed program versions the reports name by 8 digits: the full digest and where the file is on D:. 2: text-like contents of the list whose only copies on D: lie in scratch_1223 or scratch_1224."""
import os, re
from collections import Counter, defaultdict
import common_lost as K
TEXT = ('.py', '.sh', '.md', '.txt', '.diff', '.patch', '.tsv', '.csv', '.cmd', '.bat', '.ps1', '.js', '.log', '.yaml', '.yml', '.toml', '.command', '.html')
D, C = defaultdict(list), defaultdict(list)
for l in (K.H / 'digests.tsv').read_text('utf-8', 'surrogatepass').split('\n'):
    if l:
        h, p = l.split('\t', 1)
        (D if p.startswith(K.R) else C)[h].append(p[len(K.R if p.startswith(K.R) else K.S) + 1:].replace('\\', '/'))
for s in 'd3b638d1 a7c1ceb8 c12499f9 e4edd9e3 a290d51d b98bdd3d cc565c1d d4ee9f14 be3c178a 7b46be77'.split():
    h = [x for x in set(D) | set(C) if x.startswith(s)]
    print(s, [(sorted(D.get(x, []), key=len)[:3], 'C', len(C.get(x, []))) for x in h])
text = {h: v for h, v in C.items() if any(p.lower().endswith(TEXT) and K.ent(K.S + '\\' + p.replace('/', '\\')) for p in v)}
print('text-like contents in the list', len(text), 'not on D', sum(h not in D for h in text))
w = Counter(); ex = defaultdict(list)
for h, v in text.items():
    if h in D:
        top = {p.split('/')[0] for p in D[h]}
        k = 'only in ' + ', '.join(sorted(top)) if top <= {'scratch_1223', 'scratch_1224'} else 'elsewhere'
        w[k] += 1; ex[k].append((v[0], D[h][0]))
print(w)
for k, v in ex.items():
    if k != 'elsewhere': print(k, Counter('/'.join(b.split('/')[:3]) for a, b in v).most_common(10)); print('   ', v[:8])
