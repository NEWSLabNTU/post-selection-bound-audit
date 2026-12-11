#!/bin/bash
# Command record only. Do not run without a separate user approval.
set -eu

WORK=/mnt/disk1/thsxw/skillformer_obs_boundary_v1
TOOL="$WORK/tools/first_d0_gate_v1/stat_first_d0_shards_v1.py"
TOOL_SHA=ed99714ad643f5866a41b4e6ffe2692fcda7b9a0b90b80a619d188f815308f32
PYTHON="$WORK/env/sf_server_cu128/bin/python"
OUT="$WORK/runs/first_d0_stat_v1_20261030"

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
test -d "$WORK/tools/first_d0_gate_v1"
test ! -L "$WORK/tools/first_d0_gate_v1"
test "$(realpath "$WORK/tools/first_d0_gate_v1")" = "$WORK/tools/first_d0_gate_v1"
test -f "$TOOL"
test ! -L "$TOOL"
test "$(realpath "$TOOL")" = "$TOOL"
test "$(stat -c %h "$TOOL")" -eq 1
test "$(sha256sum "$TOOL" | awk '{print $1}')" = "$TOOL_SHA"
test -x "$PYTHON"
case "$(realpath "$PYTHON")" in
  "$WORK"/env/sf_server_cu128/*) ;;
  *) printf 'PYTHON_ESCAPES_DEPLOYED_ENV\n' >&2; exit 44 ;;
esac
pid_max=$(tr -d '\n' < /proc/sys/kernel/pid_max)
case "$pid_max" in
  ''|*[!0-9]*) printf 'INVALID_PID_MAX\n' >&2; exit 43 ;;
esac
test "$pid_max" -gt 0
test ! -e "$OUT"
umask 077
if test -e "$WORK/runs"; then
  test -d "$WORK/runs"
  test ! -L "$WORK/runs"
  test "$(realpath "$WORK/runs")" = "$WORK/runs"
else
  mkdir -m 700 "$WORK/runs"
fi
mkdir -m 700 "$OUT"

set +e
/usr/bin/nice -n 19 /usr/bin/timeout -k 5 60 \
  /usr/bin/env -i PATH=/usr/bin:/bin LANG=C.UTF-8 LC_ALL=C.UTF-8 \
  HOME="$WORK/tmp/home" TMPDIR="$WORK/tmp/t" PYTHONDONTWRITEBYTECODE=1 \
  "$PYTHON" -I -S -B "$TOOL" \
  > "$OUT/stat.raw.json.pending" 2> "$OUT/stat.stderr.txt.pending"
tool_exit=$?
set -e
printf '%s\n' "$tool_exit" > "$OUT/tool_exit_code.txt.pending"
printf '%s\n' "$pid_max" > "$OUT/pid_max.txt.pending"
if test "$tool_exit" -ne 0; then
  mv -n "$OUT/stat.stderr.txt.pending" "$OUT/stat.stderr.txt"
  mv -n "$OUT/tool_exit_code.txt.pending" "$OUT/tool_exit_code.txt"
  mv -n "$OUT/pid_max.txt.pending" "$OUT/pid_max.txt"
  printf 'STAT_TOOL_FAILED exit=%s output=%s\n' "$tool_exit" "$OUT" >&2
  exit "$tool_exit"
fi

"$PYTHON" -I -S -B - \
  "$OUT/stat.raw.json.pending" "$OUT/result.json.pending" "$pid_max" \
  "$load1" "$mem_kib" "$io_some" "$io_full" "$TOOL_SHA" <<'PY'
import json
import os
import stat as stat_module
import sys

source, target = sys.argv[1], sys.argv[2]
pid_max = int(sys.argv[3])
load1, mem_kib, io_some, io_full = float(sys.argv[4]), int(sys.argv[5]), float(sys.argv[6]), float(sys.argv[7])
tool_sha = sys.argv[8]
map_path = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/maps/us-nv-las-vegas-strip/9.15.1915/map.gpkg"
with open(source, "r", encoding="utf-8") as handle:
    stat_report = json.load(handle)
expected_paths = [
    "/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_vegas_1/2021.05.14.00.01.18_veh-30_00016_00095.db",
    "/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_vegas_1/2021.05.14.00.01.18_veh-30_00106_00508.db",
    "/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_vegas_1/2021.05.14.00.01.18_veh-30_00519_01041.db",
    "/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_vegas_1/2021.05.14.00.01.18_veh-30_01052_01259.db",
]
rows = stat_report.get("db_files")
if not (
    stat_report.get("schema") == "skillformer_first_d0_shard_stat_v1"
    and stat_report.get("role") == "D0"
    and stat_report.get("parent_log") == "2021.05.14.00.01.18_veh-30"
    and stat_report.get("archive") == "train_vegas_1"
    and stat_report.get("shard_count") == 4
    and stat_report.get("data_opened") is False
    and stat_report.get("directory_listed") is False
    and isinstance(rows, list)
    and [row.get("path") for row in rows] == expected_paths
    and all(type(row.get("size_bytes")) is int and row["size_bytes"] > 0 and row.get("hard_links") == 1 for row in rows)
    and stat_report.get("total_size_bytes") == sum(row["size_bytes"] for row in rows)
):
    raise SystemExit("stat acceptance gate failed")
if os.path.realpath(map_path) != map_path:
    raise SystemExit("map path or ancestor is a symlink")
map_info = os.lstat(map_path)
if not (stat_module.S_ISREG(map_info.st_mode) and map_info.st_nlink == 1 and map_info.st_size > 0):
    raise SystemExit("map identity gate failed")
result = {
    "schema": "skillformer_first_d0_stat_result_v1",
    "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
    "tool_sha256": tool_sha,
    "environment": {"python": sys.version.split()[0]},
    "pid_max": pid_max,
    "preflight": {
        "load1": load1,
        "mem_available_kib": mem_kib,
        "io_some_avg60": io_some,
        "io_full_avg60": io_full,
        "limits": {"load1_max": 24.0, "mem_available_kib_min": 8388608,
                   "io_some_avg60_max": 10.0, "io_full_avg60_max": 5.0},
    },
    "stat": stat_report,
    "map_file_stat": {
        "path": map_path,
        "size_bytes": map_info.st_size,
        "mtime_ns": map_info.st_mtime_ns,
        "ctime_ns": map_info.st_ctime_ns,
        "device": map_info.st_dev,
        "inode": map_info.st_ino,
        "hard_links": map_info.st_nlink,
        "location": "us-nv-las-vegas-strip",
        "version": "9.15.1915",
        "approved_sha256": "f1509eeed9c1c96e1cddf1c5f6d71f7ab9eed8f895de59ab36132308708e8937",
        "content_opened": False,
    },
    "use": "metadata-only first D0 gate; not map or extraction authorization",
}
with open(target, "x", encoding="utf-8") as handle:
    json.dump(result, handle, sort_keys=True, indent=2)
    handle.write("\n")
PY

mv -n "$OUT/stat.raw.json.pending" "$OUT/stat.raw.json"
mv -n "$OUT/stat.stderr.txt.pending" "$OUT/stat.stderr.txt"
mv -n "$OUT/tool_exit_code.txt.pending" "$OUT/tool_exit_code.txt"
mv -n "$OUT/pid_max.txt.pending" "$OUT/pid_max.txt"
mv -n "$OUT/result.json.pending" "$OUT/result.json"
chmod 400 "$OUT"/*
printf 'STAT_ACCEPTED output=%s\n' "$OUT"
sha256sum "$OUT/result.json" "$OUT/stat.raw.json" "$OUT/pid_max.txt" "$TOOL"
cat "$OUT/result.json"
