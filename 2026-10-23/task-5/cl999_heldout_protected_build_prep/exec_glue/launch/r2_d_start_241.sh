set -eu
umask 077
# CL999A supplement 01 r2 start: one apply_heldout_r2.py run (held-out loader on dev inputs) under strace, CPU only, background
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
cd /home/thsxw/cl999_glue_rehearsal/r2
test -f STAGED_UTC
test ! -e START_UTC
command -v strace >/dev/null
test -z "$(ls -A private | grep -v ^runtime$)"
date -u +%Y-%m-%dT%H:%M:%SZ > START_UTC
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
export TMPDIR="/home/thsxw/cl999_glue_rehearsal/r2/private/runtime" HOME="/home/thsxw/cl999_glue_rehearsal/r2/private/runtime" CUDA_VISIBLE_DEVICES=""
nohup setsid nice -n 19 ionice -c2 -n7 bash -c '
    run="$1"; cd "$run"; ulimit -c 0
    py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
    sha=$(cat input/config_loader.sha256)
    strace -f -qq -yy -e trace=open,openat,openat2 -o "$run/private/read.trace" \
        "$py" -I -B "$run/code/apply_heldout_r2.py" "$run/input/config_loader.json" "$sha" "$run/private" </dev/null >/dev/null 2>&1
    rc=$?
    date -u "+%Y-%m-%dT%H:%M:%SZ" > "$run/END_UTC"
    printf "%s\n" "$rc" > "$run/RC"
    if test "$rc" -eq 0; then printf "1\n" > "$run/PASS"; else printf "0\n" > "$run/PASS"; fi
    test -f "$run/private/PUBLIC.json" && cp -- "$run/private/PUBLIC.json" "$run/PUBLIC.json"
' _ /home/thsxw/cl999_glue_rehearsal/r2 </dev/null >/dev/null 2>&1 &
sleep 2
cat START_UTC
pgrep -f "apply_heldout_r2.py" -a | head -3 || true
