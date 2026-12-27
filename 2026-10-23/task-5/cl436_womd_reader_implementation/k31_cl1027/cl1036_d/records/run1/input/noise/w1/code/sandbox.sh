#!/bin/bash
# CL308 confined worker launcher (synthetic stand-in of the pinned sandbox.sh layout).
set -euo pipefail
T=/synthetic/cl308
MODE="$1"; shift
ENVD=/synthetic/env
LEDGER=D:/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/k31_cl1027/cl1036_d/records/run1/input/formal
TRAIN=/synthetic
CK6=$TRAIN/s20261006/epoch=100.ckpt
CK7=$TRAIN/s20261007/epoch=100.ckpt
CF6=$TRAIN/configs/womd-s20261006-v2.json
CF7=$TRAIN/configs/womd-s20261007-v2.json
A=(--unshare-all --new-session --die-with-parent --cap-drop ALL --clearenv
   --ro-bind /usr /usr --ro-bind "$ENVD" "$ENVD"
   --ro-bind "$LEDGER/ledger_20261006" "$LEDGER/ledger_20261006" --ro-bind "$LEDGER/ledger_20261007" "$LEDGER/ledger_20261007"
   --ro-bind "$CK6" "$CK6" --ro-bind "$CK7" "$CK7" --ro-bind "$CF6" "$CF6" --ro-bind "$CF7" "$CF7"
   --ro-bind "$T/code" "$T/code" --bind "$T/work" "$T/work"
   --setenv USER thsxw --setenv LOGNAME thsxw
   --chdir "$T/work")
exec bwrap "${A[@]}" "$ENVD/bin/python" "$@"
