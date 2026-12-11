#!/usr/bin/env bash
# Command record for the WSL test run with the new server environment; not implementation code.
cd /mnt/d/Codex/Skillformer/aris-handoff/tools || exit 3
T=$(mktemp -d)
start=$(date +%s%N)
TMPDIR="$T" PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX="$T/pyc" timeout 900 /home/thsxw/skillformer_envs/sf_server_cu128/bin/python -B -m unittest -v test_formal_scaleup_v5 test_formal_scaleup_v4 test_mini_compat_driver_v2 > "/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch2/SCALEUP_v5_test_20261029_162129/wsl_test.log" 2>&1
code=$?
end=$(date +%s%N)
rm -rf -- "${T:?}"
echo "exit=$code ms=$(( (end - start) / 1000000 ))" | tee "/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch2/SCALEUP_v5_test_20261029_162129/wsl_exit.txt"
grep -E "^(Ran|OK|FAILED)" "/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch2/SCALEUP_v5_test_20261029_162129/wsl_test.log"
