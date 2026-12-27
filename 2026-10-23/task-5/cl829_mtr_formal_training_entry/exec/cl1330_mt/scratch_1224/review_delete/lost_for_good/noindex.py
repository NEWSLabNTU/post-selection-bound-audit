"""Files that review results name by path, whose content is on D: but whose path stands in no row of the manifest; where the content is."""
import re
from collections import defaultdict
from pathlib import Path
import common_lost as K
man = {x.split('\t')[4].replace('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/', '') for x in (Path(K.R) / 'from_c_1224/MANIFEST.tsv').read_text('utf-8').split('\n')[1:] if x}
D, C = defaultdict(list), {}
for l in (K.H / 'digests.tsv').read_text('utf-8', 'surrogatepass').split('\n'):
    if l:
        h, p = l.split('\t', 1)
        if p.startswith(K.R): D[h].append(p[len(K.R) + 1:].replace('\\', '/'))
        else: C[p[len(K.S) + 1:].replace('\\', '/')] = h
import named_set
n = 0
for p, c in sorted(named_set.files.items()):
    if p in man or p not in C or C[p] not in D or 'wf_' not in str(dict(c)): continue
    n += 1; print(p, '->', sorted(D[C[p]], key=len)[0], len(D[C[p]]))
print('named, on D under another path, no row', n)
text = [p for p in C if K.ent(K.S + '\\' + p.replace('/', '\\')) and re.search(r'\.(py|sh|md|txt|diff|tsv|cmd|log)$', p)]
print('text-like files in the list', len(text), 'with a row of their own', sum(p in man for p in text))
