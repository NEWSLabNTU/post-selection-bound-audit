#!/usr/bin/env bash
# CL602 local test, WSL side: checks the frozen list, copies the frozen hook, stop writer, stand-ins, cases and driver, plus the real
# decoded entry_env.py, entry_determinism.py and entry_stop.py (checked by SHA), into a new /tmp folder, and runs the driver once.
# Writes only that /tmp folder and the record folder; signals nothing; starts no process outside its own cases.
# usage: bash wsl_run_cl602.sh RECORD_NAME
set -u
set -C
G=/mnt/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261123_cl602
DEC=/mnt/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261123_cl574/records/decoded_01
stop() { echo "STOP: $*"; exit 3; }
case "$1" in ''|*/*|.*) stop "one plain record name";; esac
REC=$G/records/$1
mkdir "$REC" || stop "$REC exists"
( cd "$G" && sha256sum -c --strict --quiet records/frozen_local_01/frozen.sha256 ) || stop "a frozen file differs"
S=$(mktemp -d /tmp/cl602_local.XXXXXX) || stop "mktemp"
mkdir "$S/deploy" "$S/pkg" || stop "mkdir"
cp "$G/replay/usercustomize.py" "$G/replay/stop_after_epoch1.py" "$G/localtest/cases_cl602.json" "$G/localtest/run_local_cl602.py" "$S/" || stop "copy"
cp "$G/localtest/standin_entry/train_entry.py" "$G/localtest/standin_entry/entry_budget.py" "$S/deploy/" || stop "copy entry"
cp -r "$G/localtest/standin_pkg/torch" "$G/localtest/standin_pkg/pytorch_lightning" "$S/pkg/" || stop "copy pkg"
cp "$DEC/entry_env.py" "$DEC/entry_determinism.py" "$S/deploy/" || stop "copy decoded"
cp "$DEC/entry_stop.py" "$S/" || stop "copy entry_stop"
printf '%s\n' "9f2eff168408ab4be7d8c76fc34fa4ae418d4111f2946de1a64ff5c5f686c5e9  deploy/entry_env.py" \
  "62a54dc1960694a686407b3afe1a95d06b3d95ddeaae0b56e3bd4389ddb0ca5e  deploy/entry_determinism.py" \
  "6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9  entry_stop.py" | ( cd "$S" && sha256sum -c --strict --quiet - ) || stop "a decoded module is not the registered one"
( cd "$S" && sha256sum usercustomize.py stop_after_epoch1.py cases_cl602.json run_local_cl602.py deploy/train_entry.py deploy/entry_budget.py \
    deploy/entry_env.py deploy/entry_determinism.py entry_stop.py pkg/torch/__init__.py pkg/pytorch_lightning/__init__.py \
    pkg/pytorch_lightning/trainer/__init__.py pkg/pytorch_lightning/trainer/trainer.py ) > "$REC/copies.sha256"
echo "WSL work=$S python=$(/usr/bin/python3 --version 2>&1) started=$(date -Iseconds)"
cat "$REC/copies.sha256"
/usr/bin/python3 -I -B "$S/run_local_cl602.py" "$S"
c=$?
echo "WSL finished=$(date -Iseconds) rc=$c"
exit "$c"
