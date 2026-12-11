# CL521 answers and stop report as a new file: body, raw outputs, rule-12 scan; then its manifest.  Nothing existing is overwritten.
# usage: bash finish_cl521.sh
set -u
set -C
C=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining
D=$C/checks/20261122_cl521
R=$D/records
F=$R/finish
P=$C/checks/20261122_cl514/records/poll_03
J="C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/8b03a9f6-435a-4847-995f-d13142dfcada.jsonl"
S=STOP_CL417_2026-11-22_cl521_answers_intersection_not_empty.md
M=SHA256SUMS_CL417_CL521.txt
OLD=$C/checks/20261122_cl514/scan_commands_v3.py
[ ! -e "$C/$S" ] && [ ! -e "$C/$M" ] || { echo "STOP: a delivery name already exists"; exit 3; }
mkdir "$F" || { echo "STOP: $F exists"; exit 3; }
sed "s/'SHA256SUMS_CL417_SUPP09_S3_1_STOP.txt')/'SHA256SUMS_CL417_SUPP09_S3_1_STOP.txt', 'SHA256SUMS_CL417_CL514_31B.txt')/" "$OLD" > "$D/scan_commands_v4.py" || { echo "STOP: scan v4"; exit 3; }
diff "$OLD" "$D/scan_commands_v4.py" > "$F/scan_v3_to_v4.diff"
[ "$(grep -c '^>' "$F/scan_v3_to_v4.diff")" = 1 ] || { echo "STOP: scan v4 differs by other than the manifest line"; exit 3; }
( cd "$D" && sha256sum scan_commands_v4.py ) > "$F/scan_frozen.sha256"
for rec in queries_01 intersection_01 access_audit_01 access_audit_02 cited_lines_01; do
  ( cd "$D" && sha256sum -c "$R/$rec/frozen.sha256" ) > "$F/frozen_$rec.txt" 2>&1 || { echo "STOP: a frozen script changed ($rec)"; exit 3; }
done
for m in SHA256SUMS_CL417_SUPP09_S1.txt SHA256SUMS_CL417_SUPP09_S3_1_STOP.txt SHA256SUMS_CL417_CL514_31B.txt; do
  ( cd "$C" && sha256sum -c "$m" ) > "$F/check_$m" 2>&1 || { echo "STOP: a delivered file changed ($m)"; grep -v ': OK$' "$F/check_$m"; exit 3; }
done
find "$C" -type f -newermt '2026-11-22 22:24:42 +0800' ! -path '*/work/*' -printf '%TY-%Tm-%Td %TH:%TM:%.2TS %P\n' | sort -k3 > "$F/files_changed_since_last_delivery.txt"
python -I -B "$(cygpath -m "$D/scan_commands_v4.py")" "$J" report_31b_body.md "$(cygpath -m "$C")" > "$F/scan.txt" || { echo "STOP: scan failed"; exit 3; }
grep -q '^scan_end$' "$F/scan.txt" || { echo "STOP: scan incomplete"; exit 3; }
if grep -E ' (Write|Edit|NotebookEdit) (updated-existing|failed-or-unknown) DELIVERED-NAME ' "$F/scan.txt"; then echo "STOP: the scan shows a delivered file rewritten"; exit 3; fi
last=$(ls "$P" | grep '^tick_' | sort | tail -n 1)
attach() {  # title, file
  printf '\n%s\n\n' "$1"
  printf '%s\n' '~~~~text'
  cat "$2"
  printf '\n%s\n' '~~~~'
}
{
  cat "$D/report_cl521_body.md"
  attach '## Appendix A. The intersection check, verbatim' "$R/intersection_01/output.txt"
  printf '\n%s\n\n' '## Appendix B. Query sweeps, verbatim (messages are in `records\queries_01\output_241.txt`)'
  printf '%s\n' '~~~~text'
  for h in 241 243; do grep -E '^SWEEP\||^QUERY|^\[ssh_log\]|^[0-9], ' "$R/queries_01/output_$h.txt"; echo "SWEEP_MSG lines: $(grep -c '^SWEEP_MSG' "$R/queries_01/output_$h.txt")"; done
  grep '^totals' "$R/queries_01/old_runs.txt"
  printf '%s\n' '~~~~'
  attach '## Appendix C. Latest poll3 probe at delivery, verbatim' "$P/$last"
  attach '## Appendix D. Rule 12 scan, verbatim' "$F/scan.txt"
} > "$C/$S"
(
  cd "$C" && {
    printf '%s\n' "./$S" "./checks/20261122_cl514/records/poll_03/$last"
    find ./checks/20261122_cl521 -type f
  } | sort -u | xargs -d '\n' sha256sum > "$M"
)
echo "== scan summary"
grep -E '^==|^agent_records_found|^tool_calls_scanned' "$F/scan.txt"
awk '/^== /{p=($0 ~ /^== (TaskStop|agent)/)} p' "$F/scan.txt"
echo "== latest probe $last"
cat "$P/$last"
echo "== events"
cat "$P"/event_*.txt
echo "== delivered"
( cd "$C" && sha256sum -c --quiet "$M" && echo "manifest_ok entries=$(wc -l < "$M")" && sha256sum "$S" "$M" && wc -c "$S" )
date -Iseconds
