#!/usr/bin/env bash
# Command record for the approved single mini smoke run; not implementation code.
W=/mnt/d/Codex/Skillformer/aris-handoff
POLICY_SHA=bb69ad152bba3d03c0ceff802015d644a8822f93093dd2c23bf8a56dd3d88caf
PREFIX=/tmp/skillformer_mini_pycache_20261029_01
[ -e "$PREFIX" ] && { echo "pycache prefix exists" >&2; exit 3; }
start=$(date +%s%N)
env PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX="$PREFIX" /home/thsxw/miniconda3/envs/wayformer/bin/python -B "$W/tools/mini_compat_driver_v2.py" \
  --policy "$W/config/execution_policy.json" "$POLICY_SHA" \
  --request "$W/runs/SF-OBS-BOUNDARY-20261026-v1/mini_compat/REQUEST_20261029_01.json" ccb66caf8dbcada49a7b92c88d66e2f57cf7b41923fc11301b08110479f5f4ae \
  --exposure "$W/runs/SF-OBS-BOUNDARY-20261026-v1/preflight/history_exposure.json" 05bc6c68431922a60f783d094ec04e04ed94da31602aee7d71f83cb078418ac1 \
  --parents "$W/runs/SF-OBS-BOUNDARY-20261026-v1/roles/role_allocation_run03/parents.csv" ff525b696b2e1cae5876a0576ba560f8c578712e47b5f44ac4bcf67b1424b4ca \
  > "$W/runs/SF-OBS-BOUNDARY-20261026-v1/mini_compat/RUN_20261029_01.stdout.txt" \
  2> "$W/runs/SF-OBS-BOUNDARY-20261026-v1/mini_compat/RUN_20261029_01.stderr.txt"
code=$?
end=$(date +%s%N)
echo "exit=$code wall_ms=$(( (end - start) / 1000000 )) pycache_prefix_created=$([ -e "$PREFIX" ] && echo yes || echo no)"
