#!/usr/bin/env bash
set -euo pipefail
nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free --format=csv,noheader,nounits
date --iso-8601=seconds
for p in 
/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full/0.h5 /mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0002-autobot-full/0.h5 /mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0005-autobot-full/0.h5 /mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0006-autobot-full-r2/0.h5 /mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0007-autobot-full/0.h5 /mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0008-autobot-full/0.h5 /mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0009-autobot-full/0.h5 /mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0010-autobot-full/0.h5 /mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0011-autobot-full/0.h5 /mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0012-autobot-full/0.h5 /mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0013-autobot-full/0.h5 /mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0014-autobot-full/0.h5 /mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0015-autobot-full/0.h5 /mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0016-autobot-full/0.h5 /mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0017-autobot-full/0.h5 /mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0018-autobot-full/0.h5 /mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0019-autobot-full/0.h5 /mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0020-autobot-full/0.h5
; do
  if test -r "$p"; then printf '241_ROUTE_PATH YES %s\n' "$p"; else printf '241_ROUTE_PATH NO %s\n' "$p"; fi
done
if command -v ssh >/dev/null && command -v tar >/dev/null; then
  if ssh -n -o BatchMode=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=5 thsxw@10.4.42.243 'nvidia-smi --query-gpu=index --format=csv,noheader; test -r /home/thsxw/cl799_train_cache_20261130_01/training_route.h5'; then
    printf 'PAIR_LINK_DIRECT YES\n'
  else
    printf 'PAIR_LINK_DIRECT NO\n'
  fi
else
  printf 'PAIR_LINK_DIRECT NO_TOOLS\n'
fi
command -v zstd || true
command -v rsync || true
