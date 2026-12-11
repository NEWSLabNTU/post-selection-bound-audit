set -u
# CL992-S3 phase B step 6: read-only print of the controller's throttle rows (action, N, MTR comparison, CL807 object
# summary, resources) and its start checks.  Writes nothing.  No here-documents.
export LC_ALL=C
D=/tmp3/thsxw_wf/womd_v1/logs/full_controller
echo "CLOCK $(date '+%F %T %z')"
echo "== throttle.jsonl ($(wc -l < $D/throttle.jsonl) rows)"
cut -c1-2500 $D/throttle.jsonl
echo "== start_checks.jsonl"
[ -e $D/start_checks.jsonl ] && cut -c1-600 $D/start_checks.jsonl
echo "== reading_errors.jsonl"
[ -e $D/reading_errors.jsonl ] && cut -c1-600 $D/reading_errors.jsonl
echo "== MTR timing tail"
tail -n 3 /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002/runs/bb2dada56e5546769cbf5c08950e2de9/timing_rank0.jsonl | cut -c1-300
echo "CLOCK_END $(date '+%F %T %z')"
