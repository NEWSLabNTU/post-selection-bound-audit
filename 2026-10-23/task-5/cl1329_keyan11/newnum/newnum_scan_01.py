"""Research 11, CL1329. Static read of the slim K6 candidate (tree A = numeric_a02_r2 with the
CL1327 overlay) to list what a new attempt with a 64 h limit and the tree E changes has to touch.
Reads named files only: the 66 files of treeA.manifest.tsv and the CL1327 oracle folder.
1. every line that holds an old limit, a disabled entry, an attempt name or a validity field;
2. the pin graph: which file holds the SHA-256 of which other file of the tree;
3. the closure of files that must change, starting from the files tree E changes and the two
   entry files that hold the limit and the disabled entry.
Usage: python -B newnum_scan_01.py <T5 root> <output file (new)>
"""
import hashlib, re, sys
from pathlib import Path

T5, dst = Path(sys.argv[1]), sys.argv[2]
SRC = {'a02_r2': T5 / 'cl1324_keyan10/dense/numeric_a02_r2', 'cl1327': T5 / 'cl1327_keyan10/dense'}
files = {}
for line in (T5 / 'cl1329_keyan11/k6sim/treeA.manifest.tsv').read_text('utf-8').splitlines():
    left, origin = line.split('\t')
    digest, rel = left.split(None, 1)
    p = SRC[origin] / rel
    raw = p.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == digest, rel
    files[rel] = (digest, raw, origin)
for p in sorted((T5 / 'cl1327_keyan10/dense/oracle').iterdir()):
    raw = p.read_bytes()
    files['../oracle/' + p.name] = (hashlib.sha256(raw).hexdigest(), raw, 'cl1327 oracle')
out = ['files read: %d (tree A manifest %d, CL1327 oracle folder %d)' % (
    len(files), len(files) - sum(1 for k in files if k.startswith('../')), sum(1 for k in files if k.startswith('../')))]

WORDS = [('old limit', re.compile(r'172800|48\s*\*\s*3600|\b48 ?h\b|LIMIT\s*=')),
         ('new limit', re.compile(r'230400|64\s*\*\s*3600')),
         ('disabled entry', re.compile(r'inactive|disabled|retired')),
         ('attempt name', re.compile(r'E9-a0\d|-a0\d\b')),
         ('validity', re.compile(r'expires_ns|valid_until|until_ns')),
         ('resource floor', re.compile(r'reserve_ram|ram=\d+|cpus')),
         ('compiled library', re.compile(r'menu28|ctypes|CDLL'))]
for label, rx in WORDS:
    out.append('')
    out.append('== %s' % label)
    n = 0
    for rel, (digest, raw, origin) in files.items():
        if rel.endswith('.json'):
            continue
        for i, line in enumerate(raw.decode('utf-8', 'replace').splitlines(), 1):
            if rx.search(line):
                n += 1
                out.append('%s:%d: %s' % (rel.split('/')[-1] if not rel.startswith('../') else rel, i, line.strip()[:170]))
    if not n:
        out.append('(none)')

byd = {d: rel for rel, (d, raw, o) in files.items()}
pins = {}
for rel, (digest, raw, origin) in files.items():
    for h in set(re.findall(rb'[0-9a-f]{64}', raw)):
        t = byd.get(h.decode())
        if t and t != rel:
            pins.setdefault(rel, set()).add(t)
out.append('')
out.append('== pin graph (file: files whose SHA-256 it holds), manifests shown by count')
for rel in sorted(pins):
    if rel.endswith('.json'):
        out.append('%s: %d files' % (rel, len(pins[rel])))
    else:
        out.append('%s: %s' % (rel.split('/')[-1], ', '.join(sorted(x.split('/')[-1] for x in pins[rel]))))

start = {'cl240_core.py': 'tree E', 'main_candidate_CL1318.py': 'tree E', 'draws.py': 'tree E',
         'refit19.py': 'tree E', 'reader_r2.py': 'tree E', 'budget21_r2.py': 'limit constant',
         'authority24.py': 'limit, disabled entry, attempt pins'}
name = {rel: rel.split('/')[-1] for rel in files}
assert all(sum(1 for v in name.values() if v == k) == 1 for k in start), 'ambiguous start name'
change = {rel: why for rel in files for k, why in start.items() if name[rel] == k}
grew = True
while grew:
    grew = False
    for rel, targets in pins.items():
        if rel not in change and targets & set(change):
            change[rel] = 'holds the digest of ' + ', '.join(sorted(name[t] for t in targets & set(change)))
            grew = True
out.append('')
out.append('== files a 64 h attempt on tree E has to replace: %d of %d' % (len(change), len(files)))
for rel in sorted(change, key=lambda r: (not r.endswith('.json'), name[r])):
    out.append('%s | %s | now %s' % (rel if rel.startswith('../') else name[rel], change[rel][:150], files[rel][0][:8]))
out.append('new file with no entry in any manifest yet: menu28.so (loaded by cl240_core at import, from the folder of cl240_core.py)')
untouched = [rel for rel in files if rel not in change]
out.append('files that stay byte-identical: %d' % len(untouched))
Path(dst).parent.mkdir(parents=True, exist_ok=True)
with open(dst, 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
print('\n'.join(out))
