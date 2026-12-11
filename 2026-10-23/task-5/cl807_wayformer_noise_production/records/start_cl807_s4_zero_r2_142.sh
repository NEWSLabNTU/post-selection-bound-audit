#!/usr/bin/env bash
set -eu
root='/tmp3/thsxw_wf/cl807/r4_s04_a02'
wave='7f386439d2a860f411686b9c66eca46e391aab066d387a40ed069bb4e146edb1'
entry_sha='1d3daf719b049ca00a2ce4dfeab642dca78d9d352cfec52b8e2d24a4a360c057'
entry="$root/bundle/cl807_wayformer_noise_production/code/run_cl807.py"
trace="$root/records/zero_exec_02"
test "$(cat "$root/records/cpu_exec_01/exit.txt")" = 0
printf '%s  %s\n' "$wave" "$root/WAVE.json" "$entry_sha" "$entry" | sha256sum -c
nvidia-smi -L
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
free=$(df -B1 --output=avail "$root" | tail -n 1)
test "$free" -ge 1000000000000
mkdir "$trace"
export CUDA_VISIBLE_DEVICES='MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
export CUBLAS_WORKSPACE_CONFIG=':4096:8' CUDA_DEVICE_ORDER='PCI_BUS_ID' PYTHONHASHSEED='20261006' PYTHONBREAKPOINT='0'
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
export TMPDIR="$root/tmp" TEMP="$root/tmp" TMP="$root/tmp"
export XDG_CACHE_HOME="$root/cache" TORCH_HOME="$root/cache/torch" MPLCONFIGDIR="$root/cache/matplotlib" CUDA_CACHE_PATH="$root/cache/cuda"
export PYTHONPATH="$root/bundle/cl471_wayformer_training/cl787_stage_a:$root/bundle/cl788_wayformer_ledger_stage_b/code"
cd "$trace"
nohup /usr/bin/bash --noprofile --norc -c '
    /home/thsxw/cl464/venv310/bin/python -B "$1" "$2" "$3" zero
    rc=$?
    printf "%s\n" "$rc" > "$4/exit.txt"
    exit "$rc"
' cl807_zero "$entry" "$root" "$wave" "$trace" </dev/null > "$trace/stdout.txt" 2> "$trace/stderr.txt" &
pid=$!
printf '%s\n' "$pid" > "$trace/pid.txt"
printf 'CL807_ZERO_STARTED pid=%s wave=%s root=%s\n' "$pid" "$wave" "$root"
