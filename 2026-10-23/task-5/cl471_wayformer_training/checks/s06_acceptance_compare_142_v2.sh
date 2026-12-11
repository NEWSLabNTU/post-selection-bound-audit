# CL471 supplement 06, ruling 8.2: compare acceptance 0001 with what was recorded before the start (read-only; supersedes v1, never run).
# The comparison always comes first: a freeze that failed after the rewrite leaves no freeze record.
# exit 0 SAME (frozen, equal); 2 NOT_FROZEN_YET (equal so far); 3 DIFFERENT (frozen or not; report, do nothing); 4 CANNOT_COMPARE (report).
# Read the result from the printed word and the logged remote rc; ssh142.py itself exits 0.
W=/home/thsxw/wf_train
T=/tmp3/thsxw_wf

main() {
  nvidia-smi -L > /dev/null
  A=frozen/acceptance_train-s02-batch-0001-wayformer-full-a2.json
  B=$T/formal_logs/acceptance_0001.before.sha256
  record=absent; [ -f "$W/frozen/FREEZE_RECORD_f20.json" ] && record=present
  before=$(cut -d' ' -f1 "$B" 2>/dev/null)
  now=$(sha256sum "$W/$A" 2>/dev/null | cut -d' ' -f1)
  echo "acceptance_0001 before=$before now=$now freeze_record=$record"
  if ! [[ $before =~ ^[0-9a-f]{64}$ && $now =~ ^[0-9a-f]{64}$ ]]; then echo "CANNOT_COMPARE"; exit 4; fi
  if [ "$before" != "$now" ]; then echo "DIFFERENT freeze_record=$record (report only)"; exit 3; fi
  if [ "$record" = present ]; then echo "SAME"; exit 0; fi
  echo "NOT_FROZEN_YET"; exit 2
}

main "$@"
