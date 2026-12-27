#!/usr/bin/env bash
set -eu
nvidia-smi -i 1 --query-compute-apps=pid,used_memory --format=csv,noheader,nounits
date -Is
b=/home/thsxw/cl788
w="$b/wayformer_nuplan_policy31_runtime_cl1015/inputs_fit"
j="$b/wayformer_nuplan_policy31_fit_cl1019_a01"
o="$b/wayformer_nuplan_policy31_formal_20261211_a01/fits"
if tmux has-session -t wf31_cl1019_a01 2>/dev/null; then tmux list-panes -t wf31_cl1019_a01 -F 'WAIT_PANE #{pane_pid} #{pane_dead} #{pane_dead_status} #{pane_current_command}'; else echo WAIT_PANE_ABSENT; fi
if test -f "$w/CL1019_WAIT.log"; then tail -n 16 "$w/CL1019_WAIT.log"; fi
if test -f "$j/PID.json"; then printf 'PID_JSON '; cat "$j/PID.json"; echo; fi
if test -f "$j/stdout.ts.log"; then
  grep -E 'WF31_(ACCESS_SNAPSHOT_VERIFIED|ALL_FIT|.*RESERVATION|MODE_START|ACTUAL_FIT_TABLE_OPEN|MODE_PASS|MODE_FAILED)|Traceback|PermissionError|RuntimeError' "$j/stdout.ts.log" || true
fi
if test -f "$j/EXIT.json"; then printf 'EXIT_JSON '; cat "$j/EXIT.json"; echo; fi
if test -f "$o/FIT_COMPARISON_RECEIPT.json"; then printf 'FIT_COMPARISON_RECEIPT '; cat "$o/FIT_COMPARISON_RECEIPT.json"; echo; fi

