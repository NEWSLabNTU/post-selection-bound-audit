#!/usr/bin/env bash
# CL587 local test, WSL side: checks the frozen list, copies the frozen script, world and cases into a new /tmp folder, checks the copies, and
# runs each case once in its own namespace.  Writes only that /tmp folder and the new record folder; signals nothing outside its namespaces.
# usage: bash wsl_run_cl587.sh RECORD_NAME
set -u
set -C
G=/mnt/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261123_cl587
stop() { echo "STOP: $*"; exit 3; }
case "$1" in ''|*/*|.*) stop "one plain record name";; esac
[ "$1" = localtest_02 ] || stop "r2 runs once, as localtest_02"
REC=$G/records/$1
mkdir "$REC" || stop "$REC exists"
( cd "$G" && sha256sum -c --strict --quiet records/frozen_02/frozen.sha256 ) || stop "a frozen file differs"
S=$(mktemp -d /tmp/cl587_local.XXXXXX) || stop "mktemp"
cp "$G/script/mx_replication_241_r2.sh" "$G/localtest/world_cl587_r2.py" "$G/localtest/cases_cl587_r2.json" "$S/" || stop "copy"
pins=$(grep -E ' [ *](script/mx_replication_241_r2[.]sh|localtest/world_cl587_r2[.]py|localtest/cases_cl587_r2[.]json)$' "$G/records/frozen_02/frozen.sha256" | sed -E 's# [ *](script|localtest)/#  #')
[ "$(printf '%s\n' "$pins" | grep -c .)" = 3 ] || stop "three pins"
( cd "$S" && printf '%s\n' "$pins" | sha256sum -c --strict --quiet - ) || stop "a copy is not the frozen file"
echo "WSL work=$S python=$(python3 --version 2>&1) bash=$BASH_VERSION started=$(date -Iseconds)"
inner='mount -t tmpfs tmpfs /home && mkdir -p /home/thsxw && mount -t tmpfs tmpfs /mnt && mkdir -p /mnt/harness && '
inner+='mount --bind "$0" /mnt/harness && mount -o remount,bind,ro /mnt/harness && '
inner+='mount -t tmpfs tmpfs /tmp && mount -t tmpfs tmpfs /var/tmp && mount -t tmpfs tmpfs /dev/shm && mount -t tmpfs tmpfs /run && '
inner+='mount -o remount,bind,ro / && cd / && exec /usr/bin/python3 -I -B /mnt/harness/world_cl587_r2.py "$1"'
n=0
while read -r name; do
  n=$((n + 1))
  timeout 400 unshare -Urm --pid --fork --mount-proc sh -c "$inner" "$S" "$name" < /dev/null > "$REC/$name.obs.txt" 2> "$REC/$name.sandbox_stderr.txt"
  echo "case $n $name rc=$?"
done < <(python3 -I -B "$S/world_cl587_r2.py" --list)
( cd "$S" && printf '%s\n' "$pins" | sha256sum -c --strict --quiet - ) || { echo "STOP: a copied file changed"; exit 9; }
echo "WSL finished=$(date -Iseconds) cases=$n"
