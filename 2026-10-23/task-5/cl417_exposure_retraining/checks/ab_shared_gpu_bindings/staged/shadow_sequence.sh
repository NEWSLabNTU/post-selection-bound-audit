#!/usr/bin/env bash
set -eu
root=${CL417_SHADOW_ROOT:?}
attempt=${CL417_SHADOW_ATTEMPT:?}
[[ "$root" == "/home/thsxw/cl417_exposure/ab_shadow/$attempt" &&
   "$attempt" =~ ^cl417-ab-rehearsal-[a-z0-9-]+$ &&
   -f "$root/records/attempt_started.json" ]] || { echo "STOP: missing shadow attempt"; exit 3; }
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B \
  "$root/control/watcher/watch_shared.py" "$root/control/watcher"
