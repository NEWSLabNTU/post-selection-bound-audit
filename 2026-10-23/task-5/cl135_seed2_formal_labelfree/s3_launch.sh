nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Iseconds
C=/home/thsxw/cl131/formal_s20261007; D=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test -e $C/cache && { echo "STOP: cache exists"; exit 3; }
cd $C/code
echo 'ew0KICAiY2VudGVyX29mZnNldF9vZl9tYXAiOiBbDQogICAgMzAuMCwNCiAgICAwLjANCiAgXSwNCiAgImZ1dHVyZV9sZW4iOiA2MCwNCiAgImxpbmVfdHlwZSI6IFsNCiAgICAibGFuZSIsDQogICAgInN0b3Bfc2lnbiIsDQogICAgInJvYWRfZWRnZSIsDQogICAgInJvYWRfbGluZSIsDQogICAgImNyb3Nzd2FsayIsDQogICAgInNwZWVkX2J1bXAiDQogIF0sDQogICJsb2FkX2RhdGFfd29ya2VycyI6IDEsDQogICJtYW51YWxseV9zcGxpdF9sYW5lIjogZmFsc2UsDQogICJtYXBfcmFuZ2UiOiAxMDAsDQogICJtYXNrZWRfYXR0cmlidXRlcyI6IFsNCiAgICAiel9heGlzIiwNCiAgICAic2l6ZSINCiAgXSwNCiAgIm1heF9udW1fYWdlbnRzIjogMTUsDQogICJtYXhfbnVtX3JvYWRzIjogMjU2LA0KICAibWF4X3BvaW50c19wZXJfbGFuZSI6IDIwLA0KICAibWV0aG9kIjogew0KICAgICJtb2RlbF9uYW1lIjogImF1dG9ib3QiDQogIH0sDQogICJudW1fcG9pbnRzX2VhY2hfcG9seWxpbmUiOiAyMCwNCiAgIm9iamVjdF90eXBlIjogWw0KICAgICJWRUhJQ0xFIg0KICBdLA0KICAib25seV90cmFpbl9vbl9lZ28iOiBmYWxzZSwNCiAgIm92ZXJ3cml0ZV9jYWNoZSI6IGZhbHNlLA0KICAicGFzdF9sZW4iOiAyMSwNCiAgInBvaW50X3NhbXBsZWRfaW50ZXJ2YWwiOiAxLA0KICAicmVtb3ZlX291dGxpZXJzIjogZmFsc2UsDQogICJzdGFydGluZ19mcmFtZSI6IDAsDQogICJzdG9yZV9kYXRhX2luX21lbW9yeSI6IGZhbHNlLA0KICAidHJhamVjdG9yeV9zYW1wbGVfaW50ZXJ2YWwiOiAxLA0KICAidXNlX2NhY2hlIjogZmFsc2UsDQogICJ2ZWN0b3JfYnJlYWtfZGlzdF90aHJlc2giOiAxLjANCn0NCg==' | base64 -d > autobot_read_config.json
sha256sum autobot_read_config.json
nohup setsid nice -n 19 env MPLCONFIGDIR=$C/work/mpl CUDA_VISIBLE_DEVICES= PYTHONPATH=$C/code:/home/thsxw/cl133/src/MetaDrive:/home/thsxw/cl133/src/ScenarioNet \
  $PY -B -m cl131.cache_build --out $C/cache --split dev \
  --window-list $D/code/task_CL75_h5_serial_v4/inputs/dev_targets_ego.csv.gz \
  --scene-manifest $D/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json \
  --scene-root $D/data/scenarionet/task_D_dev_anchors_2026-10-23_v1/scenarios \
  --provenance $D/h5_b1/provenance.jsonl --h5 $D/h5_b1/0.h5 \
  --h5-sha256 ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa \
  --read-config $C/code/autobot_read_config.json \
  --unitraj-root /mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch \
  --provenance-base-dataset $C/code/base_dataset_provenance.py < /dev/null > $C/cache_build.log 2>&1 &
echo $! > $C/cache_build.pid
sleep 8; p=$(cat $C/cache_build.pid); ps -o pid,lstart,stat,args -p $p | cut -c1-200; tail -5 $C/cache_build.log
echo === end
