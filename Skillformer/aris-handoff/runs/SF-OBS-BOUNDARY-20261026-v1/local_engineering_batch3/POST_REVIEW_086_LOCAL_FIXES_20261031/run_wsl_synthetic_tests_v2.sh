#!/bin/bash
set -u

root=/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_REVIEW_086_LOCAL_FIXES_20261031
out="$root/WSL_SYNTHETIC_ATTEMPT2"
test ! -e "$out"
mkdir -p "$root"
mkdir "$out"

export PATH=/home/thsxw/skillformer_envs/sf_server_cu128/bin:/usr/bin:/bin
export CUDA_VISIBLE_DEVICES=
export OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
python=/home/thsxw/skillformer_envs/sf_server_cu128/bin/python

"$python" -I -B -c 'import importlib.metadata as metadata, numpy, sys, torch; print("python=" + sys.version.split()[0]); print("numpy=" + numpy.__version__); print("torch=" + torch.__version__); print("nuplan-devkit=" + metadata.version("nuplan-devkit"))' > "$out/environment.txt" 2> "$out/environment.stderr.bin"
environment_code=$?
printf '%s\n' "$environment_code" > "$out/environment_exit_code.txt"
if [ "$environment_code" -ne 0 ]; then
  printf '%s\n' 'environment probe failed; tests not started' > "$out/status.txt"
  exit 0
fi

cd /mnt/d/Codex/Skillformer/aris-handoff/tools
"$python" -E -s -B -m unittest -v test_formal_data_load_v6 test_deploy_server_v2_selftest_v3 > "$out/stdout.bin" 2> "$out/stderr.bin"
test_code=$?
printf '%s\n' "$test_code" > "$out/exit_code.txt"
printf '%s\n' 'test process returned; inspect exit_code.txt' > "$out/status.txt"
exit 0
