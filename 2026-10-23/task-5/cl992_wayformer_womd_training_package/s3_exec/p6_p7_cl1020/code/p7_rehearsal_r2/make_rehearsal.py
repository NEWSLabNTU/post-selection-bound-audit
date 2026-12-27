"""make_rehearsal.py NN : one script that unpacks code/p7, the driver and the two yaml files on 241 and runs the rehearsal."""
import hashlib, io, sys, tarfile
from pathlib import Path
H = Path(__file__).resolve().parents[2]
nn = sys.argv[1]
Y = H.parent / 'phase_b/code_from_142/unitraj/configs'
members = {'p7/' + f.relative_to(H / 'code/p7_r2').as_posix(): f for f in sorted((H / 'code/p7_r2').rglob('*.py'))}
members.update({'driver/rehearse_p7.py': H / 'code/p7_rehearsal_r2/rehearse_p7.py', 'configs/config.yaml': Y / 'config.yaml', 'configs/wayformer.yaml': Y / 'method/wayformer.yaml'})
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w:xz') as t:
    for name, f in members.items():
        i = tarfile.TarInfo(name); d = f.read_bytes(); i.size = len(d); t.addfile(i, io.BytesIO(d))
P = '/mnt/evo/thsxw/womd_eval/wf_p7_cl1020'
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
s = f"""set -u
nvidia-smi
date '+%F %T %z'
df -B1 /mnt/evo /home
R={P}/rehearsal_{nn}
if [ -e $R ]; then echo "STOP $R exists"; exit 2; fi
mkdir -p -m 700 {P}
mkdir $R $R/code $R/tmp
{PY} -I -B - <<'PY'
import io, tarfile
tarfile.open(fileobj=io.BytesIO(bytes.fromhex('{buf.getvalue().hex()}'))).extractall('{P}/rehearsal_{nn}/code')
PY
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 TMPDIR=$R/tmp CUBLAS_WORKSPACE_CONFIG=:4096:8
cd $R
nice -n 19 ionice -c3 {PY} -B -s $R/code/driver/rehearse_p7.py $R/run $R/code/p7 $R/code/configs /mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014/out/0.h5 __H5SHA__ > $R/console.txt 2>&1
echo "REHEARSAL_RC $?"
cat $R/console.txt
sha256sum $R/console.txt
date '+%F %T %z'
"""
sha = sys.argv[2]
assert len(sha) == 64
out = H / f'scripts/rehearse_p7_{nn}.sh'
with out.open('xb') as h: h.write(s.replace('__H5SHA__', sha).encode())
print(hashlib.sha256(out.read_bytes()).hexdigest(), out.name, out.stat().st_size)
