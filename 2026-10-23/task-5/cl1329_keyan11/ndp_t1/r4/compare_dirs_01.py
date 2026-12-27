"""Compare two output folders file by file (research 11, 2026-12-23, PC only).
usage: compare_dirs_01.py <folder a> <folder b>
Prints the file sets, every file present in only one folder, and every common file whose bytes differ (names only,
never contents).  RESULT: SAME when the sets and all bytes are equal."""
import hashlib, sys
from pathlib import Path

a, b = Path(sys.argv[1]), Path(sys.argv[2])
fa = {p.relative_to(a).as_posix(): p for p in a.rglob('*') if p.is_file()}
fb = {p.relative_to(b).as_posix(): p for p in b.rglob('*') if p.is_file()}
only_a, only_b = sorted(set(fa) - set(fb)), sorted(set(fb) - set(fa))
diff = sorted(k for k in set(fa) & set(fb) if fa[k].read_bytes() != fb[k].read_bytes())
print('files a %d, b %d, common %d' % (len(fa), len(fb), len(set(fa) & set(fb))))
print('only in a:', only_a)
print('only in b:', only_b)
print('bytes differ:', diff)
same = not only_a and not only_b and not diff
print('RESULT:', 'SAME' if same else 'DIFFERENT')
sys.exit(0 if same else 1)
