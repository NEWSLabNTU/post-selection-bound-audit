#!/bin/bash
# Command record only. Do not run without separate user approval.
set -eu

WORK=/mnt/disk1/thsxw/skillformer_obs_boundary_v1
TOOLS="$WORK/code/aris-handoff/tools"
TARGET="$TOOLS/formal_data_load_v6.py"
PARTIAL="$TARGET.partial"
LOADER_SHA=fad526dd182859e6d8b64a95b4ff10d08fc3977329372cb929aa4da54893e5c2

read_pressure() {
  label=$1
  test -r /proc/loadavg
  test -r /proc/meminfo
  test -r /proc/pressure/io
  load1=$(awk 'NR==1 {print $1}' /proc/loadavg)
  mem_kib=$(awk '$1=="MemAvailable:" {print $2}' /proc/meminfo)
  io_some=$(awk '$1=="some" {for (i=2;i<=NF;i++) if ($i ~ /^avg60=/) {split($i,a,"="); print a[2]}}' /proc/pressure/io)
  io_full=$(awk '$1=="full" {for (i=2;i<=NF;i++) if ($i ~ /^avg60=/) {split($i,a,"="); print a[2]}}' /proc/pressure/io)
  test -n "$load1"
  test -n "$mem_kib"
  test -n "$io_some"
  test -n "$io_full"
  printf '%s load1=%s mem_available_kib=%s io_some_avg60=%s io_full_avg60=%s\n' \
    "$label" "$load1" "$mem_kib" "$io_some" "$io_full"
}

preflight=$(read_pressure PREFLIGHT)
printf '%s\n' "$preflight"
load1=$(printf '%s\n' "$preflight" | sed -n 's/.*load1=\([^ ]*\).*/\1/p')
mem_kib=$(printf '%s\n' "$preflight" | sed -n 's/.*mem_available_kib=\([^ ]*\).*/\1/p')
io_some=$(printf '%s\n' "$preflight" | sed -n 's/.*io_some_avg60=\([^ ]*\).*/\1/p')
io_full=$(printf '%s\n' "$preflight" | sed -n 's/.*io_full_avg60=\([^ ]*\).*/\1/p')
test -n "$load1"
test -n "$mem_kib"
test -n "$io_some"
test -n "$io_full"
[[ "$load1" =~ ^[0-9]+(\.[0-9]+)?$ ]]
[[ "$mem_kib" =~ ^[0-9]+$ ]]
[[ "$io_some" =~ ^[0-9]+(\.[0-9]+)?$ ]]
[[ "$io_full" =~ ^[0-9]+(\.[0-9]+)?$ ]]
awk -v l="$load1" -v m="$mem_kib" -v s="$io_some" -v f="$io_full" \
  'BEGIN {exit !(l <= 24.0 && m >= 8388608 && s <= 10.0 && f <= 5.0)}'

test -d "$TOOLS"
test ! -L "$TOOLS"
test "$(realpath "$TOOLS")" = "$TOOLS"
test ! -e "$TARGET"
test -f "$PARTIAL"
test ! -L "$PARTIAL"
test "$(stat -c %h "$PARTIAL")" -eq 1
test "$(sha256sum "$PARTIAL" | awk '{print $1}')" = "$LOADER_SHA"
chmod 400 "$PARTIAL"
mv -- "$PARTIAL" "$TARGET"
test -f "$TARGET"
test ! -L "$TARGET"
test "$(stat -c %h "$TARGET")" -eq 1
test "$(stat -c %a "$TARGET")" = 400
test "$(sha256sum "$TARGET" | awk '{print $1}')" = "$LOADER_SHA"
printf 'LOADER_V6_UPLOAD_FINALIZED path=%s sha256=%s mode=400 hardlinks=1\n' "$TARGET" "$LOADER_SHA"
