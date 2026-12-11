#!/usr/bin/env bash
# CL543 R5: end one local process of this session by pid, with its descendants; nothing else.  Local only: no ssh, nothing on 142.
# usage: bash checks/s16_end_watcher_v3.sh inspect|end MSYS_PID WINPID SCRIPT ARGS STARTED_ISO LIMIT_ISO WORKDIR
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
first() { local v=; IFS= read -r v 2> /dev/null < "$1"; printf -v "$2" '%s' "$v"; }
HZ=$(getconf CLK_TCK)
BTIME=
while read -r key value; do if [ "$key" = btime ]; then BTIME=$value; fi; done < /proc/stat
ticks() {
  local line
  local -a f
  first "/proc/$1/stat" line
  read -r -a f <<< "$line"
  echo "${f[21]:-}"
}
born() {
  local t
  t=$(ticks "$1")
  [[ $t =~ ^[0-9]+$ && $BTIME =~ ^[0-9]+$ && $HZ =~ ^[1-9][0-9]*$ ]] || return 1
  echo $(( BTIME + t / HZ ))
}
show() {
  local q=$1 win pp line part c='' at=''
  local -a f
  first "/proc/$q/winpid" win
  first "/proc/$q/ppid" pp
  first "/proc/$q/stat" line
  read -r -a f <<< "$line"
  if [[ ${f[21]:-} =~ ^[0-9]+$ ]]; then printf -v at '%(%Y-%m-%dT%H:%M:%S%z)T' $(( BTIME + f[21] / HZ )); fi
  while IFS= read -r -d '' part; do c="$c$part "; done 2> /dev/null < "/proc/$q/cmdline"
  echo "PROC msys=$q winpid=$win parent=$pp start=$at cmd=[${c:0:200}]"
}
table() {
  local d
  echo "PROCESS_LIST_$1 $(date -Iseconds)"
  for d in /proc/[0-9]*; do show "${d##*/}"; done
  echo "PROCESS_LIST_$1_END"
}
descendants() {  # one snapshot of every parent and start, then the tree below $1
  local d pp q line again=1
  local -a f
  local -A parent=() since=() inside=()
  for d in /proc/[0-9]*; do
    first "$d/ppid" pp
    first "$d/stat" line
    read -r -a f <<< "$line"
    if [ -n "$pp" ] && [[ ${f[21]:-} =~ ^[0-9]+$ ]]; then parent[${d##*/}]=$pp; since[${d##*/}]=${f[21]}; fi
  done
  [ -n "${since[$1]:-}" ] || return 0
  inside[$1]=1
  while [ "$again" = 1 ]; do
    again=0
    for q in "${!parent[@]}"; do
      if [ -n "${inside[${parent[$q]}]:-}" ] && [ -z "${inside[$q]:-}" ] && [ "$q" != "$$" ] && [ "${since[$q]}" -ge "${since[${parent[$q]}]}" ]; then
        inside[$q]=1
        again=1
        echo "$q"
      fi
    done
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
