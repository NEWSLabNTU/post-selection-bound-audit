"""Independent re-check of the PC move: the 17 files listed before the move sit in the void folder with the same digests.  Read-only."""
import hashlib
from pathlib import Path
H = Path(__file__).resolve().parent.parent
rows = [x.split(' *', 1) for x in (H / 'records/VOID_PC_LIST_BEFORE.txt').read_text(encoding='utf-8').splitlines()]
print('CHECK', len(rows), 'DIGESTS_EQUAL', all(hashlib.sha256((H / 'void_20261212_gpu0s' / n).read_bytes()).hexdigest() == h for h, n in rows), 'SOURCES_GONE', not any((H / n).exists() for _, n in rows))
