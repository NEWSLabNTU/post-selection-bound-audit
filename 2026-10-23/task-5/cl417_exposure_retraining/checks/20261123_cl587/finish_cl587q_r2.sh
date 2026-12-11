# CL417 / CL587 question delivery (stopped before the send): the note with its appendices, the rule-12 scan since the CL574 delivery, the manifest.
# New names only.  Re-checks every earlier manifest and the freezes first.  Sends nothing; deletes nothing.
# r2 (question_part3.md): the scan window starts after the CL574 delivery; scan v10 is reused, not made again.
# usage: bash finish_cl587q_r2.sh
set -u
set -C
C=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining
G=$C/checks/20261123_cl587
E=$C/checks/20261123_cl574
R=$G/records
F=$R/finish_cl587q_r2
P4=$C/checks/20261123_cl534/part5/poll4/frozen/records/poll4_run_01
J="C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/8b03a9f6-435a-4847-995f-d13142dfcada.jsonl"
S=QUESTION_CL417_CL587_E5.md
M=SHA256SUMS_CL417_CL587_Q.txt
stop() { echo "STOP: $*"; exit 3; }
[ ! -e "$C/$S" ] && [ ! -e "$C/$M" ] && [ -f "$G/scan_commands_v10.py" ] || stop "a new name already exists"
mkdir "$F" || stop "$F exists"
( cd "$G" && sha256sum finish_cl587q_r2.sh question_body.md question_part2.md question_part3.md ) > "$F/frozen.sha256" || stop "freeze"

echo "== earlier deliveries and freezes"
for m in SHA256SUMS_CL417_SUPP09_S1.txt SHA256SUMS_CL417_SUPP09_S3_1_STOP.txt SHA256SUMS_CL417_CL514_31B.txt SHA256SUMS_CL417_CL521.txt \
         SHA256SUMS_CL417_CORRECTION_NOTE.txt SHA256SUMS_CL417_STEP4_REHEARSAL_STOP.txt SHA256SUMS_CL417_STEP4_REHEARSAL_STOP_ADDENDUM_1.txt \
         SHA256SUMS_CL417_STEP4.txt SHA256SUMS_CL417_CL574.txt; do
  ( cd "$C" && sha256sum -c "$m" ) > "$F/check_$m" 2>&1 || { grep -v ': OK$' "$F/check_$m"; stop "a delivered file changed ($m)"; }
  echo "unchanged $m $(grep -c ': OK$' "$F/check_$m")"
done
( cd "$C" && sha256sum -c SHA256SUMS_CL417_STAGE_A.txt ) > "$F/check_stage_a.txt" 2> /dev/null
[ "$(grep -v ': OK$' "$F/check_stage_a.txt")" = "./launch/make_payload_cl417.py: FAILED" ] || stop "stage A manifest"
( cd "$C" && sha256sum -c SHA256SUMS_CL417_LAUNCH.txt ) > "$F/check_launch.txt" 2> /dev/null
[ "$(grep -v ': OK$' "$F/check_launch.txt" | tr '\n' ';')" = "./launch/make_payload_cl417.py: FAILED;./launch/run_start_241.py: FAILED;" ] || stop "launch manifest"
echo "unchanged stage A and launch manifests, but for the two admitted edits"
{ ( cd "$G" && sha256sum -c --strict records/frozen_01/frozen.sha256 ) && ( cd "$G" && sha256sum -c --strict records/frozen_02/frozen.sha256 ); } > "$F/check_freezes.txt" 2>&1 || { grep -v ': OK$' "$F/check_freezes.txt"; stop "a freeze"; }
echo "unchanged freeze entries $(grep -c ': OK$' "$F/check_freezes.txt")"

echo "== poll4, scan"
m=$(ls "$P4" | grep '^done_' | sort | tail -n 1)
t=$P4/tick_${m#done_}
grep -q '^probe_end$' "$t" || stop "the marked probe is incomplete"
cp "$t" "$F/poll4_latest.txt"
cmp -s "$t" "$F/poll4_latest.txt" || stop "poll copy"
cat "$P4"/event_*.txt > "$F/poll4_events.txt"
diff "$E/scan_commands_v9.py" "$G/scan_commands_v10.py" > "$F/scan_v9_to_v10.diff"
[ "$(grep -c '^>' "$F/scan_v9_to_v10.diff")" = 1 ] || stop "scan v10 differs by other than the manifest line"
python -I -B "$(cygpath -m "$G/scan_commands_v10.py")" "$J" cl417-cl574-presend-query-done.md "$(cygpath -m "$C")" > "$F/scan.txt" || stop "scan failed"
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
  cat "$G/question_body.md" "$G/question_part2.md" "$G/question_part3.md"
  attach '## Appendix A. The premise of the question, raw output of check_e5_premise.py' "$R/premise_01/output.txt"
  attach '## Appendix B. The script as it would be sent (r2), verbatim' "$G/script/mx_replication_241_r2.sh"
  attach '### builder r2 output' "$R/build_02/output.txt"
  attach '### the copied comparison code against compare_runs.py' "$R/copied_02/output.txt"
  attach '## Appendix C. Local test r2, case results' "$R/localtest_02_judge_output.txt"
  attach '### all_equal: the script'"'"'s output' "$R/localtest_02/all_equal.stdout.txt"
  attach '### checkpoint_binding_differs: the judge r2 on it' "$R/localtest_02/checkpoint_binding_differs.judge.txt"
  attach '### local test r1 (8 cases), case results' "$R/localtest_01_judge_output.txt"
  attach '## Appendix D. Independent review, condensed' "$R/review_01/summary.txt"
  attach '## Appendix E. poll4, latest complete probe and events' "$F/poll4_latest.txt"
  attach '### poll4 events' "$F/poll4_events.txt"
  attach '## Appendix F. Rule 12 scan since the CL574 delivery, verbatim' "$F/scan.txt"
  attach '## Appendix G. The first finishing run'"'"'s stop: diagnostic, raw' "$R/finish_cl587q/diag_delivered_name.txt"
} > "$C/$S" || stop "note"
( cd "$C" && { printf '%s\n' "./$S"; find ./checks/20261123_cl587 -type f; } | LC_ALL=C sort -u | xargs -d '\n' sha256sum > "$M" ) || stop "manifest"

echo "== scan summary"
grep -E '^==|^agent_records_found|^tool_calls_scanned|^window' "$F/scan.txt"
echo "== delivered"
( cd "$C" && sha256sum -c --quiet "$M" ) || stop "the new manifest does not check"
echo "manifest_ok entries=$(wc -l < "$C/$M")"
( cd "$C" && sha256sum "$S" "$M" && wc -c "$S" "$M" )
grep -E '^(time|job|entry|terminal|steps|watchers|watch|my_deployed|evo_free)=|^1, ' "$F/poll4_latest.txt"
date -Iseconds
