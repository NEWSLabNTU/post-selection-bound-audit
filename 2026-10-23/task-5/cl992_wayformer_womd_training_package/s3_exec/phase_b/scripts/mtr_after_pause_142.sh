set -u
# CL992-S3 phase B step 6, after the controller's PAUSED_AT_ZERO exit (2026-12-08 01:42:23): read-only MTR readings by
# the deployed reader s3_throttle_r3.py mtr (the reader behind the controller's MTR rows) over the last 0.15 h (all
# after our last writer ended) and the last 1 h; the CL807 gate reading; own processes; P8 key file line count.
# Writes nothing.  No here-documents.
export LC_ALL=C
W=/tmp3/thsxw_wf/womd_v1; PY=/home/thsxw/cl464/venv310/bin/python
R=/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002/runs/bb2dada56e5546769cbf5c08950e2de9
echo "CLOCK $(date '+%F %T %z') epoch $(date +%s.%N)"
for h in 0.15 0.5 1; do
  echo "== mtr hours=$h"
  nice -n 19 $PY -I -B $W/code/s3_throttle_r3.py mtr --timing $R/timing_rank0.jsonl --end-record $R/run_end_record.json --pid 632320 --cmd-contains MTR_NUPLAN_S20261006_NAS_A0002.json --expect-ino 83100216 --hours $h | cut -c1-1200
done
echo "== MTR timing tail"; tail -n 5 $R/timing_rank0.jsonl | cut -c1-200
echo "== CL807 gate"; nice -n 19 $PY -I -B $W/code/s3_throttle_r3.py gate
echo "== own processes"; ps -u "$(id -u)" -o pid=,etimes=,stat=,args= | grep -E 's3_write_wf|s3_controller|step678' | grep -v grep | cut -c1-160; echo "(end of own processes)"
echo "== P8 inputs"; wc -l $W/p8/ab_keys_all.jsonl $W/p8/ref/full_sample_identity_manifest.jsonl
echo "== load"; cat /proc/loadavg; grep MemAvailable /proc/meminfo
echo "CLOCK_END $(date '+%F %T %z')"
