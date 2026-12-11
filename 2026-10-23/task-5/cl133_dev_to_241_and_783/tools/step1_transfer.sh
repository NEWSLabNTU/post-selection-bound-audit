#!/bin/bash
# CL133 step 1: pull dev H5 + dev scenes + manifests from 243 (read-only) to 241.
# Runs on 241. Single stream, sequential. 243 side: nice -n 19 ionice -c2 -n7.
set -u
P=/mnt/disk1/thsxw/unitraj_av2_v1
DST=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133
LOG=/home/thsxw/cl133/logs
mkdir -p "$LOG"
SSHCMD="ssh -i $HOME/.ssh/id_pull243 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=10"
RP="nice -n 19 ionice -c2 -n7 rsync"
ts() { date +%s.%N; }
echo "start $(date -Is) $(ts)"
df -B1 /mnt/evo
# space gate: need >=150 GB left after transfer (~33.66e9 B)
AVAIL=$(df -B1 --output=avail /mnt/evo | tail -1 | tr -d ' ')
NEED=33700000000
if [ $((AVAIL-NEED)) -lt 150000000000 ]; then echo "STOP: space $AVAIL"; exit 3; fi
if [ -e "$DST" ]; then echo "STOP: $DST already exists"; exit 4; fi
mkdir -p "$DST/data/h5/dev-v1-autobot-full" "$DST/data/scenarionet" "$DST/code/task_CL75_h5_serial_v4/inputs"
run() { # name src dst
  local t0=$(ts)
  echo "== $1 begin $(date -Is)"
  nice -n 19 rsync -a --partial --stats --rsync-path="$RP" -e "$SSHCMD" "$2" "$3" < /dev/null
  local rc=$?
  echo "== $1 end $(date -Is) rc=$rc t0=$t0 t1=$(ts)"
  [ $rc -eq 0 ] || { echo "STOP: rsync $1 rc=$rc"; exit 5; }
}
run manifests "thsxw@10.4.42.243:$P/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json" "$DST/code/task_CL75_h5_serial_v4/inputs/"
run targets   "thsxw@10.4.42.243:$P/code/task_CL75_h5_serial_v4/inputs/dev_targets_ego.csv.gz" "$DST/code/task_CL75_h5_serial_v4/inputs/"
run prov      "thsxw@10.4.42.243:$P/data/h5/dev-v1-autobot-full/provenance.jsonl" "$DST/data/h5/dev-v1-autobot-full/"
run scenes    "thsxw@10.4.42.243:$P/data/scenarionet/task_D_dev_anchors_2026-10-23_v1" "$DST/data/scenarionet/"
run h5        "thsxw@10.4.42.243:$P/data/h5/dev-v1-autobot-full/0.h5" "$DST/data/h5/dev-v1-autobot-full/"
echo "transfer done $(date -Is) $(ts)"
# verification hashes on 241 (nice)
cd "$DST"
echo "== sha begin $(date -Is)"
nice -n 19 sha256sum code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json code/task_CL75_h5_serial_v4/inputs/dev_targets_ego.csv.gz data/h5/dev-v1-autobot-full/provenance.jsonl data/h5/dev-v1-autobot-full/0.h5 > "$LOG/sha_main.txt"
(cd data/scenarionet/task_D_dev_anchors_2026-10-23_v1 && find . -type f -print0 | sort -z | xargs -0 nice -n 19 sha256sum) > "$LOG/sha_scenes_all_files.txt"
echo "== sha end $(date -Is) $(ts)"
find data/scenarionet/task_D_dev_anchors_2026-10-23_v1/scenarios -type f -name '*.pkl' | wc -l
find data/scenarionet/task_D_dev_anchors_2026-10-23_v1 -type f -printf '%s\n' | awk '{s+=$1} END {print "all_bytes", s}'
find data/scenarionet/task_D_dev_anchors_2026-10-23_v1/scenarios -type f -name '*.pkl' -printf '%s\n' | awk '{s+=$1} END {print "pkl_bytes", s}'
stat -c '%s %n' data/h5/dev-v1-autobot-full/0.h5 data/h5/dev-v1-autobot-full/provenance.jsonl code/task_CL75_h5_serial_v4/inputs/*
df -B1 /mnt/evo
echo "ALL_DONE $(date -Is)"
