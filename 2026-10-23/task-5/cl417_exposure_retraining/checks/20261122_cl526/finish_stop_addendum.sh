# Addendum to the step-4 stop report: its empty poll appendix.  New files only; the delivered report is not touched.
# usage: bash finish_stop_addendum.sh
set -u
set -C
C=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining
D=$C/checks/20261122_cl526
R=$D/records
F=$R/finish_stop_addendum
P=$C/checks/20261122_cl514/records/poll_03
J="C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/8b03a9f6-435a-4847-995f-d13142dfcada.jsonl"
S=STOP_CL417_STEP4_REHEARSAL_CASE075_ADDENDUM_1.md
M=SHA256SUMS_CL417_STEP4_REHEARSAL_STOP_ADDENDUM_1.txt
OLDM=SHA256SUMS_CL417_STEP4_REHEARSAL_STOP.txt
[ ! -e "$C/$S" ] && [ ! -e "$C/$M" ] && [ ! -e "$D/scan_commands_v7.py" ] || { echo "STOP: a new name already exists"; exit 3; }
mkdir "$F" || { echo "STOP: $F exists"; exit 3; }
( cd "$C" && sha256sum -c "$OLDM" ) > "$F/check_stop_manifest.txt" 2>&1 || { echo "STOP: the stop delivery changed"; exit 3; }
( cd "$D" && sha256sum finish_stop_addendum.sh ) > "$F/frozen.sha256"

marker=$(ls "$P" | grep '^done_' | sort | tail -n 1)
n=${marker#done_}; n=${n%.txt}
tick=$P/tick_$n.txt
grep -q '^probe_end$' "$tick" || { echo "STOP: the marked probe is incomplete: $tick"; exit 3; }
cp "$tick" "$F/poll_complete.txt"
cmp -s "$tick" "$F/poll_complete.txt" || { echo "STOP: the poll copy differs"; exit 3; }
prev=$R/finish_note/poll_latest.txt
if grep -q '^probe_end$' "$prev"; then pr="complete: it has its probe_end line"; else pr="incomplete: it has no probe_end line"; fi

sed "s/'SHA256SUMS_CL417_CORRECTION_NOTE.txt')/'SHA256SUMS_CL417_CORRECTION_NOTE.txt', '$OLDM')/" "$D/scan_commands_v6.py" > "$D/scan_commands_v7.py" || { echo "STOP: scan v7"; exit 3; }
diff "$D/scan_commands_v6.py" "$D/scan_commands_v7.py" > "$F/scan_v6_to_v7.diff"
[ "$(grep -c '^>' "$F/scan_v6_to_v7.diff")" = 1 ] || { echo "STOP: scan v7 differs by other than the manifest line"; exit 3; }
python -I -B "$(cygpath -m "$D/scan_commands_v7.py")" "$J" stop_body_rehearsal_01.md "$(cygpath -m "$C")" > "$F/scan.txt" || { echo "STOP: scan failed"; exit 3; }
grep -q '^scan_end$' "$F/scan.txt" || { echo "STOP: scan incomplete"; exit 3; }
if grep -E ' (Write|Edit|NotebookEdit) (updated-existing|failed-or-unknown) DELIVERED-NAME ' "$F/scan.txt"; then echo "STOP: the scan shows a delivered file rewritten"; exit 3; fi

{
  cat <<EOF
# CL417 step-4 stop report, addendum 1

Supersedes, in \`STOP_CL417_STEP4_REHEARSAL_CASE075.md\` (93acb4e8a5622714c7328b66d6738a2cebb1ff158d5d6546ac02ce957e7af8e0), **Appendix D and the poll statement of section 8 only**. That file is unchanged. The failure, its cause and the ruling requested stand.

- **Error, mine:** Appendix D there is empty (0 bytes). \`finish_stop_rehearsal.sh\` took the newest \`tick_\` file, which the poll was still writing, and did not check it. Section 8 therefore pointed at no evidence.
- **Correction:** below is the latest probe that has its completion marker (\`$marker\`) and its \`probe_end\` line.
- **The same copy step in the correction note's finish script:** that note's poll copy is $pr.

## State on 241 at the probe's own time

~~~~text
$(cat "$F/poll_complete.txt")
~~~~

## Script

~~~~text
$(cat "$F/frozen.sha256")
~~~~

## Rule 12 scan since the stop report's body was written, verbatim

~~~~text
$(cat "$F/scan.txt")
~~~~
EOF
} > "$C/$S"
( cd "$C" && { printf '%s\n' "./$S" "./checks/20261122_cl526/finish_stop_addendum.sh" "./checks/20261122_cl526/scan_commands_v7.py"; find ./checks/20261122_cl526/records/finish_stop_addendum -type f; } | sort -u | xargs -d '\n' sha256sum > "$M" )

echo "== poll";          cat "$F/poll_complete.txt"
echo "== previous note's poll copy: $pr"
echo "== scan summary";  grep -E '^==|^tool_calls_scanned' "$F/scan.txt"
echo "== delivered"
( cd "$C" && sha256sum -c --quiet "$OLDM" && echo stop_manifest_still_ok && sha256sum -c --quiet "$M" && echo "manifest_ok entries=$(wc -l < "$M")" && sha256sum "$S" "$M" )
date -Iseconds
