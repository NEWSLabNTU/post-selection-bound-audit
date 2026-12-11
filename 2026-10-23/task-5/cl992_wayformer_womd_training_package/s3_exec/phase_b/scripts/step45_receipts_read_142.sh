set -u
# CL992-S3 phase B: read-only copy-out of the step-4 and step-5 receipts of job step45_r1 into this wrapper's stdout,
# for the delivery.  Each file is framed by '=== <path> sha256=<hex> BEGIN' and '=== <path> END'.  The large cache
# files (0.h5) are not hashed here: P7 compared them and pilot_result.json carries the writer's own digests.
# Writes nothing.  No here-documents.
export LC_ALL=C
W=/tmp3/thsxw_wf/womd_v1
J=$W/logs/jobs/step45_r1
echo "CLOCK $(date '+%F %T %z') epoch $(date +%s.%N)"
show() {
  [ -f "$1" ] || { echo "=== $1 ABSENT"; return; }
  echo "=== $1 sha256=$(sha256sum "$1" | cut -c1-64) bytes=$(stat -c %s "$1") mtime=$(stat -c %y "$1") BEGIN"
  cat "$1"; echo; echo "=== $1 END"
}
for f in launch.json start.json exit.json stdout.txt gate_log.txt resource_log.txt job.sh cl211_womd_resolved_00008.json; do show "$J/$f"; done
for f in "$W"/receipts/step4/* "$W"/receipts/step5/*; do show "$f"; done
for run in pre p7a p7b; do
  L=$W/logs/$run/00008
  for f in pipeline_exit.json child_config.json child_write.json config_audit.json pilot_result.json w_config.json wf_config.json; do show "$L/$f"; done
  echo "=== $L listing"; ls -la --time-style=+%FT%T%z "$L"
done
for root in "$W"/pre/cache_raw/training-00008 "$W"/p7/a/cache_raw/training-00008 "$W"/p7/b/cache_raw/training-00008; do
  echo "=== ROOT $root"; ls -la --time-style=+%FT%T%z "$root"; sha256sum "$root/file_list.pkl"
done
echo "CLOCK_END $(date '+%F %T %z')"
