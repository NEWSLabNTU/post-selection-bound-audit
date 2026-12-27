"""PC, research 11. Unpacks the tar of fetch4_01.sh from a saved SSH record and checks each file against the digest printed on 243.
usage: python -I -B unpack4.py <stdout.txt of the record> <out folder, new>"""
import base64, hashlib, io, sys, tarfile
from pathlib import Path
t, out = Path(sys.argv[1]).read_text('utf-8', errors='replace'), Path(sys.argv[2]); out.mkdir()
want = {x.split()[1]: x.split()[0] for x in t.split('@@TAR')[0].splitlines() if len(x.split()) == 2 and len(x.split()[0]) == 64}
tar = tarfile.open(fileobj=io.BytesIO(base64.b64decode(''.join(t.split('@@TAR')[1].split('@@END')[0].split()))), mode='r:gz'); n = 0
for m in tar.getmembers():
    if not m.isfile() or m.name.startswith('/') or '..' in m.name: raise SystemExit(f'refused {m.name}')
    b = tar.extractfile(m).read(); assert hashlib.sha256(b).hexdigest() == want[m.name], m.name; p = out / m.name; p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(b); n += 1; print(want[m.name], m.name)
assert n == len(want); print('UNPACKED', n)
