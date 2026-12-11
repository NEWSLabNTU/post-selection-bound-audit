# CL514 3.1b report as a new file: body, raw outputs, rule-12 scan; then its manifest.  Nothing existing is overwritten.
# usage: bash finish_31b.sh
set -u
set -C
C=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining
D=$C/checks/20261122_cl514
R=$D/records
F=$R/finish_31b
J="C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/8b03a9f6-435a-4847-995f-d13142dfcada.jsonl"
S=STOP_CL417_2026-11-22_cl514_31b_not_compared.md
M=SHA256SUMS_CL417_CL514_31B.txt
OLD=$C/checks/20261122_supp09_s3/scan_commands_v2.py
[ ! -e "$C/$S" ] && [ ! -e "$C/$M" ] || { echo "STOP: a delivery name already exists"; exit 3; }
mkdir "$F" || { echo "STOP: $F exists"; exit 3; }
# scan version 3: version 2 with the manifest of the last delivery added, as a new file
sed "s/'SHA256SUMS_CL417_SUPP09_S1.txt')/'SHA256SUMS_CL417_SUPP09_S1.txt', 'SHA256SUMS_CL417_SUPP09_S3_1_STOP.txt')/" "$OLD" > "$D/scan_commands_v3.py" || { echo "STOP: scan v3"; exit 3; }
diff "$OLD" "$D/scan_commands_v3.py" > "$F/scan_v2_to_v3.diff"
[ "$(grep -c '^>' "$F/scan_v2_to_v3.diff")" = 1 ] || { echo "STOP: scan v3 differs by other than the manifest line"; exit 3; }
( cd "$D" && sha256sum scan_commands_v3.py ) > "$F/scan_frozen.sha256"
{
  for rec in "$R/poll3_rehearsal_01/frozen.sha256" "$R/gate_31b_01/frozen.sha256" "$R/list_sends_frozen.sha256" "$R/listing_31b/frozen.sha256"; do
    ( cd "$D" && sha256sum -c "$rec" ) || { echo "STOP frozen $rec"; exit 3; }
  done
} > "$F/frozen_check.txt" 2>&1 || { echo "STOP: a frozen script changed"; cat "$F/frozen_check.txt"; exit 3; }
for m in SHA256SUMS_CL417_SUPP09_S1.txt SHA256SUMS_CL417_SUPP09_S3_1_STOP.txt; do
  ( cd "$C" && sha256sum -c "$m" ) > "$F/check_$m" 2>&1 || { echo "STOP: a delivered file changed ($m)"; grep -v ': OK$' "$F/check_$m"; exit 3; }
done
find "$C" -type f -newermt '2026-11-22 21:31:16 +0800' ! -path '*/work/*' -printf '%TY-%Tm-%Td %TH:%TM:%.2TS %P\n' | sort -k3 > "$F/files_changed_since_last_delivery.txt"
python -I -B "$(cygpath -m "$D/scan_commands_v3.py")" "$J" stop_body_v2.md "$(cygpath -m "$C")" > "$F/scan.txt" || { echo "STOP: scan failed"; exit 3; }
grep -q '^scan_end$' "$F/scan.txt" || { echo "STOP: scan incomplete"; exit 3; }
if grep -E ' (Write|Edit|NotebookEdit) (updated-existing|failed-or-unknown) DELIVERED-NAME ' "$F/scan.txt"; then echo "STOP: the scan shows a delivered file rewritten"; exit 3; fi
last=$(ls "$R/poll_03" | grep '^tick_' | sort | tail -n 1)
last_done=${last/tick_/done_}
attach() {  # title, file
  printf '\n%s\n\n' "$1"
  printf '%s\n' '~~~~text'
  cat "$2"
  printf '\n%s\n' '~~~~'
}
{
  cat "$D/report_31b_body.md"
  attach '## Appendix A. Check 3.1b, verbatim' "$R/gate_31b_01/wrapper_output.txt"
  attach '## Appendix B. The .pyc time gate, verbatim' "$R/gate_31b_01/pyc_gate.txt"
  attach '## Appendix C. Latest poll3 probe at delivery, verbatim' "$R/poll_03/$last"
  attach '## Appendix D. Rule 12 scan, verbatim' "$F/scan.txt"
} > "$C/$S"
(
  cd "$C" && {
    printf '%s\n' "./$S"
    find ./checks/20261122_cl514 -type f ! -path '*/work/*' ! -path '*/records/poll_03/*'
    for f in START.txt event_00001.txt tick_00001.txt done_00001.txt; do echo "./checks/20261122_cl514/records/poll_03/$f"; done
    [ "$last" = tick_00001.txt ] || echo "./checks/20261122_cl514/records/poll_03/$last"
    if [ "$last_done" != done_00001.txt ] && [ -f "$R/poll_03/$last_done" ]; then echo "./checks/20261122_cl514/records/poll_03/$last_done"; fi
  } | sort -u | xargs -d '\n' sha256sum > "$M"
)
echo "== scan summary"
grep -E '^==|^agent_records_found|^tool_calls_scanned' "$F/scan.txt"
echo "== latest probe $last"
cat "$R/poll_03/$last"
echo "== delivered"
( cd "$C" && sha256sum -c --quiet "$M" && echo "manifest_ok entries=$(wc -l < "$M")" && sha256sum "$S" "$M" && wc -c "$S" )
date -Iseconds
