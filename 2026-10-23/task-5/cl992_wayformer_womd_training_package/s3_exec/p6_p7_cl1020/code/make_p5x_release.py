"""make_p5x_release.py OUT_DIR : plan, code manifest and one launch script for the formal P5X build on 241 (not run here)."""
import hashlib, io, json, sys, tarfile
from pathlib import Path
H = Path(__file__).resolve().parents[1]
out = H / sys.argv[1]
out.mkdir()
E = '/mnt/evo/thsxw/womd_eval'
P5 = E + '/wf_eval_inputs_cl1014'
T = E + '/wf_p7_cl1020'
U = '/mnt/evo/thsxw/unitraj_av2_v1'
PY = U + '/env/miniforge3/envs/unitraj_cu128/bin/python'
sha = lambda b: hashlib.sha256(b).hexdigest()


def new(name, data):
    with (out / name).open('xb') as h:
        h.write(data)
    print(sha(data), len(data), name)


files = sorted((H / 'code/p5x').rglob('*.py'))
manifest = ''.join('%s  %s\n' % (sha(f.read_bytes()), f.relative_to(H / 'code/p5x').as_posix()) for f in files).encode()
p5 = dict(line.split()[::-1] for line in (H.parent / 'p5_phase_b_cl1014/code/MANIFEST.sha256').read_text().splitlines())
old = json.loads((H.parent / 'p5_phase_b_cl1014/code/plan_B.json').read_bytes())
plan = json.dumps(dict({k: old[k] for k in ('window_list', 'window_list_sha256', 'window_count', 'converted_root', 'converted_shard_count', 'config', 'config_sha256')},
                       p5_code=P5 + '/code', p5_code_sha256={k: p5[k] for k in ('build_eval_wf_b.py', 'scalar_argsort.py')},
                       p5_cache=P5 + '/out/0.h5', p5_cache_sha256='5d305e6133f54e58dc0b63332fb3fa8e5263933b48b39ce8b6ecc81159992935',
                       write_prefix=T, output_dir=T + '/action_cache', min_free_disk_bytes=100 * 10 ** 9), indent=1, sort_keys=True).encode() + b'\n'
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w:xz') as t:
    for name, data in [(f.relative_to(H / 'code/p5x').as_posix(), f.read_bytes()) for f in files] + [('MANIFEST.sha256', manifest), ('PLAN_P5X.json', plan)]:
        i = tarfile.TarInfo(name)
        i.size = len(data)
        t.addfile(i, io.BytesIO(data))
new('CODE_P5X.sha256', manifest)
new('PLAN_P5X.json', plan)
new('build_p5x_241.sh', f"""# P5X formal build on 241: action cache with objects beyond 32 slots. Needs its own release. CPU, nice 19, idle I/O, deletes nothing.
set -u
export LC_ALL=C.UTF-8
nvidia-smi --query-gpu=index,memory.used --format=csv
date '+%F %T %z'
df -B1 {E}
C={T}/code_p5x
for x in $C {T}/action_cache {T}/action_cache_INPUT_PROCESS_ACCESS.jsonl; do if [ -e $x ]; then echo "STOP exists: $x"; exit 2; fi; done
mkdir $C $C/runtime $C/runtime/tmp $C/runtime/mpl $C/runtime/cache
{PY} -I -B - <<'PY'
import io, tarfile
tarfile.open(fileobj=io.BytesIO(bytes.fromhex('{buf.getvalue().hex()}'))).extractall('{T}/code_p5x')
PY
cd $C && sha256sum -c MANIFEST.sha256 || {{ echo "STOP code differs; no scene opened"; exit 2; }}
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export PYTHONPATH={U}/repos/MetaDrive:{U}/repos/ScenarioNet TMPDIR=$C/runtime/tmp MPLCONFIGDIR=$C/runtime/mpl XDG_CACHE_HOME=$C/runtime/cache
nice -n 19 ionice -c3 {PY} -B -s $C/build_candidates_wf.py $C/PLAN_P5X.json {sha(plan)} > $C/console.txt 2>&1
echo "P5X_RC $?"
tail -n 40 $C/console.txt
cat {T}/action_cache_INPUT_PROCESS_ACCESS.jsonl
sha256sum {T}/action_cache/INDEX.json {T}/action_cache/BUILD_RECEIPT.json
df -B1 {E}
date '+%F %T %z'
""".encode())
