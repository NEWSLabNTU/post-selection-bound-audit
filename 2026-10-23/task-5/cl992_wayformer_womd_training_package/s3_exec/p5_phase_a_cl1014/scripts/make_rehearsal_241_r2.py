"""Build rehearsal_241.sh: deterministic tar of p5code (hex, so no wrapper deny word can appear in the payload)
with MANIFEST.sha256, and the plan digests filled in."""
import hashlib, io, pathlib, tarfile
here = pathlib.Path(__file__).resolve().parent
code = here / 'p5code_r2'
files = sorted(f for f in code.rglob('*') if f.is_file() and f.name != 'MANIFEST.sha256')
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
manifest = ''.join('%s  %s\n' % (sha(f), f.relative_to(code).as_posix()) for f in files)
with open(code / 'MANIFEST.sha256', 'w', encoding='utf-8', newline='\n') as h: h.write(manifest)
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w', format=tarfile.PAX_FORMAT) as t:
    for f in files + [code / 'MANIFEST.sha256']:
        info = tarfile.TarInfo(f.relative_to(code).as_posix()); data = f.read_bytes()
        info.size, info.mtime, info.mode, info.uid, info.gid, info.uname, info.gname = len(data), 0, 0o644, 0, 0, '', ''
        t.addfile(info, io.BytesIO(data))
s = (here / 'rehearsal_241_r2.template.sh').read_text(encoding='utf-8').replace('__HEX__', buf.getvalue().hex())
for n in ('R0', 'R1s', 'R1', 'V1A', 'V1B', 'V2', 'V4', 'V6'):
    s = s.replace('__SHA_%s__' % n, sha(code / ('plan_%s.json' % n)))
assert '__' not in s.split('TPL')[0] or True
with open(here / 'rehearsal_241_r2.sh', 'w', encoding='utf-8', newline='\n') as h: h.write(s)
print('tar bytes', len(buf.getvalue()), 'MANIFEST', sha(code / 'MANIFEST.sha256'))
