#!/bin/bash
# Command record only. Metadata-only; do not run without separate user approval.
set -eu

WORK=/mnt/disk1/thsxw/skillformer_obs_boundary_v1
TOOLS="$WORK/code/aris-handoff/tools_post091_v1"
TOOL="$TOOLS/stat_parent_shards_v3.py"
HELPER="$TOOLS/formal_frozen_parents_v1.py"
REQUEST="$WORK/requests/full_stat_v3_20261031/request.json"
PARENTS="$WORK/code/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/roles/role_allocation_run03/parents.csv"
PYTHON="$WORK/env/sf_server_cu128/bin/python"
TOOL_SHA=19f4238a5b6e62d0206ce92bd97e068b37063ab39e493c89f59ebc1974e66009
HELPER_SHA=fd4dd9f0fa9abf2055d28f546df89542a57c521929e394d96514f893cc2f7377
REQUEST_SHA=098d537442ecb117abe9461a546e59bff1049a0f552d6a4aebd6374c22c01647
PARENTS_SHA=ff525b696b2e1cae5876a0576ba560f8c578712e47b5f44ac4bcf67b1424b4ca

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
    "$load1" "$mem_kib" "$io_some" "$io_full" >&2
  awk -v l="$load1" -v m="$mem_kib" -v s="$io_some" -v f="$io_full" \
    'BEGIN {exit !(l <= 24.0 && m >= 8388608 && s <= 10.0 && f <= 5.0)}'
}

check_file() {
  file=$1; expected=$2
  test -f "$file"; test ! -L "$file"; test "$(realpath "$file")" = "$file"
  test "$(stat -c %h "$file")" -eq 1
  test "$(sha256sum "$file" | awk '{print $1}')" = "$expected"
}

read_pressure
test -d "$WORK"; test ! -L "$WORK"; test "$(realpath "$WORK")" = "$WORK"
test -d "$TOOLS"; test ! -L "$TOOLS"; test "$(realpath "$TOOLS")" = "$TOOLS"
check_file "$TOOL" "$TOOL_SHA"
check_file "$HELPER" "$HELPER_SHA"
check_file "$REQUEST" "$REQUEST_SHA"
check_file "$PARENTS" "$PARENTS_SHA"
test -x "$PYTHON"
case "$(realpath "$PYTHON")" in "$WORK"/env/sf_server_cu128/*) ;; *) exit 44 ;; esac

# No -I: the adjacent helper must remain importable.  -E -s -B are mandatory.
exec /usr/bin/choom -n 1000 -- \
  "$PYTHON" -E -s -B "$TOOL" "$REQUEST" "$REQUEST_SHA"
