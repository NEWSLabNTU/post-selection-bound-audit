"""PC, read-only. Which files differ between the tree a02 really ran (numeric_a02_r2), tree A of the 118 timing, and
the a03 build. Usage: python -I -B tree_a02_vs_A_01.py <T5>"""
import hashlib, sys
from pathlib import Path
T = Path(sys.argv[1])
H = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()


def walk(root):
    return {p.relative_to(root).as_posix(): H(p) for p in root.rglob('*') if p.is_file() and '__pycache__' not in p.parts}


a02 = walk(T / 'cl1324_keyan10/dense/numeric_a02_r2')
a03 = walk(T / 'cl1329_keyan11/newnum/a03/r2/numeric_a03')
A = {}
for line in (T / 'cl1329_keyan11/k6sim/treeA.manifest.tsv').read_text('utf-8').splitlines():
    if line.strip() and not line.startswith('#'):
        parts = line.replace('\t', ' ').split()
        if len(parts[0]) == 64:
            A[parts[1]] = parts[0]
print('files a02', len(a02), 'tree A', len(A), 'a03', len(a03))
print('== a02 -> tree A')
for n in sorted(set(a02) | set(A)):
    if a02.get(n) != A.get(n):
        print(' ', n, (a02.get(n) or 'absent')[:8], '->', (A.get(n) or 'absent')[:8])
print('== tree A -> a03')
for n in sorted(set(A) | set(a03)):
    if A.get(n) != a03.get(n):
        print(' ', n, (A.get(n) or 'absent')[:8], '->', (a03.get(n) or 'absent')[:8])
