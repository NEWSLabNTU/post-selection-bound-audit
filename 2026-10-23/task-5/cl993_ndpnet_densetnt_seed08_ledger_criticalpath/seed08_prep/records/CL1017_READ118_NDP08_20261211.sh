#!/bin/bash
set -eu
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free --format=csv,noheader
date -Is
o=/home/thsxw/ndpnet_womd_prep_20261202/formal_08
ls -ld "$o" "$o/20261008"
ls -l "$o/20261008"
p="$o/20261008.log"
if ! grep '^SEED_COMPLETE ' "$p" | tail -1 | grep '"seed": 20261008'; then
  echo NDP08_TRAINING_COMPLETION_NOT_FOUND
  tail -n 6 "$p" | grep -E 'ADAMW_UPDATED|epoch_end|SEED_' || true
  exit 0
fi
test -f "$o/20261008/epoch32.ckpt"
test -f "$o/20261008/training_config.json"
sha256sum "$o/20261008/epoch32.ckpt" "$o/20261008/training_config.json"
