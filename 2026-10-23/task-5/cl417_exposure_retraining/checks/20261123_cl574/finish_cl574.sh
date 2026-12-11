# CL417 / CL574 section 3 delivery: the report with its appendices, the rule-12 scan since REPORT_CL417_STEP4_MY_PACKAGE.md, the manifest.
# New names only.  Re-checks every earlier manifest and the freezes first.  Sends nothing; deletes nothing.
# usage: bash finish_cl574.sh SEND_PREFIX_NAME
set -u
set -C
C=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining
E=$C/checks/20261123_cl574
D=$C/checks/20261123_cl534
O=$C/checks/20261122_cl526
R=$E/records
F=$R/finish_cl574
P4=$D/part5/poll4/frozen/records/poll4_run_01
J="C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/8b03a9f6-435a-4847-995f-d13142dfcada.jsonl"
S=REPORT_CL417_CL574_PRESEND_QUERY.md
M=SHA256SUMS_CL417_CL574.txt
SEND=$R/$1
stop() { echo "STOP: $*"; exit 3; }
[ ! -e "$C/$S" ] && [ ! -e "$C/$M" ] && [ ! -e "$E/scan_commands_v9.py" ] || stop "a new name already exists"
[ -f "$SEND/query.stdout.txt" ] && [ -f "$SEND/judge_output.txt" ] || stop "no send record $SEND"
mkdir "$F" || stop "$F exists"
( cd "$E" && sha256sum finish_cl574.sh report_body.md report_part_events.md report_part_static.md report_part_walk.md report_part_closing.md ) > "$F/frozen.sha256" || stop "freeze"

echo "== earlier deliveries and freezes"
for m in SHA256SUMS_CL417_SUPP09_S1.txt SHA256SUMS_CL417_SUPP09_S3_1_STOP.txt SHA256SUMS_CL417_CL514_31B.txt SHA256SUMS_CL417_CL521.txt \
         SHA256SUMS_CL417_CORRECTION_NOTE.txt SHA256SUMS_CL417_STEP4_REHEARSAL_STOP.txt SHA256SUMS_CL417_STEP4_REHEARSAL_STOP_ADDENDUM_1.txt \
         SHA256SUMS_CL417_STEP4.txt; do
  ( cd "$C" && sha256sum -c "$m" ) > "$F/check_$m" 2>&1 || { grep -v ': OK$' "$F/check_$m"; stop "a delivered file changed ($m)"; }
  echo "unchanged $m $(grep -c ': OK$' "$F/check_$m")"
done
( cd "$C" && sha256sum -c SHA256SUMS_CL417_STAGE_A.txt ) > "$F/check_stage_a.txt" 2> /dev/null
[ "$(grep -v ': OK$' "$F/check_stage_a.txt")" = "./launch/make_payload_cl417.py: FAILED" ] || stop "stage A manifest"
( cd "$C" && sha256sum -c SHA256SUMS_CL417_LAUNCH.txt ) > "$F/check_launch.txt" 2> /dev/null
[ "$(grep -v ': OK$' "$F/check_launch.txt" | tr '\n' ';')" = "./launch/make_payload_cl417.py: FAILED;./launch/run_start_241.py: FAILED;" ] || stop "launch manifest"
echo "unchanged stage A and launch manifests, but for the two admitted edits"
{
  ( cd "$E" && sha256sum -c --strict records/query_frozen/frozen.sha256 ) &&
  ( cd "$E" && sha256sum -c --strict records/query_frozen_r2/frozen.sha256 ) &&
  ( cd "$E" && sha256sum -c --strict records/query_frozen_r3/frozen.sha256 ) &&
  ( cd "$D/part5/poll4/frozen" && sha256sum -c --strict records/rehearsal_01/frozen.sha256 )
} > "$F/check_freezes.txt" 2>&1 || { grep -v ': OK$' "$F/check_freezes.txt"; stop "a freeze"; }
echo "unchanged freezes $(grep -c ': OK$' "$F/check_freezes.txt")"

echo "== poll4, scan"
m=$(ls "$P4" | grep '^done_' | sort | tail -n 1)
t=$P4/tick_${m#done_}
grep -q '^probe_end$' "$t" || stop "the marked probe is incomplete"
cp "$t" "$F/poll4_latest.txt"
cmp -s "$t" "$F/poll4_latest.txt" || stop "poll copy"
cat "$P4"/event_*.txt > "$F/poll4_events.txt"
sed "s/'SHA256SUMS_CL417_STEP4_REHEARSAL_STOP_ADDENDUM_1.txt')/'SHA256SUMS_CL417_STEP4_REHEARSAL_STOP_ADDENDUM_1.txt', 'SHA256SUMS_CL417_STEP4.txt')/" "$D/scan_commands_v8.py" > "$E/scan_commands_v9.py" || stop "scan v9"
diff "$D/scan_commands_v8.py" "$E/scan_commands_v9.py" > "$F/scan_v8_to_v9.diff"
[ "$(grep -c '^>' "$F/scan_v8_to_v9.diff")" = 1 ] || stop "scan v9 differs by other than the manifest line"
python -I -B "$(cygpath -m "$E/scan_commands_v9.py")" "$J" finish_step4.sh "$(cygpath -m "$C")" > "$F/scan.txt" || stop "scan failed"
grep -q '^scan_end$' "$F/scan.txt" || stop "scan incomplete"
if grep -E ' (Write|Edit|NotebookEdit) (updated-existing|failed-or-unknown) DELIVERED-NAME ' "$F/scan.txt"; then stop "the scan shows a delivered file rewritten"; fi
find "$C" -type f -newermt '2026-11-23 03:35:53 +0800' ! -path '*/work/*' -printf '%TY-%Tm-%Td %TH:%TM:%.2TS %P\n' | sort > "$F/files_changed_since_last_delivery.txt"

( cd "$E" && sha256sum -c --strict "$F/frozen.sha256" ) > "$F/check_finish_frozen.txt" 2>&1 || stop "a finishing input changed"
attach() {  # title, file
  printf '\n%s\n\n' "$1"
  printf '%s\n' '~~~~~~~~text'
  cat "$2"
  printf '\n%s\n' '~~~~~~~~'
}
{
  cat "$E/report_body.md" "$E/report_part_events.md" "$E/report_part_static.md" "$E/report_part_walk.md" "$E/report_part_closing.md"
  attach '## Appendix A. The query sent to 241, verbatim' "$E/query/query_cl574_241_r2.sh"
  attach '## Appendix B. Its raw standard output from 241' "$SEND/query.stdout.txt"
  attach '### send_one.py output' "$SEND/send_output.txt"
  attach '### the probe'"'"'s standard error, from the wrapper'"'"'s own record' "$SEND/remote_stderr.txt"
  attach '## Appendix C. The judge on that output' "$SEND/judge_output.txt"
  attach '## Appendix D. The rehearsal that ran these query bytes (rehearsal_03)' "$R/rehearsal_03_judge_output.txt"
  attach '## Appendix E. The independent review of the query and judge' "$R/query_review_01/summary.txt"
  attach '## Appendix F. poll4, latest complete probe and events' "$F/poll4_latest.txt"
  attach '### poll4 events' "$F/poll4_events.txt"
  attach '## Appendix H. Scope record of the agents'"'"' tool calls, workflow wf_2bc8e7e1-dde' "$R/agent_audit_03/wf_2bc8e7e1-dde.txt"
  attach '### workflow wf_370f7236-34b' "$R/agent_audit_03/wf_370f7236-34b.txt"
  printf '\nFiles changed in the task folder since the last delivery: %s, listed in `checks\\20261123_cl574\\records\\finish_cl574\\files_changed_since_last_delivery.txt` (rehearsal `work` folders left out).\n' "$(grep -c . "$F/files_changed_since_last_delivery.txt")"
  attach '## Appendix G. Rule 12 scan since the step 4 delivery, verbatim' "$F/scan.txt"
} > "$C/$S" || stop "report"
( cd "$C" && { printf '%s\n' "./$S"; find ./checks/20261123_cl574 -type f; } | LC_ALL=C sort -u | xargs -d '\n' sha256sum > "$M" ) || stop "manifest"

echo "== scan summary"
grep -E '^==|^agent_records_found|^tool_calls_scanned|^window' "$F/scan.txt"
echo "== delivered"
( cd "$C" && sha256sum -c --quiet "$M" ) || stop "the new manifest does not check"
echo "manifest_ok entries=$(wc -l < "$C/$M")"
( cd "$C" && sha256sum "$S" "$M" && wc -c "$S" "$M" )
grep -E '^(time|job|entry|terminal|steps|watchers|watch|my_deployed|evo_free)=' "$F/poll4_latest.txt"
date -Iseconds
