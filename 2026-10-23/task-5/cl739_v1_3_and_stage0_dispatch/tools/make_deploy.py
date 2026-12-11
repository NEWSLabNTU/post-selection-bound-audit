"""CL739 own tooling: deterministic deploy tar of v1_3/code (build_tar.py method) and the filled launch script.
usage: python -I -B tools/make_deploy.py CODE_DIR TAR_OUT TEMPLATE SCRIPT_OUT"""
import base64
import hashlib
import io
import os
import sys
import tarfile

root, tar_out, tmpl, out = sys.argv[1:5]
files = []
for base, dirs, fs in os.walk(root):
    dirs[:] = sorted(d for d in dirs if d != '__pycache__')
    for f in sorted(fs):
        if not f.endswith('.pyc'):
            files.append(os.path.relpath(os.path.join(base, f), root).replace(os.sep, '/'))
buf = io.BytesIO()
fmt = tarfile.USTAR_FORMAT if all(len(f) < 99 for f in files) else tarfile.PAX_FORMAT
with tarfile.open(fileobj=buf, mode='w', format=fmt) as t:
    for f in sorted(files):
        data = open(os.path.join(root, f), 'rb').read()
        ti = tarfile.TarInfo(f); ti.size = len(data); ti.mtime = 0; ti.mode = 0o644; ti.uid = ti.gid = 0
        ti.uname = ti.gname = ''
        t.addfile(ti, io.BytesIO(data))
data = buf.getvalue()
if os.path.exists(tar_out) or os.path.exists(out):
    raise SystemExit('refusing to overwrite %s / %s' % (tar_out, out))
open(tar_out, 'wb').write(data)
sha = hashlib.sha256(data).hexdigest()
s = open(tmpl, encoding='utf-8').read().replace('__B64__', base64.b64encode(data).decode()).replace('__TARSHA__', sha)
open(out, 'w', encoding='utf-8', newline='\n').write(s)
print('files=%d tar_bytes=%d tar_sha256=%s script_sha256=%s' % (len(files), len(data), sha,
                                                                hashlib.sha256(s.encode()).hexdigest()))
for f in sorted(files):
    print('  ' + f)
