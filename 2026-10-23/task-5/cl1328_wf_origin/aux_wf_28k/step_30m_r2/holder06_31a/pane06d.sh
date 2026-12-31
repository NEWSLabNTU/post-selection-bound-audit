#!/bin/bash
nvidia-smi --help </dev/null >/dev/null 2>&1 || { printf '%s\n' HOLD; exit 75; }
set -euo pipefail
umask 077
ulimit -c 0
exec 2>/dev/null
trap 'printf "%s\n" HOLD' EXIT
[[ "$(hostname)" == newslab-server-241 && "$(id -u)" == 1000090 && "$(id -un)" == thsxw ]]
row=$(/usr/bin/tmux -N display-message -p -t '=WF-W06-K:' '#{session_name}:#{session_windows}:#{window_panes}:#{session_created}:#{window_created}:#{m:*once/W06-K.outer*,#{pane_start_command}}:#{m:*batch_m.pyz*,#{pane_start_command}}:#{pane_dead}:#{pane_dead_status}:#{?pane_dead_signal,1,}' </dev/null)
[[ $row =~ ^WF-W06-K:1:1:([1-9][0-9]{9}):([1-9][0-9]{9})?:1:1:([01]):([0-9]{1,3})?:(1?)$ ]] || exit 75
s=${BASH_REMATCH[1]} w=${BASH_REMATCH[2]} dead=${BASH_REMATCH[3]} status=${BASH_REMATCH[4]} signal=${BASH_REMATCH[5]}
(( s >= 1798665263 && s <= 1798665334 )) || exit 75
[[ -z $w ]] || (( w >= 1798665263 && w <= 1798665334 )) || exit 75
[[ $dead == 1 || -z $status$signal ]] || exit 75
trap - EXIT
printf 'pane_dead=%s pane_dead_status=%s%s\n' "$dead" "$status" "${signal:+ signal=true}"
