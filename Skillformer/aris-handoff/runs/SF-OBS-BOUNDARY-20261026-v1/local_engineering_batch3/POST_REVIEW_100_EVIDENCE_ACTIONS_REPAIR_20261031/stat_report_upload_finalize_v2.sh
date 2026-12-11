#!/bin/bash
# Command record only. Do not execute without a separate reviewed user approval.
set -eu

WORK=/mnt/disk1/thsxw/skillformer_obs_boundary_v1
attempt=${1-}
[[ "$attempt" =~ ^[1-9][0-9]*$ ]]
BASE="$WORK/evidence/full_stat_v3_attempt3_upload_attempt${attempt}"
PARTIAL="$BASE/stat_report.json.partial"
FINAL="$BASE/stat_report.json"
EXPECTED_SHA=b2de1b37e88bf7b2b3f3d4622d6c2e98a8a8f340114728c0d2cf0d17a46019d6
EXPECTED_BYTES=1093148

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
test -d "$BASE"; test ! -L "$BASE"; test "$(realpath "$BASE")" = "$BASE"
test -f "$PARTIAL"; test ! -L "$PARTIAL"; test "$(realpath "$PARTIAL")" = "$PARTIAL"
test "$(stat -c %h "$PARTIAL")" -eq 1
test "$(stat -c %s "$PARTIAL")" -eq "$EXPECTED_BYTES"
test "$(sha256sum "$PARTIAL" | awk '{print $1}')" = "$EXPECTED_SHA"
test ! -e "$FINAL"; test ! -L "$FINAL"
chmod 400 "$PARTIAL"
mv -n "$PARTIAL" "$FINAL"
test -f "$FINAL"; test ! -L "$FINAL"; test "$(realpath "$FINAL")" = "$FINAL"
test "$(stat -c %h "$FINAL")" -eq 1
test "$(stat -c %a "$FINAL")" = 400
test "$(stat -c %s "$FINAL")" -eq "$EXPECTED_BYTES"
test "$(sha256sum "$FINAL" | awk '{print $1}')" = "$EXPECTED_SHA"
printf 'STAT_REPORT_UPLOAD_FINAL attempt=%s path=%s sha256=%s bytes=%s mode=%s nlink=%s\n' \
  "$attempt" "$FINAL" "$EXPECTED_SHA" "$EXPECTED_BYTES" "$(stat -c %a "$FINAL")" "$(stat -c %h "$FINAL")"
