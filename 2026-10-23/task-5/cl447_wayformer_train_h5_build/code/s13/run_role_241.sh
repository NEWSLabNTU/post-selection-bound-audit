#!/bin/bash
# CL447 supplement 13: run one unchanged CL447 plan on 241 under the unchanged supervisor (derived from run_role_142.sh 590fc093).
# Differences from the 142 launcher, all host wiring, none in what is computed:
#   - 241's unitraj_cu128 (the byte-identical copy of 243's) is bound at the plan's interpreter path;
#   - its editable metadrive / scenarionet point at /mnt/disk1/.../repos, so CL133's SHA-recorded source copies are bound there;
#   - the whole /mnt is replaced, so /mnt/evo (dev and other data) is not visible to the process.
# argv: <task root> <plan path as seen inside> <result dir outside the product>
set -u
T=$1; PLAN=$2; OUT=$3
M=$T/mnt_disk1
Q=$T/ns_mnt
VENV=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
SRC=/home/thsxw/cl133/src
REL=thsxw/unitraj_av2_v1
ENVDIR=/mnt/disk1/$REL/env/miniforge3/envs/unitraj_cu128
SUP=/mnt/disk1/$REL/code/task_CL83_h5_serial_v4_1/supervisor.py
UNIT=h5-s13-$(date +%s)-$$
export M Q VENV SRC REL ENVDIR SUP PLAN
date -Iseconds > "$OUT/start"
echo "$UNIT" > "$OUT/unit"
systemd-run --user --scope --unit=$UNIT -p MemoryMax=34359738368 -p MemorySwapMax=0 -p TasksMax=64 -p CPUQuota=100% -- \
  unshare --user --map-root-user --mount --pid --fork --mount-proc -- \
  /bin/bash -c 'set -e
mount --bind "$VENV" "$M/$REL/env/miniforge3/envs/unitraj_cu128"
mount --bind "$SRC/MetaDrive" "$M/$REL/repos/MetaDrive"
mount --bind "$SRC/ScenarioNet" "$M/$REL/repos/ScenarioNet"
mount --rbind "$M" "$Q/disk1"
mount --rbind "$Q" /mnt
cd /
exec "$ENVDIR/bin/python" -B -I "$SUP" "$PLAN"' > "$OUT/supervisor.stdout" 2> "$OUT/supervisor.stderr"
echo $? > "$OUT/rc"
date -Iseconds > "$OUT/end"
