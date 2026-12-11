#!/usr/bin/env bash
# CL992 line, read-only: modification times of the seed-06 and seed-07 checkpoints (epoch pace for end estimates).
set -u
w=/tmp3/thsxw_wf/womd_v1/train
date -Is
for s in 06 07; do
  echo "== seed $s"
  ls "$w/womd-s202610$s-v1/checkpoints" | sort | sed -n '1p;$p'
  for f in $(ls "$w/womd-s202610$s-v1/checkpoints" | sort | sed -n '1p;2p;$p'); do stat -c '%Y %y %n' "$w/womd-s202610$s-v1/checkpoints/$f"; done
  ls "$w/womd-s202610$s-v1/checkpoints" | sort | tail -n 25 | while read -r f; do stat -c '%Y %n' "$w/womd-s202610$s-v1/checkpoints/$f"; done
done
date -Is
