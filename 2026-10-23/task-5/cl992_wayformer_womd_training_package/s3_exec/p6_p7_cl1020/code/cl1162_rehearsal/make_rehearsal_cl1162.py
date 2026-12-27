"""make_rehearsal_cl1162.py NN : one script that unpacks the code on 241 below /home/thsxw/wf_p7_cl1020 (the only folder it writes) and runs the rehearsal of CL1166 section 3 in tmux."""
import hashlib
import io
import sys
import tarfile
from pathlib import Path

H, nn = Path(__file__).resolve().parents[2], sys.argv[1]
Y = H.parent / 'phase_b/code_from_142/unitraj/configs'
parts = ('p7', 'p7g', 'p7f', 'handover', 'cl1038', 'cl1038_rehearsal', 'cl1055', 'cl1058', 'cl1064', 'cl1064_rehearsal', 'cl1162_home', 'cl1162_rehearsal')
members = {f.relative_to(H).as_posix(): f for part in parts for f in sorted((H / 'code' / part).rglob('*')) if f.suffix in ('.py', '.sh')}
for n in ('code/make_handover_package.py', 'code/p7g_rehearsal/rehearse_p7g.py', 'p6_s06/MANIFEST.json', 'release_seg1x_T22928/RELEASE_P7_S06_X.json', 'release_seg1x_T22928/WAITER_CONFIG_S06_X.json'):
    members[n] = H / n
members.update({'configs/config.yaml': Y / 'config.yaml', 'configs/wayformer.yaml': Y / 'method/wayformer.yaml'})
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w:xz') as t:
    for name, f in members.items():
        d = f.read_bytes()
        i = tarfile.TarInfo(name)
        i.size = len(d)
        t.addfile(i, io.BytesIO(d))
TOP = '/home/thsxw/wf_p7_cl1020'
R, U = TOP + '/rehearsal_cl1162_' + nn, '/mnt/evo/thsxw/unitraj_av2_v1'
PY = U + '/env/miniforge3/envs/unitraj_cu128/bin/python'
s = f"""set -u
export LC_ALL=C.UTF-8
nvidia-smi --query-gpu=index,memory.used --format=csv
date '+%F %T %z'
df -B1 /home /mnt/evo
R={R}
if [ -e $R ]; then echo "STOP $R exists"; exit 2; fi
mkdir -p {TOP} && mkdir $R $R/tree $R/tmp $R/mpl $R/cache || exit 2
{PY} -I -B - <<'PY'
import io, tarfile
tarfile.open(fileobj=io.BytesIO(bytes.fromhex('{buf.getvalue().hex()}'))).extractall('{R}/tree')
PY
cat > $R/run.sh <<'SH'
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 CUBLAS_WORKSPACE_CONFIG=:4096:8
export PYTHONPATH={U}/repos/MetaDrive:{U}/repos/ScenarioNet TMPDIR={R}/tmp MPLCONFIGDIR={R}/mpl XDG_CACHE_HOME={R}/cache LC_ALL=C.UTF-8
cd {R}
nice -n 19 ionice -c3 {PY} -B -s {R}/tree/code/cl1162_rehearsal/rehearse_cl1162.py {R}/run {R}/tree all > {R}/console.txt 2>&1
echo "REHEARSAL_RC $?" > {R}/DONE.txt
SH
tmux new-session -d -s c62_driver_{nn} "bash {R}/run.sh"
sleep 4
tmux ls -F '#{{session_name}}' | grep c62_
echo STARTED
"""
out = H / f'scripts/rehearse_cl1162_{nn}.sh'
with out.open('xb') as h:
    h.write(s.encode())
print(hashlib.sha256(out.read_bytes()).hexdigest(), out.name, out.stat().st_size)
