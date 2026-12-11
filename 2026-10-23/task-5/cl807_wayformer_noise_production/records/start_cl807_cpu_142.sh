#!/usr/bin/env bash
set -eu
root='/tmp3/thsxw_wf/cl807/r4_20261130_a01'
wave='7f386439d2a860f411686b9c66eca46e391aab066d387a40ed069bb4e146edb1'
entry="$root/bundle/cl807_wayformer_noise_production/code/run_cl807.py"
entry_sha='1d3daf719b049ca00a2ce4dfeab642dca78d9d352cfec52b8e2d24a4a360c057'
printf '%s  %s\n' "$wave" "$root/WAVE.json" "$entry_sha" "$entry" | sha256sum -c
free=$(df -B1 --output=avail "$root" | tail -n 1)
test "$free" -ge 1000000000000
trace="$root/records/cpu_exec_01"
mkdir "$trace"
export CUDA_VISIBLE_DEVICES=''
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
export TMPDIR="$root/tmp" TEMP="$root/tmp" TMP="$root/tmp"
export XDG_CACHE_HOME="$root/cache" TORCH_HOME="$root/cache/torch" MPLCONFIGDIR="$root/cache/matplotlib" CUDA_CACHE_PATH="$root/cache/cuda"
export PYTHONPATH="$root/bundle/cl471_wayformer_training/cl787_stage_a:$root/bundle/cl788_wayformer_ledger_stage_b/code"
cd "$trace"
nohup /usr/bin/bash --noprofile --norc -c '
    /usr/bin/nice -n 15 /usr/bin/ionice -c 3 /home/thsxw/cl464/venv310/bin/python -B "$1" "$2" "$3" cpu
    rc=$?
    printf "%s\n" "$rc" > "$4/exit.txt"
    exit "$rc"
' cl807_cpu "$entry" "$root" "$wave" "$trace" </dev/null > "$trace/stdout.txt" 2> "$trace/stderr.txt" &
pid=$!
printf '%s\n' "$pid" > "$trace/pid.txt"
printf 'CL807_CPU_STARTED pid=%s wave=%s root=%s\n' "$pid" "$wave" "$root"
