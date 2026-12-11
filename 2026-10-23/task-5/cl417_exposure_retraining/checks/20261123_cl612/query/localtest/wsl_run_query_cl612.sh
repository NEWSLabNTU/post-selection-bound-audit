#!/usr/bin/env bash
# CL612 local rehearsal of the source query, WSL side: checks the frozen list, copies the frozen script, world and cases into a new /tmp
# folder, checks the copies, runs the world once in its own namespace.  Writes only that /tmp folder and the new record file.
# usage: bash wsl_run_query_cl612.sh RECORD_NAME
set -u
set -C
G=/mnt/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261123_cl612
stop() { echo "STOP: $*"; exit 3; }
case "$1" in ''|*/*|.*) stop "one plain record name";; esac
REC=$G/records/$1
mkdir "$REC" || stop "$REC exists"
( cd "$G" && sha256sum -c --strict --quiet records/frozen_query_01/frozen.sha256 ) || stop "a frozen file differs"
S=$(mktemp -d /tmp/cl612_query.XXXXXX) || stop "mktemp"
cp "$G/script/query_sources_cl612_241.sh" "$G/query/localtest/world_query_cl612.py" "$G/query/localtest/cases_query_cl612.json" "$S/" || stop "copy"
pins=$(grep -E ' [ *](script/query_sources_cl612_241[.]sh|query/localtest/world_query_cl612[.]py|query/localtest/cases_query_cl612[.]json)$' \
       "$G/records/frozen_query_01/frozen.sha256" | sed -E 's# [ *](script|query/localtest)/#  #')
[ "$(printf '%s\n' "$pins" | grep -c .)" = 3 ] || stop "three pins"
( cd "$S" && printf '%s\n' "$pins" | sha256sum -c --strict --quiet - ) || stop "a copy is not the frozen file"
echo "WSL work=$S python=$(python3 --version 2>&1) bash=$BASH_VERSION started=$(date -Iseconds)"
inner='mount -t tmpfs tmpfs /home && mkdir -p /home/thsxw && mount -t tmpfs tmpfs /mnt && mkdir -p /mnt/harness && '
inner+='mount --bind "$0" /mnt/harness && mount -o remount,bind,ro /mnt/harness && '
inner+='mount -t tmpfs tmpfs /tmp && mount -t tmpfs tmpfs /var/tmp && mount -t tmpfs tmpfs /dev/shm && mount -t tmpfs tmpfs /run && '
inner+='mount -o remount,bind,ro / && cd / && exec /usr/bin/python3 -I -B /mnt/harness/world_query_cl612.py'
timeout 400 unshare -Urm --pid --fork --mount-proc sh -c "$inner" "$S" < /dev/null > "$REC/obs.txt" 2> "$REC/sandbox_stderr.txt"
echo "world rc=$?"
( cd "$S" && printf '%s\n' "$pins" | sha256sum -c --strict --quiet - ) || { echo "STOP: a copied file changed"; exit 9; }
echo "WSL finished=$(date -Iseconds)"
