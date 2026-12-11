#!/bin/sh
# Pull our benchmark inputs from 243 to 241 (runs ON 241, detached; test only).
# v2: best-effort I/O class, lowest level (the idle class starved behind the busy 243 disk). Read-only on 243: rsync sender and nice 19, limited to 60 MB/s.
# Writes only under our new root on 241's /home (HDD). Never touches /mnt/evo or the other mainline's files.
set -eu
R=/home/thsxw/skillformer_obs_boundary_v1
S=thsxw@10.4.42.243:/mnt/disk1/thsxw/skillformer_obs_boundary_v1
E="ssh -i $HOME/.ssh/id_pull243 -o BatchMode=yes -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=15"
RP="ionice -c2 -n7 nice -n 19 rsync"
OPT="-a --bwlimit=60000"
stamp() { echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) $1"; }
stamp start
for d in a4_roles_d0_20261106_v1 a4_roles_v0_20261106_v1; do
  rsync $OPT --rsync-path="$RP" -e "$E" "$S/$d" "$R/"
  stamp "done $d $(du -s --apparent-size -B1M "$R/$d" | cut -f1) MiB"
done
rsync $OPT --rsync-path="$RP" -e "$E" "$S/a4_codec1_task_20261106_v4/training_request.json" "$R/a4_codec1_task_20261106_v4/"
for f in checkpoint.pt completion.json provenance.json; do
  rsync $OPT --rsync-path="$RP" -e "$E" "$S/a4_codec1_task_20261106_v4/training/$f" "$R/a4_codec1_task_20261106_v4/training/"
done
rsync $OPT --rsync-path="$RP" -e "$E" "$S/a4_codec1_bundle_20261106_v6/phase_plan.json" "$R/a4_codec1_bundle_20261106_v6/"
stamp "done codec"
rsync $OPT --rsync-path="$RP" -e "$E" "$S/env/sf_server_cu128" "$R/env/"
stamp "done env $(du -s --apparent-size -B1M "$R/env/sf_server_cu128" | cut -f1) MiB"
CUDA_VISIBLE_DEVICES=GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f "$R/env/sf_server_cu128/bin/python" -I -c \
  "import torch, numpy; print('torch', torch.__version__, 'cuda', torch.cuda.is_available(), torch.cuda.device_count(), torch.cuda.get_device_name(0))"
stamp COPY_COMPLETE
