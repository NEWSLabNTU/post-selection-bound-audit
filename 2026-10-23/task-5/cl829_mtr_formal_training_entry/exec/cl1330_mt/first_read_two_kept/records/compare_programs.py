"""File by file: the program delivered on 12-24 and the one of this round. Usage: compare_programs.py <old code folder> <new code folder> <old list digest> <new list digest>
The list digest is that of release41.manifest: the canonical JSON {file: sha256} of code/, as the release names it (records/manifest_digest.py)."""
import hashlib
import json
import sys
from pathlib import Path
old, new = map(Path, sys.argv[1:3])
def files(d):
    return {p.relative_to(d).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(d.rglob('*')) if p.is_file() and '__pycache__' not in p.parts}
a, b = files(old), files(new)
digest = lambda x: hashlib.sha256((json.dumps(x, sort_keys=True, separators=(',', ':')) + chr(10)).encode()).hexdigest()
print('old', len(a), 'files, list digest', digest(a), 'expected', sys.argv[3])
print('new', len(b), 'files, list digest', digest(b), 'expected', sys.argv[4])
print('only in old', sorted(set(a) - set(b)), '| only in new', sorted(set(b) - set(a)))
changed = [k for k in a if k in b and a[k] != b[k]]
print('changed', changed)
must = [k for k in a if k.startswith('fit29/')] + ['seed41.py', 'labels41.py', 'prelabel41.py', 'projection39.py', 'endpoint40.py']
print('named by the mainline as not to change:', len(must), 'files, changed among them', [k for k in must if a[k] != b[k]])
print('\nfile | old | new | same')
for k in sorted(a):
    print(k, '|', a[k], '|', b.get(k), '|', 'same' if a[k] == b.get(k) else 'CHANGED')
