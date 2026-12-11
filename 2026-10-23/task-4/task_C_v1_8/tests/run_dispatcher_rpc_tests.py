"""Local-only synthetic scene materializer, actual converter/files/RPC ledger.

One process, one RPC service I/O thread, serial test cases. No file deletion.
"""
import copy
import json
import os
import pickle
import sys
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
os.environ.update({"CUDA_VISIBLE_DEVICES": "", "OMP_NUM_THREADS": "1", "MKL_NUM_THREADS": "1",
                   "OPENBLAS_NUM_THREADS": "1", "PYTHONDONTWRITEBYTECODE": "1"})
import production_entry as converter
from cross_stage_ledger import LedgerConfig, LedgerScheduler, _TCPServer, _RPCHandler
from recording_dispatcher import RecordingDispatcher, DispatchFailed
from ledger_client import LedgerClient


def write(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as h:
        json.dump(obj, h, sort_keys=True, indent=2)
        h.write("\n")


def bound(path):
    return {"path": str(path.resolve()), "sha256": converter.sha256_file(path)}


def run_case(base, name):
    project = (base / name).resolve()
    project.mkdir()
    isolation = project / "isolation"
    isolation.mkdir()
    (isolation / "dbroot").mkdir()
    (isolation / "maps").mkdir()
    server = _TCPServer(("127.0.0.1", 0), _RPCHandler)
    endpoint = {"kind": "tcp", "host": "127.0.0.1", "port": server.server_address[1]}
    cap = 900_000_000_000
    config = {
        "schema": "cross-stage-budget-config-v1", "project_root": str(project),
        "ledger_path": str(isolation / "ledger.sqlite3"), "reserve_free_bytes": 4_000_000_000_000,
        "budgets": {"scenes": {"cap_bytes": cap, "fixed_overhead_bytes": 4294967296},
                    "wayformer_h5": {"cap_bytes": 2250000000000, "fixed_overhead_bytes": 4294967296},
                    "autobot_h5": {"cap_bytes": 1100000000000, "fixed_overhead_bytes": 4294967296}},
        "legacy_committed": [], "endpoint": endpoint,
        "allocation_quantum_bytes": 4096, "per_artifact_allocation_margin_bytes": 65536,
    }
    if name == "stage_denied":
        config["legacy_committed"] = [{"artifact_id": "synthetic-baseline", "stage": "scenes", "component": "synthetic-baseline",
            "path": str(isolation / "synthetic-legacy"), "actual_allocated_bytes": cap-4294967296-1}]
    config_path = isolation / "config.json"
    write(config_path, config)
    ready = threading.Event()
    server_errors = []

    def serve():
        try:
            cfg = LedgerConfig.load(config_path)
            free = 4_000_000_000_001 if name == "disk_denied" else 6_000_000_000_000
            scheduler = LedgerScheduler(cfg, disk_free=lambda _: free)
            server.scheduler = scheduler
            ready.set()
            try:
                server.serve_forever(poll_interval=0.01)
            finally:
                scheduler.close()
        except BaseException as exc:
            server_errors.append(repr(exc))
            ready.set()

    thread = threading.Thread(target=serve)
    thread.start()
    assert ready.wait(10)
    if server_errors:
        server.server_close()
        raise RuntimeError(server_errors)
    client = LedgerClient(endpoint)
    rows = []
    for rid, ts in [("synthetic-A", 100), ("synthetic-B", 200), ("synthetic-A", 300)]:
        rows.append({"recording_id": rid, "actual_anchor_timestamp_us": ts,
            "actual_anchor_token": f"anchor-{ts}", "start_token": f"start-{ts}",
            "start_timestamp_us": ts-20, "end_timestamp_us": ts+60, "member_path": rid+".db",
            "map_version": "synthetic", "expected_timestamps_sha256": "a"*64,
            "expected_tokens_sha256": "b"*64, "eligible_vehicle_track_ids_json": '["ego"]'})
    batch_list = isolation / "all_rows.json"
    ids_path = isolation / "identities.json"
    write(batch_list, rows)
    write(ids_path, [[r["recording_id"], r["actual_anchor_timestamp_us"]] for r in rows])
    plan = {"authorization": {"production": False, "continuation": False, "training": False},
            "batches": [{"batch_id": "synthetic-batch", "identities": bound(ids_path)}]}
    plan_path = isolation / "plan.json"
    write(plan_path, plan)
    records = []
    for ordinal, rid in enumerate(["synthetic-A", "synthetic-B"]):
        selected = [r for r in rows if r["recording_id"] == rid]
        if name == "incomplete_recording" and ordinal == 0:
            selected = selected[:1]
        path = isolation / f"recording-{ordinal}.json"
        write(path, selected)
        records.append({"recording_id": rid, "list": bound(path), "task_id": f"{name}-r{ordinal}",
            "component": "synthetic-recording", "initial_logical_bytes": 70000,
            "maximum_logical_bytes": 70000 if name == "extension_ceiling_denied" else 4000000})
    spec = {"schema": "task-c-recording-dispatch-v1", "batch_id": "synthetic-batch", "split": "train",
        "mode": "PRODUCTION" if name == "production_disabled" else "ISOLATION",
        "isolation_root": str(isolation), "plan_sha256": converter.sha256_file(plan_path),
        "execution": {"workers": 1, "internal_threads": 1, "gpu": False},
        "ledger_config": bound(config_path), "output_root": str(isolation / "batch-output"),
        "code_sha256": {p.name: converter.sha256_file(p) for p in (ROOT / "code").glob("*.py")},
        "batch_list": bound(batch_list), "recordings": records,
        "index": {"task_id": name+"-index", "component": "synthetic-batch-index",
                  "initial_logical_bytes": 70000, "maximum_logical_bytes": 4000000},
        "dbroot": str(isolation / "dbroot"), "map_root": str(isolation / "maps")}
    if name == "bad_code_hash":
        spec["code_sha256"]["production_entry.py"] = "0"*64
    spec_path = isolation / "dispatch.json"
    write(spec_path, spec)
    builds = []

    def synthetic_materializer(row, _dbroot, _maproot):
        builds.append([row["recording_id"], row["actual_anchor_timestamp_us"]])
        if name == "second_recording_failure" and row["recording_id"] == "synthetic-B":
            raise RuntimeError("synthetic second recording materializer failure")
        ts = row["actual_anchor_timestamp_us"]
        export = "scene-100.pkl" if name == "cross_recording_duplicate_export" and ts == 200 else f"scene-{ts}.pkl"
        return export, {"metadata": {"scenario_id": row["start_token"], "log_name": row["recording_id"],
                                    "order_marker": ts}, "synthetic_payload": "x"*200000}

    original = converter.build_converted_anchor
    converter.build_converted_anchor = synthetic_materializer
    try:
        try:
            result = RecordingDispatcher().dispatch(batch_id="synthetic-batch", plan_path=plan_path,
                plan_sha256="0"*64 if name == "bad_plan_hash" else spec["plan_sha256"],
                dispatch_spec_path=spec_path, dispatch_spec_sha256=converter.sha256_file(spec_path),
                config_path=config_path, endpoint=endpoint, output_root=spec["output_root"],
                admission={"state": "ADMITTED", "next_batch_id": "synthetic-batch", "plan_sha256": spec["plan_sha256"]})
            assert name == "success", name
        except Exception as exc:
            if name == "success":
                raise
            result = exc.report if isinstance(exc, DispatchFailed) else {"error": str(exc), "preflight_rejected": True}
        status = client.status()
        states = [r["state"] for r in status["reservations"]]
        if name == "success":
            assert states == ["COMMITTED", "COMMITTED", "COMMITTED"]
            index_root = Path(result["scene_root"])
            with (index_root / "dataset_mapping.pkl").open("rb") as h:
                mapping = pickle.load(h)
            with (index_root / "dataset_summary.pkl").open("rb") as h:
                summary = pickle.load(h)
            assert list(mapping) == ["scene-100.pkl", "scene-200.pkl", "scene-300.pkl"]
            assert [v["order_marker"] for v in summary.values()] == [100, 200, 300]
            assert all((index_root / directory / name).is_file() for name, directory in mapping.items())
            assert result["committed_bytes"] == sum(r["actual_written_bytes"] for r in status["reservations"])
            assert any(r["extensions"] for r in result["recordings"])
            assert len(result["recordings"]) == 2
        elif name == "second_recording_failure":
            assert states == ["COMMITTED", "HELD"]
            assert not (Path(spec["output_root"]) / "index").exists()
            assert len(result["completed_recordings"]) == 1
        elif name == "extension_ceiling_denied":
            assert states == ["HELD"]
            assert not list(Path(spec["output_root"]).rglob("scene-*.pkl"))
        elif name == "cross_recording_duplicate_export":
            assert states == ["COMMITTED", "COMMITTED", "HELD"]
            assert not (Path(spec["output_root"]) / "index" / "dataset_mapping.pkl").exists()
        else:
            assert not states, (name, states)
            assert not Path(spec["output_root"]).exists()
            assert not builds
        summary = {"case": name, "status": "PASS", "reservation_states": states,
                   "materializer_calls": len(builds), "converter_is_real": True,
                   "rpc_is_real_v1_2": True, "sdk_materializer_is_synthetic": True,
                   "error": result.get("error"), "production_authorized": False}
        write(project / "dispatch_result.json", result)
        write(project / "ledger_status.json", status)
        write(project / "RESULT.json", summary)
        return summary
    finally:
        converter.build_converted_anchor = original
        server.shutdown()
        thread.join(10)
        server.server_close()
        assert not thread.is_alive()


if __name__ == "__main__":
    base = Path(sys.argv[1]).resolve()
    if base.exists():
        raise RuntimeError("test output already exists")
    base.mkdir(parents=True)
    results = [run_case(base, name) for name in ["success", "incomplete_recording", "bad_plan_hash",
        "bad_code_hash", "production_disabled", "second_recording_failure", "extension_ceiling_denied",
        "cross_recording_duplicate_export", "disk_denied", "stage_denied"]]
    write(base / "RESULT.json", {"status": "PASS", "cases_passed": len(results), "cases": results,
        "server_connected": False, "local_loopback_rpc_only": True, "production_ledger_touched": False,
        "real_sdk_conversion": "NOT_RUN", "production_authorized": False, "continuation_authorized": False})
    print(json.dumps({"status": "PASS", "cases_passed": len(results), "result": str(base / "RESULT.json")}))
