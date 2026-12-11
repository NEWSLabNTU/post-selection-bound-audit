"""Deterministic deploy tar of code/ for 241 and the filled stage-1 launch script.
usage: build_deploy.py TAR_NAME [TEMPLATE OUT]"""
import base64
import hashlib
import io
import os
import sys
import tarfile

names = ['cl240_core.py', 'cl240_run.py', 'cl243_core.py', 'cl244_core.py', 'cl244_run.py', 'cl245_core.py', 'cl245_run.py',
         'cl247_core.py', 'cl248_core.py', 'cl248_run.py', 'cl253_core.py', 'cl253_run.py', 'cl259_core.py', 'cl259_run.py',
         'cl1005_core.py', 'cl1005_run.py', 'config_real.json', 'config_dry.json', 'tests/test_cl1005.py']
root = os.path.dirname(os.path.abspath(__file__))
base = os.path.join(root, 'code')
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w', format=tarfile.USTAR_FORMAT) as t:
    for n in names:
        data = open(os.path.join(base, n), 'rb').read()
        ti = tarfile.TarInfo(n); ti.size = len(data); ti.mtime = 1797004800; ti.mode = 0o644
        t.addfile(ti, io.BytesIO(data))
tarname = sys.argv[1]
open(os.path.join(root, tarname), 'wb').write(buf.getvalue())
sha = hashlib.sha256(buf.getvalue()).hexdigest()
print(sha, tarname)
for n in names:
    print(hashlib.sha256(open(os.path.join(base, n), 'rb').read()).hexdigest(), n)
if len(sys.argv) > 3:
    tpl = open(os.path.join(root, 'remote', sys.argv[2]), encoding='utf-8').read()
    if tpl.count('__B64__') != 1:
        raise SystemExit('template must hold one __B64__')
    out = tpl.replace('__B64__', base64.b64encode(buf.getvalue()).decode()).replace('__TARSHA__', sha)
    open(os.path.join(root, 'remote', sys.argv[3]), 'w', encoding='utf-8', newline='\n').write(out)
