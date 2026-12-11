"""Deterministic deploy tar of the CL286 stage-B code (sorted names, mtime 0, uid/gid 0, mode 644)."""
import hashlib, io, sys, tarfile, pathlib
here = pathlib.Path(__file__).resolve().parent / 'code'
files = ['cl286_forward.py', 'cl286_gpu.py', 'cl286_analysis.py', 'cl286_gates.py', 'cl286_constructed.py', 'tests/__init__.py', 'tests/cl286_reference.py']
out = pathlib.Path(sys.argv[1])
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w', format=tarfile.USTAR_FORMAT) as t:
    for name in sorted(files):
        data = (here / name).read_bytes()
        ti = tarfile.TarInfo(name); ti.size = len(data); ti.mtime = 0; ti.mode = 0o644; ti.uid = ti.gid = 0; ti.uname = ti.gname = ''
        t.addfile(ti, io.BytesIO(data))
out.write_bytes(buf.getvalue())
lines = ['%s  %s' % (hashlib.sha256((here / n).read_bytes()).hexdigest(), n) for n in sorted(files)]
(out.parent / (out.stem + '.manifest.sha256')).write_text('\n'.join(lines) + '\n', encoding='utf-8')
print(hashlib.sha256(out.read_bytes()).hexdigest(), out.name); print('\n'.join(lines))
