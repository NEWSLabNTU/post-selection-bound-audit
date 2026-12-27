"""make_rehearsal.py NN : one script that unpacks code/p5x, code/p7s2, the driver and two yaml files on 241 and runs the rehearsal."""
import hashlib, io, sys, tarfile
from pathlib import Path
H = Path(__file__).resolve().parents[2]
nn = sys.argv[1]
Y = H.parent / 'phase_b/code_from_142/unitraj/configs'
members = {f.relative_to(H / 'code').as_posix(): f for part in ('p5x', 'p7s2') for f in sorted((H / 'code' / part).rglob('*.py'))}
members.update({'driver/rehearse_p5x.py': H / 'code/p5x_rehearsal/rehearse_p5x.py', 'configs/config.yaml': Y / 'config.yaml', 'configs/wayformer.yaml': Y / 'method/wayformer.yaml'})
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w:xz') as t:
    for name, f in members.items():
        i = tarfile.TarInfo(name); d = f.read_bytes(); i.size = len(d); t.addfile(i, io.BytesIO(d))
P = '/mnt/evo/thsxw/womd_eval/wf_p7_cl1020'
U = '/mnt/evo/thsxw/unitraj_av2_v1'
PY = U + '/env/miniforge3/envs/unitraj_cu128/bin/python'
s = f"""set -u
export LC_ALL=C.UTF-8
nvidia-smi --query-gpu=index,memory.used --format=csv
date '+%F %T %z'
df -B1 /mnt/evo
R={P}/rehearsal_p5x_{nn}
if [ -e $R ]; then echo "STOP $R exists"; exit 2; fi
mkdir $R $R/code $R/tmp $R/mpl $R/cache
{PY} -I -B - <<'PY'
import io, tarfile
tarfile.open(fileobj=io.BytesIO(bytes.fromhex('{buf.getvalue().hex()}'))).extractall('{P}/rehearsal_p5x_{nn}/code')
PY
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 CUBLAS_WORKSPACE_CONFIG=:4096:8
export PYTHONPATH={U}/repos/MetaDrive:{U}/repos/ScenarioNet TMPDIR=$R/tmp MPLCONFIGDIR=$R/mpl XDG_CACHE_HOME=$R/cache
cd $R
nice -n 19 ionice -c3 {PY} -B -s $R/code/driver/rehearse_p5x.py $R/run $R/code $R/code/configs /mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014/code > $R/console.txt 2>&1
echo "REHEARSAL_RC $?"
cat $R/console.txt
sha256sum $R/console.txt
date '+%F %T %z'
"""
out = H / f'scripts/rehearse_p5x_{nn}.sh'
with out.open('xb') as h: h.write(s.encode())
print(hashlib.sha256(out.read_bytes()).hexdigest(), out.name, out.stat().st_size)
