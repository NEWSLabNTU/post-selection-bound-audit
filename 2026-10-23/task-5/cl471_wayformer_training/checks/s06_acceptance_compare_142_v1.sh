# CL471 supplement 06, ruling 8.2: after the freeze, compare the rewritten acceptance file with the SHA recorded before the start (read-only).
# exit 0 SAME; 2 NOT_FROZEN_YET; 3 DIFFERENT (report, do nothing); 4 cannot compare (report).
W=/home/thsxw/wf_train
T=/tmp3/thsxw_wf

main() {
  nvidia-smi -L > /dev/null
  A=frozen/acceptance_train-s02-batch-0001-wayformer-full-a2.json
  B=$T/formal_logs/acceptance_0001.before.sha256
  if [ ! -f "$W/frozen/FREEZE_RECORD_f20.json" ]; then echo "NOT_FROZEN_YET"; exit 2; fi
  before=$(cut -d' ' -f1 "$B" 2>/dev/null)
  now=$(sha256sum "$W/$A" 2>/dev/null | cut -d' ' -f1)
  echo "acceptance 0001 before=$before now=$now"
  if ! [[ $before =~ ^[0-9a-f]{64}$ && $now =~ ^[0-9a-f]{64}$ ]]; then echo "CANNOT_COMPARE"; exit 4; fi
  if [ "$before" = "$now" ]; then echo "SAME"; exit 0; fi
  echo "DIFFERENT (report only)"; exit 3
}

main "$@"
