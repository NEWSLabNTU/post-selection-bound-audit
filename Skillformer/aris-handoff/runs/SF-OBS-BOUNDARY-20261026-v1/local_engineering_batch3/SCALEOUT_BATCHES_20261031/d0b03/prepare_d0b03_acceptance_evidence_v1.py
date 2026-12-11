"""Assemble pinned local-only acceptance evidence for completed d0b03.

This helper performs no server access and opens no numeric arrays.  It only
pins already-written JSON/text evidence, derives the pre-registered extractor
grid counts from the four fixed timeline payloads, and audits the exact
worker_argv -> worker_request -> extraction_argv CUDA-disable chain.  The
reviewed validate_full_batch_acceptance_v3.py remains the acceptance logic.
"""
from __future__ import annotations

import copy
import hashlib
import json
import os
import shlex
from datetime import datetime, timezone
from pathlib import Path


CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
BATCH_ID = "d0b03"
PARENTS = [
    "2021.05.14.16.27.17_veh-35",
    "2021.05.17.16.59.41_veh-30",
    "2021.08.18.18.46.28_veh-40",
    "2021.08.18.19.08.11_veh-40",
    "2021.08.23.14.02.02_veh-42",
    "2021.09.13.21.07.09_veh-45",
    "2021.09.24.06.28.45_veh-51",
    "2021.09.28.08.23.59_veh-50",
]
FIXED = {
    "runtime_plan": "206385b43a96aa1771781e6161af0e2e65233e4f10835f6537223ea82e4bc97c",
    "pre_ledger": "b894caf4a47a36676eb0302b42b9717fa65d81689713b600425450022e0aad24",
    "post_ledger": "0b90bf0d75e43b1a597aaa6cb5e396280b9d214928f71e06da8a19b86420aed2",
    "clock": "88db68b656b738c9b4bc42a2cff4399bdebbab4fbb694226720a09a910b07a03",
    "plan_tool": "fd4a29a008d2911f112e5270c3737ac3ba70f79b3ea25379b16f484ede16e069",
    "ledger_tool": "e5ef502fa7e5945e9b17dc39d5d3c8dd71b196b2f2dc350172422dbb23f41bc5",
    "receipt_tool": "4c226983129fc221c22fd6dc8e882aef47a007ec2ab2455d9a2f379edf70d863",
    "original_plan_spec": "1366d1af306b16ee20b7f25b08757487588afef4691ae4fbdc797ef034ae3c36",
    "worker": "0d3bed79c2d58ac18e9ccecdee8c457c1ed31122330538a210f07c8b23013ab0",
}


class Refused(RuntimeError):
    pass


def require(condition, message):
    if not condition:
        raise Refused(message)


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       allow_nan=False, separators=(",", ":")) + "\n").encode("utf-8")


def digest_bytes(raw):
    return hashlib.sha256(raw).hexdigest()


def digest(path):
    return digest_bytes(Path(path).read_bytes())


def pin(path, expected=None):
    path = Path(path).resolve()
    require(path.is_file() and not path.is_symlink(), "pinned path is not a regular file: " + str(path))
    actual = digest(path)
    if expected is not None:
        require(actual == expected, "SHA-256 mismatch: " + str(path))
    return {"path": str(path), "sha256": actual}


def read_json(path, expected=None):
    item = pin(path, expected)
    return json.loads(Path(item["path"]).read_bytes()), item


def new_bytes(path, raw):
    path = Path(path)
    require(not os.path.lexists(path), "output already exists: " + str(path))
    with open(path, "xb") as handle:
        handle.write(raw)


def main():
    here = Path(__file__).resolve().parent
    handoff = next(parent for parent in here.parents if parent.name == "aris-handoff")
    batch = here
    attempt = batch / "BATCH_EXTRACT_ATTEMPT1"
    control = batch / "CONTROL_UPLOAD_ATTEMPT1"
    output_dir = batch / "LOCAL_ACCEPTANCE_V1"
    require(not os.path.lexists(output_dir), "acceptance output already exists")

    package = (handoff / "runs" / CONTRACT / "local_engineering_batch3" /
               "POST_20261101_D0V0_RCHAR_LEDGER_ACCEPTANCE_REVIEW_PACKAGE_V1")
    plan_package = (handoff / "runs" / CONTRACT / "local_engineering_batch3" /
                    "POST_20261101_FULL_BATCH_LEDGER_IMPORT_LOCAL_V1")
    reviewed_plan_dir = (handoff / "runs" / CONTRACT / "local_engineering_batch3" /
                         "POST_REVIEW_161_POLICY_INIT_AND_FIRST_D0_PLAN_20261101" /
                         "FIRST_8_D0_REBUILD")
    preflight = handoff / "runs" / CONTRACT / "preflight"
    ledger_dir = batch.parent / "ledgers" / "D0"

    runtime_plan, runtime_plan_pin = read_json(batch / "bundle" / "plan.json", FIXED["runtime_plan"])
    batch_summary, batch_summary_pin = read_json(attempt / "batch_summary.json")
    require(runtime_plan["contract_id"] == CONTRACT and runtime_plan["role"] == "D0", "runtime plan identity differs")
    require([row["parent_log"] for row in runtime_plan["jobs"]] == PARENTS, "runtime plan parent order differs")
    require(batch_summary["status"] == "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED", "batch is not complete")
    require(batch_summary["accepted_parents"] == batch_summary["planned_parents"] == PARENTS, "accepted parent order differs")
    require(batch_summary["unclosed_running_parent"] is None and batch_summary["reason"] is None, "batch did not close cleanly")
    require(batch_summary["plan_sha256"] == FIXED["runtime_plan"], "batch summary plan binding differs")
    require(batch_summary["final_ledger"]["sha256"] == FIXED["post_ledger"], "final ledger binding differs")

    pre_ledger_pin = pin(ledger_dir / "ledger_revision_000008.json", FIXED["pre_ledger"])
    post_ledger_pin = pin(ledger_dir / "ledger_revision_000024.json", FIXED["post_ledger"])
    runtime_policy_pin = pin(attempt / "policy_used.json", batch_summary["policy_sha256"])
    clock_pin = pin(attempt / "clock_measurement_used.json", FIXED["clock"])
    require(pin(attempt / "plan_used.json", FIXED["runtime_plan"])["sha256"] ==
            runtime_plan_pin["sha256"],
            "runtime plan copy binding differs")

    plan_tool_pin = pin(plan_package / "formal_full_batch_ledger_plan_v3.py", FIXED["plan_tool"])
    ledger_tool_pin = pin(handoff / "tools" / "formal_extraction_ledger_v2.py", FIXED["ledger_tool"])
    receipt_tool_pin = pin(handoff / "tools" / "formal_parent_receipt_v4.py", FIXED["receipt_tool"])

    original_plan, original_plan_pin = read_json(
        reviewed_plan_dir / "FIRST_FULL_D0_BATCH_LEDGER_PLAN_SPEC_V1.json",
        FIXED["original_plan_spec"])
    require(len(original_plan["batches"]) == 1 and
            original_plan["batches"][0]["batch_id"] == "full_d0_batch01_proposed" and
            original_plan["batches"][0]["parents"] == PARENTS and
            original_plan["authoritative_ledger"] == pre_ledger_pin,
            "reviewed ledger plan input differs")
    derived_plan = copy.deepcopy(original_plan)
    derived_plan["batches"][0]["batch_id"] = BATCH_ID
    derived_plan_raw = canonical(derived_plan)
    derived_plan_path = output_dir / "D0B03_ACCEPTANCE_LEDGER_PLAN_SPEC_V1.json"
    derived_plan_pin = {"path": str(derived_plan_path.resolve()), "sha256": digest_bytes(derived_plan_raw)}
    changed = []
    for key in set(original_plan) | set(derived_plan):
        if original_plan.get(key) != derived_plan.get(key):
            changed.append(key)
    require(changed == ["batches"], "derived plan changed fields beyond batches")
    old_batch = copy.deepcopy(original_plan["batches"][0])
    new_batch = copy.deepcopy(derived_plan["batches"][0])
    old_batch_id = old_batch.pop("batch_id")
    new_batch_id = new_batch.pop("batch_id")
    require(old_batch_id == "full_d0_batch01_proposed" and new_batch_id == BATCH_ID and
            old_batch == new_batch, "derived plan differs beyond the transport batch id")

    timeline_pins = []
    timeline_index = {}
    expected_timeline_hashes = [
        "9188c1516e122c675e8316bce16dab208bba5ff6f16dc84da47bb2e5be108f67",
        "8d5e4dd6cd8fd506677ce42881b6f75751e9e55d23c18926c76cb5d771a85eba",
        "d79eda1069980a6ff8f0a2b9ffb8d70f8f421649cb23a94589e110bcb50ee5da",
        "b4ef3c41efb5e53b7ababc7bed5086c615fb9dda08871c826957f2a722daa4c8",
    ]
    for number, expected_sha in enumerate(expected_timeline_hashes, 1):
        path = preflight / ("timeline_full_run01_b%dof4" % number) / "stdout.json"
        payload, payload_pin = read_json(path, expected_sha)
        timeline_pins.append(payload_pin)
        require(payload.get("schema") == "skillformer_nuplan_timeline_probe_v2", "timeline schema differs")
        for recording in payload.get("recordings", []):
            parent = recording.get("recording_id") if isinstance(recording, dict) else None
            if parent not in PARENTS:
                continue
            require(parent not in timeline_index, "timeline parent duplicated")
            timeline = recording.get("timeline")
            require(timeline.get("status") == "ok" and timeline["rule"]["stride_us"] == 5_000_000,
                    "timeline record differs")
            timeline_index[parent] = {
                "count": ((timeline["last_frame_us"] - timeline["origin_us"]) // 5_000_000 + 1),
                "source_sha256": expected_sha,
            }
    require(set(timeline_index) == set(PARENTS), "timeline coverage differs")

    jobs = {row["parent_log"]: row for row in runtime_plan["jobs"]}
    events = {row["parent_log"]: row for row in batch_summary["events"]}
    grid_payloads = {}
    rows = []
    chain_rows = []
    for index, parent in enumerate(PARENTS, 1):
        job = jobs[parent]
        attempt_id = job["attempt_id"]
        evidence = attempt / ("%03d_%s_%s" % (index, parent, attempt_id))
        require(evidence.is_dir() and not evidence.is_symlink(), "evidence directory differs: " + parent)
        local_worker_path = batch / "bundle" / parent / "worker_request.json"
        worker_request, worker_request_pin = read_json(local_worker_path, job["worker_request"]["sha256"])
        require(worker_request["attempt_id"] == attempt_id and worker_request["parent_log"] == parent,
                "worker request identity differs: " + parent)
        worker_argv, _ = read_json(evidence / "worker_argv.json")
        require(set(worker_argv) == {"argv"} and isinstance(worker_argv["argv"], list),
                "worker argv shape differs: " + parent)
        remote_tokens = shlex.split(worker_argv["argv"][-1])
        expected_triple = [runtime_plan["remote_worker"]["path"],
                           job["worker_request"]["path"], job["worker_request"]["sha256"]]
        require(any(remote_tokens[pos:pos + 3] == expected_triple
                    for pos in range(max(0, len(remote_tokens) - 2))),
                "worker argv request path/SHA chain differs: " + parent)
        extraction_argv = worker_request.get("extraction_argv")
        require(isinstance(extraction_argv, list), "extraction argv is missing: " + parent)
        cuda_tokens = [token for token in extraction_argv
                       if isinstance(token, str) and token.startswith("CUDA_VISIBLE_DEVICES=")]
        require(cuda_tokens == ["CUDA_VISIBLE_DEVICES="],
                "CUDA_VISIBLE_DEVICES is not exactly once and empty: " + parent)

        grid = {
            "schema": "skillformer_extractor_grid_count_v1",
            "contract_id": CONTRACT,
            "role": "D0",
            "parent_log": parent,
            "extractor_grid_count": timeline_index[parent]["count"],
            "source_kind": "fixed_sha_full_timeline_payload_v2",
            "source_sha256": timeline_index[parent]["source_sha256"],
        }
        grid_raw = canonical(grid)
        grid_path = output_dir / "extractor_grid" / (parent + ".json")
        grid_pin = {"path": str(grid_path.resolve()), "sha256": digest_bytes(grid_raw)}
        grid_payloads[grid_path] = grid_raw

        event = events[parent]
        require(event["attempt_id"] == attempt_id and event["status"] == "ENGINEERING_ACCEPTED",
                "batch event differs: " + parent)
        receipt_pin = pin(evidence / "parent_receipt.json")
        stdout_pin = pin(evidence / "worker.stdout.bin")
        stderr_pin = pin(evidence / "worker.stderr.bin")
        handshake_pin = pin(evidence / "handshake_timing.json")
        limits_pin = pin(evidence / "limits.json", event["limits"]["sha256"])
        rows.append({
            "parent_log": parent,
            "attempt_id": attempt_id,
            "request_sha256": job["request_sha256"],
            "policy_sha256": job["policy_sha256"],
            "receipt": receipt_pin,
            "worker_stdout": stdout_pin,
            "worker_stderr": stderr_pin,
            "handshake_timing": handshake_pin,
            "limits": limits_pin,
            "extractor_grid": grid_pin,
        })
        chain_rows.append({
            "parent_log": parent,
            "attempt_id": attempt_id,
            "worker_argv_remote_request_path": job["worker_request"]["path"],
            "worker_argv_remote_request_sha256": job["worker_request"]["sha256"],
            "local_worker_request_path": str(local_worker_path.resolve()),
            "local_worker_request_sha256": worker_request_pin["sha256"],
            "cuda_visible_devices_tokens": cuda_tokens,
            "cuda_token_count": len(cuda_tokens),
            "cuda_value": cuda_tokens[0].split("=", 1)[1],
        })

    control_pins = {
        "summary": pin(control / "SUMMARY.json"),
        "stdout": pin(control / "001_control_upload.stdout.bin"),
        "stderr": pin(control / "001_control_upload.stderr.bin"),
        "outcome": pin(control / "001_control_upload.outcome.json"),
    }
    acceptance_spec = {
        "schema": "skillformer_full_batch_acceptance_spec_v2",
        "contract_id": CONTRACT,
        "role": "D0",
        "batch_id": BATCH_ID,
        "completion_mode": "COMPLETE",
        "plan_tool": plan_tool_pin,
        "plan_spec": derived_plan_pin,
        "ledger_tool": ledger_tool_pin,
        "receipt_tool": receipt_tool_pin,
        "pre_ledger": pre_ledger_pin,
        "post_ledger": post_ledger_pin,
        "runtime_plan": runtime_plan_pin,
        "runtime_policy": runtime_policy_pin,
        "clock_measurement": clock_pin,
        "timeline_payloads": timeline_pins,
        "batch_summary": batch_summary_pin,
        "control_upload": control_pins,
        "receipts": rows,
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
    }
    acceptance_raw = canonical(acceptance_spec)
    acceptance_path = output_dir / "D0B03_FULL_BATCH_ACCEPTANCE_SPEC_V1.json"
    acceptance_pin = {"path": str(acceptance_path.resolve()), "sha256": digest_bytes(acceptance_raw)}
    chain_check = {
        "schema": "skillformer_d0b03_worker_chain_check_v1",
        "contract_id": CONTRACT,
        "batch_id": BATCH_ID,
        "status": "PASS",
        "rows": chain_rows,
        "all_cuda_visible_devices_exactly_once_and_empty": True,
        "reviewed_plan_spec": original_plan_pin,
        "derived_plan_spec": derived_plan_pin,
        "derived_plan_only_changes_transport_batch_id": True,
        "runtime_plan": runtime_plan_pin,
        "batch_summary": batch_summary_pin,
        "acceptance_spec": acceptance_pin,
        "server_connected": False,
        "numeric_arrays_opened": False,
    }
    chain_raw = canonical(chain_check)
    chain_path = output_dir / "D0B03_WORKER_CHAIN_CHECK_V1.json"

    output_dir.mkdir(parents=False, exist_ok=False)
    (output_dir / "extractor_grid").mkdir(parents=False, exist_ok=False)
    for path, raw in grid_payloads.items():
        new_bytes(path, raw)
    new_bytes(derived_plan_path, derived_plan_raw)
    new_bytes(acceptance_path, acceptance_raw)
    new_bytes(chain_path, chain_raw)
    result = {
        "status": "PREPARED_FOR_REVIEWED_VALIDATOR",
        "acceptance_spec": acceptance_pin,
        "worker_chain_check": pin(chain_path),
        "derived_plan_spec": derived_plan_pin,
        "grid_evidence_count": len(grid_payloads),
        "server_connected": False,
        "numeric_arrays_opened": False,
    }
    result_raw = canonical(result)
    result_path = output_dir / "PREPARATION_RESULT_V1.json"
    new_bytes(result_path, result_raw)
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
