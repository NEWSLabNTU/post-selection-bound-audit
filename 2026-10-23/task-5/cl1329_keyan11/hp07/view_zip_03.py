"""PC only, research 11. Unpack the a05 bound code bundle into a new view folder for reading and compare the guest
code with the a04 view. Loads no module.
usage: python -I -B view_zip_03.py <T5> <new out folder> <a04 view folder>
"""
import hashlib, io, sys, zipfile
from pathlib import Path

T, OUT, OLD = Path(sys.argv[1]), Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve()
H = lambda b: hashlib.sha256(b).hexdigest()
src = (T / 'cl1329_keyan11/hp07/a05/r2/origin/bound24_r2.zip').read_bytes()
print('bundle', len(src), H(src))
assert H(src).startswith('cced78fd')
OUT.mkdir(parents=True, exist_ok=False)
rows = []


def unpack(z, part):
    for name in z.namelist():
        raw = z.read(name)
        rows.append((part, name, len(raw), H(raw)))
        p = OUT / part / name
        assert OUT in p.resolve().parents
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(raw)


outer = zipfile.ZipFile(io.BytesIO(src))
unpack(outer, 'outer')
unpack(zipfile.ZipFile(io.BytesIO(outer.read('cl1312_hp_origin/code_only.zip'))), 'guest')
(OUT / 'MEMBERS.tsv').write_text(''.join('%s\t%s\t%d\t%s\n' % r for r in rows), encoding='utf-8', newline='\n')
new = {(a, b): d for a, b, _, d in rows}
old = {tuple(x.split('\t')[:2]): x.split('\t')[3] for x in (OLD / 'MEMBERS.tsv').read_text(encoding='utf-8').splitlines()}
print('members', len(new), 'a04', len(old), 'only in one', sorted(set(new) ^ set(old)))
for k in sorted(set(new) & set(old)):
    if new[k] != old[k]:
        print('changed', *k, new[k])
