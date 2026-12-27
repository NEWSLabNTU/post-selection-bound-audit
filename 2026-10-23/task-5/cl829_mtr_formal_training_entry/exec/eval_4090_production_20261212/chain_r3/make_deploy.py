"""Deployment of this folder to 118 as one tar in hex text, digests checked there.  usage: python -B make_deploy.py reh NN | final
reh NN: to chain_reh_pkg_NN, then both test programs.   final: to chain_r3 (the place named in the queue), with the two parent folders of the outputs; starts nothing."""
import hashlib
import io
import sys
import tarfile
from pathlib import Path

H = Path(__file__).resolve().parent
sha = lambda b: hashlib.sha256(b).hexdigest()
P, LAB, PY = '/home/thsxw/mtr_eval_118_20261212/prod_r1', '/home/thsxw/labdrive_home', '/home/thsxw/cl820/cl823/venv/bin/python'
kind = sys.argv[1]
D = P + ('/chain_reh_pkg_' + sys.argv[2] if kind == 'reh' else '/chain_r3')
data = {str(p.relative_to(H)).replace('\\', '/'): p.read_bytes() for d in ('tools', 'noise', 'jobs') for p in sorted((H / d).iterdir()) if p.is_file()}
data['QUEUE_S06.json'] = (H / 'QUEUE_S06.json').read_bytes()
assert not any(b'\r' in b for b in data.values())
data['SHA256SUMS'] = ''.join('%s  %s\n' % (sha(b), n) for n, b in data.items()).encode()
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w:gz', compresslevel=9) as t:
    for n, b in data.items():
        i = tarfile.TarInfo(n)
        i.size, i.mode = len(b), 0o600
        t.addfile(i, io.BytesIO(b))
raw = buf.getvalue()
h = raw.hex()
L = ['nvidia-smi --query-gpu=index,uuid,memory.used --format=csv,noheader', 'set -eu', 'umask 077', 'date -Is', 'D=' + D, 'df -BG --output=avail %s %s' % (P, LAB), 'test ! -e $D', 'mkdir $D', 'cd $D', "cat > pkg.hex <<'HEXEND'"]
L += [h[i:i + 120] for i in range(0, len(h), 120)] + ['HEXEND', 'tr -d "\\n" < pkg.hex | %s -B -c "import sys; sys.stdout.buffer.write(bytes.fromhex(sys.stdin.read()))" > pkg.tgz' % PY, "echo '%s  pkg.tgz' | sha256sum -c" % sha(raw),
      'tar -xzf pkg.tgz --no-same-owner', 'sha256sum -c --quiet SHA256SUMS && echo PACKAGE_OK', 'sha256sum SHA256SUMS QUEUE_S06.json']
if kind == 'reh':
    L += ['set +e', 'export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=2',
          'nice -n 10 %s -B tools/test_cpu_tools.py %s/mtr_formal/nuplan/eval_4090_checks_20261212 %s/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl $D/cpu_work' % (PY, LAB, LAB), 'echo "CPU_RC $?"',
          'nice -n 10 python3 -B tools/test_chain118.py QUEUE_S06.json $D/chain_work', 'echo "CHAIN_RC $?"', 'echo "== the same cases on the r2 queue: the gate R cases must fail"', 'nice -n 10 python3 -B tools/test_chain118.py %s/chain_r2/QUEUE_S06.json $D/chain_work_r2 | grep -E "^FAIL|CHAIN_REHEARSAL"' % P, 'date -Is', 'echo REHEARSAL_DONE']
else:
    L += ['mountpoint -q ' + LAB, 'mkdir -p %s/mtr_formal/nuplan/noise_4090_20261212' % LAB, 'ls -ld %s/mtr_formal/nuplan/*4090_20261212' % LAB, 'date -Is', 'echo DEPLOY_DONE']
out = H / ('remote/%s.sh' % ('rehearse_%s' % sys.argv[2] if kind == 'reh' else 'deploy_final'))
out.parent.mkdir(exist_ok=True)
with open(out, 'xb') as f:
    f.write(('\n'.join(L) + '\n').encode())
print(sha(out.read_bytes()), out.name, 'package', sha(data['SHA256SUMS']), len(raw))
