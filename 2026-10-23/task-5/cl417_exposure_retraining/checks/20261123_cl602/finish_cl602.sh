# CL417 / CL602 delivery (dispatch section 4): the plan with its records as appendices, the rule-12 scan since the CL587 replication
# delivery, and the manifest.  New names only.  Sends nothing; deletes nothing.
# usage: bash finish_cl602.sh
set -u
set -C
C=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining
G=$C/checks/20261123_cl602
G587=$C/checks/20261123_cl587
R=$G/records
F=$R/finish_cl602
J="C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/8b03a9f6-435a-4847-995f-d13142dfcada.jsonl"
S=REPORT_CL417_CL602_INIT_CAPTURE_PLAN.md
M=SHA256SUMS_CL417_CL602.txt
stop() { echo "STOP: $*"; exit 3; }
[ ! -e "$C/$S" ] && [ ! -e "$C/$M" ] && [ ! -e "$G/scan_commands_v12.py" ] || stop "a new name already exists"
for f in local_01_output.txt replay_cfg_01/output.txt regen_01/output.txt start_diff_01/output.txt start_line181_01/output.txt \
         start_line181_02/output.txt numbers_01/output.txt compare_builders_01/output.txt compare_scripts_01/build_mx.txt \
         compare_scripts_01/build_my.txt compare_scripts_01/copied_mx.txt compare_scripts_01/copied_my.txt compare_local_01_wsl_output.txt \
         compare_local_01_judge_output.txt initread_build_01/output.txt initread_build_01/standin_verdict_output.txt \
         initread_local_01_wsl_output.txt initread_local_01_judge_output.txt initread_local_01/all_hold.judge.txt; do
  [ -f "$R/$f" ] || stop "no $R/$f"
done
mkdir "$F" || stop "$F exists"
( cd "$G" && sha256sum finish_cl602.sh report_body.md ) > "$F/frozen.sha256" || stop "freeze"

echo "== earlier deliveries and freezes"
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
echo "unchanged stage A and launch manifests, but for the two admitted edits"
{ ( cd "$G" && sha256sum -c --strict records/frozen_local_01/frozen.sha256 ) && ( cd "$G" && sha256sum -c --strict records/frozen_initread_01/frozen.sha256 ) \
  && ( cd "$G" && sha256sum -c --strict records/frozen_compare_01/frozen.sha256 ); } > "$F/check_freezes.txt" 2>&1 || { grep -v ': OK$' "$F/check_freezes.txt"; stop "a freeze"; }
echo "unchanged freeze entries $(grep -c ': OK$' "$F/check_freezes.txt")"
for d in map_01 regen_01 replay_cfg_01 compare_builders_01 start_diff_01 start_line181_01 start_line181_02 numbers_01 initread_build_01; do
  ( cd "$G" && sha256sum -c --strict "records/$d/script.sha256" ) >> "$F/check_script_shas.txt" 2>&1 || { cat "$F/check_script_shas.txt"; stop "a script changed after its run ($d)"; }
done
echo "scripts unchanged since their recorded runs $(grep -c ': OK$' "$F/check_script_shas.txt")"

echo "== scan"
sed "s/'SHA256SUMS_CL417_CL587_Q.txt')/'SHA256SUMS_CL417_CL587_Q.txt', 'SHA256SUMS_CL417_CL587.txt')/" "$G587/scan_commands_v11.py" > "$G/scan_commands_v12.py" || stop "scan v12"
diff "$G587/scan_commands_v11.py" "$G/scan_commands_v12.py" > "$F/scan_v11_to_v12.diff"
[ "$(grep -c '^>' "$F/scan_v11_to_v12.diff")" = 1 ] || stop "scan v12 differs by other than the manifest line"
python -I -B "$(cygpath -m "$G/scan_commands_v12.py")" "$J" cl417-cl587-replication-done.md "$(cygpath -m "$C")" > "$F/scan.txt" || stop "scan failed"
grep -q '^scan_end$' "$F/scan.txt" || stop "scan incomplete"
if grep -E ' (Write|Edit|NotebookEdit) (updated-existing|failed-or-unknown) DELIVERED-NAME ' "$F/scan.txt"; then stop "the scan shows a delivered file rewritten"; fi

( cd "$G" && sha256sum -c --strict "$F/frozen.sha256" ) > "$F/check_finish_frozen.txt" 2>&1 || stop "a finishing input changed"
attach() {  # title, file
  printf '\n%s\n\n' "$1"
  printf '%s\n' '~~~~~~~~text'
  cat "$2"
  printf '\n%s\n' '~~~~~~~~'
}
{
  cat "$G/report_body.md"
  attach '## Appendix A. Hook and stop-writer local test (records/local_01_output.txt), verbatim' "$R/local_01_output.txt"
  attach '## Appendix B. Difference lists.  B1: regeneration check (records/regen_01)' "$R/regen_01/output.txt"
  attach '### B2: replay configs against the real runs (records/replay_cfg_01)' "$R/replay_cfg_01/output.txt"
  attach '### B3: start scripts line by line (records/start_diff_01; UNEXPECTED 2, left as it ran)' "$R/start_diff_01/output.txt"
  attach '### B4: follow-up r1 (records/start_line181_01; read the wrong line, kept as the diagnostic, says nothing)' "$R/start_line181_01/output.txt"
  attach '### B5: follow-up r2 (records/start_line181_02)' "$R/start_line181_02/output.txt"
  attach '## Appendix C. Memory, time and disk figures (records/numbers_01)' "$R/numbers_01/output.txt"
  attach '## Appendix D. Comparison builders: D1 the derived builders and their diff (records/compare_builders_01)' "$R/compare_builders_01/output.txt"
  attach '### D2: build of the M_X comparison script' "$R/compare_scripts_01/build_mx.txt"
  attach '### D3: build of the M_Y comparison script' "$R/compare_scripts_01/build_my.txt"
  attach '### D4: copied-text check, M_X / M_Y' "$R/compare_scripts_01/copied_mx.txt"
  attach '###' "$R/compare_scripts_01/copied_my.txt"
  attach '### D5: comparison local test, WSL side' "$R/compare_local_01_wsl_output.txt"
  attach '### D6: comparison local test, judged' "$R/compare_local_01_judge_output.txt"
  attach '## Appendix E. Digest reader and judge: E1 build of the reader and of the stand-in verdict' "$R/initread_build_01/output.txt"
  attach '###' "$R/initread_build_01/standin_verdict_output.txt"
  attach '### E2: local test, WSL side' "$R/initread_local_01_wsl_output.txt"
  attach '### E3: local test, judged' "$R/initread_local_01_judge_output.txt"
  attach '### E4: the judge output of case all_hold, as an example of observed beside expected' "$R/initread_local_01/all_hold.judge.txt"
  attach '## Appendix F. Rule 12 scan since the CL587 replication delivery, verbatim' "$F/scan.txt"
} > "$C/$S" || stop "report"
( cd "$C" && { printf '%s\n' "./$S"; find ./checks/20261123_cl602 -type f; } | LC_ALL=C sort -u | xargs -d '\n' sha256sum > "$M" ) || stop "manifest"

echo "== scan summary"
grep -E '^==|^agent_records_found|^tool_calls_scanned|^window' "$F/scan.txt"
echo "== delivered"
( cd "$C" && sha256sum -c --quiet "$M" ) || stop "the new manifest does not check"
echo "manifest_ok entries=$(wc -l < "$C/$M")"
( cd "$C" && sha256sum "$S" "$M" && wc -c "$S" "$M" )
date -Iseconds
