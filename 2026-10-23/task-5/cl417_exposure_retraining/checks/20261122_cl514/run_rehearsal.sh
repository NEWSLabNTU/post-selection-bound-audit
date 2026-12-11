# Freeze poll3 and its rehearsal, run the rehearsal once, keep the raw output, show the SHAs did not change.
# usage: bash run_rehearsal.sh NEW_RECORD_NAME
set -u
set -C
D=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261122_cl514
R=$D/records/$1
mkdir "$R" || { echo "STOP: $R exists"; exit 3; }
cd "$D" || exit 3
sha256sum poll3.py rehearse_poll3.py run_rehearsal.sh > "$R/frozen.sha256"
python -I -B "$(cygpath -m "$D/rehearse_poll3.py")" "$(cygpath -m "$D/poll3.py")" "$(cygpath -m "$R/work")" > "$R/output.txt" 2>&1
rc=$?
echo "rc=$rc" > "$R/rc.txt"
sha256sum -c "$R/frozen.sha256" > "$R/frozen_after.txt" 2>&1 || rc=9
cat "$R/frozen.sha256" "$R/output.txt" "$R/frozen_after.txt"
echo "rehearsal_rc=$rc"
exit $rc
