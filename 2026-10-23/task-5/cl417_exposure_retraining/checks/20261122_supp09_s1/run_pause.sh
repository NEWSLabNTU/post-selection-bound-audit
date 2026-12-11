# Sends the frozen pause script once through ssh_log.py. --allow-term-own is that wrapper's option for exactly one form,
# a TERM to an own process that the user approved (supplement 09 section 1 and the user's "Pause v3"). records\pause.txt is never overwritten.
set -u
set -C
D=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261122_supp09_s1
P=/d/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b
R=$D/records
[ ! -e "$R/pause.txt" ] || { echo "STOP: already sent once"; exit 3; }
sha256sum -c --quiet "$R/scripts_frozen.sha256" || { echo "STOP: frozen scripts changed"; exit 3; }
grep -q '^PRECHECK_PASS' "$R/precheck.txt" || { echo "STOP: no passing precheck"; exit 3; }
sha256sum "$D/run_pause.sh" "$D/built/pause_v3_241.sh" > "$R/pause_sent.sha256"
( cd "$P" && python ssh_log.py 10.4.42.241 --script "$(cygpath -m "$D/built/pause_v3_241.sh")" --allow-term-own --timeout 400 ) > "$R/pause.txt" 2>&1
echo "send_rc=$?"
cat "$R/pause.txt"
sha256sum -c --quiet "$R/scripts_frozen.sha256" && echo "scripts_unchanged"
