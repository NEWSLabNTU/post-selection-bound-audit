"""Linux-only synthetic end-to-end: worker v14 -> supervisor v11 -> receipt v6.

The worker's real ``run`` function launches the real supervisor as a subprocess.
Only the data extractor is a synthetic executable; it writes the exact v5 store
shape needed by the unchanged receipt validators.  No DB, map, server, network,
GPU, or project policy is touched.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import shutil
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path


HERE = Path(__file__).resolve().parent
HANDOFF = HERE.parents[3]
TOOLS = HANDOFF / "tools"
PARENT = "2021.07.23.00.10.00_veh-47"
TOOL_NAMES = (
    "formal_rchar_formula_v4.py",
    "formal_rchar_formula_v5.py",
    "formal_scaleout_remote_worker_v11.py",
    "formal_scaleout_remote_worker_v12.py",
    "formal_scaleout_remote_worker_v13.py",
    "formal_scaleout_remote_worker_v14.py",
    "proc_io_supervisor_v9.py",
    "proc_io_supervisor_v10.py",
    "proc_io_supervisor_v11.py",
    "formal_parent_receipt_v3.py",
    "formal_parent_receipt_v4.py",
    "formal_parent_receipt_v5.py",
    "formal_parent_receipt_v6.py",
)
INPUT_ARRAYS = (
    "record_id", "anchor_timestamp_us", "anchor_pose_timestamp_us",
    "history_lidar_timestamps_us", "history_pose_timestamps_us", "ego_global_pose",
    "agent_count", "lane_count", "agents", "agent_valid_mask", "matrix",
    "map_valid_mask",
)
TARGET_ARRAYS = ("record_id", "xy", "lidar_timestamps_us", "pose_timestamps_us")


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"),
                       ensure_ascii=True, allow_nan=False) + "\n").encode("utf-8")


def sha_bytes(raw):
    return hashlib.sha256(raw).hexdigest()


def sha(path):
    return sha_bytes(Path(path).read_bytes())


def write_new(path, raw):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "xb") as handle:
        handle.write(raw)
    return path


def pin(path):
    return {"path": str(path), "sha256": sha(path)}


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


SYNTHETIC_EXTRACTOR = r'''from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path

PARENT = "2021.07.23.00.10.00_veh-47"
INPUTS = ("record_id","anchor_timestamp_us","anchor_pose_timestamp_us",
          "history_lidar_timestamps_us","history_pose_timestamps_us","ego_global_pose",
          "agent_count","lane_count","agents","agent_valid_mask","matrix","map_valid_mask")
TARGETS = ("record_id","xy","lidar_timestamps_us","pose_timestamps_us")

def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True) + "\n").encode("utf-8")

def digest(raw): return hashlib.sha256(raw).hexdigest()

parser = argparse.ArgumentParser()
for name in ("policy","policy-sha256","freeze","freeze-sha256","parents","parents-sha256",
             "request","request-sha256","contract","contract-sha256","output"):
    parser.add_argument("--" + name, required=True)
args = parser.parse_args()
out = Path(args.output) / "V0"
out.mkdir(parents=True)
controls = {name: getattr(args, name.replace("-", "_")) for name in
            ("policy_sha256","freeze_sha256","parents_sha256","request_sha256","contract_sha256")}
control_sha = {name[:-7]: value for name, value in controls.items()}
code_sha = {"synthetic_extractor": digest(b"synthetic extractor for receipt-v6 chain")}
common = {"sampling_rule":"nearest_grid_v3","store":"per_parent_npy_v5","numpy_version":"synthetic",
          "processor_mapping":{},"map_scope":{"lane_and_lane_connector_only":True},
          "target_validity_source":"synthetic_fixture","actual_pose_nonoverlap":True}
exclusions = {"parent_log":PARENT,"exclusions":[]}
ex_raw = canonical(exclusions)
(out / "exclusions").mkdir()
(out / "exclusions" / (PARENT + ".json")).write_bytes(ex_raw)
manifests = {}
for kind, arrays in (("inputs", INPUTS), ("targets", TARGETS)):
    group = out / kind / PARENT
    group.mkdir(parents=True)
    files = {}
    for index, name in enumerate(arrays):
        raw = ("synthetic-%s-%s-%d\n" % (kind, name, index)).encode("ascii")
        (group / (name + ".npy")).write_bytes(raw)
        files[name] = digest(raw)
    entry = {"parent_log":PARENT,"records":1,"directory":kind + "/" + PARENT,"files":files}
    if kind == "inputs":
        entry["exclusions"] = {"path":"exclusions/" + PARENT + ".json","sha256":digest(ex_raw)}
    manifest = {"schema":"skillformer_formal_manifest_v5","kind":kind,"role":"V0",
                "parents":[entry],"record_count":1,"freeze_sha256":control_sha["freeze"],
                "control_sha256":control_sha,"code_sha256":code_sha,
                "future_validity":"D0_V0_INPUT_AND_TARGET_VALIDITY_FILTERED",**common}
    raw = canonical(manifest)
    (out / (kind + "_manifest.json")).write_bytes(raw)
    manifests[kind] = digest(raw)
summary = {"schema":"skillformer_formal_extract_summary_v5","role":"V0","parents":1,
           "records":1,"exclusions":0,"input_sha256":control_sha,"code_sha256":code_sha,
           "A_future_read":False,"B_access":False,
           "validation_scope":"extraction only; no training or final G1 authorization",
           "inputs_manifest_sha256":manifests["inputs"],
           "targets_manifest_sha256":manifests["targets"],**common}
raw = canonical(summary)
(out / "summary.json").write_bytes(raw)
import sys
sys.stdout.buffer.write(raw)
'''


def main():
    if os.name != "posix" or not Path("/proc").is_dir():
        raise RuntimeError("this test must run on Linux/WSL with /proc")
    for required in ("/usr/bin/nice", "/usr/bin/timeout", "/usr/bin/env",
                     "/usr/bin/choom", "/usr/bin/prlimit", "/usr/bin/time"):
        if not Path(required).is_file():
            raise RuntimeError("required real wrapper executable is missing: " + required)

    with tempfile.TemporaryDirectory(prefix="sf_receipt_v6_chain_") as temp:
        work = Path(temp).resolve()
        remote_tools = work / "tools" / "scaleout_rchar_v5_v2"
        remote_tools.mkdir(parents=True)
        for name in TOOL_NAMES:
            shutil.copyfile(TOOLS / name, remote_tools / name)

        python_link = work / "env" / "sf_server_cu128" / "bin" / "python"
        python_link.parent.mkdir(parents=True)
        python_link.symlink_to(Path(sys.executable).resolve())
        (work / "tmp" / "home").mkdir(parents=True)
        (work / "tmp" / "t").mkdir(parents=True)
        (work / "runs").mkdir()

        extractor = work / "code" / "aris-handoff" / "tools" / "formal_data_extract_v5.py"
        write_new(extractor, SYNTHETIC_EXTRACTOR.encode("utf-8"))
        controls_root = work / "requests" / "synthetic"
        controls_root.mkdir(parents=True)
        contract = write_new(controls_root / "research_contract.md", b"synthetic contract fixture\n")
        freeze = write_new(controls_root / "freeze.json", canonical({"fixture": "freeze"}))
        parents = write_new(controls_root / "parents.csv", ("parent_log,role\n" + PARENT + ",V0\n").encode("ascii"))
        policy = write_new(controls_root / "policy.json", canonical({"fixture": "policy"}))

        shard_bytes, map_bytes, max_records = 4096, 4096, 2
        db_path = str(work / "synthetic" / "db.sqlite")
        map_path = str(work / "synthetic" / "map.gpkg")
        scope = {
            "role": "V0", "parent_logs": [PARENT], "max_records": max_records,
            "all_registered_shards_included": True, "archive": "synthetic-archive",
            "db_files": [{"path": db_path, "size_bytes": shard_bytes, "mtime_ns": 1,
                          "parent_log": PARENT, "map_name": "las_vegas"}],
            "map_files": {"las_vegas": {"path": map_path, "size_bytes": map_bytes,
                                           "mtime_ns": 2, "version": "nuplan-maps-v1.0"}},
        }
        extraction_request = write_new(controls_root / "extraction_request.json", canonical(scope))
        control_pins = {"policy": pin(policy), "freeze": pin(freeze), "parents": pin(parents),
                        "request": pin(extraction_request), "contract": pin(contract)}
        control_sha = {name: value["sha256"] for name, value in control_pins.items()}

        evidence_root = work / "evidence"
        evidence_root.mkdir()
        stat_report = {
            "schema": "skillformer_parent_shard_stat_report_v3", "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
            "data_opened": False, "map_content_opened": False, "directory_listed": False,
            "parents_csv": pin(parents),
            "parents": [{"parent_log": PARENT, "role": "V0", "city": "las_vegas",
                         "archive": "synthetic-archive", "shard_count": 1,
                         "total_size_bytes": shard_bytes,
                         "db_files": [{"path": db_path, "size_bytes": shard_bytes,
                                       "mtime_ns": 1, "parent_log": PARENT,
                                       "map_name": "las_vegas"}]}],
            "map_files": [{"location": "las_vegas", "version": "nuplan-maps-v1.0",
                           "path": map_path, "size_bytes": map_bytes, "mtime_ns": 2}],
        }
        stat_path = write_new(evidence_root / "stat_report.json", canonical(stat_report))
        map_report = {
            "schema": "skillformer_server_parent_map_report_v4", "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
            "role": "D0", "city": "las_vegas", "aligned_by_precommitted_rule": True,
            "parents_csv": pin(parents),
            "map": {"location": "las_vegas", "version": "nuplan-maps-v1.0",
                    "path": map_path, "size_bytes": map_bytes, "mtime_ns": 2},
        }
        map_report_path = write_new(evidence_root / "map_report.json", canonical(map_report))

        worker = load("receipt_v6_chain_worker14", remote_tools / "formal_scaleout_remote_worker_v14.py")
        formula = load("receipt_v6_chain_formula5", remote_tools / "formal_rchar_formula_v5.py")
        base = worker._base
        base.WORK_ROOT = str(work)

        now = datetime.now(timezone.utc)
        start_deadline = now + timedelta(hours=1)
        mainline = now + timedelta(hours=2)
        cutoff = base.compute_start_cutoff(start_deadline, mainline, "local", 0)
        clock_binding = base.clock_binding_sha256(start_deadline, mainline, "local", 0, 300)
        attempt = work / "runs" / "synthetic-batch" / PARENT
        role_dir = attempt / "formal_output" / "V0"
        evidence = {
            "supervisor_receipt": str(attempt / "supervisor_receipt.json"),
            "stdout": str(attempt / "stdout.bin"),
            "stderr": str(attempt / "stderr.bin"),
            "gnu_time": str(attempt / "gnu_time.txt"),
            "exit_code": str(attempt / "supervisor_exit_code.txt"),
        }
        limits = {
            "max_records": max_records, "fsize_bytes": 16 << 20,
            "output_cap_bytes": 32 << 20,
            "read_bytes_limit": shard_bytes + map_bytes + (2 << 30),
            "rchar_limit": formula.rchar_limit_bytes("V0", shard_bytes, map_bytes, max_records),
            "shard_bytes": shard_bytes, "map_bytes": map_bytes,
            "grid_points": 1, "per_record_bytes": 1,
        }
        request = {
            "schema": "skillformer_scaleout_remote_worker_request_v6",
            "contract_id": "SF-OBS-BOUNDARY-20261026-v1", "role": "V0",
            "parent_log": PARENT, "attempt_id": "synthetic-receipt-v6-chain",
            "work_root": str(work), "attempt_root": str(attempt),
            "role_output_dir": str(role_dir), "expected_limits": limits,
            "evidence": evidence, "stat_report": pin(stat_path), "map_report": pin(map_report_path),
            "control_sha256": control_sha,
            "parent_receipt_tool": pin(remote_tools / "formal_parent_receipt_v6.py"),
            "supervisor_tool": pin(remote_tools / "proc_io_supervisor_v11.py"),
            "extraction_tool": pin(extractor), "extraction_controls": control_pins,
            "gates": dict(base.GATES), "true_start_deadline_utc": start_deadline.isoformat(),
            "true_next_mainline_action_utc": mainline.isoformat(),
            "mainline_time_clock_basis": "local", "server_clock_offset_seconds": 0,
            "clock_safety_margin_seconds": 300,
            "disk_reserve_bytes": base.FIXED_DISK_RESERVE_BYTES,
            "created_at_utc": now.isoformat(),
        }
        request["extraction_argv"] = worker.expected_extraction_argv(
            request, limits, work, attempt, role_dir, evidence)
        request_path = write_new(work / "requests" / "worker_request.json", canonical(request))

        pressure = {"load1": 0.0, "mem_available_kib": 64 * 1024 * 1024,
                    "io_some_avg60": 0.0, "io_full_avg60": 0.0}
        result = worker.run(
            str(request_path), sha(request_path), limits,
            expected_start_cutoff=cutoff.isoformat(), expected_stat_sha=sha(stat_path),
            expected_map_sha=sha(map_report_path), expected_clock_binding=clock_binding,
            expected_parent=PARENT, expected_attempt="synthetic-receipt-v6-chain",
            now_fn=lambda: now, sleep_fn=lambda _seconds: None,
            pressure_fn=lambda: dict(pressure), disk_free_fn=lambda _path: 1 << 40,
            handshake_fn=lambda: None,
        )
        assert result["status"] == "ENGINEERING_ACCEPTED"
        receipt = json.loads((attempt / "parent_receipt.json").read_bytes())
        assert receipt["status"] == "ENGINEERING_ACCEPTED"
        assert receipt["role"] == "V0"
        supervisor_receipt = json.loads((attempt / "supervisor_receipt.json").read_bytes())
        assert supervisor_receipt["status"] == "completed"
        assert supervisor_receipt["rchar_limit_role"] == "V0"
        assert (attempt / "formal_output" / "V0" / "summary.json").is_file()
        print(json.dumps({
            "status": "PASS", "worker": "formal_scaleout_remote_worker_v14.py",
            "supervisor": "proc_io_supervisor_v11.py",
            "receipt": "formal_parent_receipt_v6.py",
            "receipt_status": receipt["status"],
            "supervisor_status": supervisor_receipt["status"],
            "network_used": False, "real_data_read": False, "gpu_used": False,
        }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

