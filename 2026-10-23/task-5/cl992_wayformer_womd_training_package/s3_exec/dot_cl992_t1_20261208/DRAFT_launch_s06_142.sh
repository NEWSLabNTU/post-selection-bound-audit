#!/usr/bin/env bash
# PRELAUNCH DRAFT: do not stage or execute before distinct owner release.
set -euo pipefail
cfg=/tmp3/thsxw_wf/womd_v1/configs/womd-s20261006-v1.json
cfg_sha="${1:?supply the formal release config SHA-256}"
printf '%s  %s\n' "$cfg_sha" "$cfg" | sha256sum -c
target="$(nvidia-smi -i 1 --query-gpu=uuid,pci.bus_id,mig.mode.current --format=csv,noheader)"
printf '%s\n' "$target"
[[ "$target" = 'GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe, 00000001:01:00.0, Disabled' ]]
pids="$(nvidia-smi -i 1 --query-compute-apps=pid --format=csv,noheader,nounits)"
printf '%s\n' "$pids"
[[ -z "$pids" ]]
cd /home/thsxw/wf_train/entry
exec /usr/bin/python3 -B -I -S entry_launcher.py --config "$cfg" --config-sha256 "$cfg_sha" --mode train
