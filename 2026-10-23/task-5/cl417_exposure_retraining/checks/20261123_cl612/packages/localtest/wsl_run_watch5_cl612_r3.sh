#!/usr/bin/env bash
# r3 (supersedes wsl_run_watch5_cl612_r2.sh, which stays with its record watch5_local_02): rehearses watch_241_v5r2.py with
# world_watch5_cl612_r3.py and cases_watch5_cl612_r2.json against records/frozen_watch5_03; everything else as r2.
# CL612 local rehearsal of the watcher, WSL side: checks the frozen list, copies the frozen watcher, fake job, world and cases into a new /tmp
# folder, checks the copies, and runs each scenario once in its own user, mount and PID namespace (stand-in processes stay inside it).
# usage: bash wsl_run_watch5_cl612_r3.sh RECORD_NAME
set -u
set -C
G=/mnt/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261123_cl612
stop() { echo "STOP: $*"; exit 3; }
case "$1" in ''|*/*|.*) stop "one plain record name";; esac
REC=$G/records/$1
mkdir "$REC" || stop "$REC exists"
( cd "$G" && sha256sum -c --strict --quiet records/frozen_watch5_03/frozen.sha256 ) || stop "a frozen file differs"
S=$(mktemp -d /tmp/cl612_watch5.XXXXXX) || stop "mktemp"
cp "$G/packages/watch_241_v5r2.py" "$G/packages/localtest/fake_job_cl612.py" "$G/packages/localtest/world_watch5_cl612_r3.py" "$G/packages/localtest/cases_watch5_cl612_r2.json" "$S/" || stop "copy"
pins=$(grep -E ' [ *](packages/watch_241_v5r2[.]py|packages/localtest/(fake_job_cl612[.]py|world_watch5_cl612_r3[.]py|cases_watch5_cl612_r2[.]json))$' \
       "$G/records/frozen_watch5_03/frozen.sha256" | sed -E 's# [ *](packages/localtest|packages)/#  #')
[ "$(printf '%s\n' "$pins" | grep -c .)" = 4 ] || stop "four pins"
( cd "$S" && printf '%s\n' "$pins" | sha256sum -c --strict --quiet - ) || stop "a copy is not the frozen file"
echo "WSL work=$S python=$(python3 --version 2>&1) started=$(date -Iseconds)"
inner='mount -t tmpfs tmpfs /home && mkdir -p /home/thsxw && mount -t tmpfs tmpfs /mnt && mkdir -p /mnt/harness && '
inner+='mount --bind "$0" /mnt/harness && mount -o remount,bind,ro /mnt/harness && mount -t tmpfs tmpfs /tmp && '
inner+='cd / && exec /usr/bin/python3 -I -B /mnt/harness/world_watch5_cl612_r3.py "$1"'
n=0
while read -r name; do
  n=$((n + 1))
  timeout 600 unshare -Urm --pid --fork --mount-proc sh -c "$inner" "$S" "$name" < /dev/null > "$REC/$name.obs.txt" 2> "$REC/$name.sandbox_stderr.txt"
  echo "case $n $name rc=$?"
done < <(python3 -I -B "$S/world_watch5_cl612_r3.py" --list)
( cd "$S" && printf '%s\n' "$pins" | sha256sum -c --strict --quiet - ) || { echo "STOP: a copied file changed"; exit 9; }
echo "WSL finished=$(date -Iseconds) cases=$n"
