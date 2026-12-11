#!/bin/bash
# Command record only. Do not run without a separate user approval.
set -eu

WORK=/mnt/disk1/thsxw/skillformer_obs_boundary_v1
TARGET="$WORK/tools/first_d0_gate_v1"
STAT_SHA=ed99714ad643f5866a41b4e6ffe2692fcda7b9a0b90b80a619d188f815308f32
MAP_SHA=c3a1c744f05646bb5dacea5f9e16c9f94408782b21651a5e0709822f81676294
SUPERVISOR_SHA=cb9c70905eebe0176c966a24aa8082629b906b53b275eeac4029a45c32bc279f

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
test -d "$WORK/tools"
test ! -L "$WORK/tools"
test "$(realpath "$WORK/tools")" = "$WORK/tools"
test -d "$TARGET"
test ! -L "$TARGET"
test "$(realpath "$TARGET")" = "$TARGET"

check_partial() {
  name=$1
  expected=$2
  partial="$TARGET/$name.partial"
  final="$TARGET/$name"
  test -f "$partial"
  test ! -L "$partial"
  test "$(realpath "$partial")" = "$partial"
  test "$(stat -c %h "$partial")" -eq 1
  test ! -e "$final"
  actual=$(sha256sum "$partial" | awk '{print $1}')
  test "$actual" = "$expected"
}

check_partial stat_first_d0_shards_v1.py "$STAT_SHA"
check_partial verify_server_parent_map_v2.py "$MAP_SHA"
check_partial proc_io_supervisor_v4.py "$SUPERVISOR_SHA"

mv -n "$TARGET/stat_first_d0_shards_v1.py.partial" "$TARGET/stat_first_d0_shards_v1.py"
mv -n "$TARGET/verify_server_parent_map_v2.py.partial" "$TARGET/verify_server_parent_map_v2.py"
mv -n "$TARGET/proc_io_supervisor_v4.py.partial" "$TARGET/proc_io_supervisor_v4.py"
chmod 400 \
  "$TARGET/stat_first_d0_shards_v1.py" \
  "$TARGET/verify_server_parent_map_v2.py" \
  "$TARGET/proc_io_supervisor_v4.py"

RECEIPT="$TARGET/UPLOAD_READBACK_V1.txt"
test ! -e "$RECEIPT"
test ! -e "$RECEIPT.pending"
umask 077
{
  printf 'schema=skillformer_first_d0_tool_upload_readback_v1\n'
  printf 'load1=%s\nmem_available_kib=%s\nio_some_avg60=%s\nio_full_avg60=%s\n' \
    "$load1" "$mem_kib" "$io_some" "$io_full"
  sha256sum \
    "$TARGET/stat_first_d0_shards_v1.py" \
    "$TARGET/verify_server_parent_map_v2.py" \
    "$TARGET/proc_io_supervisor_v4.py"
  stat -c 'identity=%n size=%s mtime_epoch_s=%Y inode=%i hard_links=%h mode=%a' \
    "$TARGET/stat_first_d0_shards_v1.py" \
    "$TARGET/verify_server_parent_map_v2.py" \
    "$TARGET/proc_io_supervisor_v4.py"
} > "$RECEIPT.pending"
chmod 400 "$RECEIPT.pending"
mv -n "$RECEIPT.pending" "$RECEIPT"
cat "$RECEIPT"
sha256sum "$RECEIPT"
