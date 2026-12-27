"""Write one deploy script that adds files to a NEW folder under prod_r1 on 118 (hex text, digests checked, nothing overwritten).
usage: python -B make_diag_deploy.py FOLDER OUT.sh FILE [FILE ...]      files are paths below the production folder"""
import hashlib
import io
import sys
import tarfile
from pathlib import Path

H = Path(__file__).resolve().parent.parent
sha = lambda b: hashlib.sha256(b).hexdigest()
folder, out, names = sys.argv[1], H / sys.argv[2], sys.argv[3:]
if out.exists() or '/' in folder:
    sys.exit('exists or bad folder')
data = {Path(n).name: (H / n).read_bytes() for n in names}
assert len(data) == len(names)
for n, b in data.items():
    assert b'\r' not in b, n
    if n.endswith('.py'):
        compile(b, n, 'exec')
data['SUMS.sha256'] = ''.join('%s  %s\n' % (sha(b), n) for n, b in data.items()).encode()
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w:gz', compresslevel=9) as t:
    for n, b in data.items():
        i = tarfile.TarInfo(n)
        i.size, i.mode = len(b), 0o600
        t.addfile(i, io.BytesIO(b))
raw = buf.getvalue()
h = raw.hex()
L = ['nvidia-smi --query-gpu=index,uuid,memory.used --format=csv,noheader', 'set -eu', 'P=/home/thsxw/mtr_eval_118_20261212/prod_r1/%s' % folder, 'date -Is', 'test ! -e "$P"', 'mkdir -m 700 "$P"', 'cd "$P"',
     "cat > pkg.hex <<'HEXEND'"] + [h[i:i + 120] for i in range(0, len(h), 120)] + ['HEXEND',
     "/home/thsxw/cl820/cl823/venv/bin/python -B -c 'import sys; open(\"pkg.tgz\", \"wb\").write(bytes.fromhex(open(\"pkg.hex\").read().replace(chr(10), \"\")))'",
     "echo '%s  pkg.tgz' | sha256sum -c" % sha(raw), 'tar -xzf pkg.tgz --no-same-owner', 'sha256sum -c SUMS.sha256', 'echo DEPLOY_DIAG_DONE']
out.write_bytes(('\n'.join(L) + '\n').encode())
print(sha(out.read_bytes()), out.name, len(raw))
