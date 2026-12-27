"""Launcher of the apply rehearsal on 241.  usage: python -B tools/make_rehearsal_apply_241.py R1 RUN_NAME POLICY_MANIFEST_SHA256
Carries R1/code and the three tools; everything else is on the server and is checked there by digest.  Two detached jobs: world (A3-A10), dev (A1, A2)."""
import base64
import gzip
import hashlib
import io
import sys
import tarfile
from pathlib import Path

H = Path(__file__).resolve().parent.parent
rel, run, policy_sha = sys.argv[1:4]
sha = lambda b: hashlib.sha256(b).hexdigest()
files = {'make_world.py': (H / 'tools/make_world.py').read_bytes(), 'check_apply.py': (H / 'tools/check_apply_r3.py').read_bytes(), 'check_cuts.py': (H / 'tools/check_cuts.py').read_bytes()}
for p in sorted((H / rel / 'code').rglob('*')):
    if p.is_file():
        files['code/' + p.relative_to(H / rel / 'code').as_posix()] = p.read_bytes()
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w') as tar:
    for name in sorted(files):
        info = tarfile.TarInfo(name)
        info.size = len(files[name])
        tar.addfile(info, io.BytesIO(files[name]))
packed = gzip.compress(buf.getvalue(), mtime=0)
b64 = base64.b64encode(packed).decode()
body = '\n'.join(b64[i:i + 100] for i in range(0, len(b64), 100))
sums = ''.join('%s  %s\n' % (sha(files[n]), n) for n in sorted(files))
out = '''nvidia-smi --query-gpu=index,memory.used,memory.total --format=csv,noheader
set -eu
B=/home/thsxw/cl829_mtr_apply
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
date -Is
df -BG --output=avail /home | tail -1
mkdir -p $B
mkdir $B/%s
cd $B/%s
base64 -d > pack.tar.gz <<'EOF_B'
%s
EOF_B
echo '%s  pack.tar.gz' | sha256sum -c
mkdir pack
tar -xzf pack.tar.gz -C pack
cat > SUMS <<'EOF_S'
%sEOF_S
(cd pack && sha256sum -c --quiet ../SUMS && echo FILES_OK)
(cd /home/thsxw/cl829_mtr_label_join/run_01/pack && sha256sum -c --quiet ../SUMS && echo JOIN_OK)
cat > world.sh <<'EOF_R'
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
A=$PWD/pack/code; J=/home/thsxw/cl829_mtr_label_join/run_01/pack/code; P=/home/thsxw/cl829_mtr_policy
date -Is
$1 -B pack/make_world.py $A $J $P/blindfit_r3/code $P/mtr_nuplan_policy31_rehearsal_r1/fake_real_outputs/fits/own_base %s $PWD/world && $1 -B pack/check_apply.py $A $J $PWD/world
echo RC $?
date -Is
echo WORLD_END
EOF_R
cat > dev.sh <<'EOF_R'
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
date -Is
$1 -B pack/check_dev.py $PWD/pack/code /home/thsxw/cl829_mtr_scoring/bundle_s06_r2/candidate_01 /home/thsxw/cl829_mtr_dev_input_20261212/all_01 9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931 /home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features $2 /home/thsxw/cl788/full01_20261130_s05/full/cache $3 /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_formal_off_s06 $PWD/dev
echo RC $?
date -Is
echo DEV_END
EOF_R
FM=$(sha256sum /home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/MANIFEST.json | cut -d' ' -f1)
CI=$(sha256sum /home/thsxw/cl788/full01_20261130_s05/full/cache/INDEX.json | cut -d' ' -f1)
case $FM in 47ec83ae*) ;; *) echo FEATURE_MANIFEST_DIFFERS; exit 1;; esac
case $CI in 7f5ba0c4*) ;; *) echo CACHE_INDEX_DIFFERS; exit 1;; esac
echo FEATURES $FM
echo CACHE $CI
nice -n 19 $PY -B pack/check_cuts.py pack/code /home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features $FM
setsid nohup nice -n 19 bash world.sh $PY > WORLD.log 2>&1 < /dev/null &
echo "WORLD_PID $!"
for i in $(seq 1 110); do sleep 5; grep -q WORLD_END WORLD.log && break; done
cut -c1-600 WORLD.log
''' % (run, run, body, sha(packed), sums, policy_sha)
(H / ('remote/rehearse_%s.sh' % run)).open('xb').write(out.encode('utf-8'))
(H / ('remote/read_%s.sh' % run)).open('xb').write(('nvidia-smi --query-gpu=index,memory.used --format=csv,noheader\ndate -Is\ncd /home/thsxw/cl829_mtr_apply/%s\ncut -c1-600 WORLD.log\n' % run).encode())
for n in ('remote/rehearse_%s.sh' % run, 'remote/read_%s.sh' % run):
    print(sha((H / n).read_bytes()), n)
