# CL514 section 4: start poll3 only with the bytes that passed the named rehearsal.  Runs in the foreground of its own background task.
# usage: bash launch_poll3.sh REHEARSAL_RECORD RUN_NAME TICKS INTERVAL_S
set -u
set -C
D=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261122_cl514
H=$D/records/$1
cd "$D" || exit 3
grep -q '^REHEARSAL cases=[0-9]* failed=0$' "$H/output.txt" || { echo "STOP: the rehearsal did not pass"; exit 3; }
grep -qx 'rc=0' "$H/rc.txt" || { echo "STOP: rehearsal rc"; exit 3; }
sha256sum -c --quiet "$H/frozen.sha256" || { echo "STOP: bytes differ from the rehearsed ones"; exit 3; }
echo "launch poll3 run=$2 ticks=$3 interval_s=$4 sha=$(sha256sum < poll3.py | cut -c1-64) at=$(date -Iseconds)"
exec python -I -B "$(cygpath -m "$D/poll3.py")" run "$(cygpath -m "$D/records/$2")" "$3" "$4"
