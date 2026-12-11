# CL417 step 4 delivery: package_my (byte copies and the step table), the report with its appendices, the rule-12 scan, the manifest.
# New names only.  Re-checks every earlier manifest and every freeze first.  Sends nothing; deletes nothing.
# usage: bash finish_step4.sh
set -u
set -C
C=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining
D=$C/checks/20261123_cl534
O=$C/checks/20261122_cl526
R=$D/records
F=$R/finish_step4
G=$C/package_my
PK=$O/records/package_build_01/package
P=$C/checks/20261122_cl514/records/poll_03
PS=$D/part5/poststart/frozen
P4=$D/part5/poll4/frozen
EF=$D/part5/effects/frozen
J="C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/8b03a9f6-435a-4847-995f-d13142dfcada.jsonl"
S=REPORT_CL417_STEP4_MY_PACKAGE.md
M=SHA256SUMS_CL417_STEP4.txt
PREV=SHA256SUMS_CL417_STEP4_REHEARSAL_STOP_ADDENDUM_1.txt
stop() { echo "STOP: $*"; exit 3; }
[ ! -e "$C/$S" ] && [ ! -e "$C/$M" ] && [ ! -e "$G" ] && [ ! -e "$D/scan_commands_v8.py" ] || stop "a new name already exists"
mkdir "$F" || stop "$F exists"
( cd "$D" && sha256sum finish_step4.sh step4_report_body_r3.md START_STEPS_LEAD_ADDENDUM_r2.md part5/effects/final/START_STEPS.md ) > "$F/frozen.sha256" || stop "freeze"

echo "== earlier deliveries and freezes"
for m in SHA256SUMS_CL417_SUPP09_S1.txt SHA256SUMS_CL417_SUPP09_S3_1_STOP.txt SHA256SUMS_CL417_CL514_31B.txt SHA256SUMS_CL417_CL521.txt \
         SHA256SUMS_CL417_CORRECTION_NOTE.txt SHA256SUMS_CL417_STEP4_REHEARSAL_STOP.txt "$PREV"; do
  ( cd "$C" && sha256sum -c "$m" ) > "$F/check_$m" 2>&1 || { grep -v ': OK$' "$F/check_$m"; stop "a delivered file changed ($m)"; }
  echo "unchanged $m $(grep -c ': OK$' "$F/check_$m")"
done
( cd "$C" && sha256sum -c SHA256SUMS_CL417_STAGE_A.txt ) > "$F/check_stage_a.txt" 2> /dev/null
[ "$(grep -v ': OK$' "$F/check_stage_a.txt")" = "./launch/make_payload_cl417.py: FAILED" ] || stop "stage A manifest"
( cd "$C" && sha256sum -c SHA256SUMS_CL417_LAUNCH.txt ) > "$F/check_launch.txt" 2> /dev/null
[ "$(grep -v ': OK$' "$F/check_launch.txt" | tr '\n' ';')" = "./launch/make_payload_cl417.py: FAILED;./launch/run_start_241.py: FAILED;" ] || stop "launch manifest"
echo "unchanged stage A and launch manifests, but for the two admitted edits"
{
  ( cd "$D/harness_v2_r2" && sha256sum -c --strict "$R/harness_v2_frozen/frozen.sha256" ) &&
  ( cd "$PS" && sha256sum -c --strict frozen.sha256 ) &&
  ( cd "$O" && sha256sum -c --strict "$PS/INPUTS.sha256" ) &&
  ( cd "$P4" && sha256sum -c --strict records/rehearsal_01/frozen.sha256 ) &&
  ( cd "$EF" && sha256sum -c --strict frozen.sha256 ) &&
  ( cd "$D" && sha256sum -c --strict "$R/part5_spec_freeze/frozen.sha256" ) &&
  ( cd "$PK" && sha256sum -c --strict "$O/records/rehearsal_01/package.sha256" )
} > "$F/check_freezes.txt" 2>&1 || { grep -v ': OK$' "$F/check_freezes.txt"; stop "a freeze"; }
echo "unchanged freezes $(grep -c ': OK$' "$F/check_freezes.txt")"

echo "== package_my"
mkdir "$G" "$G/plain" || stop "package_my"
while read -r h name; do
  name=${name#\*}; name=${name#./}
  cp "$PK/$name" "$G/$name" || stop "copy $name"
  [ "$(sha256sum < "$G/$name" | cut -c1-64)" = "$h" ] || stop "package_my/$name is not the package file"
  echo "copied $h $name"
done < "$O/records/rehearsal_01/package.sha256" > "$F/package_copies.txt"
[ "$(grep -c '^copied ' "$F/package_copies.txt")" = 10 ] || stop "not ten package files"
cat "$D/part5/effects/final/START_STEPS.md" "$D/START_STEPS_LEAD_ADDENDUM_r2.md" > "$G/START_STEPS.md" || stop "step table"
echo "package_my 10 files + START_STEPS.md"

echo "== poll, hashes, scan"
m=$(ls "$P" | grep '^done_' | sort | tail -n 1)
t=$P/tick_${m#done_}
grep -q '^probe_end$' "$t" || stop "the marked probe is incomplete"
cp "$t" "$F/poll_latest.txt"
cmp -s "$t" "$F/poll_latest.txt" || stop "poll copy"
cat "$P"/event_*.txt > "$F/poll_events.txt"

( cd "$C" && {
  echo package_my/START_STEPS.md
  D1=checks/20261123_cl534
  printf '%s\n' checks/20261122_cl526/cl417_lib.py checks/20261122_cl526/records/my_checks_01/prestart.txt checks/20261122_cl526/records/my_checks_01/bytes_241.txt \
    $D1/SPEC_PART5.md $D1/harness_v2_r2/make_fixtures_v2.py $D1/harness_v2_r2/rehearse_package_v2.py $D1/harness_v2_r2/run_package_rehearsal_v2.sh \
    $D1/harness_v2_r2/sandbox_case_v2.py $D1/harness_v2_r2/wsl_rehearsal_v2.sh $D1/records/harness_v2_frozen/frozen.sha256 \
    $D1/records/rehearsal_02/output.txt $D1/records/rehearsal_02/rc.txt $D1/records/rehearsal_02/final_rc.txt $D1/records/harness_v2_static_04/compare.txt \
    $D1/records/query_241_01/query.stdout.txt $D1/records/query_241_01_read_01/output.txt \
    $D1/part5/poststart/frozen/frozen.sha256 $D1/part5/poststart/frozen/INPUTS.sha256 $D1/part5/poststart/frozen/build_collect_poststart.py \
    $D1/part5/poststart/frozen/rehearse_verify_poststart.py $D1/records/poststart_rehearsal_01/output.txt $D1/records/poststart_rehearsal_02/output.txt \
    $D1/records/collectors_241_01/my.stdout.txt $D1/records/collectors_241_01/mx_shape.stdout.txt \
    $D1/part5/poll4/frozen/records/rehearsal_01/frozen.sha256 $D1/part5/poll4/frozen/rehearse_poll4.py $D1/part5/poll4/frozen/wsl_watch_states.py \
    $D1/part5/poll4/frozen/records/rehearsal_01/world_output.txt $D1/part5/poll4/frozen/records/rehearsal_01/output.txt \
    $D1/part5/effects/frozen/frozen.sha256 $D1/part5/effects/frozen/extract_effects.py $D1/records/effects_01/output.txt $D1/records/effects_01/out/SSH_RULES.txt \
    $D1/extract_effect_lines_strict_v3.py $D1/records/effect_lines_strict_03/output.txt \
    $D1/check_report_facts.py $D1/records/report_facts_01/output.txt $D1/records/agent_events_02/output.txt
} | xargs -d '\n' sha256sum ) > "$F/cited_sha256.txt" || stop "cited hashes"

find "$C" -type f -newermt '2026-11-23 00:02:33 +0800' ! -path '*/work/*' -printf '%TY-%Tm-%Td %TH:%TM:%.2TS %P\n' | sort > "$F/files_changed_since_last_delivery.txt"
sed "s/'SHA256SUMS_CL417_STEP4_REHEARSAL_STOP.txt')/'SHA256SUMS_CL417_STEP4_REHEARSAL_STOP.txt', '$PREV')/" "$O/scan_commands_v7.py" > "$D/scan_commands_v8.py" || stop "scan v8"
diff "$O/scan_commands_v7.py" "$D/scan_commands_v8.py" > "$F/scan_v7_to_v8.diff"
[ "$(grep -c '^>' "$F/scan_v7_to_v8.diff")" = 1 ] || stop "scan v8 differs by other than the manifest line"
python -I -B "$(cygpath -m "$D/scan_commands_v8.py")" "$J" finish_stop_addendum.sh "$(cygpath -m "$C")" > "$F/scan.txt" || stop "scan failed"
grep -q '^scan_end$' "$F/scan.txt" || stop "scan incomplete"
if grep -E ' (Write|Edit|NotebookEdit) (updated-existing|failed-or-unknown) DELIVERED-NAME ' "$F/scan.txt"; then stop "the scan shows a delivered file rewritten"; fi

( cd "$D" && sha256sum -c --strict "$F/frozen.sha256" ) > "$F/check_finish_frozen.txt" 2>&1 || stop "a finishing input changed"
attach() {  # title, file
  printf '\n%s\n\n' "$1"
  printf '%s\n' '~~~~~~~~text'
  cat "$2"
  printf '\n%s\n' '~~~~~~~~'
}
{
  cat "$D/step4_report_body_r3.md"
  attach '## Appendix A. The one rehearsal run, raw output' "$R/rehearsal_02/output.txt"
  attach '## Appendix B. Every delete, move, overwrite, signal and sudo line of the named plain texts (CL514 section 6.4)' "$R/effect_lines_strict_03/output.txt"
  attach '## Appendix C. Latest complete poll3 probe' "$F/poll_latest.txt"
  attach '### poll3 events so far' "$F/poll_events.txt"
  attach '## Appendix D. Agent events for ruling 7, with command and output' "$R/agent_events_02/output.txt"
  attach '## Appendix E. SHA-256 of the step table, the rehearsal scripts and the cited raw outputs' "$F/cited_sha256.txt"
  attach '### package_my: the copies' "$F/package_copies.txt"
  printf '\nFiles changed in the task folder since the last delivery: %s, listed in `checks\\20261123_cl534\\records\\finish_step4\\files_changed_since_last_delivery.txt` (rehearsal `work` folders left out).\n' "$(grep -c . "$F/files_changed_since_last_delivery.txt")"
  attach '## Appendix F. Rule 12 scan since the stop addendum, verbatim' "$F/scan.txt"
} > "$C/$S" || stop "report"
( cd "$C" && { printf '%s\n' "./$S"; find ./package_my ./checks/20261123_cl534 -type f; } | LC_ALL=C sort -u | xargs -d '\n' sha256sum > "$M" ) || stop "manifest"

echo "== scan summary"
grep -E '^==|^agent_records_found|^tool_calls_scanned|^window' "$F/scan.txt"
echo "updated-existing writes:"; grep -E ' (Write|Edit|NotebookEdit) (updated-existing|failed-or-unknown) ' "$F/scan.txt" | awk '{print $1, $2, $3, $4, $5, $NF}' | sort | uniq -c -f 3 | head -30
echo "== delivered"
( cd "$C" && sha256sum -c --quiet "$M" ) || stop "the new manifest does not check"
echo "manifest_ok entries=$(wc -l < "$C/$M")"
( cd "$C" && sha256sum "$S" "$M" package_my/START_STEPS.md package_my/install_watch4_241.sh && wc -c "$S" "$M" package_my/START_STEPS.md )
grep -E '^(time|job|entry|terminal|steps|watchers|my_deployed|evo_free)=|^1, ' "$F/poll_latest.txt"
date -Iseconds
