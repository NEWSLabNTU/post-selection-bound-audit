U=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
E=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
S=/home/thsxw/cl131/cl196_womd_stage0
F=/home/thsxw/cl436_womd_reader/formal_dev35_evo20
date -Iseconds; stat -c '%n inode=%i ctime=%z' $U $E $S $F/deploy/dev35
for d in $U $S $E $F/deploy/dev35; do
  echo "== $d"; echo "files $(find $d -type f | wc -l) links $(find $d -type l | wc -l)"
  echo "changed (ctime) since 2026-12-06 00:00:"; find $d \( -type f -o -type l \) -newerct '2026-12-06 00:00:00' -printf '%CY-%Cm-%CdT%CH:%CM %P\n' | sort | awk 'NR<=15{print} END{print "count", NR}'
  echo "newest three ctimes:"; find $d -type f -printf '%CY-%Cm-%CdT%CH:%CM:%CS %P\n' | sort | tail -3
done
ls -la $U | head -40
cat $F/run-root/seed/20261006/INPUT_STATUS.json; head -c 400 $F/run-root/seed/20261006/FINAL_IDS.json; echo; sha256sum $F/run-root/seed/*/FINAL_IDS.json $F/run-root/seed/*/CENSUS.jsonl; head -2 $F/run-root/seed/20261006/CENSUS.jsonl
