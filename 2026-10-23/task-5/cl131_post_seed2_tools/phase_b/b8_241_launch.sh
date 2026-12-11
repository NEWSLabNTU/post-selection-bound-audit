nvidia-smi --query-gpu=index,memory.used,memory.total --format=csv,noheader
date -Iseconds
D=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133
C=/home/thsxw/cl131
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
SR=$D/data/scenarionet/task_D_dev_anchors_2026-10-23_v1/scenarios
echo "lw_report_sha=$(sha256sum $C/code/cl131/lw_report.py | cut -c1-64) want=a81005df7cda325b086a5d1e4f55f3af9dafb45e256836e72ff24fa0875b71b4"
echo "manifest_sha=$(sha256sum $D/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json | cut -c1-64)"
echo "targets_sha=$(sha256sum $D/code/task_CL75_h5_serial_v4/inputs/dev_targets_ego.csv.gz | cut -c1-64)"
echo "scene_pkls=$(ls $SR | grep -c '\.pkl$')"
[ "$(sha256sum $C/code/cl131/lw_report.py | cut -c1-64)" = a81005df7cda325b086a5d1e4f55f3af9dafb45e256836e72ff24fa0875b71b4 ] || { echo "STOP: lw_report differs"; exit 3; }
[ "$(ls $SR | grep -c '\.pkl$')" = 2915 ] || { echo "STOP: scene count"; exit 3; }
test -e $C/b8 && { echo "STOP: $C/b8 exists"; exit 3; }
mkdir -p $C/b8 && cd $C/b8
nohup setsid nice -n 19 ionice -c2 -n7 env PYTHONPATH=$C/code $PY -B -m cl131.lw_report --counts-only --out out \
  --window-list $D/code/task_CL75_h5_serial_v4/inputs/dev_targets_ego.csv.gz \
  --scene-manifest $D/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json \
  --scene-root $SR --progress progress.jsonl < /dev/null > b8.log 2>&1 &
echo $! > b8.pid
sleep 5
p=$(cat b8.pid); echo "pid=$p"; ps -o pid,lstart,stat,args -p $p
wc -l < progress.jsonl 2>/dev/null
echo === end
