#!/usr/bin/env bash
# Same tracker for a formal draft and synthetic positive/duplicate rehearsal.
set -eu
test "$#" -ge 4
O=$1; A=$2; L=$3; PY=$4; shift 4
test "$#" -gt 0
test -d "$O"; test -f "$A"
test ! -e "$L"
line=$(sha256sum -- "$A")
H="${line%% *}"
CLAIM="$O/authority_${H}.claimed"
if ( set -C; printf '%s\n' "$L" >"$CLAIM" ) 2>/dev/null; then
 printf 'CL1083_TOKEN_ACQUIRED %s\n' "$H"
else
 printf 'CL1083_TOKEN_EXISTS_REFUSED_BEFORE_ENTRY %s\n' "$H" >&2
 exit 73
fi
mkdir -- "$L"
{
 date -Is; nvidia-smi; uptime; free -b; df -B1 /home
 printf 'COMMAND'; printf ' %q' "$@"; printf '\n'
 printf 'PYTHON='; readlink -f -- "$PY"
 printf 'STDOUT=%s\nSTDERR=%s\nRETURN=%s\n' "$L/stdout.txt" "$L/stderr.txt" "$L/exit_code.txt"
 printf 'requested nice=19 threads=4 CUDA_VISIBLE_DEVICES=empty\n'
} >"$L/environment.txt"
nohup setsid bash -c 'log=$1; shift; set +e; "$@"; rc=$?; printf "%s\n" "$rc" >"$log/exit_code.tmp"; mv -- "$log/exit_code.tmp" "$log/exit_code.txt"; exit "$rc"' sh "$L" "$@" </dev/null >"$L/stdout.txt" 2>"$L/stderr.txt" &
printf 'CL1083_DETACHED_PID %s log=%s\n' "$!" "$L"

