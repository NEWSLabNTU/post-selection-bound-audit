"""Write one script for 241: a local folder as hex text in a new remote folder, digests checked, then optional commands run in that folder.
Supersedes make_deploy_241.py (e5038951) for folders other than the scoring bundle.  usage: python -B make_deploy_241_r2.py FOLDER REMOTE_NAME OUT.sh [AFTER.sh]"""
import hashlib
import io
import sys
import tarfile
from pathlib import Path

H = Path(__file__).resolve().parent.parent
sha = lambda b: hashlib.sha256(b).hexdigest()
folder, name, out = H / sys.argv[1], sys.argv[2], H / sys.argv[3]
if out.exists():
    sys.exit('exists')
data = {str(p.relative_to(folder)).replace('\\', '/'): p.read_bytes() for p in sorted(folder.rglob('*')) if p.is_file() and '__pycache__' not in p.parts}
if any(b'\r' in b for n, b in data.items() if n.endswith(('.py', '.sh'))):
    sys.exit('CR in a script')
data['SUMS.sha256'] = ''.join('%s  %s\n' % (sha(b), n) for n, b in data.items()).encode()
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w:gz', compresslevel=9) as t:
    for n, b in data.items():
        i = tarfile.TarInfo(n)
        i.size, i.mode = len(b), 0o600
        t.addfile(i, io.BytesIO(b))
raw = buf.getvalue()
h = raw.hex()
L = ['nvidia-smi --query-gpu=index,memory.used --format=csv,noheader', 'set -eu', 'df -h --output=avail /home/thsxw | tail -1', 'B=/home/thsxw/cl829_mtr_scoring/%s' % name, 'date -Is', 'test ! -e "$B"', 'mkdir -p -m 700 "$B"', 'cd "$B"',
     "cat > pkg.hex <<'HEXEND'"] + [h[i:i + 120] for i in range(0, len(h), 120)] + ['HEXEND', 'xxd -r -p pkg.hex > pkg.tgz',
     "echo '%s  pkg.tgz' | sha256sum -c" % sha(raw), 'tar -xzf pkg.tgz --no-same-owner', 'sha256sum -c --quiet SUMS.sha256', 'wc -l SUMS.sha256', 'echo DEPLOY_DONE']
if len(sys.argv) > 4:
    L += (H / sys.argv[4]).read_text(encoding='utf-8').splitlines()
out.write_bytes(('\n'.join(L) + '\n').encode())
print(sha(out.read_bytes()), out.name, len(raw))
