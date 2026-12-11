#!/usr/bin/env bash
# CL788 seed 20261008 Part B read-back (release 769e84e7, plan c16ef714 step 3), read-only.
# Lists continuation_20261206_02, hashes the deployed files, the three written files, the three stop records and
# SERIAL_AUDIT, and prints access_check.json, S08_ADJUDICATION.json and DELIVERY.json between markers so the PC
# keeps byte copies (checked against the sha256 lines below by the PC parser). Opens no ledger, label or checkpoint.
set -u
R=/tmp3/thsxw_wf/cl788/full02_20261130_r6
C=$R/continuation_20261206_02
S=$R/seed_20261008
echo "READBACK_START $(date '+%F %T %z')"
echo "--- listing $C"
ls -la --time-style=full-iso "$C"
echo "--- sha256"
sha256sum "$C"/continuation.json "$C"/continue_s08_disposition_20261206_02.py "$C"/owner.json "$C"/decision.json \
  "$C"/investigation.json "$C"/reviewer_record.md "$C"/S08_ADJUDICATION.json \
  "$S"/certificate_r7_a01/access_check.json "$S"/DELIVERY.json \
  "$S"/S08_SCOPE.terminal.json "$S"/certificate_r7_a01/terminal.json \
  "$R"/continuation_20261206_01/S08_CERTIFICATE_CONTINUATION.terminal.json \
  "$S"/certificate_r7_a01/SERIAL_AUDIT.json
echo "--- stat written"
stat -c '%n %s %y %A' "$C"/S08_ADJUDICATION.json "$S"/certificate_r7_a01/access_check.json "$S"/DELIVERY.json
for f in "$S"/certificate_r7_a01/access_check.json "$C"/S08_ADJUDICATION.json "$S"/DELIVERY.json; do
  n=$(stat -c %s "$f")
  echo "BEGIN_FILE $f $n"
  if [ "$n" -le 262144 ]; then cat "$f"; else head -c 4096 "$f"; echo; echo "TRUNCATED"; fi
  echo "END_FILE $f"
done
echo "--- controller processes"
ps -u "$(id -un)" -o pid,etime,args | grep -F continue_s08_disposition | grep -v grep || echo "none"
echo "READBACK_END $(date '+%F %T %z')"
