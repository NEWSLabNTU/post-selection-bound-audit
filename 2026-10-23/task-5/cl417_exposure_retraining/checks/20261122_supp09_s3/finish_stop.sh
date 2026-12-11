# Section 3.1 stop report as a new file: body, first raw check output, raw rule-12 scan; then its manifest.  Nothing existing is overwritten.
# usage: bash finish_stop.sh BODY_FILE_IN_THIS_DIR POLL_TICK_FILE_NAME
set -u
set -C
C=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining
D=$C/checks/20261122_supp09_s3
R=$D/records/stop31
V=$D/records/v31
P=checks/20261122_supp09_s1/records/poll_02/$2
J="C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/8b03a9f6-435a-4847-995f-d13142dfcada.jsonl"
S=STOP_CL417_2026-11-22_supp09_s3_1_D4_mismatch.md
M=SHA256SUMS_CL417_SUPP09_S3_1_STOP.txt
[ ! -e "$C/$S" ] && [ ! -e "$C/$M" ] || { echo "STOP: a delivery name already exists"; exit 3; }
[ -f "$D/$1" ] && [ -f "$C/$P" ] || { echo "STOP: body or tick missing"; exit 3; }
( cd "$D" && sha256sum -c "$V/frozen.sha256" "$R/list_frozen.sha256" "$R/scan_v2_frozen.sha256" ) > "$R/final_frozen_check.txt" 2>&1 || { echo "STOP: a frozen script changed"; cat "$R/final_frozen_check.txt"; exit 3; }
( cd "$C" && sha256sum -c SHA256SUMS_CL417_SUPP09_S1.txt ) > "$R/final_s1_delivery_check.txt" 2>&1 || { echo "STOP: a section 1 delivered file changed"; grep -v ': OK$' "$R/final_s1_delivery_check.txt"; exit 3; }
find "$C" -type f -newermt '2026-11-22 20:58:52 +0800' -printf '%TY-%Tm-%Td %TH:%TM:%.2TS %P\n' | sort -k3 > "$R/final_files_changed_since_s1.txt"
python -I -B "$(cygpath -m "$D/scan_commands_v2.py")" "$J" STATUS_CL417_2026-11-21_2216_restart_on_evo.md "$(cygpath -m "$C")" > "$R/scan_final.txt" || { echo "STOP: scan failed"; exit 3; }
grep -q '^scan_end$' "$R/scan_final.txt" || { echo "STOP: scan incomplete"; exit 3; }
if grep -E ' (Write|Edit|NotebookEdit) (updated-existing|failed-or-unknown) DELIVERED-NAME ' "$R/scan_final.txt"; then echo "STOP: the scan shows a delivered file rewritten"; exit 3; fi
{
  cat "$D/$1"
  printf '\n%s\n\n' '## Appendix A. First and only checker output, verbatim (`records\v31\verify.txt`)'
  printf '%s\n' '~~~~text'
  cat "$V/verify.txt"
  printf '%s\n\n' '~~~~'
  printf '%s\n\n' '## Appendix B. Rule 12 scan since the 22:16 status of 11-21, verbatim (`records\stop31\scan_final.txt`)'
  printf '%s\n' '~~~~text'
  cat "$R/scan_final.txt"
  printf '%s\n' '~~~~'
} > "$C/$S"
( cd "$C" && { printf '%s\n' "./$S" "./$P"; find ./checks/20261122_supp09_s3 -type f; } | sort | xargs -d '\n' sha256sum > "$M" )
echo "== scan summary"
grep '^==' "$R/scan_final.txt"
echo "== files changed since the section 1 delivery, top level"
awk '{ $1=""; $2=""; print }' "$R/final_files_changed_since_s1.txt" | sed -E 's/^ +//; s#^(checks/[^/]+/(records/[^/]+)?).*#\1#' | sort | uniq -c
echo "== delivered"
( cd "$C" && sha256sum -c --quiet "$M" && echo "manifest_ok entries=$(wc -l < "$M")" && sha256sum "$S" "$M" )
date -Iseconds
