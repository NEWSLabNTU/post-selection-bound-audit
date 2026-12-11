nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Iseconds
C=/home/thsxw/cl131/formal_s20261007; D=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cd $C/code
nice -n 19 /usr/bin/time -v env MPLCONFIGDIR=$C/work/mpl CUDA_VISIBLE_DEVICES= PYTHONPATH=$C/code:/home/thsxw/cl133/src/MetaDrive:/home/thsxw/cl133/src/ScenarioNet \
  $PY -B -m cl131.cache_build --out $C/cache --split dev \
  --window-list $D/code/task_CL75_h5_serial_v4/inputs/dev_targets_ego.csv.gz \
  --scene-manifest $D/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json \
  --scene-root $D/data/scenarionet/task_D_dev_anchors_2026-10-23_v1/scenarios \
  --provenance $D/h5_b1/provenance.jsonl --h5 $D/h5_b1/0.h5 --h5-sha256 ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa \
  --read-config $C/code/autobot_read_config.json \
  --unitraj-root /mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch \
  --provenance-base-dataset $C/code/base_dataset_provenance.py --windows $C/work/next_window.txt < /dev/null > $C/work/one.log 2>&1
echo rc=$?
grep -v "^Warning: object type" $C/work/one.log | grep -v -E "^\s+(Average|Socket|Signals|Swaps|File system|Page size|Voluntary|Involuntary|Minor|Major|Percent|Exit)" | tail -14
wc -l < $C/cache/WINDOWS.jsonl
echo === end
