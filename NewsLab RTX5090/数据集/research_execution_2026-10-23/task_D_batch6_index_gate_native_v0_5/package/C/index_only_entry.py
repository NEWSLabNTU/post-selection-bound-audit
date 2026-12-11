"""Narrow index-only entry: bound committed source, fresh leaf/task/RPC token.

CLI stdout is a receipt for D to save in its accounted runtime. No controller,
no close-held, no recording conversion, and no writable source-ledger handle.
"""
from __future__ import annotations

import argparse
import json
import sqlite3
import sys
from pathlib import Path

import production_entry as converter
from anchor_81_adapter import load_anchor_rows
from cross_stage_ledger import LedgerConfig
from ledger_client import LedgerClient
from native_h5_ledger_adapter import tree_allocated_bytes
from recording_dispatcher import RecordingDispatcher, DispatchFailed, read_bound, under, identity, process_identity
from index_payloads import IndexRejected, read_recording_inputs, aggregate_index_payloads, index_reservation
from index_publisher import check_index_policy, write_reserved_index, index_validation_record
from batch6_external_approval import select_fixed_branch, authorize_fixed_index


def load_json(binding):
    return json.loads(read_bound(binding).read_text(encoding="utf-8"))


def verify_code(hashes):
    directory = Path(__file__).parent
    if set(hashes) != {p.name for p in directory.glob("*.py")}:
        raise IndexRejected("bind every delivered C code file")
    for name, expected in hashes.items():
        read_bound({"path": str(directory / name), "sha256": expected})
        loaded = sys.modules.get(Path(name).stem)
        if loaded is not None and converter.sha256_file(Path(loaded.__file__)) != expected:
            raise IndexRejected("loaded C code differs: " + name)


def verify_committed_snapshot(snapshot_binding, completed, isolation_root, target_ledger, rebindings=None):
    """D supplies a hash-bound, checkpointed read-only copy, not a live database.

    Verify selected original reservations, artifacts and commit events; no
    modifications or copying/importing original charges into the target ledger.
    """
    path = read_bound(snapshot_binding)
    under(isolation_root, path)
    if path == target_ledger or any(Path(str(path) + suffix).exists() for suffix in ("-wal", "-shm", "-journal")):
        raise IndexRejected("source must be standalone snapshot, separate from target ledger")
    hashes, task_ids, tokens, roots = {}, set(), set(), set()
    with sqlite3.connect(path.as_uri() + "?mode=ro&immutable=1", uri=True) as db:
        db.row_factory = sqlite3.Row
        for record in completed:
            commit, reservation = record["commit"], record["reservation"]
            token, task_id = commit["token"], reservation["task_id"]
            root = str(Path(record["output_root"]).resolve())
            if token in tokens or task_id in task_ids or root in roots:
                raise IndexRejected("duplicate source commit/token/task/root")
            tokens.add(token); task_ids.add(task_id); roots.add(root)
            row = db.execute("SELECT * FROM reservations WHERE token=?", (token,)).fetchone()
            artifact = db.execute("SELECT * FROM artifacts WHERE artifact_id=?", (commit["artifact_id"],)).fetchone()
            if row is None or artifact is None:
                raise IndexRejected("source commit absent from bound snapshot")
            if reservation["token"] != token or row["task_id"] != task_id or row["state"] != "COMMITTED" or row["stage"] != "scenes":
                raise IndexRejected("source reservation not exact COMMITTED scenes record")
            amount = commit["committed_bytes"]
            if type(amount) is not int or amount <= 0 or row["actual_written_bytes"] != amount:
                raise IndexRejected("source committed amount mismatch")
            if (str(Path(row["output_root"]).resolve()) != root or str(Path(commit["path"]).resolve()) != root
                or str(Path(artifact["path"]).resolve()) != root or artifact["task_id"] != task_id
                or artifact["stage"] != "scenes" or artifact["actual_allocated_bytes"] != amount
                or artifact["source"] != "PRODUCTION_COMMIT" or not artifact["sha256"]):
                raise IndexRejected("source artifact/path/task/amount binding mismatch")
            events = [json.loads(x[0]) for x in db.execute(
                "SELECT payload_json FROM events WHERE kind='reservation_committed' AND task_id=?", (task_id,))]
            if events != [{"token": token, "artifact_id": commit["artifact_id"], "actual_allocated_bytes": amount}]:
                raise IndexRejected("source commit event absent/ambiguous/mismatched")
            approved = (rebindings or {}).get(token)
            if approved is not None:
                from published_revalidation import require_exact_rebinding
                hashes[record["output_root"]] = require_exact_rebinding(record, artifact, approved)
            else:
                if tree_allocated_bytes(Path(root)) != amount:
                    raise IndexRejected("source allocated bytes changed since commit")
                hashes[record["output_root"]] = artifact["sha256"]
    read_bound(snapshot_binding)  # reject changes during verification
    return hashes, task_ids


def dispatch_index_only(*, request_path, request_sha256, held_exception_validator=None, preflight_only=False):
    spec = load_json({"path": str(request_path), "sha256": request_sha256})
    if spec.get("schema") != "task-c-index-only-v1":
        raise IndexRejected("index-only request schema mismatch")
    if spec.get("execution") != {"workers": 1, "internal_threads": 1, "gpu": False}:
        raise IndexRejected("serial CPU execution required")
    verify_code(spec["code_sha256"])
    plan = load_json(spec["plan"])
    plan_sha, batch_id = spec["plan"]["sha256"], spec["batch_id"]
    external_proof = None
    if select_fixed_branch(spec, plan):
        external_proof = authorize_fixed_index(spec, plan)
    elif spec["mode"] == "PRODUCTION":
        auth = plan.get("authorization", {})
        if any(auth.get(k) is not True for k in ("production", "continuation", "index_only_recovery")):
            raise IndexRejected("separate production index-only recovery authorization absent")
    elif spec["mode"] != "ISOLATION":
        raise IndexRejected("unknown index-only mode")
    config_path = read_bound(spec["ledger_config"])
    cfg = LedgerConfig.load(config_path)
    if spec["endpoint"] != cfg.endpoint:
        raise IndexRejected("endpoint/config binding mismatch")
    root = under(cfg.project_root, spec["output_root"])
    isolation = Path(spec["isolation_root"]).resolve(strict=True)
    # Read-only snapshots are always required in an explicit evidence namespace.
    if spec["mode"] == "ISOLATION":
        under(isolation, root); under(isolation, cfg.ledger_path)
        if cfg.endpoint["kind"] == "unix":
            under(isolation, cfg.endpoint["path"])
        elif cfg.endpoint.get("host") != "127.0.0.1":
            raise IndexRejected("isolated TCP must be loopback")
    if root.exists() or not root.parent.is_dir():
        raise IndexRejected("index-only requires new leaf and existing parent")
    maximum = check_index_policy(spec["index"])
    admission = spec["admission"]
    if admission.get("state") != "ADMITTED" or admission.get("next_batch_id") != batch_id or admission.get("plan_sha256") != plan_sha:
        raise IndexRejected("index-only admission batch/plan mismatch")
    client = LedgerClient(spec["endpoint"])
    guard = RecordingDispatcher(held_exception_validator=held_exception_validator)
    guard._quiescent(client)  # identical existing gate: NEVER a second HELD exception

    source = spec["source"]
    old_spec, old_plan = load_json(source["dispatch_spec"]), load_json(source["plan"])
    failed = load_json(source["failure_receipt"])
    if (old_spec["batch_id"] != batch_id or old_spec["plan_sha256"] != source["plan"]["sha256"]
        or failed.get("batch_id") != batch_id or failed.get("plan_sha256") != source["plan"]["sha256"]
        or failed.get("status") != "FAILED_NO_CONTINUATION"):
        raise IndexRejected("original failure/plan/spec batch binding mismatch")
    old_root = Path(old_spec["output_root"]).resolve()
    if root == old_root or old_root in root.parents or root in old_root.parents:
        raise IndexRejected("new index must be disjoint from original batch root")
    rows = load_anchor_rows(read_bound(old_spec["batch_list"]), old_spec["batch_list"]["sha256"])
    for p in (old_plan, plan):
        batches = [b for b in p["batches"] if b["batch_id"] == batch_id]
        if len(batches) != 1 or load_json(batches[0]["identities"]) != [list(identity(r)) for r in rows]:
            raise IndexRejected("frozen batch identities/order mismatch")
    groups = {}
    for row in rows:
        if "eligible_vehicle_track_ids_json" not in row:
            raise IndexRejected("missing A target ID binding")
        groups.setdefault(str(row["recording_id"]), []).append(row)
    completed = failed["completed_recordings"]
    if [r["recording_id"] for r in completed] != list(groups) or [r["recording_id"] for r in old_spec["recordings"]] != list(groups):
        raise IndexRejected("original complete recording sequence mismatch")
    for i, (item, record) in enumerate(zip(old_spec["recordings"], completed)):
        if (load_anchor_rows(read_bound(item["list"]), item["list"]["sha256"]) != groups[item["recording_id"]]
            or item["task_id"] != record["reservation"]["task_id"]
            or Path(record["output_root"]).resolve() != old_root / "recordings" / f"{i:06d}"):
            raise IndexRejected("original sublist/task/output binding mismatch")
    rebindings = None
    if source.get("revalidation_registry") is not None:
        from published_revalidation import approved_records
        all_approved = approved_records(source["revalidation_registry"], plan, spec["mode"])
        rebindings = {r["commit"]["token"]: all_approved[r["commit"]["token"]] for r in completed
            if r["commit"]["token"] in all_approved}
        if len(rebindings) != 1 or completed[0]["commit"]["token"] not in rebindings:
            raise IndexRejected("registry must apply exactly to this batch's first original recording")
        if next(iter(rebindings.values()))["batch_id"] != batch_id:
            raise IndexRejected("revalidation batch mismatch")
    tree_hashes, source_tasks = verify_committed_snapshot(source["ledger_snapshot"], completed, isolation, cfg.ledger_path, rebindings)
    if spec["index"]["task_id"] in source_tasks or spec["index"]["task_id"] == old_spec["index"]["task_id"]:
        raise IndexRejected("index-only requires a new task ID")
    snapshots = read_recording_inputs(completed, tree_hashes)
    payloads = aggregate_index_payloads(batch_id, rows, snapshots, root, plan_sha, request_sha256)
    sizing = index_reservation(payloads, maximum_reservation_bytes=maximum,
        allocation_quantum=cfg.allocation_quantum_bytes, artifact_margin=cfg.per_artifact_allocation_margin_bytes)
    if preflight_only:
        result = {"status": "PREFLIGHT_ONLY_NO_RESERVE", "batch_id": batch_id, "index_sizing": sizing,
                "referenced_committed_bytes": sum(r["commit"]["committed_bytes"] for r in completed)}
        if external_proof is not None:
            result.update(plan_sha256=plan_sha, external_approval_proof=external_proof)
        return result
    guard._quiescent(client)  # repeat after long input checks, before RPC reserve/df
    current = {"task_id": spec["index"]["task_id"], "output_root": str(root), "phase": "RESERVING_INDEX"}
    try:
        reservation = client.reserve(task_id=current["task_id"], stage="scenes",
            component=spec["index"]["component"], output_root=str(root), bytes_requested=sizing["required_reservation_bytes"])
        current.update(reservation=reservation, phase="WRITING_INDEX_ONLY")
        commit = write_reserved_index(client, reservation, root, payloads, sizing, cfg)
        current = None
        validation = index_validation_record(batch_id=batch_id, root=root, payloads=payloads,
            commit=commit, plan_sha256=plan_sha, spec_sha256=request_sha256, forbidden_roots=[old_root / "index"])
        result = {"schema": "task-c-index-only-result-v1", "status": "COMMITTED", "batch_id": batch_id,
            "plan_sha256": plan_sha, "request_sha256": request_sha256, "scene_root": str(root),
            "source": source, "referenced_recordings": completed,
            "source_revalidation_tokens": sorted(rebindings or {}),
            "referenced_committed_bytes": sum(r["commit"]["committed_bytes"] for r in completed),
            "committed_bytes": commit["committed_bytes"], "index_commit": commit, "index_sizing": sizing,
            "index_validation_record": validation, "products": validation["products"],
            "new_recording_reservations": 0, "process": process_identity(), "retry_count": 0}
        if external_proof is not None:
            result["external_approval_proof"] = external_proof
        return result
    except BaseException as exc:
        report = {"status": "FAILED_NO_CONTINUATION", "batch_id": batch_id, "error": f"{type(exc).__name__}: {exc}",
            "current": current, "referenced_recordings": completed, "process": process_identity(),
            "hold": getattr(exc, "ledger_hold", None), "hold_error": getattr(exc, "ledger_hold_error", None), "retry_count": 0}
        try:
            report["ledger_status_after_failure"] = client.status()
        except Exception as status_exc:
            report["ledger_status_uncertain"] = str(status_exc)
        raise DispatchFailed(report) from exc


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request", type=Path, required=True)
    parser.add_argument("--request-sha256", required=True)
    parser.add_argument("--preflight-only", action="store_true")
    args = parser.parse_args()
    spec = load_json({"path": str(args.request), "sha256": args.request_sha256})
    validator = None
    if spec.get("held_exception"):
        from main_controller_held_exception import ExactHeldExceptionValidator
        cfg = load_json(spec["ledger_config"])
        h = spec["held_exception"]
        validator = ExactHeldExceptionValidator.approved_d_v0_12(database=Path(cfg["ledger_path"]),
            binding_path=read_bound(h["binding"]), checker_module_path=read_bound(h["checker"]))
    print(json.dumps(dispatch_index_only(request_path=args.request, request_sha256=args.request_sha256,
        held_exception_validator=validator, preflight_only=args.preflight_only), sort_keys=True))


if __name__ == "__main__":
    try:
        main()
    except BaseException as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc), "native_failure": getattr(exc, "report", None)}), file=sys.stderr)
        raise
