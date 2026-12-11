#!/usr/bin/env bash
# Command record for the WSL test run; not implementation code.
cd /mnt/d/Codex/Skillformer/aris-handoff/tools || exit 3
T=$(mktemp -d)
start=$(date +%s%N)
TMPDIR="$T" PYTHONDONTWRITEBYTECODE=1 timeout 600 /home/thsxw/miniconda3/envs/wayformer/bin/python -B -m unittest -v test_formal_scaleup_v4 test_mini_compat_driver_v2 > "/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch2/SCALEUP_v4_test_20261029_135202/wsl_test.log" 2>&1
code=$?
end=$(date +%s%N)
rm -rf -- "${T:?}"
echo "exit=$code ms=$(( (end - start) / 1000000 ))" | tee "/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch2/SCALEUP_v4_test_20261029_135202/wsl_exit.txt"
grep -E "skip|Ran|OK|FAIL|ERROR" "/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch2/SCALEUP_v4_test_20261029_135202/wsl_test.log" | head
