#!/bin/bash
# Command record only. Do not run without a separate user approval.
set -eu

WORK=/mnt/disk1/thsxw/skillformer_obs_boundary_v1
REQUEST_DIR="$WORK/requests"
REQUEST="$REQUEST_DIR/first_d0_map_recheck_v2_20261031.json"
PARTIAL="$REQUEST.partial"
REQUEST_SHA=64167d3b315b2dfc8f022703fef85aefe2abce9724c5289ab9196f3f8fc8c653
REQUEST_BYTES=2111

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
if test -e "$REQUEST_DIR"; then
  test -d "$REQUEST_DIR"
  test ! -L "$REQUEST_DIR"
  test "$(realpath "$REQUEST_DIR")" = "$REQUEST_DIR"
else
  mkdir -m 700 "$REQUEST_DIR"
fi
test ! -e "$REQUEST"
test ! -e "$PARTIAL"

umask 077
cat > "$PARTIAL" <<'REQUEST_JSON'
{
  "all_registered_shards_included": true,
  "archive": "train_vegas_1",
  "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
  "db_files": [
    {
      "mtime_ns": 1792597489503550048,
      "parent_log": "2021.05.14.00.01.18_veh-30",
      "path": "/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_vegas_1/2021.05.14.00.01.18_veh-30_00016_00095.db",
      "size_bytes": 36671488
    },
    {
      "mtime_ns": 1792597491632550085,
      "parent_log": "2021.05.14.00.01.18_veh-30",
      "path": "/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_vegas_1/2021.05.14.00.01.18_veh-30_00106_00508.db",
      "size_bytes": 274677760
    },
    {
      "mtime_ns": 1792597495263550148,
      "parent_log": "2021.05.14.00.01.18_veh-30",
      "path": "/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_vegas_1/2021.05.14.00.01.18_veh-30_00519_01041.db",
      "size_bytes": 328884224
    },
    {
      "mtime_ns": 1792597497939550194,
      "parent_log": "2021.05.14.00.01.18_veh-30",
      "path": "/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_vegas_1/2021.05.14.00.01.18_veh-30_01052_01259.db",
      "size_bytes": 124911616
    }
  ],
  "expected_location": "us-nv-las-vegas-strip",
  "map_file": {
    "approved_sha256": "f1509eeed9c1c96e1cddf1c5f6d71f7ab9eed8f895de59ab36132308708e8937",
    "location": "us-nv-las-vegas-strip",
    "mtime_ns": 1793276279152344093,
    "path": "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/maps/us-nv-las-vegas-strip/9.15.1915/map.gpkg",
    "size_bytes": 523767808,
    "version": "9.15.1915"
  },
  "map_metadata": {
    "path": "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/maps/nuplan-maps-v1.0.json",
    "sha256": "b9c0a62335dded8b25e634bc63e3f271908b6f4f803398f0250ef7769facc504"
  },
  "parent_log": "2021.05.14.00.01.18_veh-30",
  "role": "D0",
  "samples": 50,
  "schema": "skillformer_server_parent_map_request_v2",
  "thresholds": {
    "fraction_within_5m_min": 0.95,
    "median_m_max": 1.0,
    "p95_m_max": 3.0
  }
}
REQUEST_JSON

test -f "$PARTIAL"
test ! -L "$PARTIAL"
test "$(stat -c %h "$PARTIAL")" -eq 1
test "$(stat -c %s "$PARTIAL")" -eq "$REQUEST_BYTES"
test "$(sha256sum "$PARTIAL" | awk '{print $1}')" = "$REQUEST_SHA"
chmod 400 "$PARTIAL"
mv -n "$PARTIAL" "$REQUEST"
test -f "$REQUEST"
test ! -L "$REQUEST"
test "$(stat -c %a "$REQUEST")" = 400
test "$(stat -c %h "$REQUEST")" -eq 1
test "$(stat -c %s "$REQUEST")" -eq "$REQUEST_BYTES"
test "$(sha256sum "$REQUEST" | awk '{print $1}')" = "$REQUEST_SHA"
sha256sum "$REQUEST"
printf 'REQUEST_UPLOAD_ACCEPTED path=%s mode=%s hard_links=%s bytes=%s\n' \
  "$REQUEST" "$(stat -c %a "$REQUEST")" "$(stat -c %h "$REQUEST")" "$(stat -c %s "$REQUEST")"
