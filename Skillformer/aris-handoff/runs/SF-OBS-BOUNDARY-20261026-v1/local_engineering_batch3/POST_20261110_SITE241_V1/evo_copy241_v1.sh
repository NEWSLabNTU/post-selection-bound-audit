#!/bin/sh
# Copy our two read-only role stores (D0 9.8 GB, V0 13 GB) from the 241 HDD to our own new folder on the lab-shared
# NVMe /mnt/evo, then verify every file against the pinned manifests. Runs ON 241, detached; test/setup only.
# User decision 2026-11-10 (verbatim): "这23GB可以放evo里面，不过我们跑完之后要把他删掉。"
# Removal duty: delete /mnt/evo/thsxw/skillformer_obs_boundary_v1_data when our 241 runs are done.
# Writes only the new folder (exclusive mkdir: stops if it exists); never touches other folders on /mnt/evo.
set -eu
W=/home/thsxw/skillformer_obs_boundary_v1
D=/mnt/evo/thsxw/skillformer_obs_boundary_v1_data
date -u +%FT%TZ
df -h /mnt/evo | tail -1
mkdir "$D"
cd "$W"
ionice -c2 -n7 nice -n 19 cp -a a4_roles_d0_20261106_v1 a4_roles_v0_20261106_v1 "$D"/
date -u +%FT%TZ
df -h /mnt/evo | tail -1
du -sh "$D"
ionice -c2 -n7 nice -n 19 python3 setup/verify_roles241_v1.py "$D" setup/role_pins241_v1.json
date -u +%FT%TZ
echo EVO_COPY_COMPLETE
