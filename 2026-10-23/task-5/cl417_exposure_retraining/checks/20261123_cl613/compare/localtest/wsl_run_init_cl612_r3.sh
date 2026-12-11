#!/usr/bin/env bash
# r3 (CL613 answer 02b; supersedes wsl_run_init_cl612_r2.sh in checks/20261123_cl612, which stays): the same reader
# (checks/20261123_cl612/script/read_init_records_cl612_r3_241.sh, unchanged) with world_init_cl612_r3.py and cases_init_cl612_r3.json of
# checks/20261123_cl613, against checks/20261123_cl613/records/frozen_init_03 (paths in it relative to checks/20261123_cl613); else as r2.
# CL612 local test of the init-records reader, WSL side: checks the frozen list, copies the frozen reader, world and cases into a new /tmp
# folder, checks the copies, and runs each case once in its own namespace.  Writes only that /tmp folder and the new record folder.
# usage: bash wsl_run_init_cl612_r3.sh RECORD_NAME
set -u
set -C
G=/mnt/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261123_cl613
READER=../20261123_cl612/script/read_init_records_cl612_r3_241.sh
stop() { echo "STOP: $*"; exit 3; }
case "$1" in ''|*/*|.*) stop "one plain record name";; esac
REC=$G/records/$1
mkdir "$REC" || stop "$REC exists"
( cd "$G" && sha256sum -c --strict --quiet records/frozen_init_03/frozen.sha256 ) || stop "a frozen file differs"
S=$(mktemp -d /tmp/cl613_init.XXXXXX) || stop "mktemp"
cp "$G/$READER" "$G/compare/localtest/world_init_cl612_r3.py" "$G/compare/localtest/cases_init_cl612_r3.json" "$S/" || stop "copy"
n=0
for rel in "$READER" compare/localtest/world_init_cl612_r3.py compare/localtest/cases_init_cl612_r3.json; do
  want=$(grep -F " *$rel" "$G/records/frozen_init_03/frozen.sha256" | cut -c1-64)
  [ "$(printf '%s\n' "$want" | grep -c .)" = 1 ] || stop "one pin for $rel"
  [ "$(sha256sum < "$S/$(basename "$rel")" | cut -c1-64)" = "$want" ] || stop "the copy of $rel is not the frozen file"
  n=$((n + 1))
done
[ "$n" = 3 ] || stop "three pins"
echo "WSL work=$S python=$(python3 --version 2>&1) bash=$BASH_VERSION started=$(date -Iseconds)"
inner='mount -t tmpfs tmpfs /home && mkdir -p /home/thsxw && mount -t tmpfs tmpfs /mnt && mkdir -p /mnt/harness && '
inner+='mount --bind "$0" /mnt/harness && mount -o remount,bind,ro /mnt/harness && '
inner+='mount -t tmpfs tmpfs /tmp && mount -t tmpfs tmpfs /var/tmp && mount -t tmpfs tmpfs /dev/shm && mount -t tmpfs tmpfs /run && '
inner+='mount -o remount,bind,ro / && cd / && exec /usr/bin/python3 -I -B /mnt/harness/world_init_cl612_r3.py "$1"'
n=0
while read -r name; do
  n=$((n + 1))
  timeout 400 unshare -Urm --pid --fork --mount-proc sh -c "$inner" "$S" "$name" < /dev/null > "$REC/$name.obs.txt" 2> "$REC/$name.sandbox_stderr.txt"
  echo "case $n $name rc=$?"
done < <(python3 -I -B "$S/world_init_cl612_r3.py" --list)
echo "WSL finished=$(date -Iseconds) cases=$n"
