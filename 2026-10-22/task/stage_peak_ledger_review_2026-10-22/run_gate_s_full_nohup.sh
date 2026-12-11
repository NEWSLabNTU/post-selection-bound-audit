#!/bin/sh
set -eu
CODE=/mnt/disk1/thsxw/unitraj_av2_v1/code/gate_s_full_v0_1
RUNTIME=/mnt/disk1/thsxw/unitraj_av2_v1/runtime/gate_s_full_v0_1
PYTHON=/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python
mkdir -p "$RUNTIME"
exec flock -n "$RUNTIME/nohup.lock" sh -c '
  code="$1"; runtime="$2"; python="$3"
  "$python" -B "$code/gate_s_full_launcher.py" \
    --plan "$code/GATE_S_FULL_PLAN_CANDIDATE_V0_1.json.gz" \
    --config "$code/GATE_S_FULL_CONFIG_CANDIDATE_V0_1.json" \
    --plan-sha ba4009edbac1b401249e2858fbee33a6ce8a5decfc698ddb5c6736aa0cfeca06 \
    --config-sha a8501047eacb921ac117b2735488eaad465ae5c44b989e54cfebb88a391970a3
  rc=$?
  tmp="$runtime/final_exit_code.tmp"
  printf "%s\n" "$rc" > "$tmp"
  sync "$tmp"
  mv -n "$tmp" "$runtime/final_exit_code"
  exit "$rc"
' sh "$CODE" "$RUNTIME" "$PYTHON"
