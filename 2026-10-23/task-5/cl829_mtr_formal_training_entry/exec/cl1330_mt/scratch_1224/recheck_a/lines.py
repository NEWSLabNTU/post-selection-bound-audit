import sys
from pathlib import Path
p = Path(sys.argv[1]); b = p.read_bytes()
print('bytes', len(b), 'LF', b.count(b'\n'), 'CR', b.count(b'\r'), 'CRLF', b.count(b'\r\n'), 'FF/VT', b.count(b'\x0c'), b.count(b'\x0b'))
for name, L in (('splitlines', b.decode('utf-8', 'replace').splitlines()), ('LF', b.decode('utf-8', 'replace').split('\n')), ('open', open(p, encoding='utf-8', errors='replace').readlines())):
    print(name, [(i, z[:40].strip()) for i, z in enumerate(L, 1) if 'PINS 06' in z])
