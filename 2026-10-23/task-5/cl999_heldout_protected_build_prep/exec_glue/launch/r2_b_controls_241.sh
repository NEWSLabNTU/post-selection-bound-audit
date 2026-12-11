set -eu
umask 077
# CL999A supplement 01 r2 loader controls (ruling 1), CPU only, background; output under /home/thsxw/cl999_glue_rehearsal/r2/checks
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
cd /home/thsxw/cl999_glue_rehearsal/r2
test -f STAGED_UTC
test ! -e checks/LOADER_CONTROLS_START_UTC
date -u +%Y-%m-%dT%H:%M:%SZ > checks/LOADER_CONTROLS_START_UTC
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 CUDA_VISIBLE_DEVICES=""
export TMPDIR="/home/thsxw/cl999_glue_rehearsal/r2/private/runtime" HOME="/home/thsxw/cl999_glue_rehearsal/r2/private/runtime"
nohup setsid nice -n 19 ionice -c2 -n7 bash -c '
    run="$1"; cd "$run"; ulimit -c 0
    /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B "$run/tools/loader_controls.py" "$run" </dev/null >"$run/checks/loader_controls.txt" 2>&1
    rc=$?
    date -u "+%Y-%m-%dT%H:%M:%SZ" > "$run/checks/LOADER_CONTROLS_END_UTC"
    printf "%s\n" "$rc" > "$run/checks/LOADER_CONTROLS_RC"
' _ /home/thsxw/cl999_glue_rehearsal/r2 </dev/null >/dev/null 2>&1 &
sleep 2
cat checks/LOADER_CONTROLS_START_UTC
pgrep -f "loader_controls.py" -a | head -3 || true
