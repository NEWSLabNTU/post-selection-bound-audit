#!/bin/bash
# Command record only. Read-only first-D0 acceptance bundle; do not run without
# Claude review PASS and a separate user approval bound to exact SHA-256 values.
set -eu

RUN=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/runs/first_d0_extract_v1_20261031_attempt1
PYTHON=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/bin/python

fail() {
  printf 'READONLY_ACCEPTANCE_REFUSED:%s\n' "$1" >&2
  exit 42
}

test -x "$PYTHON" || fail python_missing
test -r /proc/loadavg || fail loadavg_unreadable
test -r /proc/meminfo || fail meminfo_unreadable
test -r /proc/pressure/io || fail io_pressure_unreadable

load1=$(awk 'NR==1 {print $1}' /proc/loadavg)
mem_kib=$(awk '$1=="MemAvailable:" {print $2}' /proc/meminfo)
io_some=$(awk '$1=="some" {for (i=2;i<=NF;i++) if ($i ~ /^avg60=/) {split($i,a,"="); print a[2]}}' /proc/pressure/io)
io_full=$(awk '$1=="full" {for (i=2;i<=NF;i++) if ($i ~ /^avg60=/) {split($i,a,"="); print a[2]}}' /proc/pressure/io)

test -n "$load1" || fail load1_empty
test -n "$mem_kib" || fail mem_available_empty
test -n "$io_some" || fail io_some_empty
test -n "$io_full" || fail io_full_empty
[[ "$load1" =~ ^[0-9]+(\.[0-9]+)?$ ]] || fail load1_invalid
[[ "$mem_kib" =~ ^[0-9]+$ ]] || fail mem_available_invalid
[[ "$io_some" =~ ^[0-9]+(\.[0-9]+)?$ ]] || fail io_some_invalid
[[ "$io_full" =~ ^[0-9]+(\.[0-9]+)?$ ]] || fail io_full_invalid
if ! awk -v l="$load1" -v m="$mem_kib" -v s="$io_some" -v f="$io_full" \
  'BEGIN {exit !(l <= 24.0 && m >= 8388608 && s <= 10.0 && f <= 5.0)}'; then
  fail preflight_gate_exceeded
fi

"$PYTHON" -I -B - "$RUN" "$load1" "$mem_kib" "$io_some" "$io_full" <<'PY'
import datetime
import hashlib
import json
import os
import pathlib
import stat
import struct
import sys


MAGIC = b"SKILLFORMER_READONLY_BUNDLE_V1\n"
TOTAL_CAP = 32 * 1024 * 1024
PARENT = "2021.05.14.00.01.18_veh-30"
FILES = (
    ("supervisor_receipt.json", "supervisor_receipt.json", 2 * 1024 * 1024),
    ("stderr.bin", "stderr.bin", 4 * 1024 * 1024),
    ("stdout.bin", "stdout.bin", 4 * 1024 * 1024),
    ("gnu_time.txt", "gnu_time.txt", 64 * 1024),
    ("preflight.txt", "preflight.txt", 64 * 1024),
    ("postflight.txt", "postflight.txt", 64 * 1024),
    ("supervisor_exit_code.txt", "supervisor_exit_code.txt", 4 * 1024),
    ("hard_limits.txt", "hard_limits.txt", 64 * 1024),
    ("output_sha256.txt", "output_sha256.txt", 2 * 1024 * 1024),
    ("control_sha256.txt", "control_sha256.txt", 1024 * 1024),
    ("summary.json", "formal_output/D0/summary.json", 1024 * 1024),
    ("inputs_manifest.json", "formal_output/D0/inputs_manifest.json", 2 * 1024 * 1024),
    ("targets_manifest.json", "formal_output/D0/targets_manifest.json", 2 * 1024 * 1024),
    ("exclusions.json", "formal_output/D0/exclusions/" + PARENT + ".json", 4 * 1024 * 1024),
)
PENDING = (
    "formal_output/D0/summary.json.pending",
    "formal_output/D0/inputs_manifest.json.pending",
    "formal_output/D0/targets_manifest.json.pending",
)


def refuse(message):
    raise RuntimeError(message)


def assert_no_symlink_components(root, relative):
    current = root
    for part in pathlib.PurePosixPath(relative).parts:
        current = current / part
        info = os.lstat(str(current))
        if stat.S_ISLNK(info.st_mode):
            refuse("symlink component: " + str(current))


def read_exact_plain_file(root, label, relative, cap):
    assert_no_symlink_components(root, relative)
    path = root / relative
    before = os.lstat(str(path))
    if not stat.S_ISREG(before.st_mode):
        refuse("not a regular file: " + relative)
    if before.st_size > cap:
        refuse("file exceeds cap: %s size=%d cap=%d" % (relative, before.st_size, cap))
    flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0)
    descriptor = os.open(str(path), flags)
    try:
        opened = os.fstat(descriptor)
        if not stat.S_ISREG(opened.st_mode):
            refuse("opened object is not regular: " + relative)
        if (opened.st_dev, opened.st_ino) != (before.st_dev, before.st_ino):
            refuse("file identity changed before open: " + relative)
        chunks, total = [], 0
        while True:
            chunk = os.read(descriptor, min(1 << 20, cap + 1 - total))
            if not chunk:
                break
            chunks.append(chunk)
            total += len(chunk)
            if total > cap:
                refuse("file grew beyond cap: " + relative)
        after = os.fstat(descriptor)
    finally:
        os.close(descriptor)
    data = b"".join(chunks)
    if after.st_size != len(data) or before.st_size != after.st_size:
        refuse("file size changed during read: " + relative)
    return data, {
        "label": label,
        "relative_path": relative,
        "size_bytes": len(data),
        "size_cap_bytes": cap,
        "sha256": hashlib.sha256(data).hexdigest(),
        "mode": stat.S_IMODE(after.st_mode),
        "hard_links": after.st_nlink,
    }


try:
    root = pathlib.Path(sys.argv[1])
    root_info = os.lstat(str(root))
    if not stat.S_ISDIR(root_info.st_mode) or stat.S_ISLNK(root_info.st_mode):
        refuse("run root is not a plain directory")
    if str(root.resolve(strict=True)) != str(root):
        refuse("run root realpath differs")
    declared_cap = sum(row[2] for row in FILES)
    if declared_cap > TOTAL_CAP:
        refuse("declared file caps exceed total cap")
    payloads, file_rows, total = [], [], 0
    for label, relative, cap in FILES:
        data, row = read_exact_plain_file(root, label, relative, cap)
        payloads.append(data)
        file_rows.append(row)
        total += len(data)
        if total > TOTAL_CAP:
            refuse("bundle exceeds total cap")
    pending = {relative: os.path.lexists(str(root / relative)) for relative in PENDING}
    header = {
        "schema": "skillformer_first_d0_readonly_bundle_v1",
        "run_root": str(root),
        "parent_log": PARENT,
        "preflight": {
            "load1": float(sys.argv[2]),
            "mem_available_kib": int(sys.argv[3]),
            "io_some_avg60": float(sys.argv[4]),
            "io_full_avg60": float(sys.argv[5]),
        },
        "files": file_rows,
        "file_count": len(file_rows),
        "content_bytes": total,
        "total_cap_bytes": TOTAL_CAP,
        "pending_paths_exist": pending,
        "server_write_performed": False,
        "directory_listing_performed": False,
        "numeric_array_read": False,
        "db_or_map_read": False,
        "loader_run": False,
        "created_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    }
    header_bytes = json.dumps(header, ensure_ascii=True, sort_keys=True,
                              separators=(",", ":")).encode("utf-8")
    output = sys.stdout.buffer
    output.write(MAGIC)
    output.write(struct.pack(">Q", len(header_bytes)))
    output.write(header_bytes)
    for data in payloads:
        output.write(data)
    output.flush()
except Exception as exc:
    print("READONLY_ACCEPTANCE_REFUSED:%s:%s" % (type(exc).__name__, exc), file=sys.stderr)
    raise SystemExit(43)
PY
