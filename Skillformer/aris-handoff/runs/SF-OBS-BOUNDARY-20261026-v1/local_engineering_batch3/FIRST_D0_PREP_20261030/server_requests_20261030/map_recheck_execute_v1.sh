#!/bin/bash
# Command record only. Do not run without a separate user approval after request upload PASS.
set -eu

WORK=/mnt/disk1/thsxw/skillformer_obs_boundary_v1
PYTHON="$WORK/env/sf_server_cu128/bin/python"
TOOL="$WORK/tools/first_d0_gate_v1/verify_server_parent_map_v2.py"
TOOL_SHA=c3a1c744f05646bb5dacea5f9e16c9f94408782b21651a5e0709822f81676294
REQUEST="$WORK/requests/first_d0_map_recheck_v2_20261031.json"
REQUEST_SHA=64167d3b315b2dfc8f022703fef85aefe2abce9724c5289ab9196f3f8fc8c653
REQUEST_BYTES=2111
out="$WORK/runs/first_d0_map_recheck_v2_20261031"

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
test -f "$TOOL"
test ! -L "$TOOL"
test "$(realpath "$TOOL")" = "$TOOL"
test "$(stat -c %h "$TOOL")" -eq 1
test "$(sha256sum "$TOOL" | awk '{print $1}')" = "$TOOL_SHA"
test -f "$REQUEST"
test ! -L "$REQUEST"
test "$(realpath "$REQUEST")" = "$REQUEST"
test "$(stat -c %a "$REQUEST")" = 400
test "$(stat -c %h "$REQUEST")" -eq 1
test "$(stat -c %s "$REQUEST")" -eq "$REQUEST_BYTES"
test "$(sha256sum "$REQUEST" | awk '{print $1}')" = "$REQUEST_SHA"
test -x "$PYTHON"
case "$(realpath "$PYTHON")" in
  "$WORK"/env/sf_server_cu128/*) ;;
  *) printf 'PYTHON_ESCAPES_DEPLOYED_ENV\n' >&2; exit 44 ;;
esac

versions=$(CUDA_VISIBLE_DEVICES= "$PYTHON" -I -B -c \
  'import sys, numpy, pyogrio; from importlib.metadata import version; print(sys.version.split()[0], numpy.__version__, version("nuplan-devkit"), pyogrio.__gdal_version_string__)')
test "$versions" = "3.9.25 2.0.2 1.2.2 3.10.3"
test ! -e "$out"
if test -e "$WORK/runs"; then
  test -d "$WORK/runs"
  test ! -L "$WORK/runs"
  test "$(realpath "$WORK/runs")" = "$WORK/runs"
else
  mkdir -m 700 "$WORK/runs"
fi
umask 077
mkdir -m 700 "$out"
printf '%s\n' "$versions" > "$out/environment.txt"

set +e
/usr/bin/nice -n 19 /usr/bin/timeout -k 5 900 \
  /usr/bin/choom -n 1000 -- \
  /usr/bin/env -i PATH=/usr/bin:/bin LANG=C.UTF-8 LC_ALL=C.UTF-8 \
  HOME="$WORK/tmp/home" TMPDIR="$WORK/tmp/t" CUDA_VISIBLE_DEVICES= \
  OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
  "$PYTHON" -I -B "$TOOL" "$REQUEST" "$REQUEST_SHA" "$out/report.json" \
  > "$out/stdout.txt" 2> "$out/stderr.txt"
tool_exit=$?
set -e
printf '%s\n' "$tool_exit" > "$out/tool_exit_code.txt"
if test "$tool_exit" -ne 0; then
  chmod 400 "$out"/*
  printf 'MAP_TOOL_FAILED exit=%s output=%s\n' "$tool_exit" "$out" >&2
  exit "$tool_exit"
fi

test -f "$out/report.json"
test ! -L "$out/report.json"
chmod 400 "$out"/*
sha256sum "$out/report.json" "$out/stdout.txt" "$out/stderr.txt" \
  "$out/tool_exit_code.txt" "$out/environment.txt"
cat "$out/report.json"
