#!/bin/bash
set -eu
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free --format=csv,noheader
date -Is
o=/home/thsxw/ndpnet_womd_prep_20261202/formal_08
ls -l "$o/supervisor.log" "$o/20261008/epoch32.ckpt" "$o/20261008/training_config.json"
c=$(grep '^SEED_COMPLETE ' "$o/supervisor.log" | grep '"seed": 20261008' | tail -1 || true)
if test -z "$c"; then
  echo NDP08_TRAINING_SUPERVISOR_COMPLETION_NOT_FOUND
  tail -n 5 "$o/supervisor.log"
  exit 0
fi
printf '%s\n' "$c"
printf '%s\n' "$c" | python3 -I -B -c 'import sys,json; r=json.loads(sys.stdin.read().split(" ",1)[1]); q=r["checkpoints"]["epoch32.ckpt"]; print("TERMINAL_WEIGHT",q); assert r["seed"]==20261008 and q["epoch"]==32 and q["global_step"]==387904'
sha256sum "$o/20261008/epoch32.ckpt" "$o/20261008/training_config.json"
