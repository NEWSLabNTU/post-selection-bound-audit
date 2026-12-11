# Final scan, then the status as a new file (body + raw scan), then its manifest. Nothing existing is overwritten (set -C).
set -u
set -C
C=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining
D=$C/checks/20261122_supp09_s1
R=$D/records
J="C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/8b03a9f6-435a-4847-995f-d13142dfcada.jsonl"
S=STATUS_CL417_2026-11-22_2058_supp09_s1_v3_paused.md
M=SHA256SUMS_CL417_SUPP09_S1.txt
[ ! -e "$C/$S" ] && [ ! -e "$C/$M" ] || { echo "STOP: a delivery name already exists"; exit 3; }
sha256sum -c --quiet "$R/scripts_frozen.sha256" || { echo "STOP: frozen scripts changed"; exit 3; }
python -I -B "$(cygpath -m "$D/scan_commands.py")" "$J" STATUS_CL417_2026-11-21_2216_restart_on_evo.md "$(cygpath -m "$C")" > "$R/scan_02.txt" || { echo "STOP: scan failed"; exit 3; }
grep -q '^scan_end$' "$R/scan_02.txt" || { echo "STOP: scan incomplete"; exit 3; }
grep -q '^== TaskStop calls: 0$' "$R/scan_02.txt" || { echo "STOP: the status says 0 TaskStop, the scan differs"; exit 3; }
if grep -E '^  L[0-9].* (Write|Edit) [a-z-]+ DELIVERED-NAME ' "$R/scan_02.txt"; then echo "STOP: the status says 0 delivered files written, the scan differs"; exit 3; fi
{ cat "$D/status_body.md"; printf '%s\n' '~~~~text'; cat "$R/scan_02.txt"; printf '%s\n' '~~~~'; } > "$C/$S"
( cd "$C" && find "./$S" ./checks/20261122_2040 ./checks/20261122_supp09_s1 -type f -not -path '*/records/poll_02/tick_*' | sort | xargs sha256sum > "$M" )
echo "== scan summary"
grep '^==' "$R/scan_02.txt"
echo "== signal, delete, move, runner hits"
awk '/^== /{p=($0 ~ /^== (signal|delete|move|retired_runner)/)} p' "$R/scan_02.txt"
echo "== delivered"
( cd "$C" && sha256sum -c --quiet "$M" && echo "manifest_ok entries=$(wc -l < "$M")" && sha256sum "$S" "$M" )
echo "== latest poll"
ls "$R/poll_02"
date -Iseconds
