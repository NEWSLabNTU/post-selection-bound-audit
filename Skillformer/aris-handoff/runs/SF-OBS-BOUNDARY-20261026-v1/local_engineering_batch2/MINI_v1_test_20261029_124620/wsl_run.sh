#!/usr/bin/env bash
# Command record for the WSL test run; not implementation code.
wrun=/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch2/MINI_v1_test_20261029_124620
cd /mnt/d/Codex/Skillformer/aris-handoff/tools || exit 3
mkdir -p "$wrun/wsl_tmp"
start=$(date +%s%N)
TMPDIR="$wrun/wsl_tmp" /home/thsxw/miniconda3/envs/wayformer/bin/python -B -m unittest -v test_mini_compat_driver_v1 > "$wrun/wsl_test.log" 2>&1
code=$?
end=$(date +%s%N)
echo "exit=$code ms=$(( (end - start) / 1000000 ))" | tee "$wrun/wsl_exit.txt"
tail -n 4 "$wrun/wsl_test.log"
