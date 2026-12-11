#!/usr/bin/env bash
# CL543 R5: end one local process of this session by pid, with its descendants; nothing else.  Local only: no ssh, nothing on 142.
# usage: bash checks/s16_end_watcher_v1.sh inspect|end MSYS_PID WINPID SCRIPT ARGS STARTED_ISO LIMIT_ISO WORKDIR
#   inspect  prints command line, parent, start time, working directory, descendants and the process list; ends nothing
#   end      repeats every condition, then sends one TERM to the pid and one to each descendant that was listed; never escalates
# The target is this session's instance only if ALL hold: the msys pid maps to that Windows pid; command line "bash SCRIPT ARGS";
# working directory WORKDIR; started within 10 s of the recorded STARTED_ISO and before LIMIT_ISO.
# Source of the readings: Git Bash's own /proc (no WMI, no PowerShell).
# exit 0 IDENTITY_OK / ENDED;  3 REFUSED, nothing signalled;  4 NOT_CONFIRMED after a signal: report.
MODE=$1
P=$2
WIN=$3
SCRIPT=$4
ARGS=$5
STARTED=$6
LIMIT=$7
DIR=$8

refuse() { echo "REFUSED $*"; exit 3; }
ticks() { awk '{print $22}' "/proc/$1/stat" 2> /dev/null; }
born() {
  local t b hz
  t=$(ticks "$1")
  b=$(awk '/^btime /{print $2}' /proc/stat)
  hz=$(getconf CLK_TCK)
  [[ $t =~ ^[0-9]+$ && $b =~ ^[0-9]+$ && $hz =~ ^[1-9][0-9]*$ ]] || return 1
  echo $(( b + t / hz ))
}
show() {
  local q=$1 e
  e=$(born "$q")
  echo "PROC msys=$q winpid=$(cat "/proc/$q/winpid" 2> /dev/null) parent=$(cat "/proc/$q/ppid" 2> /dev/null) start=$([ -n "$e" ] && date -Iseconds -d "@$e") cmd=[$(tr '\0' ' ' < "/proc/$q/cmdline" 2> /dev/null | cut -c1-200)]"
}
table() {
  local d
  echo "PROCESS_LIST_$1 $(date -Iseconds)"
  for d in /proc/[0-9]*; do show "${d##*/}"; done
  echo "PROCESS_LIST_$1_END"
}
descendants() {
  local d q
  for d in /proc/[0-9]*; do
    q=${d##*/}
    if [ "$(cat "$d/ppid" 2> /dev/null)" = "$1" ] && [ "$q" != "$$" ]; then
      echo "$q"
      descendants "$q"
    fi
  done
}

main() {
  set -u -o pipefail
  [ "$MODE" = inspect ] || [ "$MODE" = end ] || refuse "unknown mode"
  [[ $P =~ ^[0-9]+$ ]] && [ -d "/proc/$P" ] || refuse "no process $P"
  echo "NOW $(date -Iseconds)"
  echo "TARGET"
  show "$P"
  echo "TARGET_CWD $(readlink "/proc/$P/cwd")"
  echo "TARGET_PARENT"
  local pp e cmd
  pp=$(cat "/proc/$P/ppid")
  if [ -d "/proc/$pp" ]; then show "$pp"; else echo "PROC msys=$pp is gone (orphaned)"; fi

  [ "$(cat "/proc/$P/winpid")" = "$WIN" ] || refuse "Windows pid differs"
  cmd=$(tr '\0' ' ' < "/proc/$P/cmdline")
  case "$cmd" in
    "bash $SCRIPT $ARGS "|*/"bash $SCRIPT $ARGS "|*/"bash.exe $SCRIPT $ARGS ") ;;
    *) refuse "command line differs" ;;
  esac
  [ "$(readlink "/proc/$P/cwd")" = "$DIR" ] || refuse "working directory differs"
  e=$(born "$P") || refuse "start time unreadable"
  local rec lim d
  rec=$(date -d "$STARTED" +%s) || refuse "recorded start unreadable"
  lim=$(date -d "$LIMIT" +%s) || refuse "limit unreadable"
  d=$(( e - rec ))
  [ "${d#-}" -le 10 ] || refuse "start differs from the recorded one by $d s"
  [ "$e" -lt "$lim" ] || refuse "started after the limit"

  local -a kids=() kt=()
  local q mine
  mine=$(ticks "$P")
  for q in $(descendants "$P"); do
    if [ -d "/proc/$q" ]; then
      echo "DESCENDANT"
      show "$q"
      kids+=("$q")
      kt+=("$(ticks "$q")")
    fi
  done
  table BEFORE
  if [ "$MODE" = inspect ]; then echo "IDENTITY_OK pid=$P winpid=$WIN descendants=${#kids[@]}"; exit 0; fi

  [ "$(ticks "$P")" = "$mine" ] && [ "$(cat "/proc/$P/winpid")" = "$WIN" ] || refuse "the process changed"
  echo "SIGNAL TERM $P"
  kill -TERM "$P" || { echo "NOT_CONFIRMED signal to $P failed"; exit 4; }
  local i
  for i in "${!kids[@]}"; do
    q=${kids[$i]}
    if [ -d "/proc/$q" ] && [ "$(ticks "$q")" = "${kt[$i]}" ]; then
      echo "SIGNAL TERM $q"
      kill -TERM "$q" || echo "signal to $q failed (it may have ended)"
    fi
  done
  local left n
  for n in {1..20}; do
    left=
    if [ -d "/proc/$P" ] && [ "$(ticks "$P")" = "$mine" ]; then left=$P; fi
    for i in "${!kids[@]}"; do
      q=${kids[$i]}
      if [ -d "/proc/$q" ] && [ "$(ticks "$q")" = "${kt[$i]}" ]; then left="$left $q"; fi
    done
    [ -z "$left" ] && break
    sleep 0.5
  done
  table AFTER
  if [ -n "$left" ]; then echo "NOT_CONFIRMED still there: $left"; exit 4; fi
  echo "ENDED pid=$P winpid=$WIN descendants=${#kids[@]} $(date -Iseconds)"
}

main
