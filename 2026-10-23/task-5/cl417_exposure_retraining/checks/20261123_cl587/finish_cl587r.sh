# CL417 / CL587 result delivery (CL589 section 4): the report with the raw output from 241, the judge output, the poll4 probes before and
# after, the rule-12 scan since the CL587 question delivery, and the manifest.  New names only.  Sends nothing; deletes nothing.
# usage: bash finish_cl587r.sh
set -u
set -C
C=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining
G=$C/checks/20261123_cl587
R=$G/records
F=$R/finish_cl587r
SEND=$R/send_01
J="C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/8b03a9f6-435a-4847-995f-d13142dfcada.jsonl"
S=REPORT_CL417_CL587_REPLICATION.md
M=SHA256SUMS_CL417_CL587.txt
stop() { echo "STOP: $*"; exit 3; }
[ ! -e "$C/$S" ] && [ ! -e "$C/$M" ] && [ ! -e "$G/scan_commands_v11.py" ] || stop "a new name already exists"
for f in mx.stdout.txt remote_stderr.txt send_output.txt judge_output.txt poll4_before_tick_00066.txt poll4_after.txt ssh_log_meta.json; do
  [ -f "$SEND/$f" ] || stop "no $SEND/$f"
done
mkdir "$F" || stop "$F exists"
( cd "$G" && sha256sum finish_cl587r.sh result_body.md ) > "$F/frozen.sha256" || stop "freeze"

echo "== earlier deliveries and freezes"
for m in SHA256SUMS_CL417_SUPP09_S1.txt SHA256SUMS_CL417_SUPP09_S3_1_STOP.txt SHA256SUMS_CL417_CL514_31B.txt SHA256SUMS_CL417_CL521.txt \
         SHA256SUMS_CL417_CORRECTION_NOTE.txt SHA256SUMS_CL417_STEP4_REHEARSAL_STOP.txt SHA256SUMS_CL417_STEP4_REHEARSAL_STOP_ADDENDUM_1.txt \
         SHA256SUMS_CL417_STEP4.txt SHA256SUMS_CL417_CL574.txt SHA256SUMS_CL417_CL587_Q.txt; do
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

echo "== scan"
sed "s/'SHA256SUMS_CL417_CL574.txt')/'SHA256SUMS_CL417_CL574.txt', 'SHA256SUMS_CL417_CL587_Q.txt')/" "$G/scan_commands_v10.py" > "$G/scan_commands_v11.py" || stop "scan v11"
diff "$G/scan_commands_v10.py" "$G/scan_commands_v11.py" > "$F/scan_v10_to_v11.diff"
[ "$(grep -c '^>' "$F/scan_v10_to_v11.diff")" = 1 ] || stop "scan v11 differs by other than the manifest line"
python -I -B "$(cygpath -m "$G/scan_commands_v11.py")" "$J" cl417-cl587-question-e5.md "$(cygpath -m "$C")" > "$F/scan.txt" || stop "scan failed"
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
  cat "$G/result_body.md"
  attach '## Appendix A. Raw standard output from 241, verbatim' "$SEND/mx.stdout.txt"
  attach '### standard error, from the wrapper'"'"'s own record' "$SEND/remote_stderr.txt"
  attach '### send_one.py output' "$SEND/send_output.txt"
  attach '### the wrapper'"'"'s meta record' "$SEND/ssh_log_meta.json"
  attach '## Appendix B. The judge r2 on that output' "$SEND/judge_output.txt"
  attach '## Appendix C. poll4, the complete probe before the send' "$SEND/poll4_before_tick_00066.txt"
  attach '### the first complete probe after the send' "$SEND/poll4_after.txt"
  attach '## Appendix D. Rule 12 scan since the CL587 question delivery, verbatim' "$F/scan.txt"
} > "$C/$S" || stop "report"
( cd "$C" && { printf '%s\n' "./$S"; find ./checks/20261123_cl587 -type f; } | LC_ALL=C sort -u | xargs -d '\n' sha256sum > "$M" ) || stop "manifest"

echo "== scan summary"
grep -E '^==|^agent_records_found|^tool_calls_scanned|^window' "$F/scan.txt"
echo "== delivered"
( cd "$C" && sha256sum -c --quiet "$M" ) || stop "the new manifest does not check"
echo "manifest_ok entries=$(wc -l < "$C/$M")"
( cd "$C" && sha256sum "$S" "$M" && wc -c "$S" "$M" )
date -Iseconds
