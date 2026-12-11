#!/bin/bash
# Command record only. Do not run without separate user approval.
set -eu

WORK=/mnt/disk1/thsxw/skillformer_obs_boundary_v1
PARENT="$WORK/requests"
TARGET="$PARENT/full_stat_v3_20261031"
PARTIAL="$TARGET.partial"
REQUEST_SHA=098d537442ecb117abe9461a546e59bff1049a0f552d6a4aebd6374c22c01647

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
test -d "$PARENT"; test ! -L "$PARENT"; test "$(realpath "$PARENT")" = "$PARENT"
test ! -e "$TARGET"
test -d "$PARTIAL"; test ! -L "$PARTIAL"; test "$(realpath "$PARTIAL")" = "$PARTIAL"
SOURCE="$PARTIAL/request.json.partial"
test -f "$SOURCE"; test ! -L "$SOURCE"; test "$(stat -c %h "$SOURCE")" -eq 1
test "$(sha256sum "$SOURCE" | awk '{print $1}')" = "$REQUEST_SHA"
test ! -e "$PARTIAL/request.json"
mv -n "$SOURCE" "$PARTIAL/request.json"
chmod 400 "$PARTIAL/request.json"
mv -n "$PARTIAL" "$TARGET"
FILE="$TARGET/request.json"
test -f "$FILE"; test ! -L "$FILE"; test "$(realpath "$FILE")" = "$FILE"
test "$(stat -c %h "$FILE")" -eq 1; test "$(stat -c %a "$FILE")" = 400
actual=$(sha256sum "$FILE" | awk '{print $1}')
test "$actual" = "$REQUEST_SHA"
printf 'FULL_STAT_REQUEST_READBACK path=%s sha256=%s size=%s hard_links=1 mode=400\n' \
  "$FILE" "$actual" "$(stat -c %s "$FILE")"
