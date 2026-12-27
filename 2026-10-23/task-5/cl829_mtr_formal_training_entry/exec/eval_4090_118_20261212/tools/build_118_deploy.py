"""Build remote/deploy_118_c1.sh (base64 payloads; digests embedded).  usage: python -B build_118_deploy.py  (refuses to overwrite)"""
import base64
import hashlib
import json
import sys
from pathlib import Path

E = Path(__file__).resolve().parent.parent
TAR = E.parent / 'label_free_throughput_20261206' / 'nuplan' / 'deploy_4' / 'tree.tar'
R = '/home/thsxw/mtr_eval_118_20261212'
sha = lambda b: hashlib.sha256(b).hexdigest()


def b64(b):
    t = base64.b64encode(b).decode()
    return '\n'.join(t[i:i + 76] for i in range(0, len(t), 76))


plan = json.loads((E / 'PLAN_118_C1.json').read_bytes())
build2 = dict(plan, purpose='rehearsal: real build on 118 in two workers, no GPU phase', stages=[dict(next(s for s in plan['stages'] if s['name'] == 'cert8'), workers=[0, 1])])
files = {'PLAN_118_C1.json': (E / 'PLAN_118_C1.json').read_bytes(), 'PLAN_BUILD2_118.json': (json.dumps(build2, indent=1) + '\n').encode()}
for n in ('mig_cert_118.py', 'formal_model_118.py', 'compare_mig_r3.py', 'launch_118_c1.sh'):
    files['tools/' + n] = (E / 'tools' / n).read_bytes()
for n in ('EVAL_FORMAL_118.json', 'nuplan_intention_points.pkl', 'A1_EVAL_CONFIG.json', 'WEIGHTS_06_E40.json'):
    files['payload/' + n] = (E / 'payload' / n).read_bytes()
assert sha(files['PLAN_118_C1.json']) in files['tools/launch_118_c1.sh'].decode()
tar = TAR.read_bytes()
assert sha(tar).startswith('738d36ab'), sha(tar)
sums = ''.join('%s  %s\n' % (sha(b), n) for n, b in files.items()).encode()
L = ['nvidia-smi --query-gpu=index,uuid,memory.used --format=csv,noheader', 'set -eu', 'E=%s' % R, 'date -Is', 'test ! -e "$E"', 'mkdir -m 700 "$E"',
     'mkdir "$E/tools" "$E/payload" "$E/tree" "$E/build2_work"',
     "base64 -d > \"$E/tree.tar\" <<'B64'", b64(tar), 'B64', "echo '%s  tree.tar' | (cd \"$E\" && sha256sum -c)" % sha(tar),
     'tar -xf "$E/tree.tar" -C "$E/tree" --no-same-owner', '(cd "$E/tree" && sha256sum -c MANIFEST.sha256 | grep -v ": OK$" | head; echo MANIFEST_LINES $(wc -l < MANIFEST.sha256))']
for n, b in files.items():
    L += ["base64 -d > \"$E/%s\" <<'B64'" % n, b64(b), 'B64']
L += ["base64 -d > \"$E/SUMS.sha256\" <<'B64'", b64(sums), 'B64', '(cd "$E" && sha256sum -c SUMS.sha256)', 'set +e',
      'ls "$E/tree"',
      'echo "== real build in two workers (GPU1 named in the environment, no CUDA context is opened)"',
      'cd "$E"',
      'timeout 1800s env CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_VISIBLE_DEVICES=%s PYTHONHASHSEED=20261006 '
      'PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 TMPDIR=$E/build2_work '
      'MPLCONFIGDIR=$E/build2_work PYTHONDONTWRITEBYTECODE=1 /home/thsxw/cl820/cl823/venv/bin/python -B -u "$E/tools/mig_cert_118.py" supervise --mode real '
      '--build-only --seed 20261006 --plan "$E/PLAN_BUILD2_118.json" --plan-sha256 %s --r4-dir "$E/tree/label_free_entry/throughput" '
      '--build-module formal_model_118 --input "$E/tree/input/INPUT.json" --input-sha256 4a9446508a69fe5510b9c7dbcdf54873028ea064bd806f4cb1eeeb4329d8229e '
      '--out "$E/build2" --entry-dir /home/thsxw/mtr_formal_118/smoke_v1/entry --formal-config "$E/payload/EVAL_FORMAL_118.json" '
      '--formal-config-sha256 %s --lineage "$E/payload/WEIGHTS_06_E40.json" --epoch 40 --require-epochs 40 > "$E/build2.stdout" 2> "$E/build2.stderr"'
      % (plan['device_uuid'], sha(files['PLAN_BUILD2_118.json']), sha(files['payload/EVAL_FORMAL_118.json'])),
      'echo "BUILD2_RC $?"', 'cut -c1-1500 "$E/build2.stdout"', 'for f in "$E"/build2/worker_*.err; do echo "$f $(stat -c %s "$f")"; tail -c 900 "$f"; done',
      'tail -c 900 "$E/build2.stderr"',
      'echo "== GPU1 after the build"', 'nvidia-smi -i %s --query-gpu=memory.used --format=csv,noheader' % plan['gpu_uuid'],
      'nvidia-smi -i %s --query-compute-apps=pid --format=csv,noheader' % plan['gpu_uuid'], 'echo DEPLOY_118_DONE']
out = E / 'remote' / 'deploy_118_c1.sh'
if out.exists():
    sys.exit('exists')
data = ('\n'.join(L) + '\n').encode()
out.write_bytes(data)
print('%s  remote/deploy_118_c1.sh' % sha(data))
for n, b in files.items():
    print('%s  %s' % (sha(b), n))
