#!/usr/bin/env bash
# CL417 / CL612 delivery: checks that every earlier delivery and every CL612 freeze and run record is unchanged, runs the rule-12 scan
# (scan_commands_v12.py, made from v11 with SHA256SUMS_CL417_CL587.txt added to its manifests; window from the Write of the memory note
# cl417-cl587-replication-done.md), builds the report (build_report_cl612.py) and writes the manifest.  New names only.  Sends nothing;
# deletes nothing; starts nothing.
# usage: bash finish_cl612.sh
set -u
set -C
C=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining
G=$C/checks/20261123_cl612
R=$G/records
F=$R/finish_cl612
J="C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/8b03a9f6-435a-4847-995f-d13142dfcada.jsonl"
S=REPORT_CL417_CL612_MEASURED_INIT_REFIT.md
M=SHA256SUMS_CL417_CL612.txt
stop() { echo "STOP: $*"; exit 3; }
[ ! -e "$C/$S" ] && [ ! -e "$C/$M" ] || stop "a new name already exists"
mkdir "$F" || stop "$F exists"
( cd "$G" && sha256sum finish_cl612.sh report_body_cl612.md build_report_cl612.py scan_commands_v12.py ) > "$F/frozen.sha256" || stop "freeze"

echo "== earlier deliveries"
for m in SHA256SUMS_CL417_SUPP09_S1.txt SHA256SUMS_CL417_SUPP09_S3_1_STOP.txt SHA256SUMS_CL417_CL514_31B.txt SHA256SUMS_CL417_CL521.txt \
         SHA256SUMS_CL417_CORRECTION_NOTE.txt SHA256SUMS_CL417_STEP4_REHEARSAL_STOP.txt SHA256SUMS_CL417_STEP4_REHEARSAL_STOP_ADDENDUM_1.txt \
         SHA256SUMS_CL417_STEP4.txt SHA256SUMS_CL417_CL574.txt SHA256SUMS_CL417_CL587_Q.txt SHA256SUMS_CL417_CL587.txt; do
  ( cd "$C" && sha256sum -c "$m" ) > "$F/check_$m" 2>&1 || { grep -v ': OK$' "$F/check_$m"; stop "a delivered file changed ($m)"; }
  echo "unchanged $m $(grep -c ': OK$' "$F/check_$m")"
done
( cd "$C" && sha256sum -c SHA256SUMS_CL417_STAGE_A.txt ) > "$F/check_stage_a.txt" 2> /dev/null
[ "$(grep -v ': OK$' "$F/check_stage_a.txt")" = "./launch/make_payload_cl417.py: FAILED" ] || stop "stage A manifest"
( cd "$C" && sha256sum -c SHA256SUMS_CL417_LAUNCH.txt ) > "$F/check_launch.txt" 2> /dev/null
[ "$(grep -v ': OK$' "$F/check_launch.txt" | tr '\n' ';')" = "./launch/make_payload_cl417.py: FAILED;./launch/run_start_241.py: FAILED;" ] || stop "launch manifest"
echo "unchanged stage A and launch manifests, but for the two admitted edits (as CL587 found)"

echo "== CL612 freezes and run records"
( cd "$G" && find records -name '*.sha256' ! -name copies.sha256 ! -path 'records/finish_cl612/*' | LC_ALL=C sort ) > "$F/record_digest_files.txt"
n=0
while read -r f; do
  ( cd "$G" && sha256sum -c --strict "$f" ) >> "$F/check_records.txt" 2>&1 || { grep -v ': OK$' "$F/check_records.txt"; stop "$f does not check"; }
  n=$((n + 1))
done < "$F/record_digest_files.txt"
echo "unchanged: $n digest files, $(grep -c ': OK$' "$F/check_records.txt") entries"

echo "== scan"
diff "$C/checks/20261123_cl587/scan_commands_v11.py" "$G/scan_commands_v12.py" > "$F/scan_v11_to_v12.diff"
[ "$(grep -c '^>' "$F/scan_v11_to_v12.diff")" = 1 ] && [ "$(grep -c '^<' "$F/scan_v11_to_v12.diff")" = 1 ] || stop "scan v12 differs from v11 by more than the manifest line"
python -I -B "$(cygpath -m "$G/scan_commands_v12.py")" "$J" cl417-cl587-replication-done.md "$(cygpath -m "$C")" > "$F/scan.txt" || stop "scan failed"
grep -q '^scan_end$' "$F/scan.txt" || stop "scan incomplete"
if grep -E ' (Write|Edit|NotebookEdit) (updated-existing|failed-or-unknown) DELIVERED-NAME ' "$F/scan.txt"; then stop "the scan shows a delivered file rewritten"; fi
( cd "$G" && sha256sum -c --strict "$F/frozen.sha256" ) > "$F/check_finish_frozen.txt" 2>&1 || stop "a finishing input changed"

echo "== report"
python -I -B "$(cygpath -m "$G/build_report_cl612.py")" "$(cygpath -m "$G/report_body_cl612.md")" "$(cygpath -m "$F/scan.txt")" "$(cygpath -m "$C/$S")" > "$F/build_report_output.txt" 2>&1 || { cat "$F/build_report_output.txt"; stop "report"; }
cat "$F/build_report_output.txt"
( cd "$C" && { printf '%s\n' "./$S"; find ./checks/20261123_cl612 ./checks/20261123_cl602 ./entry_rev11_cl612 ./entry_rev11_cl612_r2 ./entry_rev11_cl612_r3 -type f; } \
  | LC_ALL=C sort -u | xargs -d '\n' sha256sum > "$M" ) || stop "manifest"

echo "== scan summary"
grep -E '^==|^agent_records_found|^tool_calls_scanned|^window' "$F/scan.txt"
echo "== delivered"
( cd "$C" && sha256sum -c --quiet "$M" ) || stop "the new manifest does not check"
echo "manifest_ok entries=$(wc -l < "$C/$M")"
( cd "$C" && sha256sum "$S" "$M" && wc -c "$S" "$M" )
date -Iseconds
