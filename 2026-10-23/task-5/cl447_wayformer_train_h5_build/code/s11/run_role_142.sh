#!/bin/bash
# CL447 supplement 11: run one unchanged CL447 plan on 142 under the unchanged supervisor.
# A private mount namespace makes the mirror appear at /mnt/disk1 and the 142 venv at the plan's interpreter path, so the
# plan, manifests, mappings and code are byte-identical to 243's.  Only launch resources differ (MemoryMax 32 GiB).
# argv: <mirror root (= /mnt/disk1)> <plan path as seen inside> <result dir outside the product>
set -u
M=$1; PLAN=$2; OUT=$3
VENV=/home/thsxw/cl464/venv310
ENVDIR=/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
SUP=/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL83_h5_serial_v4_1/supervisor.py
UNIT=h5-s11-$(date +%s)-$$
export M VENV ENVDIR SUP PLAN
date -Iseconds > "$OUT/start"
echo "$UNIT" > "$OUT/unit"
systemd-run --user --scope --unit=$UNIT -p MemoryMax=34359738368 -p MemorySwapMax=0 -p TasksMax=64 -p CPUQuota=100% -- \
  unshare --user --map-root-user --mount --pid --fork --mount-proc -- \
  /bin/bash -c 'set -e
mount -t tmpfs none /mnt
mkdir /mnt/disk1
mount --bind "$M" /mnt/disk1
mount --bind "$VENV" "$ENVDIR"
exec "$ENVDIR/bin/python" -B -I "$SUP" "$PLAN"' > "$OUT/supervisor.stdout" 2> "$OUT/supervisor.stderr"
echo $? > "$OUT/rc"
date -Iseconds > "$OUT/end"
