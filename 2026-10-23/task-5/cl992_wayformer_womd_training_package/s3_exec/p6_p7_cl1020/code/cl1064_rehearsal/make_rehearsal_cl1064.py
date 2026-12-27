"""make_rehearsal_cl1064.py NN MODE : one script that unpacks the code of gate CL1064 on 241 and runs the rehearsal in a one-off folder."""
import hashlib
import io
import sys
import tarfile
from pathlib import Path

H = Path(__file__).resolve().parents[2]
nn, mode = sys.argv[1], sys.argv[2]
Y = H.parent / 'phase_b/code_from_142/unitraj/configs'
members = {f.relative_to(H).as_posix(): f for part in ('p7', 'p7g', 'handover', 'cl1038', 'cl1038_rehearsal', 'cl1064_rehearsal', 'cl1055', 'cl1058', 'cl1064') for f in sorted((H / 'code' / part).rglob('*')) if f.suffix in ('.py', '.sh')}
for n in ('code/make_handover_package.py', 'code/p7g_rehearsal/rehearse_p7g.py', 'p6_s06/MANIFEST.json', 'release_seg1x_T22928/RELEASE_P7_S06_X.json', 'release_seg1x_T22928/WAITER_CONFIG_S06_X.json', 'release_handover_s06_x/CONFIG_SEED_06.json'):
    members[n] = H / n
members.update({'configs/config.yaml': Y / 'config.yaml', 'configs/wayformer.yaml': Y / 'method/wayformer.yaml'})
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w:xz') as t:
    for name, f in members.items():
        d = f.read_bytes()
        i = tarfile.TarInfo(name)
        i.size = len(d)
        t.addfile(i, io.BytesIO(d))
R = '/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/rehearsal_cl1055_chain_' + nn
U = '/mnt/evo/thsxw/unitraj_av2_v1'
PY = U + '/env/miniforge3/envs/unitraj_cu128/bin/python'
run = f'nice -n 19 ionice -c3 {PY} -B -s $R/tree/code/cl1064_rehearsal/rehearse_cl1064.py $R/run $R/tree {mode} > $R/console.txt 2>&1'
tail = (f'tmux new-session -d -s c64_driver_{nn} "R=$R; {run}"\nsleep 5\ncat $R/console.txt\n' if mode == 'long' else f'{run}\necho "REHEARSAL_RC $?"\ncat $R/console.txt\nsha256sum $R/console.txt\n')
s = f"""set -u
export LC_ALL=C.UTF-8
nvidia-smi --query-gpu=index,memory.used --format=csv
date '+%F %T %z'
R={R}
if [ -e $R ]; then echo "STOP $R exists"; exit 2; fi
mkdir $R $R/tree $R/tmp $R/mpl $R/cache
{PY} -I -B - <<'PY'
import io, tarfile
tarfile.open(fileobj=io.BytesIO(bytes.fromhex('{buf.getvalue().hex()}'))).extractall('{R}/tree')
PY
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 CUBLAS_WORKSPACE_CONFIG=:4096:8
export PYTHONPATH={U}/repos/MetaDrive:{U}/repos/ScenarioNet TMPDIR=$R/tmp MPLCONFIGDIR=$R/mpl XDG_CACHE_HOME=$R/cache
cd $R
{tail}date '+%F %T %z'
"""
out = H / f'scripts/rehearse_cl1064_{nn}.sh'
with out.open('xb') as h:
    h.write(s.encode())
print(hashlib.sha256(out.read_bytes()).hexdigest(), out.name, out.stat().st_size)
