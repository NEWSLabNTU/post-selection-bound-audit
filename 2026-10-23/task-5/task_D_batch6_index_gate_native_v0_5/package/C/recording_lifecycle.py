"""Synchronous child -> exit fence -> runtime residual close -> publish commit."""
from __future__ import annotations
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path
import production_entry as converter
from native_h5_ledger_adapter import LedgerBackedWriterSession
from runtime_contract import proc_identity, no_writers, tree_snapshot
from recording_worker import MARKER
from readonly_maps import validate as validate_maps


def worker_command():
    return [sys.executable, "-B", str(Path(__file__).with_name("recording_worker.py"))]


def run_recording(*, client, publish, runtime, item, config_path, config, code_sha256,
                  dbroot, map_root, context, current, sync_font_discovery=None, readonly_maps=None):
    env = dict(os.environ)
    env.update(converter.THREAD_ENV)
    # Never inherit a remote/cache choice into the new SDK process.
    validate_maps(readonly_maps, map_root)
    env.update(NUPLAN_DATA_STORE="local", NUPLAN_CACHE_FROM_S3="false")
    # Before Python startup too; the child creates these under its authorized cap.
    for key, name in (("TMPDIR", "tmp"), ("TMP", "tmp"), ("TEMP", "tmp"),
                      ("XDG_CACHE_HOME", "cache"), ("MPLCONFIGDIR", "mpl"), ("NUMBA_CACHE_DIR", "numba")):
        env[key] = str(Path(runtime["output_root"]) / name)
    spawn = time.time_ns()
    process = subprocess.Popen(worker_command(), stdin=subprocess.PIPE, stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, env=env, start_new_session=True)
    current["phase"] = "CHILD_RUNNING"
    current["child_pid"] = process.pid
    try:
        who = proc_identity(process.pid)  # child is waiting for stdin; actual kernel identity.
        if (who["session_id"] != process.pid or who["process_group_id"] != process.pid
            or who["parent_pid"] != os.getpid()):
            raise RuntimeError("child was not created in this parent's separate session/group")
        current["worker_identity"] = who
        request = {"endpoint": config.endpoint, "config": str(config_path),
            "config_sha256": converter.sha256_file(config_path), "code_sha256": code_sha256,
            "worker_identity": who, "publish": publish, "runtime": runtime,
            "sync_font_discovery": sync_font_discovery,
            "readonly_maps": readonly_maps,
            "list": item["list"], "dbroot": str(dbroot), "map_root": str(map_root),
            "dispatch_context": {**context, "process": who, "runtime_root": runtime["output_root"]}}
        stdout, stderr = process.communicate(json.dumps(request).encode())
    except BaseException:
        # No signal, no auto-close, no assumed exit. Caller preserves both tokens.
        current["child_exit_code"] = process.poll()
        raise
    exited = time.time_ns()
    current.update(phase="CHILD_EXITED", child_exit_code=process.returncode, child_exit_observed_unix_ns=exited)
    wait_evidence = {"worker": who, "mechanism": "Popen.communicate_wait_returned",
        "returncode": process.returncode, "wait_return_unix_ns": exited}
    current["wait_evidence"] = wait_evidence
    lines = [line[len(MARKER):] for line in stdout.decode("utf-8", "replace").splitlines() if line.startswith(MARKER)]
    current["worker_stdout_sha256"] = hashlib.sha256(stdout).hexdigest()
    current["worker_stderr_sha256"] = hashlib.sha256(stderr).hexdigest()
    current["worker_stderr_tail"] = stderr[-8192:].decode("utf-8", "replace")
    if len(lines) != 1:
        raise RuntimeError("worker result missing/duplicated; preserve both reservations")
    result = json.loads(lines[0]); current["worker_result"] = result
    if process.returncode != 0 or result.get("status") != "PREPARED_RUNTIME_HELD" or result.get("worker") != who:
        raise RuntimeError("worker failed; no close/commit/retry")
    expected_policy="controlled-sync-font-child-v1" if sync_font_discovery else "no-python-child-or-detach-v1"
    if result.get("process_boundary", {}).get("policy") != expected_policy:
        raise RuntimeError("worker process boundary evidence missing")
    if sync_font_discovery:
        boundary=result["process_boundary"]
        if boundary.get("policy_binding")!=sync_font_discovery or any(
            r.get("status")!="SYNCHRONOUS_WAIT_RETURNED" or r.get("returncode")!=0 for r in boundary["child_calls"]):
            raise RuntimeError("font helper wait proof incomplete; preserve both tokens")
    map_receipt = result.get("readonly_maps", {})
    if (map_receipt.get("status") != "READONLY_MAP_BINDING_VERIFIED" or
        map_receipt.get("policy_binding") != readonly_maps or map_receipt.get("store") != "local" or
        map_receipt.get("source_write_permission_added") is not False or not map_receipt.get("ensure_calls")):
        raise RuntimeError("readonly map evidence missing; no close/commit")
    validate_maps(readonly_maps, map_root)  # post-exit identity check, before residual close/commit
    roots = [publish["output_root"], runtime["output_root"]]
    fence = no_writers(who, roots, wait_evidence)
    prepared = result["prepared"]["publish_snapshot"]
    if tree_snapshot(Path(publish["output_root"])) != prepared:
        raise RuntimeError("publication changed between preparation and child exit")
    state = client.status()
    matches = {r["token"]: r for r in state["reservations"]}
    for expected, state_name in ((publish, "ACTIVE"), (runtime, "HELD")):
        row = matches.get(expected["token"], {})
        if row.get("state") != state_name or any(row.get(k) != expected[k] for k in
                ("task_id", "output_root", "reserved_bytes")):
            raise RuntimeError("pre-close exact token/task/root/state mismatch")
    if matches[runtime["token"]]["actual_written_bytes"] != result["runtime_hold"]["measured_actual_bytes"]:
        raise RuntimeError("runtime HELD amount differs from worker PREEXIT evidence")
    current["phase"] = "CLOSING_RUNTIME_ONCE"
    close_started = time.time_ns()
    closed = client.close_held(token=runtime["token"], expected_task_id=runtime["task_id"],
        expected_output_root=runtime["output_root"], worker_pid=who["pid"], worker_start_ticks=who["start_ticks"])
    current["runtime_close"] = closed
    if closed.get("state") != "CLOSED_RESIDUAL":
        raise RuntimeError("runtime close did not return terminal residual receipt")
    closed_at = time.time_ns()
    second_fence = no_writers(who, roots, wait_evidence)
    if tree_snapshot(Path(publish["output_root"])) != prepared:
        raise RuntimeError("publication changed during runtime reconciliation")
    current["phase"] = "COMMITTING_STABLE_PUBLICATION_ONCE"
    session = LedgerBackedWriterSession(client, publish["token"], Path(publish["output_root"]),
        config.allocation_quantum_bytes, config.per_artifact_allocation_margin_bytes)
    committed = session.commit()
    committed_at = time.time_ns()
    current["publish_commit"] = committed
    after = tree_snapshot(Path(publish["output_root"]))
    if after != prepared:
        raise RuntimeError("publication changed across commit; halt, keep committed charge")
    states = {r["token"]: r["state"] for r in client.status()["reservations"]}
    if states.get(publish["token"]) != "COMMITTED" or states.get(runtime["token"]) != "CLOSED_RESIDUAL":
        raise RuntimeError("recording requires both terminal tokens before next")
    return {"recording_id": item["recording_id"], "output_root": publish["output_root"],
        "reservation": publish, "commit": {"status": "COMMITTED", "scenarios": result["prepared"]["scenarios"], **committed},
        "extensions": [], "runtime_reservation": runtime, "runtime_hold": result["runtime_hold"],
        "runtime_close": closed, "worker": who, "wait_evidence": wait_evidence,
        "process_boundary": result["process_boundary"], "exit_fence": [fence, second_fence],
        "readonly_maps": map_receipt,
        "publish_commit_snapshot": after, "timing": {**result["timing"], "spawn_unix_ns": spawn,
            "exit_observed_unix_ns": exited, "close_started_unix_ns": close_started,
            "runtime_closed_unix_ns": closed_at, "publish_committed_unix_ns": committed_at,
            "spawn_to_ready_seconds": (result["timing"]["converter_ready_unix_ns"]-spawn)/1e9,
            "cleanup_close_commit_seconds": (committed_at-result["runtime_hold"]["hold_return_unix_ns"])/1e9},
        "worker_stderr_sha256": current["worker_stderr_sha256"], "retry_count": 0}
