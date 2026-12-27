"""Rename the void files of 2026-12-12 14:14-14:20 into void_20261212_gpu0s, keeping the relative paths; digests before and after."""
import hashlib
import sys
from pathlib import Path

H = Path(__file__).resolve().parent.parent
V = H / 'void_20261212_gpu0s'
want = {}
for line in (H / 'records/VOID_PC_LIST_BEFORE.txt').read_text(encoding='utf-8').splitlines():
    h, n = line.split(' *', 1)
    want[n] = h
for n in want:
    if not (H / n).is_file() or (V / n).exists():
        sys.exit('stop: ' + n)
for n in want:
    (V / n).parent.mkdir(parents=True, exist_ok=True)
    (H / n).rename(V / n)
(H / 'jobs/checks_gpu0s').rmdir()
after = {n: hashlib.sha256((V / n).read_bytes()).hexdigest() for n in want}
(H / 'records/VOID_PC_LIST_AFTER.txt').write_bytes(''.join('%s *void_20261212_gpu0s/%s\n' % (h, n) for n, h in after.items()).encode())
print('MOVED', len(after), 'DIGESTS_EQUAL', after == want, 'SOURCES_GONE', not any((H / n).exists() for n in want))
