# CL534 part 5 B: start poll4 only with the bytes that passed the named rehearsal.  Runs in the foreground of its own background task.
# poll4 replaces poll3 only after the reviewer has approved the package.  Every path is relative to this script's folder.
# The bytes are tied twice: to the frozen list, and to the two EXERCISED lines that the rehearsal itself printed.
# usage: bash launch_poll4.sh REHEARSAL_RECORD RUN_NAME TICKS INTERVAL_S
set -u
set -C
[ "$#" -eq 4 ] || { echo "STOP: four arguments"; exit 3; }
for a in "$1" "$2"; do
  case "$a" in ''|.*|*/*|*\\*) echo "STOP: a record or run name is one plain name"; exit 3;; esac
done
D=$(cd "$(dirname "$0")" > /dev/null && pwd -P) || { echo "STOP: own folder"; exit 3; }
H=$D/records/$1
cd "$D" || exit 3
for f in output.txt rc.txt frozen.sha256; do
  [ -f "$H/$f" ] || { echo "STOP: no $f in the rehearsal record"; exit 3; }
done
tr -d '\r' < "$H/output.txt" | grep -q '^REHEARSAL cases=[1-9][0-9]* failed=0$' || { echo "STOP: the rehearsal did not pass"; exit 3; }
tr -d '\r' < "$H/rc.txt" | grep -qx 'rc=0' || { echo "STOP: rehearsal rc"; exit 3; }
for n in poll4.py poll4_probe_241.sh; do
  tr -d '\r' < "$H/frozen.sha256" | grep -Eq "^[0-9a-f]{64} [ *]([.]/)?${n//./[.]}\$" || { echo "STOP: the rehearsed list does not name $n in this folder"; exit 3; }
  [ -f "$n" ] || { echo "STOP: no $n in this folder"; exit 3; }
  now_sha=$(sha256sum < "$n" | cut -c1-64)
  tr -d '\r' < "$H/output.txt" | grep -qxF "EXERCISED $n sha256=$now_sha" || { echo "STOP: the rehearsal did not exercise these bytes of $n"; exit 3; }
done
sha256sum -c --strict --quiet "$H/frozen.sha256" || { echo "STOP: bytes differ from the rehearsed ones"; exit 3; }
echo "launch poll4 run=$2 ticks=$3 interval_s=$4 sha=$(sha256sum < poll4.py | cut -c1-64) probe=$(sha256sum < poll4_probe_241.sh | cut -c1-64) at=$(date -Iseconds)"
exec python -I -B "$(cygpath -m "$D/poll4.py")" run "$(cygpath -m "$D/records/$2")" "$3" "$4"
