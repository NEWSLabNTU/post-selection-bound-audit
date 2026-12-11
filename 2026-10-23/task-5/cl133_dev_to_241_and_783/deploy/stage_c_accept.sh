#!/bin/bash
# CL133 stage C (241): bind old/new H5 + provenance and the frozen inputs by SHA into an acceptance config, then run the
# three acceptances (read-only inputs; writes only /home/thsxw/cl133/acceptance).
set -u
B=/home/thsxw/cl133; D=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "stage C start $(date -Is)"; nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
[ -e "$B/acceptance" ] && { echo "STOP: acceptance dir exists"; exit 4; }
sha() { nice -n 19 sha256sum "$1" | cut -c1-64; }
CFG=$B/acceptance_config.json
[ -e "$CFG" ] && { echo "STOP: $CFG exists"; exit 4; }
cat > "$CFG" <<JSON
{"old_h5": {"path": "$D/data/h5/dev-v1-autobot-full/0.h5", "sha256": "3b1639a87f504c8edcff776302c139f704786d2fdc6d3b1ece85ac97ed04944c"},
 "old_provenance": {"path": "$D/data/h5/dev-v1-autobot-full/provenance.jsonl", "sha256": "3ee3a65e3f66a626f8e9cd9a7184bbd714048a9c104abe7bf95a33776049968a"},
 "new_h5": {"path": "$D/h5_b1/0.h5", "sha256": "$(sha $D/h5_b1/0.h5)"},
 "new_provenance": {"path": "$D/h5_b1/provenance.jsonl", "sha256": "$(sha $D/h5_b1/provenance.jsonl)"},
 "scene_manifest": {"path": "$D/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json", "sha256": "31a32838fb822309991d4b085fbd55dd5780b3941bf8a8ff446df2be46015e75"},
 "targets": {"path": "$D/code/task_CL75_h5_serial_v4/inputs/dev_targets_ego.csv.gz", "sha256": "b8437ddb1b3bac204eeed86d3a992d6efeeb65127414cdf5af593395439c8b28"},
 "cbound": {"path": "$B/inputs/dev2915.cbound.json", "sha256": "7ac982fa92afaf9b44642db754195a5a588f55d3080c478a6ba029c729e24e9d"},
 "cl75_receipt": {"path": "$B/inputs/dev-v1_BATCH_RECEIPT.json", "sha256": "49df3b1b7524ad418624112f489a2c769bd02fa62bb2ff74f6f355339ff48eb6"},
 "scenario_root": "$D/data/scenarionet/task_D_dev_anchors_2026-10-23_v1"}
JSON
cat "$CFG"
cd $B
/usr/bin/time -v env -i HOME=$HOME PATH=/usr/bin:/bin CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
  PYTHONDONTWRITEBYTECODE=1 nice -n 19 ionice -c2 -n7 $PY -I -B $B/code/accept_cl133.py "$CFG" "$(sha256sum $CFG | cut -c1-64)" $B/acceptance
echo "accept rc=$?"
echo "STAGE_C_DONE $(date -Is)"
