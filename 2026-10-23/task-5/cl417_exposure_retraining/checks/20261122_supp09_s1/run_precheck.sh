# Builds both scripts (no overwrite), rehearses the TERM ending on stubs, then sends the read-only precheck through ssh_log.py.
set -u
set -C
D=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261122_supp09_s1
P=/d/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b
R=$D/records
mkdir "$R" "$D/built" || { echo "STOP: records or built exists"; exit 3; }
cat "$D/part_checks.sh" "$D/part_end_precheck.sh" > "$D/built/precheck_241.sh"
cat "$D/part_checks.sh" "$D/part_end_term.sh" > "$D/built/pause_v3_241.sh"
bash -n "$D/built/precheck_241.sh" || exit 3
bash -n "$D/built/pause_v3_241.sh" || exit 3
sha256sum "$D"/*.sh "$D"/built/*.sh "$P/ssh_log.py" > "$R/scripts_frozen.sha256"
cat "$R/scripts_frozen.sha256"
bash "$D/rehearse_term_end.sh" > "$R/rehearsal.txt" 2>&1
rc=$?
echo "rehearsal_rc=$rc"
grep -E '^###|^REHEARSAL' "$R/rehearsal.txt"
[ "$rc" = 0 ] || { echo "STOP: rehearsal failed"; exit 3; }
( cd "$P" && python ssh_log.py 10.4.42.241 --script "$(cygpath -m "$D/built/precheck_241.sh")" --timeout 120 ) > "$R/precheck.txt" 2>&1
echo "send_rc=$?"
cat "$R/precheck.txt"
sha256sum -c --quiet "$R/scripts_frozen.sha256" && echo "scripts_unchanged"
