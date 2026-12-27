import sys
from pathlib import Path
a, b = map(Path, sys.argv[1:3]); t = a.read_bytes().decode('utf-8')
for x, y in [("Supersedes donor_try44.py (kept): every act has to", "Supersedes donor_try45.py (kept): the two records of 2026-12-25 are\nleft out of the comparison with the older program, with_without49.py looks at them. Every act has to"),
             ("def same(seed):\n    there, old = records(RUN, seed), records(OLD, seed)\n", "def same(seed):\n    there, old = {k: p for k, p in records(RUN, seed).items() if k not in ('F_gain', 'F_pick')}, records(OLD, seed)\n"),
             ("Usage: donor_try45.py", "Usage: donor_try50.py")]:
    assert t.count(x) == 1, x
    t = t.replace(x, y)
b.write_bytes(t.encode('utf-8'))
