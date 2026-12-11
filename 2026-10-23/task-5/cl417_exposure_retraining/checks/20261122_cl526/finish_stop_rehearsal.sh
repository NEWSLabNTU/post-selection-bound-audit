# Stop report for the failed step-4 rehearsal: new files only.  Reruns no case, edits no checked file, sends nothing.
# usage: bash finish_stop_rehearsal.sh
set -u
set -C
C=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining
D=$C/checks/20261122_cl526
R=$D/records
RH=$R/rehearsal_01
F=$R/finish_stop_rehearsal
P=$C/checks/20261122_cl514/records/poll_03
J="C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/8b03a9f6-435a-4847-995f-d13142dfcada.jsonl"
S=STOP_CL417_STEP4_REHEARSAL_CASE075.md
M=SHA256SUMS_CL417_STEP4_REHEARSAL_STOP.txt
W=/tmp/cl417_rehearsal.XUhzIb
[ ! -e "$C/$S" ] && [ ! -e "$C/$M" ] && [ ! -e "$D/scan_commands_v6.py" ] || { echo "STOP: a new name already exists"; exit 3; }
mkdir "$F" || { echo "STOP: $F exists"; exit 3; }

( cd "$D" && sha256sum -c "$RH/frozen.sha256" ) > "$F/check_frozen.txt" 2>&1 || { echo "STOP: a frozen script changed"; cat "$F/check_frozen.txt"; exit 3; }
( cd "$R/package_build_01/package" && sha256sum -c "$RH/package.sha256" ) > "$F/check_package.txt" 2>&1 || { echo "STOP: the package changed"; cat "$F/check_package.txt"; exit 3; }
for m in SHA256SUMS_CL417_SUPP09_S1.txt SHA256SUMS_CL417_SUPP09_S3_1_STOP.txt SHA256SUMS_CL417_CL514_31B.txt SHA256SUMS_CL417_CL521.txt SHA256SUMS_CL417_CORRECTION_NOTE.txt; do
  ( cd "$C" && sha256sum -c "$m" ) > "$F/check_$m" 2>&1 || { echo "STOP: a delivered file changed ($m)"; grep -v ': OK$' "$F/check_$m"; exit 3; }
done
( cd "$C" && sha256sum -c SHA256SUMS_CL417_STAGE_A.txt ) > "$F/check_stage_a.txt" 2>/dev/null
[ "$(grep -v ': OK$' "$F/check_stage_a.txt")" = "./launch/make_payload_cl417.py: FAILED" ] || { echo "STOP: stage A manifest"; exit 3; }
( cd "$C" && sha256sum -c SHA256SUMS_CL417_LAUNCH.txt ) > "$F/check_launch.txt" 2>/dev/null
[ "$(grep -v ': OK$' "$F/check_launch.txt" | tr '\n' ';')" = "./launch/make_payload_cl417.py: FAILED;./launch/run_start_241.py: FAILED;" ] || { echo "STOP: launch manifest"; exit 3; }

( cd "$D" && sha256sum audit_rehearsal_01.py stop_body_rehearsal_01.md finish_stop_rehearsal.sh wsl_rehearsal.sh ) > "$F/frozen.sha256"
python -I -B "$(cygpath -m "$D/audit_rehearsal_01.py")" "$(cygpath -m "$D")" "$J" > "$F/audit.txt" || { echo "STOP: audit"; exit 3; }
MSYS_NO_PATHCONV=1 wsl.exe -d Ubuntu-22.04 -- sha256sum "$W/sandbox_case.py" "$W/rehearse_package.py" > "$F/wsl_copies.txt" 2>&1
echo "read_rc=$?" >> "$F/wsl_copies.txt"
( cd "$D" && sha256sum -c "$F/frozen.sha256" ) > "$F/check_finish_frozen.txt" || { echo "STOP: a finish script changed"; exit 3; }

sed "s/'SHA256SUMS_CL417_CL521.txt')/'SHA256SUMS_CL417_CL521.txt', 'SHA256SUMS_CL417_CORRECTION_NOTE.txt')/" "$D/scan_commands_v5.py" > "$D/scan_commands_v6.py" || { echo "STOP: scan v6"; exit 3; }
diff "$D/scan_commands_v5.py" "$D/scan_commands_v6.py" > "$F/scan_v5_to_v6.diff"
[ "$(grep -c '^>' "$F/scan_v5_to_v6.diff")" = 1 ] || { echo "STOP: scan v6 differs by other than the manifest line"; exit 3; }
find "$C" -type f -newermt '2026-11-22 23:36:46 +0800' ! -path '*/work/*' -printf '%TY-%Tm-%Td %TH:%TM:%.2TS %P\n' | sort > "$F/files_changed_since_last_delivery.txt"
python -I -B "$(cygpath -m "$D/scan_commands_v6.py")" "$J" note_body.md "$(cygpath -m "$C")" > "$F/scan.txt" || { echo "STOP: scan failed"; exit 3; }
grep -q '^scan_end$' "$F/scan.txt" || { echo "STOP: scan incomplete"; exit 3; }
if grep -E ' (Write|Edit|NotebookEdit) (updated-existing|failed-or-unknown) DELIVERED-NAME ' "$F/scan.txt"; then echo "STOP: the scan shows a delivered file rewritten"; exit 3; fi
last=$(ls "$P" | grep '^tick_' | sort | tail -n 1)
cp "$P/$last" "$F/poll_latest.txt"

attach() {  # title, file
  printf '\n%s\n\n' "$1"
  printf '%s\n' '~~~~text'
  cat "$2"
  printf '\n%s\n' '~~~~'
}
{
  cat "$D/stop_body_rehearsal_01.md"
  attach '## Appendix A. rehearsal_01 raw output, verbatim' "$RH/output.txt"
  attach '## Appendix B. Post-run audit of the saved output (changes no verdict)' "$F/audit.txt"
  attach '### The two script copies that ran in WSL' "$F/wsl_copies.txt"
  attach '## Appendix C. Scripts frozen before the run' "$RH/frozen.sha256"
  attach '### Built package, for reference only' "$RH/package.sha256"
  attach '### Audit and finish scripts' "$F/frozen.sha256"
  attach '## Appendix D. Latest saved poll, verbatim' "$F/poll_latest.txt"
  attach '## Appendix E. Rule 12 scan since the correction note, verbatim' "$F/scan.txt"
  attach '## Appendix F. Files changed in the task directory since the correction note' "$F/files_changed_since_last_delivery.txt"
} > "$C/$S"
( cd "$C" && { printf '%s\n' "./$S"; find ./checks/20261122_cl526 -type f; } | sort -u | xargs -d '\n' sha256sum > "$M" )

echo "== audit";          cat "$F/audit.txt"
echo "== wsl copies";     tr -d '\0' < "$F/wsl_copies.txt"
echo "== scan summary";   grep -E '^==|^agent_records_found|^tool_calls_scanned|^window' "$F/scan.txt"
echo "== scan detail"
for section in delete move in_place_or_append copy_or_open_for_write signal retired_runner; do
  awk -v s="== $section:" 'index($0, s) == 1 {on=1; print; next} /^== |^not covered/ {on=0} on {print substr($0, 1, 170)}' "$F/scan.txt"
done
echo "== poll";           grep -E '^(time|job|entry|terminal|steps|watchers|my_deployed|evo_free)=' "$F/poll_latest.txt"
echo "== delivered"
( cd "$C" && sha256sum -c --quiet "$M" && echo "manifest_ok entries=$(wc -l < "$M")" && sha256sum "$S" "$M" && wc -c "$S" )
date -Iseconds
