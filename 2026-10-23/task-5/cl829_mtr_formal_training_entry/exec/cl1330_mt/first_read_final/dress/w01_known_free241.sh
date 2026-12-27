nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
set -eu
umask 077
B=/home/thsxw/cl1341_first_read_b02; N=/home/thsxw/mtr_womd_first_read_1; H=/home/thsxw/mtr_womd_label_free_1
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=
df -BG --output=avail,target /home /mnt/evo | cat
test ! -e $N; test ! -e $H; mkdir $N; cp -r $B/code $N/code
find $N/code -type f -exec chmod 400 {} +; find $N/code -type d -exec chmod 500 {} +
cat > $N/manifest_check.py <<'PY'
import sys
sys.path.insert(0, sys.argv[1])
import release41
from pathlib import Path
from store41 import sha, wire
m = release41.manifest(Path(sys.argv[1]))
print('files', len(m), 'observed', sha(wire(m)), 'expected', sys.argv[2], sha(wire(m)) == sys.argv[2])
sys.exit(sha(wire(m)) != sys.argv[2])
PY
$P -B -s $N/manifest_check.py $N/code 50f997719ad90a122d799fcdce9704c6d4db01a4f9b4d7a7a7800a7a75bc64ae
$P -B -s $B/dress/make_free41.py $B/dress/FACTS_1.json 211cc5ca7eb2a0f1f381132301d3635f4f1b255d2cf6de4dfa86f0d708725f15 $H /mnt/evo/thsxw/mtr_womd_label_free_1_spare $N/code 72
echo 12 > $H/PACE_KNOWN
tmux -L cl1341free -f /dev/null new-session -d -s known "FIRST_READ_PACE=$H/PACE_KNOWN nice -n 19 $P -B -s $B/dress/known241.py $N/code $B/dress/FACTS_1.json 2>&1 | tee $H/known.txt"
ls -la $H; tail -5 $B/probe/console.txt | cut -c1-160
