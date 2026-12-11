#!/bin/bash
# Command record only. Creates one new city attempt directory; no DB/map read.
set -eu

WORK=/mnt/disk1/thsxw/skillformer_obs_boundary_v1
city=${1-}
attempt=${2-}
case "$city" in singapore|boston|pittsburgh|las_vegas) ;; *) exit 40 ;; esac
[[ "$attempt" =~ ^[1-9][0-9]*$ ]]
RUN="$WORK/runs/map_recheck_v4_${city}_attempt${attempt}"

read_pressure() {
  test -r /proc/loadavg; test -r /proc/meminfo; test -r /proc/pressure/io
  load1=$(awk 'NR==1 {print $1}' /proc/loadavg)
  mem_kib=$(awk '$1=="MemAvailable:" {print $2}' /proc/meminfo)
  io_some=$(awk '$1=="some" {for (i=2;i<=NF;i++) if ($i ~ /^avg60=/) {split($i,a,"="); print a[2]}}' /proc/pressure/io)
  io_full=$(awk '$1=="full" {for (i=2;i<=NF;i++) if ($i ~ /^avg60=/) {split($i,a,"="); print a[2]}}' /proc/pressure/io)
  test -n "$load1"; test -n "$mem_kib"; test -n "$io_some"; test -n "$io_full"
  [[ "$load1" =~ ^[0-9]+(\.[0-9]+)?$ ]]; [[ "$mem_kib" =~ ^[0-9]+$ ]]
  [[ "$io_some" =~ ^[0-9]+(\.[0-9]+)?$ ]]; [[ "$io_full" =~ ^[0-9]+(\.[0-9]+)?$ ]]
  printf 'PREFLIGHT load1=%s mem_available_kib=%s io_some_avg60=%s io_full_avg60=%s\n' \
    "$load1" "$mem_kib" "$io_some" "$io_full"
  awk -v l="$load1" -v m="$mem_kib" -v s="$io_some" -v f="$io_full" \
    'BEGIN {exit !(l <= 24.0 && m >= 8388608 && s <= 10.0 && f <= 5.0)}'
}

read_pressure
test -d "$WORK"; test ! -L "$WORK"; test "$(realpath "$WORK")" = "$WORK"
test -d "$WORK/runs"; test ! -L "$WORK/runs"; test "$(realpath "$WORK/runs")" = "$WORK/runs"
test ! -e "$RUN"; test ! -L "$RUN"
umask 077
mkdir -m 700 "$RUN"
test ! -e "$RUN/request.json.partial"; test ! -e "$RUN/request.json"
printf 'MAP_RECHECK_PREPARED city=%s attempt=%s run=%s\n' "$city" "$attempt" "$RUN"
