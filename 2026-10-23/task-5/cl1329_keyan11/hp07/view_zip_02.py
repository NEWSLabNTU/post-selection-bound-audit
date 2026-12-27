"""PC only. Unpack the a04 bound code bundle into a view folder for reading. Loads no module.
usage: python -I -B view_zip_02.py <T5> <out folder>
"""
import hashlib, io, sys, zipfile
from pathlib import Path

T = Path(sys.argv[1])
OUT = Path(sys.argv[2])
H = lambda b: hashlib.sha256(b).hexdigest()
src = (T / 'cl1329_hp_origin/a04/bound24_r2.zip').read_bytes()
assert H(src) == '0db9c5d4a9bbe1036b69fa68deb4f8874784cb4394b4110b9bd2e70c49ddf280'
OUT.mkdir(parents=True, exist_ok=True)  # 02: the folder of the first run is completed, every file compared
rows = []
outer = zipfile.ZipFile(io.BytesIO(src))
for name in outer.namelist():
    raw = outer.read(name)
    rows.append(('outer', name, len(raw), H(raw)))
    p = OUT / 'outer' / name
    assert OUT in p.resolve().parents
    p.parent.mkdir(parents=True, exist_ok=True)
    if p.exists():
        assert p.read_bytes() == raw
    else:
        p.write_bytes(raw)
inner = zipfile.ZipFile(io.BytesIO(outer.read('cl1312_hp_origin/code_only.zip')))
for name in inner.namelist():
    raw = inner.read(name)
    rows.append(('guest', name, len(raw), H(raw)))
    p = OUT / 'guest' / name
    assert OUT in p.resolve().parents
    p.parent.mkdir(parents=True, exist_ok=True)
    if p.exists():
        assert p.read_bytes() == raw
    else:
        p.write_bytes(raw)
text = ''.join('%s\t%s\t%d\t%s\n' % r for r in rows)
with (OUT / 'MEMBERS.tsv').open('w', encoding='utf-8', newline='\n') as f:
    f.write(text)
sys.stdout.write(text)
