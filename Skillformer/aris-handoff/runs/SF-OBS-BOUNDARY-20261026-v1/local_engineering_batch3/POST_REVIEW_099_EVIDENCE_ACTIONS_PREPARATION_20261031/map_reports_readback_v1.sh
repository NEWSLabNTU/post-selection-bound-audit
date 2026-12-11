#!/bin/bash
# Command record only. Reads one already-PASS fixed report; never reruns map work.
set -eu

WORK=/mnt/disk1/thsxw/skillformer_obs_boundary_v1
city=${1-}
attempt=${2-}
expected_sha=${3-}
case "$city" in singapore|boston|pittsburgh|las_vegas) ;; *) exit 40 ;; esac
[[ "$attempt" =~ ^[1-9][0-9]*$ ]]
[[ "$expected_sha" =~ ^[0-9a-f]{64}$ ]]
REPORT="$WORK/runs/map_recheck_v4_${city}_attempt${attempt}/report.json"
test -r /proc/loadavg; test -r /proc/meminfo; test -r /proc/pressure/io
load1=$(awk 'NR==1 {print $1}' /proc/loadavg)
mem_kib=$(awk '$1=="MemAvailable:" {print $2}' /proc/meminfo)
io_some=$(awk '$1=="some" {for (i=2;i<=NF;i++) if ($i ~ /^avg60=/) {split($i,a,"="); print a[2]}}' /proc/pressure/io)
io_full=$(awk '$1=="full" {for (i=2;i<=NF;i++) if ($i ~ /^avg60=/) {split($i,a,"="); print a[2]}}' /proc/pressure/io)
test -n "$load1"; test -n "$mem_kib"; test -n "$io_some"; test -n "$io_full"
[[ "$load1" =~ ^[0-9]+(\.[0-9]+)?$ ]]; [[ "$mem_kib" =~ ^[0-9]+$ ]]
[[ "$io_some" =~ ^[0-9]+(\.[0-9]+)?$ ]]; [[ "$io_full" =~ ^[0-9]+(\.[0-9]+)?$ ]]
awk -v l="$load1" -v m="$mem_kib" -v s="$io_some" -v f="$io_full" \
  'BEGIN {exit !(l <= 24.0 && m >= 8388608 && s <= 10.0 && f <= 5.0)}'
test -f "$REPORT"; test ! -L "$REPORT"; test "$(realpath "$REPORT")" = "$REPORT"
test "$(stat -c %h "$REPORT")" -eq 1
size=$(stat -c %s "$REPORT")
test "$size" -gt 0; test "$size" -le 4194304
actual_sha=$(sha256sum "$REPORT" | awk '{print $1}')
test "$actual_sha" = "$expected_sha"
printf 'PREFLIGHT load1=%s mem_available_kib=%s io_some_avg60=%s io_full_avg60=%s\n' \
  "$load1" "$mem_kib" "$io_some" "$io_full"
printf 'SKILLFORMER_REPORT_V1 %s %s\n' "$actual_sha" "$size"
cat "$REPORT"
