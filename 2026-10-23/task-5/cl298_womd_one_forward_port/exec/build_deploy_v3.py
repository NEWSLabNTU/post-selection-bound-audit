"""CL298 v3 deployment tar: deploy_v2.tar with exactly two members replaced (cl298_c.py, config_c.json).

User ruling of 2026-11-19 (v3, condition 1): change only cl298_c.py line 154 and the cl298_c.py hash in config_c.json.
Every other member keeps its v2 bytes, order and tar header fields; build_deploy.py is not used because it would
regenerate all three configs (and so change the cl298_c.py hash bound in the B configs, which stay as in v2).
"""
import base64
import hashlib
import io
import os
import sys
import tarfile

root = os.path.dirname(os.path.abspath(__file__))
code = os.path.join(root, 'code')
V2_TAR, V2_SHA = 'deploy_v2.tar', '17ef27daae17fff751e4c05664a04adeae85ecac239c454a4ef768b9ae767a35'
REPLACE = ('cl298_c.py', 'config_c.json')


def sha_b(b):
    return hashlib.sha256(b).hexdigest()


v2 = open(os.path.join(root, V2_TAR), 'rb').read()
if sha_b(v2) != V2_SHA:
    raise SystemExit('deploy_v2.tar SHA differs')
buf = io.BytesIO()
changed, same = [], []
with tarfile.open(fileobj=io.BytesIO(v2)) as src, tarfile.open(fileobj=buf, mode='w', format=tarfile.USTAR_FORMAT) as dst:
    for m in src.getmembers():
        old = src.extractfile(m).read()
        data = open(os.path.join(code, m.name), 'rb').read() if m.name in REPLACE else old
        ti = tarfile.TarInfo(m.name); ti.size = len(data); ti.mtime = m.mtime; ti.mode = m.mode
        dst.addfile(ti, io.BytesIO(data))
        (changed if data != old else same).append((m.name, sha_b(old), sha_b(data)))
if sorted(n for n, _, _ in changed) != sorted(REPLACE):
    raise SystemExit('unexpected changed members: %s' % changed)
tarname = sys.argv[1]
blob = buf.getvalue()
open(os.path.join(root, tarname), 'wb').write(blob)
tsha = sha_b(blob)
lines = [tsha + '  ' + tarname]
with tarfile.open(fileobj=io.BytesIO(blob)) as t:
    for m in t.getmembers():
        lines.append(sha_b(t.extractfile(m).read()) + '  ' + m.name)
open(os.path.join(root, tarname + '.sha256'), 'w', newline='\n').write('\n'.join(lines) + '\n')
print('\n'.join(lines))
print('changed members (name, v2, v3):')
for row in changed:
    print('  %s %s %s' % row)
print('unchanged members: %d' % len(same))
if len(sys.argv) > 3:
    tpl = open(os.path.join(root, 'remote', sys.argv[2]), encoding='utf-8').read()
    extra = {}
    for kv in sys.argv[4:]:
        k, path = kv.split('=', 1)
        extra[k] = base64.b64encode(open(path, 'rb').read()).decode()
    out = tpl.replace('__B64__', base64.b64encode(blob).decode()).replace('__TARSHA__', tsha)
    for k, v in extra.items():
        out = out.replace(k, v)
    open(os.path.join(root, 'remote', sys.argv[3]), 'w', encoding='utf-8', newline='\n').write(out)
