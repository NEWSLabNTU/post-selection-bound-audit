#!/usr/bin/env bash
set -euo pipefail
nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free --format=csv,noheader,nounits
root=/home/thsxw/cl417_exposure/cl826_pc_train_scoring_20261201_02
for f in "$root/records/p1.stdout.txt" "$root/records/p1.stderr.txt" "$root/records/score_synthetic.stdout.txt" "$root/records/score_synthetic.stderr.txt"; do
  if test -f "$f"; then
    stat --format '%n %s' -- "$f"
    sha256sum -- "$f"
    tail -n 25 -- "$f"
  else
    printf 'ABSENT %s\n' "$f"
  fi
done
