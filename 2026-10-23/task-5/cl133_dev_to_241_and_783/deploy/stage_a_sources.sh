#!/bin/bash
# CL133 step 2 stage A (runs on 241): pull MetaDrive / ScenarioNet package sources and the E package from 243
# (read-only, single stream, 243 side nice/ionice), record per-file SHA, verify the deploy bundle, run the import test.
set -u
B=/home/thsxw/cl133
LOG=$B/logs
R243=/mnt/disk1/thsxw/unitraj_av2_v1
SSHCMD="ssh -i $HOME/.ssh/id_pull243 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=10"
RP="nice -n 19 ionice -c2 -n7 rsync"
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "stage A start $(date -Is)"
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
for d in "$B/src" "$B/E"; do [ -e "$d" ] && { echo "STOP: $d exists"; exit 4; }; done
mkdir -p "$B/src/MetaDrive" "$B/src/ScenarioNet" "$B/E"
pull() { nice -n 19 rsync -a --stats --exclude='__pycache__/' --rsync-path="$RP" -e "$SSHCMD" "thsxw@10.4.42.243:$1" "$2" < /dev/null || { echo "STOP: rsync $1"; exit 5; }; }
pull "$R243/repos/MetaDrive/metadrive" "$B/src/MetaDrive/"
pull "$R243/repos/ScenarioNet/scenarionet" "$B/src/ScenarioNet/"
pull "$R243/code/task_D_batch6_recovery_v0_5/E/" "$B/E/"
(cd "$B/src" && find . -type f -print0 | sort -z | xargs -0 sha256sum) > "$LOG/src_sha256.txt"
(cd "$B/E" && sha256sum *) > "$LOG/E_sha256.txt"
echo "src files: $(wc -l < $LOG/src_sha256.txt)  bytes: $(du -sb $B/src | cut -f1)"
cat "$LOG/E_sha256.txt"
echo "== deploy bundle"
(cd "$B" && sha256sum code/* inputs/* plan_cl133_b1.json)
echo "== import test"
mkdir -p "$B/work_importtest"
cd /tmp
env -i HOME=$HOME PATH=/usr/bin:/bin CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
  NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 \
  MPLCONFIGDIR=$B/work_importtest/mpl XDG_CACHE_HOME=$B/work_importtest/cache TMPDIR=$B/work_importtest/tmp NUMBA_CACHE_DIR=$B/work_importtest/numba \
  nice -n 19 $PY -I -B $B/code/import_test_241.py $B/plan_cl133_b1.json "$(sha256sum $B/plan_cl133_b1.json | cut -c1-64)" $B/work_importtest \
  > "$LOG/import_test.json" 2> "$LOG/import_test.stderr"
echo "import test rc=$?"
echo "stage A end $(date -Is)"
