#!/usr/bin/env bash
# r2 (supersedes wsl_run_cmp_cl612.sh, which stays with its record cmp_local_01): the same two scripts (unchanged) with world_cmp_cl612_r2.py
# and cases_cmp_cl612_r2.json, against records/frozen_cmp_02; everything else as r1.
# CL612 local test of the two comparison scripts, WSL side: checks the frozen list, copies the frozen scripts, world and cases into a new
# /tmp folder, checks the copies, and runs each case once in its own namespace.  Writes only that /tmp folder and the new record folder.
# Same method as the CL587 local test r2.
# usage: bash wsl_run_cmp_cl612_r2.sh RECORD_NAME
set -u
set -C
G=/mnt/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261123_cl612
stop() { echo "STOP: $*"; exit 3; }
case "$1" in ''|*/*|.*) stop "one plain record name";; esac
REC=$G/records/$1
mkdir "$REC" || stop "$REC exists"
( cd "$G" && sha256sum -c --strict --quiet records/frozen_cmp_02/frozen.sha256 ) || stop "a frozen file differs"
S=$(mktemp -d /tmp/cl612_cmp.XXXXXX) || stop "mktemp"
cp "$G/script/cmp_v3v2_cl612_241.sh" "$G/script/cmp_smoke_cl612_241.sh" "$G/compare/localtest/world_cmp_cl612_r2.py" "$G/compare/localtest/cases_cmp_cl612_r2.json" "$S/" || stop "copy"
pins=$(grep -E ' [ *](script/cmp_(v3v2|smoke)_cl612_241[.]sh|compare/localtest/world_cmp_cl612_r2[.]py|compare/localtest/cases_cmp_cl612_r2[.]json)$' \
       "$G/records/frozen_cmp_02/frozen.sha256" | sed -E 's# [ *](script|compare/localtest)/#  #')
[ "$(printf '%s\n' "$pins" | grep -c .)" = 4 ] || stop "four pins"
( cd "$S" && printf '%s\n' "$pins" | sha256sum -c --strict --quiet - ) || stop "a copy is not the frozen file"
echo "WSL work=$S python=$(python3 --version 2>&1) bash=$BASH_VERSION started=$(date -Iseconds)"
inner='mount -t tmpfs tmpfs /home && mkdir -p /home/thsxw && mount -t tmpfs tmpfs /mnt && mkdir -p /mnt/harness && '
inner+='mount --bind "$0" /mnt/harness && mount -o remount,bind,ro /mnt/harness && '
inner+='mount -t tmpfs tmpfs /tmp && mount -t tmpfs tmpfs /var/tmp && mount -t tmpfs tmpfs /dev/shm && mount -t tmpfs tmpfs /run && '
inner+='mount -o remount,bind,ro / && cd / && exec /usr/bin/python3 -I -B /mnt/harness/world_cmp_cl612_r2.py "$1"'
n=0
while read -r name; do
  n=$((n + 1))
  timeout 900 unshare -Urm --pid --fork --mount-proc sh -c "$inner" "$S" "$name" < /dev/null > "$REC/$name.obs.txt" 2> "$REC/$name.sandbox_stderr.txt"
  echo "case $n $name rc=$?"
done < <(python3 -I -B "$S/world_cmp_cl612_r2.py" --list)
( cd "$S" && printf '%s\n' "$pins" | sha256sum -c --strict --quiet - ) || { echo "STOP: a copied file changed"; exit 9; }
echo "WSL finished=$(date -Iseconds) cases=$n"
