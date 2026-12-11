set -u
# CL992-S3 phase B step 6 pause: read-only MTR window medians by the deployed reader s3_throttle_r3.py mtr, the window
# object only (mtr_after_pause_142.sh cut its lines before median_interval_s).  Windows: 0.1 h, 0.25 h, 1 h ending now,
# and 0.5 h windows ending 0.5 h, 1 h, 1.5 h and 2 h ago (--end-offset-s).  Also the epoch boundaries in the timing log
# tail.  Writes nothing.  No here-documents.
export LC_ALL=C
W=/tmp3/thsxw_wf/womd_v1; PY=/home/thsxw/cl464/venv310/bin/python
R=/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002/runs/bb2dada56e5546769cbf5c08950e2de9
A="--timing $R/timing_rank0.jsonl --end-record $R/run_end_record.json --pid 632320 --cmd-contains MTR_NUPLAN_S20261006_NAS_A0002.json --expect-ino 83100216"
echo "CLOCK $(date '+%F %T %z')"
for spec in "0.1 0" "0.25 0" "1 0" "0.5 1800" "0.5 3600" "0.5 5400" "0.5 7200" "0.5 9000"; do
  set -- $spec
  echo "hours=$1 end_offset_s=$2 $(nice -n 19 $PY -I -B $W/code/s3_throttle_r3.py mtr $A --hours $1 --end-offset-s $2 | grep -o '"window": {[^}]*}')"
done
echo "== epoch changes in the last 6000 timing rows"
tail -n 6000 $R/timing_rank0.jsonl | grep -o '"end_s":[0-9.]*,"epoch":[0-9]*' | awk -F'[:,]' '{ if ($4 != e) { print "epoch " $4 " first end_s " $2; e = $4 } }'
echo "CLOCK_END $(date '+%F %T %z')"
