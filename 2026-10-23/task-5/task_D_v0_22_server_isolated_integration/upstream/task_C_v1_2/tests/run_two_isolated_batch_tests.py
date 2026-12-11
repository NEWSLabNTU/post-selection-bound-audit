#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))

from identity_compare import compare_identities  # noqa: E402
from thin_batch_control import BatchRegistry, BatchService, FLOOR_BYTES  # noqa: E402


def h(label: str) -> str:
    return hashlib.sha256(label.encode("utf-8")).hexdigest()


def write_json(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def rel(path: Path) -> str:
    return path.resolve().relative_to(ROOT.resolve()).as_posix()


def request(service: BatchService, op: str, **payload):
    return service.dispatch({"op": op, **payload})


def require_ok(response):
    if not response.get("ok"):
        raise AssertionError(response)
    return response["result"]


def require_error(response, code: str):
    if response.get("ok") or response.get("error", {}).get("code") != code:
        raise AssertionError({"expected_error": code, "actual": response})
    return response["error"]


def binding(project: Path, batch_id: str, ordinal: int, plan: str, workers: int = 1,
            list_label: str | None = None):
    return {
        "batch_id": batch_id,
        "ordinal": ordinal,
        "stage": "scenes",
        "output_root": str(project / "batches" / batch_id),
        "plan_sha256": plan,
        "list_sha256": h(list_label or f"list-{batch_id}"),
        "conversion_config_sha256": h("conversion-config"),
        "read_config_sha256": h("read-config"),
        "code_version_sha256": h("task-c-v1.2-code"),
        "sample_plan_sha256": h("sample-plan"),
        "estimate_config_sha256": h("task-e-v0.7-estimate"),
        "requested_workers": workers,
    }


def cheap_pass():
    rows = [
        {"recording_id": "rec-a", "actual_anchor_timestamp_us": 100},
        {"recording_id": "rec-b", "actual_anchor_timestamp_us": 200},
    ]
    return compare_identities(rows, rows, outputs_committed=True)


def preprocess_pass():
    target_sha = h("target-ids")
    return {
        "status": "PASS", "timed_out": False, "exit_code": 0, "mismatch_count": 0,
        "checker_sha256": h("task-e-checker"), "sample_manifest_sha256": h("sample-manifest"),
        "expected_target_ids_sha256": target_sha, "observed_target_ids_sha256": target_sha,
    }


def commit_and_gate(service: BatchService, batch_id: str, estimate_sha: str):
    committed = require_ok(request(
        service, "commit", batch_id=batch_id, artifact_manifest_sha256=h(f"manifest-{batch_id}"),
        committed_bytes={"scenes": 1000, "wayformer_h5": 0, "autobot_h5": 0},
        in_flight_bytes=0, remaining_list_sha256=h(f"remaining-{batch_id}"),
        estimate_config_sha256=estimate_sha,
    ))
    evidence = {
        "batch_id": batch_id,
        "artifact_manifest_sha256": h(f"manifest-{batch_id}"),
        "gate_version": "task-c-batch-gate-v1",
        "commit_record_version": committed["commit_record_version"],
        "commit_record_sha256": committed["commit_record_sha256"],
        "committed_bytes": {"scenes": 1000, "wayformer_h5": 0, "autobot_h5": 0},
        "in_flight_bytes": 0,
        "remaining_list_sha256": h(f"remaining-{batch_id}"),
        "estimate_config_sha256": estimate_sha,
        "cheap_identity_check": cheap_pass(),
        "preprocess_target_check": preprocess_pass(),
        "decision": "PASS",
    }
    gated = require_ok(request(service, "evaluate_gate", batch_id=batch_id, evidence=evidence))
    return committed, gated, evidence


def case_01_success(case_root: Path) -> dict:
    project = case_root / "project"
    project.mkdir(parents=True)
    db = case_root / "batch_control.sqlite3"
    endpoint = case_root / "batch-control.test.endpoint"
    write_json(endpoint, {"kind": "isolated_in_process_dispatcher", "case": "01"})
    write_json(case_root / "endpoint.json", {"kind": "isolated_in_process_dispatcher", "path": rel(endpoint)})
    now = 1000.0
    registry = BatchRegistry(db, project, now=lambda: now, disk_free=lambda _p: FLOOR_BYTES + 10_000)
    service = BatchService(registry)
    try:
        plan = h("plan-one")
        bound = binding(project, "batch-0001", 1, plan)
        registered = require_ok(request(service, "register", binding=bound))
        if registered["idempotent_replay"]:
            raise AssertionError("new batch replayed")
        require_ok(request(service, "approve_first_batch", batch_id="batch-0001",
                           approval_record_sha256=h("synthetic-test-only-approval")))
        running = require_ok(request(service, "mark_running", batch_id="batch-0001"))
        if running["effective_workers"] != 1:
            raise AssertionError("initial workers are not 1")
        committed, gated, _ = commit_and_gate(service, "batch-0001", bound["estimate_config_sha256"])
        replay = require_ok(request(service, "register", binding=bound))
        if not replay["idempotent_replay"] or replay["charge_count"] != 1 or replay["new_charge_applied"]:
            raise AssertionError("idempotent receipt charged twice")
        status = require_ok(request(service, "status", batch_id="batch-0001"))
        result = {
            "case": "01_success_idempotent",
            "status": "PASS",
            "sqlite": rel(db), "endpoint": rel(endpoint),
            "binding_sha256": registered["binding_sha256"],
            "commit_record_sha256": committed["commit_record_sha256"],
            "pass_receipt_sha256": gated["pass_receipt_sha256"],
            "replay_charge_count": replay["charge_count"],
            "replay_new_charge_applied": replay["new_charge_applied"],
            "final_state": status["batch"]["state"],
            "final_gate_state": status["batch"]["gate_state"],
        }
        write_json(case_root / "result.json", result)
        return result
    finally:
        registry.close()


def case_02_fail_closed(case_root: Path) -> dict:
    project = case_root / "project"
    project.mkdir(parents=True)
    db = case_root / "batch_control.sqlite3"
    endpoint = case_root / "batch-control.test.endpoint"
    write_json(endpoint, {"kind": "isolated_in_process_dispatcher", "case": "02"})
    write_json(case_root / "endpoint.json", {"kind": "isolated_in_process_dispatcher", "path": rel(endpoint)})
    clock = {"now": 2000.0}
    registry = BatchRegistry(db, project, now=lambda: clock["now"], disk_free=lambda _p: FLOOR_BYTES + 10_000)
    service = BatchService(registry)
    assertions = []
    try:
        expected = [
            {"recording_id": "rec-a", "actual_anchor_timestamp_us": 100},
            {"recording_id": "rec-b", "actual_anchor_timestamp_us": 200},
            {"recording_id": "rec-c", "actual_anchor_timestamp_us": 300},
        ]
        expected_path = case_root / "expected_identities.json"
        write_json(expected_path, {"identities": expected})

        def cli_compare(label: str, published_rows):
            published_path = case_root / f"published_{label}.json"
            write_json(published_path, {"identities": published_rows})
            completed = subprocess.run(
                [sys.executable, "-B", str(ROOT / "code" / "identity_compare.py"),
                 "--expected", str(expected_path), "--published", str(published_path),
                 "--outputs-committed"],
                text=True, capture_output=True,
            )
            (case_root / f"identity_compare_{label}.stdout.json").write_text(completed.stdout, encoding="utf-8")
            (case_root / f"identity_compare_{label}.stderr.txt").write_text(completed.stderr, encoding="utf-8")
            if completed.returncode != 2:
                raise AssertionError({"label": label, "expected_exit": 2, "actual": completed.returncode})
            return json.loads(completed.stdout)

        deleted = cli_compare("deleted_one", expected[:-1])
        if deleted["status"] != "FAIL" or "MISSING_IDENTITIES" not in deleted["errors"]:
            raise AssertionError("deleted identity was not reported")
        assertions.append("deleted_identity_rejected")
        duplicated_rows = [expected[0], expected[1], expected[1], expected[2]]
        duplicated = cli_compare("duplicated_one", duplicated_rows)
        if duplicated["status"] != "FAIL" or "PUBLISHED_IDENTITIES_NOT_UNIQUE" not in duplicated["errors"]:
            raise AssertionError("duplicated identity was not reported")
        assertions.append("duplicated_identity_rejected")

        plan = h("plan-two")
        b1 = binding(project, "batch-a", 1, plan)
        require_ok(request(service, "register", binding=b1))
        require_ok(request(service, "approve_first_batch", batch_id="batch-a",
                           approval_record_sha256=h("synthetic-test-approval-a")))
        require_ok(request(service, "mark_running", batch_id="batch-a"))
        _, gated, _ = commit_and_gate(service, "batch-a", b1["estimate_config_sha256"])

        conflict = dict(b1)
        conflict["list_sha256"] = h("different-list")
        require_error(request(service, "register", binding=conflict), "BATCH_HASH_CONFLICT")
        assertions.append("same_id_different_hash_rejected")

        b2 = binding(project, "batch-b", 2, plan, workers=2)
        require_ok(request(service, "register", binding=b2))
        live = {
            "evidence_version": "task-c-live-space-evidence-v1",
            "observed_unix_seconds": clock["now"], "df_free_bytes": FLOOR_BYTES + 10_000,
            "ledger_committed_bytes": 1000, "ledger_in_flight_bytes": 0,
            "ledger_summary_sha256": h("ledger-summary-fresh"), "next_reservation_bytes": 1000,
            "reserve_free_bytes": FLOOR_BYTES,
        }
        stale_live = {**live, "observed_unix_seconds": clock["now"] - 61}
        require_error(request(
            service, "admit_next", previous_batch_id="batch-a", next_batch_id="batch-b",
            pass_receipt_sha256=gated["pass_receipt_sha256"], live_space_evidence=stale_live,
        ), "STALE_OR_REUSED_PASS_REJECTED")
        assertions.append("stale_live_df_and_ledger_evidence_rejected")
        admitted = require_ok(request(
            service, "admit_next", previous_batch_id="batch-a", next_batch_id="batch-b",
            pass_receipt_sha256=gated["pass_receipt_sha256"], live_space_evidence=live,
        ))
        if admitted["effective_workers"] != 1 or admitted["promotion_confirmed"]:
            raise AssertionError("unconfirmed promotion did not remain at worker tier 1")
        assertions.append("unconfirmed_promotion_kept_current_tier")

        b3 = binding(project, "batch-c", 2, plan)
        require_ok(request(service, "register", binding=b3))
        require_error(request(
            service, "admit_next", previous_batch_id="batch-a", next_batch_id="batch-c",
            pass_receipt_sha256=gated["pass_receipt_sha256"], live_space_evidence=live,
        ), "STALE_OR_REUSED_PASS_REJECTED")
        assertions.append("old_pass_reuse_rejected")

        partial = binding(project, "partial-a", 1, h("partial-plan"))
        require_ok(request(service, "register", binding=partial))
        require_ok(request(service, "approve_first_batch", batch_id="partial-a",
                           approval_record_sha256=h("synthetic-test-approval-partial")))
        require_ok(request(service, "mark_running", batch_id="partial-a"))
        require_ok(request(
            service, "retain_partial", batch_id="partial-a",
            committed_bytes={"scenes": 333, "wayformer_h5": 0, "autobot_h5": 0}, reason="synthetic",
        ))
        require_error(request(service, "register", binding=partial), "BATCH_STATE_REJECTED")
        partial_status = require_ok(request(service, "status", batch_id="partial-a"))
        if partial_status["charge"] is None or partial_status["batch"]["state"] != "PARTIAL":
            raise AssertionError("partial retained output was not charged")
        assertions.append("partial_replay_rejected_and_charge_retained_once")

        fail = binding(project, "gate-fail-a", 1, h("gate-fail-plan"))
        require_ok(request(service, "register", binding=fail))
        require_ok(request(service, "approve_first_batch", batch_id="gate-fail-a",
                           approval_record_sha256=h("synthetic-test-approval-fail")))
        require_ok(request(service, "mark_running", batch_id="gate-fail-a"))
        committed = require_ok(request(
            service, "commit", batch_id="gate-fail-a", artifact_manifest_sha256=h("manifest-gate-fail-a"),
            committed_bytes={"scenes": 444, "wayformer_h5": 0, "autobot_h5": 0}, in_flight_bytes=0,
            remaining_list_sha256=h("remaining-gate-fail-a"),
            estimate_config_sha256=fail["estimate_config_sha256"],
        ))
        bad_evidence = {
            "batch_id": "gate-fail-a", "artifact_manifest_sha256": h("manifest-gate-fail-a"),
            "gate_version": "task-c-batch-gate-v1", "commit_record_version": "batch-commit-v1",
            "commit_record_sha256": committed["commit_record_sha256"],
            "committed_bytes": {"scenes": 444, "wayformer_h5": 0, "autobot_h5": 0},
            "in_flight_bytes": 0, "remaining_list_sha256": h("remaining-gate-fail-a"),
            "estimate_config_sha256": fail["estimate_config_sha256"],
            "cheap_identity_check": cheap_pass(),
            "preprocess_target_check": {**preprocess_pass(), "status": "ERROR", "timed_out": True, "exit_code": 124},
            "decision": "PASS",
        }
        require_error(request(service, "evaluate_gate", batch_id="gate-fail-a", evidence=bad_evidence),
                      "GATE_REJECTED")
        failed_status = require_ok(request(service, "status", batch_id="gate-fail-a"))
        if failed_status["batch"]["gate_state"] != "FAIL" or failed_status["charge"] is None:
            raise AssertionError("failed gate did not retain charged committed output")
        assertions.append("timeout_script_error_gate_failed_but_charge_retained")

        result = {
            "case": "02_fail_closed",
            "status": "PASS",
            "sqlite": rel(db), "endpoint": rel(endpoint),
            "assertions": assertions,
            "deleted_identity_errors": deleted["errors"],
            "duplicated_identity_errors": duplicated["errors"],
        }
        write_json(case_root / "result.json", result)
        return result
    finally:
        registry.close()


def main() -> int:
    run_id = time.strftime("run_%Y%m%dT%H%M%SZ", time.gmtime())
    run_root = ROOT / "test_artifacts" / run_id
    run_root.mkdir(parents=True, exist_ok=False)
    results = []
    try:
        results.append(case_01_success(run_root / "case_01"))
        results.append(case_02_fail_closed(run_root / "case_02"))
        status = "PASS"
        exit_code = 0
    except BaseException as exc:
        results.append({"status": "FAIL", "error": f"{type(exc).__name__}: {exc}"})
        status = "FAIL"
        exit_code = 1
    summary = {
        "schema": "task-c-two-isolated-batch-tests-v1",
        "run_id": run_id,
        "status": status,
        "case_count": 2,
        "production_ledger_touched": False,
        "production_endpoint_touched": False,
        "server_touched": False,
        "results": results,
    }
    write_json(run_root / "RESULT.json", summary)
    print(json.dumps({"result": str(run_root / "RESULT.json"), "status": status}, sort_keys=True))
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
