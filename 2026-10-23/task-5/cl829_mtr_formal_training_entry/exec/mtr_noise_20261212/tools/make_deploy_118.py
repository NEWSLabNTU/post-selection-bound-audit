"""Write one deploy script for 118: a local folder (with subfolders) into a NEW folder below prod_r1, hex text, digests checked.
usage: python -B make_deploy_118.py LOCAL_FOLDER REMOTE_NAME OUT.sh"""
import hashlib
import io
import sys
import tarfile
from pathlib import Path

H = Path(__file__).resolve().parent.parent
sha = lambda b: hashlib.sha256(b).hexdigest()
src, name, out = H / sys.argv[1], sys.argv[2], H / sys.argv[3]
if out.exists() or '/' in name:
    sys.exit('exists or bad folder')
data = {str(p.relative_to(src)).replace('\\', '/'): p.read_bytes() for p in sorted(src.rglob('*')) if p.is_file() and '__pycache__' not in p.parts}
for n, b in data.items():
    if n.endswith('.py'):
        compile(b, n, 'exec')
        if b'\r' in b and n not in ('cl286_forward.py', 'cl807_reference.py'):
            sys.exit('CR in ' + n)
data['SUMS.sha256'] = ''.join('%s  %s\n' % (sha(b), n) for n, b in data.items()).encode()
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w:gz', compresslevel=9) as t:
    for n, b in data.items():
        i = tarfile.TarInfo(n)
        i.size, i.mode = len(b), 0o600
        t.addfile(i, io.BytesIO(b))
raw = buf.getvalue()
h = raw.hex()
L = ['nvidia-smi --query-gpu=index,uuid,memory.used --format=csv,noheader', 'set -eu', 'P=/home/thsxw/mtr_eval_118_20261212/prod_r1/%s' % name, 'date -Is', 'test ! -e "$P"', 'mkdir -m 700 "$P"', 'cd "$P"',
     "cat > pkg.hex <<'HEXEND'"] + [h[i:i + 120] for i in range(0, len(h), 120)] + ['HEXEND',
     "/home/thsxw/cl820/cl823/venv/bin/python -B -c 'import sys; open(\"pkg.tgz\", \"wb\").write(bytes.fromhex(open(\"pkg.hex\").read().replace(chr(10), \"\")))'",
     "echo '%s  pkg.tgz' | sha256sum -c" % sha(raw), 'tar -xzf pkg.tgz --no-same-owner', 'sha256sum -c SUMS.sha256', 'echo DEPLOY_118_DONE']
out.write_bytes(('\n'.join(L) + '\n').encode())
print(sha(out.read_bytes()), out.name, len(raw))
