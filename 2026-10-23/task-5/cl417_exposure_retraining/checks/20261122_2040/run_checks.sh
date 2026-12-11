# Runs the two read-only checks once; records never overwritten (set -C). Sends only through the original ssh_log.py.
set -u
set -C
D=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261122_2040
P=/d/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b
R=$D/records
mkdir "$R" || { echo "STOP: records exists"; exit 3; }
sha256sum "$D"/*.sh "$P/ssh_log.py" > "$R/scripts_before.sha256"
bash "$D/local_status.sh" > "$R/local.txt" 2> "$R/local.err"
echo "local_rc=$?"
( cd "$P" && python ssh_log.py 10.4.42.241 --script "$(cygpath -m "$D/remote_status.sh")" --timeout 170 ) > "$R/remote.txt" 2> "$R/remote.err"
echo "remote_rc=$?"
sha256sum "$D"/*.sh "$P/ssh_log.py" > "$R/scripts_after.sha256"
cmp "$R/scripts_before.sha256" "$R/scripts_after.sha256" && echo "scripts_unchanged"
echo "######## scripts"; cat "$R/scripts_before.sha256"
echo "######## remote";  cat "$R/remote.txt" "$R/remote.err"
echo "######## local";   cat "$R/local.txt" "$R/local.err"
