#!/usr/bin/env bash
# DIAGNOSTIC r2 (note 02 B): as diag_run_watch5_cl612.sh, running diag_world_watch5_cl612_r2.py (adds the signal masks of the left pid).
# DIAGNOSTIC (note 02 B): run diag_world_watch5_cl612.py once for scenario happy_path, in the same namespace set-up as wsl_run_watch5_cl612.sh,
# with the frozen watcher, fake job and cases (checked against records/frozen_watch5_01).  Writes only a new /tmp folder and the record.
# usage: bash diag_run_watch5_cl612.sh RECORD_NAME
set -u
set -C
G=/mnt/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261123_cl612
stop() { echo "STOP: $*"; exit 3; }
case "$1" in ''|*/*|.*) stop "one plain record name";; esac
REC=$G/records/$1
mkdir "$REC" || stop "$REC exists"
( cd "$G" && sha256sum -c --strict --quiet records/frozen_watch5_01/frozen.sha256 ) || stop "a frozen file differs"
S=$(mktemp -d /tmp/cl612_watch5_diag.XXXXXX) || stop "mktemp"
cp "$G/packages/watch_241_v5.py" "$G/packages/localtest/fake_job_cl612.py" "$G/packages/localtest/diag_world_watch5_cl612_r2.py" "$G/packages/localtest/cases_watch5_cl612.json" "$S/" || stop "copy"
sha256sum "$S"/* > "$REC/copies.sha256"
inner='mount -t tmpfs tmpfs /home && mkdir -p /home/thsxw && mount -t tmpfs tmpfs /mnt && mkdir -p /mnt/harness && '
inner+='mount --bind "$0" /mnt/harness && mount -o remount,bind,ro /mnt/harness && mount -t tmpfs tmpfs /tmp && '
inner+='cd / && exec /usr/bin/python3 -I -B /mnt/harness/diag_world_watch5_cl612_r2.py "$1"'
timeout 600 unshare -Urm --pid --fork --mount-proc sh -c "$inner" "$S" happy_path < /dev/null > "$REC/happy_path.diag.txt" 2> "$REC/happy_path.stderr.txt"
echo "diag rc=$?"
