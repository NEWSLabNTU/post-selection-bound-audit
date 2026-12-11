"""Prepare one scale-out batch locally: ledger, bundle and control upload script.  The gate init
record is written by hand from what this prints, in the format gate v8 checks.

Writes only under the batch directory and the role ledger directory; it connects to nothing and
opens no DB, map or array.  The plan is bound to the window the user gave, so this runs after the
user states the window and before the approval that names the resulting SHA values.  Building a
batch authorizes nothing.
"""
from __future__ import annotations

import base64
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import formal_extraction_ledger_v2 as ledger_v2
import formal_scaleout_batch_builder_v2 as builder
import formal_scaleout_driver_v11 as driver


BATCHES_ROOT = (Path(__file__).resolve().parents[1] / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
                "local_engineering_batch3" / "SCALEOUT_BATCHES_20261031")
BATCH_ID = re.compile(r"[a-z0-9][a-z0-9_]{0,40}")
SPEC_KEYS = frozenset({"schema", "batch_id", "role", "parents", "clock_offset_measurement",
                       "true_start_deadline_utc", "true_next_mainline_action_utc",
                       "mainline_time_clock_basis", "policy_expires_at"})
MAX_SCRIPT_BYTES = 256 * 1024
WORK = driver.transport.WORK
PRESSURE = r"""read_pressure() {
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
"""
RECEIVE = r"""receive_one() {
  final=$1; expected=$2
  partial="$final.partial"
  test ! -e "$partial"; test ! -L "$partial"; test ! -e "$final"; test ! -L "$final"
  /usr/bin/base64 -d > "$partial"
  test -f "$partial"; test ! -L "$partial"; test "$(stat -c %h "$partial")" -eq 1
  test "$(sha256sum "$partial" | awk '{print $1}')" = "$expected"
  chmod 400 "$partial"
  mv -n "$partial" "$final"
  test -f "$final"; test ! -L "$final"; test "$(stat -c %h "$final")" -eq 1
  test "$(stat -c %a "$final")" = 400
  test "$(sha256sum "$final" | awk '{print $1}')" = "$expected"
  printf 'FINAL %s %s mode=%s nlink=%s\n' "$final" "$expected" "$(stat -c %a "$final")" "$(stat -c %h "$final")"
}
"""


class Refused(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise Refused(message)


def sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def latest_ledger(sources, role, ledgers_root, created_at):
    """The role's current ledger revision; revision 0 is created once, on first use."""
    Path(ledgers_root).mkdir(exist_ok=True)
    directory = Path(ledgers_root) / role
    if not directory.exists():
        return builder.new_role_ledger(sources, role, directory, created_at)
    revisions = sorted(directory.glob("ledger_revision_*.json"))
    require(revisions, "role ledger directory has no revision")
    return builder.pin_file(revisions[-1])


def upload_script(batch_id, uploads, work):
    """One script for one SSH: make the batch's new request directories and install each file."""
    root = "%s/requests/%s" % (work, batch_id)
    parents, body = [], ""
    for row in uploads:
        remote = row["remote"]
        require(remote.startswith(root + "/") and driver.SAFE_REMOTE_TOKEN.fullmatch(remote) is not None
                and "/../" not in remote and "/./" not in remote, "upload path is outside the batch request root")
        folder = remote.rsplit("/", 1)[0]
        require(folder.rsplit("/", 1)[0] == root, "upload path layout differs")
        if folder not in parents:
            parents.append(folder)
            body += 'mkdir -m 700 "%s"\n' % folder
        raw = Path(row["local"]).read_bytes()
        require(hashlib.sha256(raw).hexdigest() == row["sha256"], "upload file SHA differs")
        body += "receive_one %s %s <<'SKILLFORMER_END_OF_FILE'\n%sSKILLFORMER_END_OF_FILE\n" % (
            remote, row["sha256"], base64.encodebytes(raw).decode("ascii"))
    head = ("#!/bin/bash\n# Command record only. Do not execute without a separate reviewed user approval.\nset -eu\n\n"
            'WORK=%s\nROOT="$WORK/requests"\nTARGET="$ROOT/%s"\n\n' % (work, batch_id) + PRESSURE + RECEIVE + """
read_pressure
test -d "$ROOT"; test ! -L "$ROOT"; test "$(realpath "$ROOT")" = "$ROOT"
test ! -e "$TARGET"; test ! -L "$TARGET"
umask 077
mkdir -m 700 "$TARGET"
printf 'CONTROL_UPLOAD_PREPARED target=%s\\n' "$TARGET"
""")
    script = head + body + "printf 'CONTROL_UPLOAD_COMPLETE files=%%s\\n' %d\n" % len(uploads)
    raw = script.encode("ascii")
    require(len(raw) <= MAX_SCRIPT_BYTES, "control upload script exceeds its size limit")
    return raw


def prepare(spec, sources, root=BATCHES_ROOT, work=WORK, created_at=None):
    require(isinstance(spec, dict) and set(spec) == SPEC_KEYS
            and spec["schema"] == "skillformer_scaleout_batch_request_spec_v1", "batch spec fields differ")
    # Before anything is created: the builder checks these too, but only after the directories exist.
    require(isinstance(spec["batch_id"], str) and BATCH_ID.fullmatch(spec["batch_id"]) is not None, "batch id differs")
    require(spec["role"] in builder.ROLES, "role differs; B is never buildable")
    created_at = created_at or datetime.now(timezone.utc).isoformat()
    clock = json.loads(builder.read_pinned(spec["clock_offset_measurement"], "clock measurement"))
    ledger = latest_ledger(sources, spec["role"], Path(root) / "ledgers", created_at)
    batch_dir = Path(root) / spec["batch_id"]
    batch_dir.mkdir()
    batch = {"schema": "skillformer_scaleout_batch_spec_v1", "batch_id": spec["batch_id"], "role": spec["role"],
             "parents": spec["parents"], "role_ledger": ledger,
             "clock_offset_measurement": spec["clock_offset_measurement"],
             "true_start_deadline_utc": spec["true_start_deadline_utc"],
             "true_next_mainline_action_utc": spec["true_next_mainline_action_utc"],
             "mainline_time_clock_basis": spec["mainline_time_clock_basis"],
             "server_clock_offset_seconds": clock["server_clock_offset_seconds"],
             "policy_expires_at": spec["policy_expires_at"], "created_at_utc": created_at}
    result = builder.build(sources, batch, batch_dir / "bundle", work=work)
    uploads = json.loads(Path(result["upload_list"]["path"]).read_bytes())["files"]
    script = batch_dir / "control_upload.sh"
    script.write_bytes(upload_script(spec["batch_id"], uploads, work))
    manifest = batch_dir / "control_upload_manifest.json"
    manifest.write_bytes(driver.canonical({
        "schema": "skillformer_scaleout_batch_control_manifest_v1", "batch_id": spec["batch_id"],
        "script_sha256": sha256_file(script), "plan": result["plan"],
        "files": [{"remote": row["remote"], "sha256": row["sha256"]} for row in uploads]}))
    return {"batch_directory": str(batch_dir), "plan": result["plan"], "jobs": result["jobs"], "role_ledger": ledger,
            "control_upload_script_sha256": sha256_file(script), "control_upload_manifest_sha256": sha256_file(manifest),
            "ledger_tool_sha256": sha256_file(ledger_v2.__file__), "driver_sha256": sha256_file(driver.__file__)}


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 2, "usage: prepare_scaleout_batch_v1.py SOURCES SPEC")
        sources = json.loads(Path(argv[0]).read_bytes())
        spec = json.loads(Path(argv[1]).read_bytes())
        print(json.dumps(prepare(spec, sources), indent=1, sort_keys=True))
        return 0
    except (Refused, builder.Refused, driver.Refused, OSError, ValueError, KeyError, TypeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
