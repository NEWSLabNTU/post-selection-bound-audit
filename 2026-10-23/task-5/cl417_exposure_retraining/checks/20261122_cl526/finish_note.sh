# Correction note as a new file: body, raw appendices, rule-12 scan since the 22:16 status; then its manifest.  Nothing overwritten.
# usage: bash finish_note.sh
set -u
set -C
C=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining
D=$C/checks/20261122_cl526
R=$D/records
F=$R/finish_note
P=$C/checks/20261122_cl514/records/poll_03
J="C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/8b03a9f6-435a-4847-995f-d13142dfcada.jsonl"
S=CORRECTION_NOTE_CL417_SUPP09_S3.md
M=SHA256SUMS_CL417_CORRECTION_NOTE.txt
OLD=$C/checks/20261122_cl521/scan_commands_v4.py
[ ! -e "$C/$S" ] && [ ! -e "$C/$M" ] || { echo "STOP: a delivery name already exists"; exit 3; }
mkdir "$F" || { echo "STOP: $F exists"; exit 3; }
sed "s/'SHA256SUMS_CL417_CL514_31B.txt')/'SHA256SUMS_CL417_CL514_31B.txt', 'SHA256SUMS_CL417_CL521.txt')/" "$OLD" > "$D/scan_commands_v5.py" || { echo "STOP: scan v5"; exit 3; }
diff "$OLD" "$D/scan_commands_v5.py" > "$F/scan_v4_to_v5.diff"
[ "$(grep -c '^>' "$F/scan_v4_to_v5.diff")" = 1 ] || { echo "STOP: scan v5 differs by other than the manifest line"; exit 3; }
( cd "$D" && sha256sum scan_commands_v5.py ) > "$F/scan_frozen.sha256"
for rec in rebuild_01 history_01 note_facts_01 note_facts_02 runner_table_01 alert_watchers_01; do
  ( cd "$D" && sha256sum -c "$R/$rec/frozen.sha256" ) > "$F/frozen_$rec.txt" 2>&1 || { echo "STOP: a frozen script changed ($rec)"; exit 3; }
done
for m in SHA256SUMS_CL417_SUPP09_S1.txt SHA256SUMS_CL417_SUPP09_S3_1_STOP.txt SHA256SUMS_CL417_CL514_31B.txt SHA256SUMS_CL417_CL521.txt; do
  ( cd "$C" && sha256sum -c "$m" ) > "$F/check_$m" 2>&1 || { echo "STOP: a delivered file changed ($m)"; grep -v ': OK$' "$F/check_$m"; exit 3; }
done
# the two oldest manifests: expected, written before the run, exactly the failures admitted as item 5 and no other
( cd "$C" && sha256sum -c SHA256SUMS_CL417_STAGE_A.txt ) > "$F/check_stage_a.txt" 2>/dev/null
[ "$(grep -v ': OK$' "$F/check_stage_a.txt")" = "./launch/make_payload_cl417.py: FAILED" ] || { echo "STOP: stage A manifest"; grep -v ': OK$' "$F/check_stage_a.txt"; exit 3; }
( cd "$C" && sha256sum -c SHA256SUMS_CL417_LAUNCH.txt ) > "$F/check_launch.txt" 2>/dev/null
[ "$(grep -v ': OK$' "$F/check_launch.txt" | tr '\n' ';')" = "./launch/make_payload_cl417.py: FAILED;./launch/run_start_241.py: FAILED;" ] || { echo "STOP: launch manifest"; grep -v ': OK$' "$F/check_launch.txt"; exit 3; }
find "$C" -type f -newermt '2026-11-22 23:11:39 +0800' ! -path '*/work/*' -printf '%TY-%Tm-%Td %TH:%TM:%.2TS %P\n' | sort -k3 > "$F/files_changed_since_last_delivery.txt"
python -I -B "$(cygpath -m "$D/scan_commands_v5.py")" "$J" STATUS_CL417_2026-11-21_2216_restart_on_evo.md "$(cygpath -m "$C")" > "$F/scan.txt" || { echo "STOP: scan failed"; exit 3; }
grep -q '^scan_end$' "$F/scan.txt" || { echo "STOP: scan incomplete"; exit 3; }
if grep -E ' (Write|Edit|NotebookEdit) (updated-existing|failed-or-unknown) DELIVERED-NAME ' "$F/scan.txt"; then echo "STOP: the scan shows a delivered file rewritten"; exit 3; fi
last=$(ls "$P" | grep '^tick_' | sort | tail -n 1)
cat "$P"/event_*.txt > "$F/poll_events.txt"
cp "$P/$last" "$F/poll_latest.txt"
attach() {  # title, file
  printf '\n%s\n\n' "$1"
  printf '%s\n' '~~~~text'
  cat "$2"
  printf '\n%s\n' '~~~~'
}
grep -E '^RESULT|^RECORD' "$R/rebuild_01/verdict_AB.txt" > "$F/rebuild_verdict.txt"
grep -E '^PASS|^FAIL' "$R/rebuild_01/verdict_AB.txt" >> "$F/rebuild_verdict.txt"
{
  cat "$D/note_body.md"
  attach '## Appendix A. Rebuild verdict' "$F/rebuild_verdict.txt"
  attach '## Appendix B. The .pyc ctimes and seed 2 start, verbatim' "$C/checks/20261122_cl514/records/gate_31b_01/pyc_gate.txt"
  attach '## Appendix C. Rule 12 scan since the 22:16 status, verbatim' "$F/scan.txt"
  attach '## Appendix D. poll3 events and latest probe at delivery, verbatim' "$F/poll_events.txt"
  printf '%s\n' '~~~~text'
  cat "$F/poll_latest.txt"
  printf '\n%s\n' '~~~~'
} > "$C/$S"
( cd "$C" && { printf '%s\n' "./$S"; find ./checks/20261122_cl526 -type f; } | sort -u | xargs -d '\n' sha256sum > "$M" )
echo "== scan summary"
grep -E '^==|^agent_records_found|^tool_calls_scanned' "$F/scan.txt"
echo "== poll"
cat "$F/poll_events.txt"
grep -E '^(time|steps|watchers|evo_free)=' "$F/poll_latest.txt"
echo "== delivered"
( cd "$C" && sha256sum -c --quiet "$M" && echo "manifest_ok entries=$(wc -l < "$M")" && sha256sum "$S" "$M" && wc -c "$S" )
date -Iseconds
