#!/bin/bash
# CL996 local WSL smoke of q241.sh / q243.sh on a synthetic tree under a fresh mktemp dir (no real data, nothing
# sent). Ledger s20261006 has a JSON header with row fields, s20261007 a text header, s20261008 none; one synthetic
# recording-shaped name and one protected-word name are placed to check masking and dropping. The tree is kept.
set -u
exec 2>&1
S=/mnt/d/Codex/2026-10-23/task-5/cl996_heldout7b_item08_sizes/exec/scripts
T=$(mktemp -d /tmp/cl996_smoke_XXXXXX); echo "== smoke dir $T"
L=$T/home/thsxw/cl131
mkdir -p "$L/formal_s20261006/ledger" "$L/formal_s20261007/ledger" "$L/formal_s20261008/ledger" "$L/formal_s20261007/cache_v2/a" \
  "$L/policy_pipeline_v1_0/features" "$T/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1" "$T/mnt/disk1/thsxw/unitraj_av2_v1/cl968_rehearsal/out_h0_a"
D=$T/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/task_D_dev_anchors_2026-10-23_v1
mkdir -p "$D/x_0/2000.01.01.00.00.00_veh-0_00001" "$D/x_1"
head -c 1000 /dev/zero > "$L/formal_s20261006/ledger/actions_000.npy"
printf '{"n_rows": 1234, "schema": "v1", "batch": {"num_actions": 99, "seed": 7}, "flag": true}' > "$L/formal_s20261006/ledger/ledger_header.json"
printf 'rows: 567\nname: x\n' > "$L/formal_s20261007/ledger/manifest.txt"
head -c 300 /dev/zero > "$L/formal_s20261007/cache_v2/a/c.bin"; head -c 77 /dev/zero > "$L/policy_pipeline_v1_0/features/f.bin"
head -c 500 /dev/zero > "$T/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5"
head -c 10 /dev/zero > "$D/dataset_summary.pkl"; head -c 20 /dev/zero > "$D/x_0/2000.01.01.00.00.00_veh-0_00001/sd.pkl"; : > "$D/x_1/sd_truth_x.pkl"
head -c 40 /dev/zero > "$T/mnt/disk1/thsxw/unitraj_av2_v1/cl968_rehearsal/out_h0_a/k.pkl"
echo "== q241"; CL996_PREFIX=$T CL996_PY=/usr/bin/python3 bash "$S/q241.sh"; echo "q241 rc $?"
echo "== q243"; CL996_PREFIX=$T bash "$S/q243.sh"; echo "q243 rc $?"
echo "== end; smoke dir kept at $T"
