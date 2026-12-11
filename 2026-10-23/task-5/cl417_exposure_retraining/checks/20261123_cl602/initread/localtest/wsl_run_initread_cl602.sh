#!/usr/bin/env bash
# CL602 local test of the init-capture reader, WSL side: checks the frozen list, copies the frozen reader, world, cases, hook and stop writer
# into a new /tmp folder, checks the copies, and runs each case once in its own namespace.  Writes only that /tmp folder and the new record
# folder; signals nothing outside its namespaces.  Same method as the CL587 local test r2 (wsl_run_cl587_r2.sh).
# usage: bash wsl_run_initread_cl602.sh RECORD_NAME
set -u
set -C
G=/mnt/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261123_cl602
stop() { echo "STOP: $*"; exit 3; }
case "$1" in ''|*/*|.*) stop "one plain record name";; esac
REC=$G/records/$1
mkdir "$REC" || stop "$REC exists"
( cd "$G" && sha256sum -c --strict --quiet records/frozen_initread_01/frozen.sha256 ) || stop "a frozen file differs"
S=$(mktemp -d /tmp/cl602_initread.XXXXXX) || stop "mktemp"
cp "$G/script/read_init_capture_cl602_241.sh" "$G/initread/localtest/world_initread_cl602.py" "$G/initread/localtest/cases_initread_cl602.json" \
   "$G/replay/usercustomize.py" "$G/replay/stop_after_epoch1.py" "$S/" || stop "copy"
pins=$(grep -E ' [ *](script/read_init_capture_cl602_241[.]sh|initread/localtest/world_initread_cl602[.]py|initread/localtest/cases_initread_cl602[.]json|replay/usercustomize[.]py|replay/stop_after_epoch1[.]py)$' \
       "$G/records/frozen_initread_01/frozen.sha256" | sed -E 's# [ *](script|initread/localtest|replay)/#  #')
[ "$(printf '%s\n' "$pins" | grep -c .)" = 5 ] || stop "five pins"
( cd "$S" && printf '%s\n' "$pins" | sha256sum -c --strict --quiet - ) || stop "a copy is not the frozen file"
echo "WSL work=$S python=$(python3 --version 2>&1) bash=$BASH_VERSION started=$(date -Iseconds)"
inner='mount -t tmpfs tmpfs /home && mkdir -p /home/thsxw && mount -t tmpfs tmpfs /mnt && mkdir -p /mnt/harness && '
inner+='mount --bind "$0" /mnt/harness && mount -o remount,bind,ro /mnt/harness && '
inner+='mount -t tmpfs tmpfs /tmp && mount -t tmpfs tmpfs /var/tmp && mount -t tmpfs tmpfs /dev/shm && mount -t tmpfs tmpfs /run && '
inner+='mount -o remount,bind,ro / && cd / && exec /usr/bin/python3 -I -B /mnt/harness/world_initread_cl602.py "$1"'
n=0
while read -r name; do
  n=$((n + 1))
  timeout 400 unshare -Urm --pid --fork --mount-proc sh -c "$inner" "$S" "$name" < /dev/null > "$REC/$name.obs.txt" 2> "$REC/$name.sandbox_stderr.txt"
  echo "case $n $name rc=$?"
done < <(python3 -I -B "$S/world_initread_cl602.py" --list)
( cd "$S" && printf '%s\n' "$pins" | sha256sum -c --strict --quiet - ) || { echo "STOP: a copied file changed"; exit 9; }
echo "WSL finished=$(date -Iseconds) cases=$n"
