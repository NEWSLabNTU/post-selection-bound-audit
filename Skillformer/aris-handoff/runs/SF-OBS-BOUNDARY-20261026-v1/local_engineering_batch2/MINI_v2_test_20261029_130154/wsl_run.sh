#!/usr/bin/env bash
# Command record for the WSL test run; not implementation code.
cd /mnt/d/Codex/Skillformer/aris-handoff/tools || exit 3
mkdir -p "/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch2/MINI_v2_test_20261029_130154/wsl_tmp"
start=$(date +%s%N)
TMPDIR="/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch2/MINI_v2_test_20261029_130154/wsl_tmp" /home/thsxw/miniconda3/envs/wayformer/bin/python -B -m unittest -v test_mini_compat_driver_v2 > "/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch2/MINI_v2_test_20261029_130154/wsl_test.log" 2>&1
code=$?
end=$(date +%s%N)
echo "exit=$code ms=$(( (end - start) / 1000000 ))" | tee "/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch2/MINI_v2_test_20261029_130154/wsl_exit.txt"
grep -E "FAIL|ERROR|Ran|OK|skip" "/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch2/MINI_v2_test_20261029_130154/wsl_test.log" | head -20
