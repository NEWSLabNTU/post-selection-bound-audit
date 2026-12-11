"""CL v0.96: read-only per-file SHA-256 manifest of the existing evidence dirs (existing evidence is not changed).  Derived from
CL v0.90 snapshot_old_evidence.py; the list gains cl90.  Format as there: files only, sorted by relative path, one "SHA  path\n"
line each."""
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parent
OLD = ('cl83_2_c2_tools/evidence', 'cl83_3_c2_tools/evidence', 'cl83_4_c2_tools/evidence',
       'cl87_c2_0003_readonly_check/evidence', 'cl88_1_c2r_tools/evidence', 'cl90_c2r_0001_readonly_check/evidence')


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def manifest():
    rows = []
    for rel in OLD:
        root = T5 / rel
        for p in sorted(root.rglob('*')):
            if p.is_file():
                rows.append((p.relative_to(T5).as_posix(), sha_file(p)))
    rows.sort()
    return ''.join('%s  %s\n' % (s, r) for r, s in rows).encode('utf-8')
