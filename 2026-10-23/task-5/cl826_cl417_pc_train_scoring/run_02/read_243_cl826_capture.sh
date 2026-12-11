#!/usr/bin/env bash
set -euo pipefail
nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free --format=csv,noheader,nounits
root=/home/thsxw/cl826_pc_train_scoring_20261201_02
c="$root/capture_control"
date --iso-8601=seconds
p=$(cat "$c/spawn.pid")
[[ "$p" =~ ^[0-9]+$ ]]
if [[ -r "$c/exit_code" ]]; then
  printf 'CAPTURE_EXIT %s pid=%s\n' "$(cat "$c/exit_code")" "$p"
else
  ps -o pid=,stat=,etime=,args= -p "$p" || true
fi
tail -n 10 -- "$c/stdout.txt"
tail -n 12 -- "$c/stderr.txt"
for f in history.pass.json label_read_started.json targets.pass.json; do
  if [[ -f "$root/capture/$f" ]]; then
    sha256sum -- "$root/capture/$f"
  fi
done
if [[ -f "$c/exit_code" && "$(cat "$c/exit_code")" == 0 && -f "$root/capture/targets.pass.json" ]]; then
  sha256sum -- "$root/capture/training_targets.zip"
  stat --format='%n %s %a' -- "$root/capture/training_targets.zip"
fi
