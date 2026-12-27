"""Write remote/deploy_prod_r1.sh: one tar of tools, payload and jobs, carried as hex text, digests checked on 118.  usage: python -B make_deploy.py"""
import hashlib
import io
import sys
import tarfile
from pathlib import Path

H = Path(__file__).resolve().parent.parent
FILES = ['tools/ledger_4090_r2.py', 'tools/compare_ledgers.py', 'tools/print_heads.py', 'tools/chain_checks.sh', 'payload/EVAL_FORMAL_118_GPU1.json', 'payload/EVAL_FORMAL_118_GPU0.json', 'ACCEPTANCE_PLAN_4090_CHECKS.md']
FILES += sorted(str(p.relative_to(H)).replace('\\', '/') for p in (H / 'jobs').glob('checks_gpu*/*'))
sha = lambda b: hashlib.sha256(b).hexdigest()
out = H / 'remote/deploy_prod_r1.sh'
if out.exists():
    sys.exit('exists')
data = {n: (H / n).read_bytes() for n in FILES}
for n, b in data.items():
    assert b'\r' not in b, n
data['SUMS.sha256'] = ''.join('%s  %s\n' % (sha(b), n) for n, b in data.items()).encode()
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w:gz', compresslevel=9) as t:
    for n, b in data.items():
        i = tarfile.TarInfo(n)
        i.size, i.mode = len(b), 0o600
        t.addfile(i, io.BytesIO(b))
raw = buf.getvalue()
h = raw.hex()
L = ['nvidia-smi --query-gpu=index,uuid,memory.used --format=csv,noheader', 'set -eu', 'P=/home/thsxw/mtr_eval_118_20261212/prod_r1', 'date -Is', 'test ! -e "$P"', 'mkdir -m 700 "$P"', 'cd "$P"',
     "cat > pkg.hex <<'HEXEND'"] + [h[i:i + 120] for i in range(0, len(h), 120)] + ['HEXEND',
     "/home/thsxw/cl820/cl823/venv/bin/python -B -c 'import sys; open(\"pkg.tgz\", \"wb\").write(bytes.fromhex(open(\"pkg.hex\").read().replace(chr(10), \"\")))'",
     "echo '%s  pkg.tgz' | sha256sum -c" % sha(raw), 'tar -xzf pkg.tgz --no-same-owner', 'sha256sum -c SUMS.sha256', 'bash -n tools/chain_checks.sh', 'ls jobs/*', 'echo DEPLOY_PROD_DONE']
out.write_bytes(('\n'.join(L) + '\n').encode())
print(sha(out.read_bytes()), out.name, len(raw))
