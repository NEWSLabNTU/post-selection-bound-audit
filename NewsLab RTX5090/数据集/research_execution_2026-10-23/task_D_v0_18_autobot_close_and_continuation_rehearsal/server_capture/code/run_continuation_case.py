#!/usr/bin/env python3
"""Exercise the real C v1.6 RPC boundary and stop at a mock dispatcher."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import sqlite3
import sys
import time
from pathlib import Path
from typing import Any


FLOOR = 4_000_000_000_000


def canonical(value: object) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def digest(value: object) -> str:
    return hashlib.sha256(canonical(value).encode("utf-8")).hexdigest()


def write_new(path: Path, value: object) -> None:
    with path.open("x", encoding="utf-8") as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2, sort_keys=True)
        handle.write("\n")
        handle.flush()
        os.fsync(handle.fileno())


def ledger_summary(database: Path) -> dict[str, Any]:
    connection = sqlite3.connect(f"file:{database.resolve()}?mode=ro", uri=True)
    connection.row_factory = sqlite3.Row
    reservations = [dict(row) for row in connection.execute("SELECT * FROM reservations ORDER BY created_unix_ns")]
    artifacts = [dict(row) for row in connection.execute("SELECT * FROM artifacts ORDER BY committed_unix_ns")]
    connection.close()
    unsettled = [row for row in reservations if row["state"] in ("ACTIVE", "HELD")]
    return {
        "reservations": reservations,
        "artifacts": artifacts,
        "unsettled_tokens": [row["token"] for row in unsettled],
        "inflight_unwritten_bytes": sum(int(row["reserved_bytes"]) - int(row["actual_written_bytes"]) for row in unsettled),
        "committed_bytes": sum(int(row["actual_allocated_bytes"]) for row in artifacts),
        "summary_sha256": digest({"reservations": reservations, "artifacts": artifacts}),
    }


def binding(plan: dict[str, Any], which: str, project: Path) -> dict[str, Any]:
    first = plan["first_batch"]
    nxt = plan["next_batch"]
    row = first if which == "first" else nxt
    return {
        "batch_id": row["batch_id"],
        "ordinal": int(row["ordinal"]),
        "stage": "scenes",
        "output_root": str((project / "mock_outputs" / row["batch_id"]).resolve()),
        "plan_sha256": plan["base_machine_plan_payload_sha256"],
        "list_sha256": first["list_sha256"] if which == "first" else nxt["identity_payload_sha256"],
        "conversion_config_sha256": "1fea061fd6537ea27f01a47fafac49291ede93b0faae82860f2a567474e7d7a3",
        "read_config_sha256": "1b5448422df9f812ba534d39addffe11623d80e2c1370a654c3f670190b2d75d",
        "code_version_sha256": plan["c_candidate"]["code_bundle_sha256"],
        "sample_plan_sha256": plan["corrected_autobot_sample_gate"]["sample_sha256"],
        "estimate_config_sha256": plan["base_machine_plan_file_sha256"],
        "requested_workers": 1,
    }


def validate_corrected_gate(gate: dict[str, Any], plan: dict[str, Any]) -> None:
    expected = plan["corrected_autobot_sample_gate"]
    checks = {
        "status": gate.get("status") == "PASS",
        "a_list": gate.get("a_list_sha256") == expected["a_list_sha256"],
        "sample": gate.get("sample_sha256") == expected["sample_sha256"],
        "h5": gate.get("h5_sha256") == expected["h5_sha256"],
        "checker": gate.get("corrected_checker_sha256") == expected["checker_sha256"],
        "target_counts": gate.get("targets_expected") == gate.get("targets_actual") == 292,
        "identity_counts": all(int(gate.get(name, -1)) == 0 for name in ("missing_count", "unexpected_count", "duplicate_identity_count", "unmapped_count")),
        "target_hash": gate.get("expected_target_ids_sha256") == gate.get("observed_target_ids_sha256"),
        "ego_training": gate.get("expected_ego_training_targets") == gate.get("expected_ego_training_targets_present") == 7,
        "scene_sdc": gate.get("scene_sdc_mappings_expected") == gate.get("scene_sdc_mappings_passed") == 8,
        "read_only": gate.get("read_only") is True and gate.get("h5_rewritten") is False,
    }
    if not all(checks.values()):
        raise RuntimeError(f"corrected gate evidence rejected: {checks}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--case", choices=("preclose", "postclose"), required=True)
    parser.add_argument("--batch-client-code", type=Path, required=True)
    parser.add_argument("--endpoint", type=Path, required=True)
    parser.add_argument("--project-root", type=Path, required=True)
    parser.add_argument("--ledger-copy", type=Path, required=True)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--gate-evidence", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    sys.path.insert(0, str(args.batch_client_code.resolve()))
    from batch_client import BatchClient, BatchClientError

    plan = json.loads(args.plan.read_text(encoding="utf-8"))
    gate = json.loads(args.gate_evidence.read_text(encoding="utf-8"))
    validate_corrected_gate(gate, plan)
    client = BatchClient(args.endpoint)
    first = binding(plan, "first", args.project_root)
    nxt = binding(plan, "next", args.project_root)
    client.call("register", binding=first)
    client.call("register", binding=nxt)
    client.call("approve_first_batch", batch_id=first["batch_id"], approval_record_sha256="a" * 64)
    client.call("mark_running", batch_id=first["batch_id"])
    committed = client.call(
        "commit", batch_id=first["batch_id"],
        artifact_manifest_sha256=plan["first_batch"]["artifact_manifest_sha256"],
        committed_bytes={"scenes": plan["first_batch"]["scene_committed_bytes"], "wayformer_h5": 0, "autobot_h5": 0},
        in_flight_bytes=0, remaining_list_sha256=plan["remaining_after_first_batch_identity_payload_sha256"],
        estimate_config_sha256=first["estimate_config_sha256"],
    )
    preprocess = {
        "status": "PASS", "timed_out": False, "exit_code": 0, "mismatch_count": 0,
        "checker_sha256": gate["corrected_checker_sha256"],
        "sample_manifest_sha256": gate["sample_sha256"],
        "expected_target_ids_sha256": gate["expected_target_ids_sha256"],
        "observed_target_ids_sha256": gate["observed_target_ids_sha256"],
        "expected_ego_training_targets": 7,
        "expected_ego_training_targets_present": 7,
        "scene_sdc_mappings_expected": 8,
        "scene_sdc_mappings_passed": 8,
        "scope_note": gate["scope_note"],
    }
    gate_receipt = client.call(
        "evaluate_gate", batch_id=first["batch_id"], evidence={
            "batch_id": first["batch_id"],
            "artifact_manifest_sha256": plan["first_batch"]["artifact_manifest_sha256"],
            "gate_version": "task-c-batch-gate-v1",
            "commit_record_version": committed["commit_record_version"],
            "commit_record_sha256": committed["commit_record_sha256"],
            "committed_bytes": {"scenes": plan["first_batch"]["scene_committed_bytes"], "wayformer_h5": 0, "autobot_h5": 0},
            "in_flight_bytes": 0,
            "remaining_list_sha256": plan["remaining_after_first_batch_identity_payload_sha256"],
            "estimate_config_sha256": first["estimate_config_sha256"],
            "cheap_identity_check": {
                "status": "PASS", "expected_count": 1416, "published_count": 1416,
                "missing_count": 0, "extra_count": 0,
                "duplicate_expected_count": 0, "duplicate_published_count": 0,
                "outputs_committed": True,
            },
            "preprocess_target_check": preprocess,
            "decision": "PASS",
        },
    )
    ledger = ledger_summary(args.ledger_copy)
    free = shutil.disk_usage(args.project_root).free
    live = {
        "evidence_version": "task-c-live-space-evidence-v1",
        "observed_unix_seconds": time.time(),
        "df_free_bytes": free,
        "ledger_committed_bytes": ledger["committed_bytes"],
        "ledger_in_flight_bytes": ledger["inflight_unwritten_bytes"],
        "ledger_summary_sha256": ledger["summary_sha256"],
        "next_logical_limit_bytes": plan["next_batch"]["logical_scene_estimate_bytes"],
        "next_reservation_bytes": plan["next_batch"]["expected_reservation_bytes"],
        "reservation_sizing_version": "task-c-logical-reservation-v1",
        "allocation_quantum_bytes": 4096,
        "artifact_margin_bytes": 65536,
        "reserve_free_bytes": FLOOR,
    }
    expected_reject = args.case == "preclose"
    try:
        admission = client.call(
            "admit_next", previous_batch_id=first["batch_id"], next_batch_id=nxt["batch_id"],
            pass_receipt_sha256=gate_receipt["pass_receipt_sha256"], live_space_evidence=live,
        )
    except BatchClientError as exc:
        if not expected_reject or "another unsettled" not in str(exc):
            raise
        result = {
            "schema": "task-d-v0.18-continuation-case-v0.1",
            "case": args.case,
            "status": "PASS_REJECTED_BEFORE_DISPATCH",
            "error": str(exc),
            "ledger": ledger,
            "corrected_gate_bound": True,
            "mock_dispatcher_called": False,
            "production_dispatch_called": False,
        }
    else:
        if expected_reject:
            raise RuntimeError("preclose copy unexpectedly reached admission")
        mock_dispatch = {
            "schema": "task-d-v0.18-hard-stop-mock-dispatch-v0.1",
            "called": True,
            "batch_id": nxt["batch_id"],
            "production_submit": False,
            "reason": "continuation_authorized=false; boundary evidence only",
        }
        result = {
            "schema": "task-d-v0.18-continuation-case-v0.1",
            "case": args.case,
            "status": "PASS_DISPATCH_BOUNDARY_REACHED_HARD_STOPPED",
            "admission": admission,
            "ledger": ledger,
            "corrected_gate_bound": True,
            "mock_dispatcher": mock_dispatch,
            "mock_dispatcher_called": True,
            "production_dispatch_called": False,
        }
    write_new(args.output, result)
    print(json.dumps({"case": args.case, "status": result["status"], "output": str(args.output)}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
