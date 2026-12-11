"""Build the local-only upload package for the gate-wait v13 tool set.

This program never connects to a server.  It refuses to overwrite an existing
batch or sources file, embeds exact local source bytes, and prepares a new
remote directory rather than replacing ``scaleout_rchar_v4_v1``.
"""
from __future__ import annotations

import base64
import hashlib
import json
import sys
from pathlib import Path


PACKAGE = Path(__file__).resolve().parent
HANDOFF = PACKAGE.parents[3]
TOOLS = HANDOFF / "tools"
SCALEOUT = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
            "local_engineering_batch3" / "SCALEOUT_BATCHES_20261031")
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import formal_control_upload_gate_v2 as gate


CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
BATCH_ID = "rcharv4tools03"
REMOTE_DIRECTORY = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v2"
SOURCE_NAMES = (
    "formal_rchar_formula_v4.py",
    "formal_scaleout_remote_worker_v13.py",
    "formal_scaleout_remote_worker_v12.py",
    "formal_scaleout_remote_worker_v11.py",
    "proc_io_supervisor_v10.py",
    "proc_io_supervisor_v9.py",
    "formal_parent_receipt_v4.py",
    "formal_parent_receipt_v3.py",
)


def sha256_bytes(raw):
    return hashlib.sha256(raw).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")


def write_new(path, raw):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "xb") as handle:
        handle.write(raw)


def receive_function():
    return r'''receive_one() {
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
'''


def build_script(rows):
    body = ""
    for row in rows:
        raw = (TOOLS / row["name"]).read_bytes()
        payload = base64.encodebytes(raw).decode("ascii")
        body += ("receive_one %s %s <<'SKILLFORMER_END_OF_FILE'\n%s"
                 "SKILLFORMER_END_OF_FILE\n" %
                 (row["remote"], row["sha256"], payload))
    script = (
        "#!/bin/bash\n"
        "# Command record only. Do not execute without a separately reviewed user approval.\n"
        "set -eu\n\n"
        "WORK=/mnt/disk1/thsxw/skillformer_obs_boundary_v1\n"
        "ROOT=\"$WORK/tools\"\n"
        "TARGET=\"$ROOT/scaleout_rchar_v4_v2\"\n\n"
        + gate.PRESSURE_WAIT + receive_function() + "\n"
        "read_pressure\n"
        "test -d \"$ROOT\"; test ! -L \"$ROOT\"; test \"$(realpath \"$ROOT\")\" = \"$ROOT\"\n"
        "test ! -e \"$TARGET\"; test ! -L \"$TARGET\"\n"
        "umask 077\n"
        "mkdir -m 700 \"$TARGET\"\n"
        "printf 'TOOL_UPLOAD_PREPARED target=%s\\n' \"$TARGET\"\n"
        + body +
        "printf 'TOOL_UPLOAD_COMPLETE files=%s\\n' %d\n" % ("%s", len(rows)))
    raw = script.encode("ascii")
    if len(raw) > 256 * 1024:
        raise RuntimeError("generated upload script exceeds 256 KiB")
    if script.index("read_pressure\n") > script.index("mkdir -m 700"):
        raise RuntimeError("pressure wait is not before the first server write")
    return raw


def prepare(batch_dir=None, sources_out=None):
    batch_dir = Path(batch_dir or (SCALEOUT / BATCH_ID))
    sources_out = Path(sources_out or (SCALEOUT / "batch_sources_v3.json"))
    if batch_dir.exists() or sources_out.exists():
        raise RuntimeError("output already exists; refusing overwrite")
    rows = []
    for name in SOURCE_NAMES:
        path = TOOLS / name
        raw = path.read_bytes()
        rows.append({"name": name, "remote": REMOTE_DIRECTORY + "/" + name,
                     "sha256": sha256_bytes(raw), "size_bytes": len(raw)})
    plan = {
        "schema": "skillformer_scaleout_tool_upload_plan_v2",
        "contract_id": CONTRACT, "batch_id": BATCH_ID,
        "action": "control-upload-only", "remote_directory": REMOTE_DIRECTORY,
        "files": rows, "server_data_read": False, "real_data_read": False,
        "gpu_used": False, "automatic_retry": False, "automatic_cleanup": False,
        "batch_extract_authorized": False,
        "hard_gate_wait": {
            "load1_max": gate.HARD_LOAD1_MAX,
            "mem_available_kib_min": gate.MEM_AVAILABLE_KIB_MIN,
            "io_some_avg60_max": gate.HARD_IO_SOME_AVG60_MAX,
            "io_full_avg60_max": gate.HARD_IO_FULL_AVG60_MAX,
            "sample_interval_seconds": gate.SAMPLE_INTERVAL_SECONDS,
            "max_gate_wait_seconds": gate.MAX_GATE_WAIT_SECONDS,
            "first_server_write_after_pass": True,
        },
        "status": "PREPARED_LOCAL_ONLY_NOT_APPROVED",
    }
    batch_dir.mkdir(parents=True)
    plan_path = batch_dir / "plan.json"
    write_new(plan_path, (json.dumps(plan, indent=1, ensure_ascii=False) + "\n").encode("utf-8"))
    script_path = batch_dir / "control_upload.sh"
    write_new(script_path, build_script(rows))
    manifest = {
        "schema": "skillformer_scaleout_batch_control_manifest_v1",
        "batch_id": BATCH_ID, "script_sha256": sha256_bytes(script_path.read_bytes()),
        "plan": {"path": str(plan_path.resolve()), "sha256": sha256_bytes(plan_path.read_bytes())},
        "files": [{"remote": row["remote"], "sha256": row["sha256"]} for row in rows],
    }
    manifest_path = batch_dir / "control_upload_manifest.json"
    write_new(manifest_path, canonical(manifest))
    sources = json.loads((SCALEOUT / "batch_sources_v2.json").read_bytes())
    by_name = {row["name"]: row for row in rows}
    for key, name in (("worker", "formal_scaleout_remote_worker_v13.py"),
                      ("supervisor", "proc_io_supervisor_v10.py"),
                      ("receipt", "formal_parent_receipt_v4.py")):
        sources["remote_tools"][key] = {
            "path": by_name[name]["remote"], "sha256": by_name[name]["sha256"]}
    write_new(sources_out, (json.dumps(sources, indent=1, sort_keys=True) + "\n").encode("utf-8"))
    return {
        "batch_directory": str(batch_dir.resolve()),
        "plan_sha256": sha256_bytes(plan_path.read_bytes()),
        "script_sha256": sha256_bytes(script_path.read_bytes()),
        "manifest_sha256": sha256_bytes(manifest_path.read_bytes()),
        "batch_sources_v3_sha256": sha256_bytes(sources_out.read_bytes()),
        "files": rows,
    }


def main():
    print(json.dumps(prepare(), indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
