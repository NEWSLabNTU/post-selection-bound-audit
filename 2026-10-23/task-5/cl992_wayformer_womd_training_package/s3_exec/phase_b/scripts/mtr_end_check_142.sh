set -u
# CL992-S3 phase B step 6 resume (coordinator ruling 2026-12-08, records/COORDINATOR_RULING_2026-12-08_RESUME_N4.txt).
# Read-only on 142: (1) run_end_record.json of the bound MTR run exists (stat, digest, content); (2) PID 632320 no longer
# runs MTR (/proc); (3) the deployed reader s3_throttle_r4a.py with the controller_142.json arguments: mtr (expect status
# OK, active false), cl807 (the row only) and gate, as the controller calls them; (4) resume state: DONE.json roots, run
# folders and raw roots without DONE.json, determinism record, controller exit.json, job r1 exit.json, own processes;
# (5) /tmp3 and memory.  One write inside womd_v1: a copy of the r1 controller exit.json under a new name (cp -n -p),
# because the restarted controller rewrites exit.json.  No here-documents.  Nothing goes to /dev/null.
export LC_ALL=C
W=/tmp3/thsxw_wf/womd_v1; PY=/home/thsxw/cl464/venv310/bin/python
R=/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002/runs/bb2dada56e5546769cbf5c08950e2de9
FC=$W/logs/full_controller
echo "CLOCK $(date '+%F %T %z')"
echo "== 1 run_end_record.json"
stat -c '%n size=%s mtime=%y ino=%i' $R/run_end_record.json 2>&1
sha256sum $R/run_end_record.json 2>&1
head -c 3000 $R/run_end_record.json 2>&1; echo
echo "== 2 PID 632320"
if [ -d /proc/632320 ]; then
  echo "PROC_PRESENT cmdline=[$(tr '\0' ' ' < /proc/632320/cmdline | cut -c1-400)] stat=[$(cut -d' ' -f1-5 /proc/632320/stat)]"
else
  echo PROC_ABSENT
fi
echo "== 3 timing file"
stat -c '%n size=%s mtime=%y ino=%i' $R/timing_rank0.jsonl 2>&1
cd $W/code || exit 2
echo "== 4a deployed reader mtr (controller_142.json arguments)"
M=$($PY -I -B s3_throttle_r4a.py mtr --timing $R/timing_rank0.jsonl --end-record $R/run_end_record.json --pid 632320 --cmd-contains MTR_NUPLAN_S20261006_NAS_A0002.json --expect-ino 83100216 --hours 1 2>&1); echo "rc=$?"
echo "$M" | grep -oE '"(status|active|process_alive|run_end_record_exists|timing_age_s|timing_mtime|rows|ino|reason)": [^,}]*'
echo "$M" | grep -o '"window": {[^}]*}'
echo "== 4b deployed reader cl807 (controller_142.json arguments; row only)"
K=$($PY -I -B s3_throttle_r4a.py cl807 --base /tmp3/thsxw_wf/cl807 --seed-pattern '^production_s2026100[78]_r\d+$' --baseline-dir $W/code/control/cl807_baselines --hours 1 --min-commits 60 --folder-case sensitive 2>&1); echo "rc=$?"
echo "$K" | grep -o '"row": {[^}]*}'
echo "$K" | grep -o '"seed_folders": \[[^]]*\]'
echo "$K" | grep -o '"current": {[^}]*}'
echo "$K" | grep -iE 'error|traceback' | head -n 5
echo "== 4c deployed reader gate"
$PY -I -B s3_throttle_r4a.py gate 2>&1 | cut -c1-600; echo "rc=$?"
echo "== 5 resume state"
echo "raw_roots=$(ls -d $W/cache_raw/training-* | wc -l) done_json=$(ls $W/cache_raw/training-*/DONE.json | wc -l) run_folders=$(ls -d $W/logs/full/* | wc -l)"
for d in $W/logs/full/*; do s=$(basename $d); [ -e $W/cache_raw/training-$s/DONE.json ] || echo "RUN_FOLDER_WITHOUT_DONE $s"; done
for d in $W/cache_raw/training-*; do [ -e $d/DONE.json ] || echo "RAW_ROOT_WITHOUT_DONE $(basename $d)"; done
echo "determinism: $(cat $FC/determinism_00008.json 2>&1 | cut -c1-300)"
echo "controller exit.json: $(tr -d '\n' < $FC/exit.json | cut -c1-600)"
echo "job r1 exit.json: $(cat $W/logs/jobs/step678_r1/exit.json 2>&1)"
test -e $W/logs/jobs/step678_r2 && echo "JOB_R2_EXISTS" || echo "job r2 folder absent"
echo "own processes:"
pgrep -af 's3_controller_wf_r4a|step678_job|s3_write_wf|s3_run_shard|repack_h5|extract-keys' | cut -c1-200
echo "b09 r2a1 receivers:"
pgrep -af 'b09.jsonl.r2a1' | cut -c1-200
echo "== 6 resources"
df -B1 /tmp3
grep -E 'MemTotal|MemAvailable' /proc/meminfo
cat /proc/loadavg
echo "== 7 keep the r1 controller exit.json (cp -n -p)"
cp -n -p $FC/exit.json $FC/exit_step678_r1_paused_at_zero.json
sha256sum $FC/exit.json $FC/exit_step678_r1_paused_at_zero.json
echo "CLOCK_END $(date '+%F %T %z')"
