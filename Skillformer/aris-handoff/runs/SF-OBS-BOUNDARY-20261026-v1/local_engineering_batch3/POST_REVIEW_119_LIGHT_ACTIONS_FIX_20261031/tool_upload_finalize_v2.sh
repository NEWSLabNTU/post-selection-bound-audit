#!/bin/bash
# Command record only. Do not execute without a separate reviewed user approval.
set -eu

WORK=/mnt/disk1/thsxw/skillformer_obs_boundary_v1
TARGET="$WORK/tools/scaleout_v2"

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

finalize_one() {
  name=$1; expected=$2
  partial="$TARGET/$name.partial"; final="$TARGET/$name"
  test -f "$partial"; test ! -L "$partial"; test "$(stat -c %h "$partial")" -eq 1
  test "$(sha256sum "$partial" | awk '{print $1}')" = "$expected"
  test ! -e "$final"; test ! -L "$final"
  chmod 400 "$partial"
  mv -n "$partial" "$final"
  test -f "$final"; test ! -L "$final"; test "$(stat -c %h "$final")" -eq 1
  test "$(stat -c %a "$final")" = 400
  test "$(sha256sum "$final" | awk '{print $1}')" = "$expected"
  printf 'FINAL %s %s mode=%s nlink=%s\n' "$name" "$expected" "$(stat -c %a "$final")" "$(stat -c %h "$final")"
}

read_pressure
test -d "$TARGET"; test ! -L "$TARGET"; test "$(realpath "$TARGET")" = "$TARGET"
finalize_one formal_scaleout_remote_worker_v11.py f59a2208c586e68da498761d1990c493df3e0a595ed746b8aa5b7aadf242cef4
finalize_one proc_io_supervisor_v7.py e6b014d634a3937a4bd4340be987566e109dc64ddde538187eb1d993889abb5c
finalize_one formal_parent_receipt_v3.py 8fe86a592f8b5eb5d4ab68d8192c5ef8b6cfc6b20d33114fc4d6cbbf6b95beab
finalize_one scaleout_handshake_probe_v2.py 7481252a207cf673826befa4a668bc89186bf7a452b3adc984be81ee6dd549d1
