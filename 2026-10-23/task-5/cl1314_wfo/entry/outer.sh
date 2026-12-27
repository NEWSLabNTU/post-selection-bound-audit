#!/bin/bash
# Only the PC-controlled one-shot dispatch passes the two authenticated digests.
set -eu
umask 077
ulimit -c 0
tmux -L WFO1307a01 set-option -w -t "$TMUX_PANE" remain-on-exit on
cd /home/thsxw/WF-O-CL1307-a01.entry
[[ "$1" =~ ^[0-9a-f]{64}$ && "$2" =~ ^[0-9a-f]{64}$ ]]
test "$(sha256sum FILES.json | cut -d' ' -f1)" = "$1"
test "$(sha256sum /home/thsxw/WF-O-CL1307-a01.grant.json | cut -d' ' -f1)" = "$2"
export CUDA_VISIBLE_DEVICES='' CUDA_DEVICE_ORDER=PCI_BUS_ID CUBLAS_WORKSPACE_CONFIG=:4096:8
export PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0
printf 'OUTER_START %s %s\n' "$(date -Is)" "$$"
rc=0
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -s /home/thsxw/WF-O-CL1307-a01.entry/run.py "$1" "$2" </dev/null 2>/dev/null || rc=$?
printf 'RAW_OUTER_EXIT %s %s\n' "$rc" "$(date -Is)"
exit "$rc"
