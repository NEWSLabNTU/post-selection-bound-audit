"""Deterministic tar of womd_port/code for 241 plus the filled launch script.  usage: build_deploy_womd.py TAR TEMPLATE OUT
Also parses every Python file (syntax) before packing."""
import ast
import base64
import hashlib
import io
import os
import sys
import tarfile

root = os.path.dirname(os.path.abspath(__file__))
base = os.path.join(root, 'code')
names = sorted(f for f in os.listdir(base) if f.endswith(('.py', '.sh'))) + ['tests/test_wmo.py'] + \
    sorted('rehearse/' + f for f in (os.listdir(os.path.join(base, 'rehearse')) if os.path.isdir(os.path.join(base, 'rehearse')) else []) if f.endswith('.py'))
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w', format=tarfile.USTAR_FORMAT) as t:
    for n in names:
        data = open(os.path.join(base, n), 'rb').read()
        if b'\r' in data or data[:3] == b'\xef\xbb\xbf':
            raise SystemExit('CR or BOM in ' + n)
        if n.endswith('.py'):
            ast.parse(data, n)
        ti = tarfile.TarInfo(n); ti.size = len(data); ti.mtime = 1796918400; ti.mode = 0o755 if n.endswith('.sh') else 0o644
        t.addfile(ti, io.BytesIO(data))
raw = buf.getvalue()
open(os.path.join(root, sys.argv[1]), 'wb').write(raw)
sha = hashlib.sha256(raw).hexdigest()
print(sha, sys.argv[1], len(names), 'files')
tpl = open(os.path.join(root, 'remote', sys.argv[2]), encoding='utf-8').read()
if tpl.count('__B64__') != 1 or tpl.count('__TARSHA__') < 1:
    raise SystemExit('template markers')
with open(os.path.join(root, 'remote', sys.argv[3]), 'w', encoding='utf-8', newline='\n') as f:
    f.write(tpl.replace('__B64__', base64.b64encode(raw).decode()).replace('__TARSHA__', sha))
