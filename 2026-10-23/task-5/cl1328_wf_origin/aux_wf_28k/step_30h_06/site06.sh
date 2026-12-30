#!/bin/bash
nvidia-smi --query-gpu=index --format=csv,noheader >/dev/null 2>&1 || { printf '%s\n' W06_06_HOLD; exit 75; }
set -euo pipefail
umask 077
ulimit -c 0
exec 2>/dev/null
trap 'printf "%s\n" W06_06_HOLD' EXIT
cd /home/thsxw/WF_W06_30H
[[ "$(hostname)" == newslab-server-241 && "$(id -u)" == 1000090 && "$(pwd -P)" == "$PWD" ]]
for d in . orders keeper once; do
  [[ -d "$d" && ! -L "$d" && "$(stat -c %u:%a "$d")" == 1000090:700 ]]
done
for f in orders/06.approved orders/06.json keeper/06.json; do
  [[ -f "$f" && ! -L "$f" && "$(stat -c %u:%a:%h "$f")" == 1000090:600:1 ]]
done
[[ -f launch_h.sh && ! -L launch_h.sh && "$(stat -c %u:%h launch_h.sh)" == 1000090:1 ]]
printf '%s  %s\n' '1cd7da983a872e96f5bff6bc0a2af206e4d0b71a5cb103afc33fde68314239b6' launch_h.sh | sha256sum --status --strict -c -
[[ "$(stat -c %s orders/06.approved)" == 65 ]]
IFS= read -r approved < orders/06.approved
[[ "$approved" =~ ^[0-9a-f]{64}$ ]]
/bin/bash ./launch_h.sh 06 "$approved" </dev/null >/dev/null
trap - EXIT
printf '%s\n' W06_06_SUBMITTED
