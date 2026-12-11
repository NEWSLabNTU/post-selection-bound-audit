"""Deterministic deploy tar of code/ (cl162 package, tests, read-only inputs)."""
import io, os, sys, tarfile
root = sys.argv[1]; out = sys.argv[2]
files = []
for base, dirs, fs in os.walk(root):
    dirs[:] = sorted(d for d in dirs if d != '__pycache__')
    for f in sorted(fs):
        if f.endswith('.pyc'):
            continue
        files.append(os.path.relpath(os.path.join(base, f), root).replace(os.sep, '/'))
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w', format=tarfile.USTAR_FORMAT if all(len(f) < 99 for f in files) else tarfile.PAX_FORMAT) as t:
    for f in sorted(files):
        data = open(os.path.join(root, f), 'rb').read()
        ti = tarfile.TarInfo(f); ti.size = len(data); ti.mtime = 0; ti.mode = 0o644; ti.uid = ti.gid = 0; ti.uname = ti.gname = ''
        t.addfile(ti, io.BytesIO(data))
open(out, 'wb').write(buf.getvalue())
print(len(files), 'files', len(buf.getvalue()), 'bytes')
