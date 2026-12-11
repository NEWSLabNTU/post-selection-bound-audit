#!/bin/bash
# Command record only. Do not run without a separate user approval.
set -eu

WORK=/mnt/disk1/thsxw/skillformer_obs_boundary_v1
TOOLS="$WORK/tools"
TARGET="$TOOLS/first_d0_gate_v1"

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
printf 'PREFLIGHT load1=%s mem_available_kib=%s io_some_avg60=%s io_full_avg60=%s\n' \
  "$load1" "$mem_kib" "$io_some" "$io_full"
awk -v l="$load1" -v m="$mem_kib" -v s="$io_some" -v f="$io_full" \
  'BEGIN {exit !(l <= 24.0 && m >= 8388608 && s <= 10.0 && f <= 5.0)}'

test -d "$WORK"
test ! -L "$WORK"
test "$(realpath "$WORK")" = "$WORK"
test -w "$WORK"
test ! -e "$TARGET"
umask 077
if test -e "$TOOLS"; then
  test -d "$TOOLS"
  test ! -L "$TOOLS"
  test "$(realpath "$TOOLS")" = "$TOOLS"
else
  mkdir -m 700 "$TOOLS"
fi
mkdir -m 700 "$TARGET"
printf 'UPLOAD_TARGET_PREPARED %s\n' "$TARGET"
