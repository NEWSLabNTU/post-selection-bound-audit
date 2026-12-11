#!/usr/bin/env bash
# CL543 R5, diagnostic after the failed stand-in rehearsal: raw values of Git Bash's own process table.  Read-only: signals nothing, judges nothing.
# Uses bash's built-in reads (no fork per field), so that it also shows how many processes the slow script walked.
# usage: bash checks/s16_local_proc_list_v1.sh
read_first() { local v=; IFS= read -r v 2> /dev/null < "$1"; printf -v "$2" '%s' "$v"; }
T0=$SECONDS
echo "NOW $(date -Iseconds) self=$$ CLK_TCK=$(getconf CLK_TCK)"
while read -r key value; do
  if [ "$key" = btime ]; then echo "BTIME $value"; fi
done < /proc/stat
n=0
for d in /proc/[0-9]*; do
  [ -r "$d/stat" ] || continue
  read_first "$d/winpid" win
  read_first "$d/ppid" pp
  read_first "$d/stat" st
  cmd=
  while IFS= read -r -d '' part; do cmd="$cmd$part "; done 2> /dev/null < "$d/cmdline"
  read -r -a f <<< "$st"
  echo "PROC msys=${d##*/} winpid=$win parent=$pp start_ticks=${f[21]:-} cmd=[${cmd:0:170}]"
  n=$((n + 1))
done
echo "PROC_COUNT $n seconds=$((SECONDS - T0))"
echo "END_LOCAL_PROC_LIST"
