# CL528 package: compare acceptance 0001 for the v3.2 layout (read-only; supersedes s06_acceptance_compare_142_v2.sh once v3.2 runs).
# v3.2 writes its own 0001 in the new root; the file under /home must stay as it was before the start, and the new one must equal it
# (its content holds no path of itself).  The comparison comes first: a freeze that failed after writing leaves no freeze record.
# exit 0 SAME (frozen, equal); 2 NOT_FROZEN_YET; 3 DIFFERENT (report, do nothing); 4 CANNOT_COMPARE (report).
# Read the result from the printed word and the logged remote rc; ssh142.py itself exits 0.
W=/home/thsxw/wf_train
T=/tmp3/thsxw_wf
R=$T/formal_v3_2

main() {
  nvidia-smi -L > /dev/null
  local A B record before old now
  A=frozen/acceptance_train-s02-batch-0001-wayformer-full-a2.json
  B=$T/formal_logs/acceptance_0001.before.sha256
  record=absent
  [ -f "$R/frozen/FREEZE_RECORD_f20.json" ] && record=present
  before=$(cut -d' ' -f1 "$B" 2> /dev/null)
  old=$(sha256sum "$W/$A" 2> /dev/null | cut -d' ' -f1)
  now=absent
  if [ -e "$R/$A" ] || [ -L "$R/$A" ]; then now=$(sha256sum "$R/$A" 2> /dev/null | cut -d' ' -f1); fi
  echo "acceptance_0001 before=$before home=$old new=$now freeze_record=$record"
  if ! [[ $before =~ ^[0-9a-f]{64}$ && $old =~ ^[0-9a-f]{64}$ ]] || [ ! -d "$R" ]; then echo "CANNOT_COMPARE"; exit 4; fi
  if [ "$before" != "$old" ]; then echo "DIFFERENT the file under /home changed (report only)"; exit 3; fi
  if [ "$now" = absent ]; then
    if [ "$record" = present ]; then echo "CANNOT_COMPARE a freeze record without the new file"; exit 4; fi
    echo "NOT_FROZEN_YET"; exit 2
  fi
  if ! [[ $now =~ ^[0-9a-f]{64}$ ]]; then echo "CANNOT_COMPARE the new file is unreadable"; exit 4; fi
  if [ "$before" != "$now" ]; then echo "DIFFERENT freeze_record=$record (report only)"; exit 3; fi
  if [ "$record" = present ]; then echo "SAME"; exit 0; fi
  echo "NOT_FROZEN_YET"; exit 2
}

main "$@"
