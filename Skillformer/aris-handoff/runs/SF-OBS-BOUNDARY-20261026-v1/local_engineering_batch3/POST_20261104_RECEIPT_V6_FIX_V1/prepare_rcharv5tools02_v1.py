"""Local-only builder for receipt-v6 rchar-v5 remote tool upload package."""
from __future__ import annotations

import base64
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
HANDOFF = HERE.parents[3]
TOOLS = HANDOFF / "tools"
BATCHES = HERE.parent / "SCALEOUT_BATCHES_20261031"
TARGET = BATCHES / "rcharv5tools02"
REMOTE = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v5_v2"
FILES = [
    ("formal_rchar_formula_v4.py", "ceb1e253648d410ae567c7c006541b7aa0b8c5733681c48d8cb0ea3d79c954a6"),
    ("formal_rchar_formula_v5.py", "8c18be8afb344862688731f3e31c6bae534c5168e0d960c8d32b97200e53a7cd"),
    ("formal_scaleout_remote_worker_v14.py", "37c3bef5e2554ee08c56b0c4b31ee6a578d6f5fbd7b1ede207f22a06929bf911"),
    ("formal_scaleout_remote_worker_v13.py", "0d3bed79c2d58ac18e9ccecdee8c457c1ed31122330538a210f07c8b23013ab0"),
    ("formal_scaleout_remote_worker_v12.py", "e385043cf21801c6e35f3db2cc7b64e9fe52d3ce82f937ba4dbc80a43e154132"),
    ("formal_scaleout_remote_worker_v11.py", "f59a2208c586e68da498761d1990c493df3e0a595ed746b8aa5b7aadf242cef4"),
    ("proc_io_supervisor_v11.py", "2060496a4f44290dee31cdfc96805a3364cd062336d940c507cf78acd09f44c9"),
    ("proc_io_supervisor_v10.py", "8c4061c13b21385075d5c70f4a7b7aa7af7146513554ef4ab9419500133ad154"),
    ("proc_io_supervisor_v9.py", "16b4fb056aedcc2d3e8b1d9a34d8d97f048a84bf70aa53a617fbed57569f8ffe"),
    ("formal_parent_receipt_v6.py", "03d37853e80be5528a71c34dc318bc37da4cc516b8d1db3aa29b5d592448d191"),
    ("formal_parent_receipt_v5.py", "84c8724fb6707da19e60f6215954fd74aae4866cf76dd13e2c446cb59364b993"),
    ("formal_parent_receipt_v4.py", "4c226983129fc221c22fd6dc8e882aef47a007ec2ab2455d9a2f379edf70d863"),
    ("formal_parent_receipt_v3.py", "8fe86a592f8b5eb5d4ab68d8192c5ef8b6cfc6b20d33114fc4d6cbbf6b95beab"),
]


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"),
                       ensure_ascii=True) + "\n").encode("ascii")


def write_new(path, raw):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "xb") as handle:
        handle.write(raw)


def main():
    if TARGET.exists():
        raise RuntimeError("rcharv5tools02 already exists")
    rows, payload = [], []
    for name, expected in FILES:
        raw = (TOOLS / name).read_bytes()
        if sha(raw) != expected:
            raise RuntimeError("tool SHA differs: " + name)
        rows.append({"name": name, "remote": REMOTE + "/" + name,
                     "sha256": expected, "size_bytes": len(raw)})
        payload.append((name, expected, raw))
    plan = {
        "schema": "skillformer_scaleout_tool_upload_plan_v3",
        "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
        "batch_id": "rcharv5tools02", "action": "control-upload-only",
        "remote_directory": REMOTE, "files": rows,
        "server_data_read": False, "real_data_read": False, "gpu_used": False,
        "automatic_retry": False, "automatic_cleanup": False,
        "batch_extract_authorized": False,
        "hard_gate_wait": {"load1_max": 24.0, "mem_available_kib_min": 8388608,
                           "io_some_avg60_max": 10.0, "io_full_avg60_max": 5.0,
                           "sample_interval_seconds": 30, "max_gate_wait_seconds": 1800,
                           "first_server_write_after_pass": True},
        "status": "PREPARED_LOCAL_ONLY_NOT_APPROVED",
    }
    plan_raw = (json.dumps(plan, indent=1, ensure_ascii=False) + "\n").encode("utf-8")
    write_new(TARGET / "plan.json", plan_raw)
    lines = [
        "#!/bin/bash", "set -eu", "WORK=/mnt/disk1/thsxw/skillformer_obs_boundary_v1",
        'ROOT="$WORK/tools"', 'TARGET="' + REMOTE + '"',
        "read_sample() { test -r /proc/loadavg; test -r /proc/meminfo; test -r /proc/pressure/io; load1=$(awk 'NR==1 {print $1}' /proc/loadavg); mem_kib=$(awk '$1==\"MemAvailable:\" {print $2}' /proc/meminfo); io_some=$(awk '$1==\"some\" {for(i=2;i<=NF;i++)if($i~/^avg60=/){split($i,a,\"=\");print a[2]}}' /proc/pressure/io); io_full=$(awk '$1==\"full\" {for(i=2;i<=NF;i++)if($i~/^avg60=/){split($i,a,\"=\");print a[2]}}' /proc/pressure/io); test -n \"$load1\"; test -n \"$mem_kib\"; test -n \"$io_some\"; test -n \"$io_full\"; [[ \"$load1\" =~ ^[0-9]+(\\.[0-9]+)?$ ]]; [[ \"$mem_kib\" =~ ^[0-9]+$ ]]; [[ \"$io_some\" =~ ^[0-9]+(\\.[0-9]+)?$ ]]; [[ \"$io_full\" =~ ^[0-9]+(\\.[0-9]+)?$ ]]; }",
        "pass() { awk -v l=\"$load1\" -v m=\"$mem_kib\" -v s=\"$io_some\" -v f=\"$io_full\" 'BEGIN{exit !(l<=24.0&&m>=8388608&&s<=10.0&&f<=5.0)}'; }",
        "start=$SECONDS; n=0; while :; do elapsed=$((SECONDS-start)); test \"$elapsed\" -lt 1800; read_sample; n=$((n+1)); elapsed=$((SECONDS-start)); printf 'PREFLIGHT_SAMPLE index=%s elapsed_seconds=%s load1=%s mem_available_kib=%s io_some_avg60=%s io_full_avg60=%s hard_pass=' \"$n\" \"$elapsed\" \"$load1\" \"$mem_kib\" \"$io_some\" \"$io_full\"; if pass && [ \"$elapsed\" -lt 1800 ]; then echo true; break; else echo false; fi; sleep 30; done",
        'test -d "$ROOT"; test ! -L "$ROOT"; test "$(realpath "$ROOT")" = "$ROOT"',
        'test ! -e "$TARGET"; test ! -L "$TARGET"; umask 077; mkdir -m 700 "$TARGET"',
        "receive_one(){ final=$1; expected=$2; partial=\"$final.partial\"; test ! -e \"$partial\"; test ! -e \"$final\"; /usr/bin/base64 -d > \"$partial\"; test -f \"$partial\"; test ! -L \"$partial\"; test \"$(stat -c %h \"$partial\")\" -eq 1; test \"$(sha256sum \"$partial\"|awk '{print $1}')\" = \"$expected\"; chmod 400 \"$partial\"; mv -n \"$partial\" \"$final\"; test \"$(stat -c %a \"$final\")\" = 400; test \"$(stat -c %h \"$final\")\" -eq 1; test \"$(sha256sum \"$final\"|awk '{print $1}')\" = \"$expected\"; printf 'FINAL %s %s mode=400 nlink=1\\n' \"$final\" \"$expected\"; }",
    ]
    for name, expected, raw in payload:
        marker = "SKILLFORMER_EOF_" + name.replace(".", "_")
        lines.append("receive_one %s/%s %s <<'%s'" % (REMOTE, name, expected, marker))
        encoded = base64.b64encode(raw).decode("ascii")
        lines.extend(encoded[index:index + 76] for index in range(0, len(encoded), 76))
        lines.append(marker)
    lines.append('chmod 500 "$TARGET"')
    script_raw = ("\n".join(lines) + "\n").encode("ascii")
    if len(script_raw) > (1 << 20):
        raise RuntimeError("upload script exceeds 1 MiB")
    write_new(TARGET / "control_upload.sh", script_raw)
    manifest = {
        "schema": "skillformer_scaleout_batch_control_manifest_v1",
        "batch_id": "rcharv5tools02",
        "files": [{"remote": row["remote"], "sha256": row["sha256"]} for row in rows],
        "plan": {"path": str((TARGET / "plan.json").resolve()), "sha256": sha(plan_raw)},
        "script_sha256": sha(script_raw),
    }
    manifest_raw = canonical(manifest)
    write_new(TARGET / "control_upload_manifest.json", manifest_raw)
    print(json.dumps({"file_count": len(rows), "script_bytes": len(script_raw),
                      "plan_sha256": sha(plan_raw), "script_sha256": sha(script_raw),
                      "manifest_sha256": sha(manifest_raw)}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

