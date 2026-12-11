#!/bin/bash
# Command record only. Do not run without separate user approval.
set -eu

WORK=/mnt/disk1/thsxw/skillformer_obs_boundary_v1
PARENT="$WORK/code/aris-handoff"
TARGET="$PARENT/tools_post091_v1"
PARTIAL="$TARGET.partial"
HELPER_SHA=fd4dd9f0fa9abf2055d28f546df89542a57c521929e394d96514f893cc2f7377
STAT_SHA=19f4238a5b6e62d0206ce92bd97e068b37063ab39e493c89f59ebc1974e66009
MAP_SHA=3d49d6ca618cb8552ef1d5508ab843d06ab442139324c8eafee33103bf4b4368

read_pressure() {
  test -r /proc/loadavg
  test -r /proc/meminfo
  test -r /proc/pressure/io
  load1=$(awk 'NR==1 {print $1}' /proc/loadavg)
  mem_kib=$(awk '$1=="MemAvailable:" {print $2}' /proc/meminfo)
  io_some=$(awk '$1=="some" {for (i=2;i<=NF;i++) if ($i ~ /^avg60=/) {split($i,a,"="); print a[2]}}' /proc/pressure/io)
  io_full=$(awk '$1=="full" {for (i=2;i<=NF;i++) if ($i ~ /^avg60=/) {split($i,a,"="); print a[2]}}' /proc/pressure/io)
  test -n "$load1"; test -n "$mem_kib"; test -n "$io_some"; test -n "$io_full"
  [[ "$load1" =~ ^[0-9]+(\.[0-9]+)?$ ]]
  [[ "$mem_kib" =~ ^[0-9]+$ ]]
  [[ "$io_some" =~ ^[0-9]+(\.[0-9]+)?$ ]]
  [[ "$io_full" =~ ^[0-9]+(\.[0-9]+)?$ ]]
  printf 'PREFLIGHT load1=%s mem_available_kib=%s io_some_avg60=%s io_full_avg60=%s\n' \
    "$load1" "$mem_kib" "$io_some" "$io_full"
  awk -v l="$load1" -v m="$mem_kib" -v s="$io_some" -v f="$io_full" \
    'BEGIN {exit !(l <= 24.0 && m >= 8388608 && s <= 10.0 && f <= 5.0)}'
}

check_partial() {
  name=$1
  expected=$2
  file="$PARTIAL/$name.partial"
  test -f "$file"; test ! -L "$file"; test "$(realpath "$file")" = "$file"
  test "$(stat -c %h "$file")" -eq 1
  test "$(sha256sum "$file" | awk '{print $1}')" = "$expected"
  test ! -e "$PARTIAL/$name"
  mv -n "$file" "$PARTIAL/$name"
  chmod 400 "$PARTIAL/$name"
}

read_pressure
test -d "$PARENT"; test ! -L "$PARENT"; test "$(realpath "$PARENT")" = "$PARENT"
test ! -e "$TARGET"
test -d "$PARTIAL"; test ! -L "$PARTIAL"; test "$(realpath "$PARTIAL")" = "$PARTIAL"
check_partial formal_frozen_parents_v1.py "$HELPER_SHA"
check_partial stat_parent_shards_v3.py "$STAT_SHA"
check_partial verify_server_parent_map_v4.py "$MAP_SHA"
mv -n "$PARTIAL" "$TARGET"
test -d "$TARGET"; test ! -L "$TARGET"; test "$(realpath "$TARGET")" = "$TARGET"
for item in \
  "formal_frozen_parents_v1.py:$HELPER_SHA" \
  "stat_parent_shards_v3.py:$STAT_SHA" \
  "verify_server_parent_map_v4.py:$MAP_SHA"
do
  name=${item%%:*}; expected=${item#*:}; file="$TARGET/$name"
  test -f "$file"; test ! -L "$file"; test "$(stat -c %h "$file")" -eq 1
  test "$(stat -c %a "$file")" = 400
  actual=$(sha256sum "$file" | awk '{print $1}')
  test "$actual" = "$expected"
  printf 'TOOL_READBACK path=%s sha256=%s hard_links=1 mode=400\n' "$file" "$actual"
done
printf 'TOOLS_UPLOAD_FINALIZED directory=%s\n' "$TARGET"
