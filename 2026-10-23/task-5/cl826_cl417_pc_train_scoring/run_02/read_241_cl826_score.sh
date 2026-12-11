#!/usr/bin/env bash
set -euo pipefail
nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free --format=csv,noheader,nounits
root=/home/thsxw/cl417_exposure/cl826_pc_train_scoring_20261201_02_r2
c="$root/score_control"
date --iso-8601=seconds
p=$(cat "$c/spawn.pid")
[[ "$p" =~ ^[0-9]+$ ]]
if [[ -r "$c/exit_code" ]]; then
  printf 'SCORE_EXIT %s pid=%s\n' "$(cat "$c/exit_code")" "$p"
else
  ps -o pid=,stat=,etime=,args= -p "$p" || true
fi
awk '/^SCORE_PART_DONE / { n++ } END { print "SCORE_PARTS_DONE", n+0 }' "$c/stdout.txt"
tail -n 9 -- "$c/stdout.txt"
tail -n 10 -- "$c/stderr.txt"
if [[ -f "$c/exit_code" && "$(cat "$c/exit_code")" == 0 ]]; then
  sha256sum -- "$root/score/READOUT.json" "$root/score/OUTPUTS.json" "$c/stdout.txt" "$c/stderr.txt"
fi
