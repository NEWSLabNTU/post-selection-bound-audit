#!/usr/bin/env bash
set -euo pipefail
nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free --format=csv,noheader,nounits
root=/home/thsxw/cl417_exposure/cl826_pc_train_scoring_20261201_02_r2
[[ -d "$root/incoming" && ! -L "$root/incoming" && ! -e "$root/score_control" && ! -L "$root/score_control" ]]
for name in history.pass.json targets.pass.json training_targets.zip; do
  [[ ! -e "$root/incoming/$name" && ! -L "$root/incoming/$name" ]]
  printf 'CL826_SLOT_ABSENT %s\n' "$root/incoming/$name"
done
stat --format='%n %a %U' -- "$root" "$root/incoming"
grep '^P1_PREFLIGHT_PASS ' "$root/records/p1.stdout.txt"
grep '^CL826_SCORE_SYNTHETIC_PASS ' "$root/records/score_synthetic.stdout.txt"
