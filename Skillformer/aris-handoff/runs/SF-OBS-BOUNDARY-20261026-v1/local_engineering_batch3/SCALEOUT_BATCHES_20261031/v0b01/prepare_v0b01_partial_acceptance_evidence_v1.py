"""Assemble pinned local evidence for the cutoff-partial v0b01 batch.

This helper never connects to the server and never opens numeric arrays.  It
creates the canonical v2 acceptance spec consumed by the reviewed full-batch
acceptance validator v4.  The runtime plan remains the authority for parent
order; only its accepted prefix receives receipt rows.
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
BATCH_ID = "v0b01"
ROLE = "V0"
FIXED = {
    "runtime_plan": "64b824b36f5a38e659109d35b8e9796d383d2e2b4bfa2a4561223a794410d147",
    "pre_ledger": "a19669b7cf0664a5e81902d205a4949118f2574683ce21a751314c0f86281821",
    "post_ledger": "8169adf659a4b2ed34e426c30b0827bb8deabad6f07932cdb09017d92a743345",
    "clock": "58c013beed06f35d7ff3d8eefdcb84999dfa186e2331fd39b4be782ca509cbf4",
    "plan_tool": "fd4a29a008d2911f112e5270c3737ac3ba70f79b3ea25379b16f484ede16e069",
    "ledger_tool": "e5ef502fa7e5945e9b17dc39d5d3c8dd71b196b2f2dc350172422dbb23f41bc5",
    "receipt_tool": "4c226983129fc221c22fd6dc8e882aef47a007ec2ab2455d9a2f379edf70d863",
    "worker": "0d3bed79c2d58ac18e9ccecdee8c457c1ed31122330538a210f07c8b23013ab0",
    "base_plan": "9af49e2fa16c6f2c68664ca2411e2563018342816303a9343431483183ee1ecd",
}
TIMELINE_HASHES = [
    "9188c1516e122c675e8316bce16dab208bba5ff6f16dc84da47bb2e5be108f67",
    "8d5e4dd6cd8fd506677ce42881b6f75751e9e55d23c18926c76cb5d771a85eba",
    "d79eda1069980a6ff8f0a2b9ffb8d70f8f421649cb23a94589e110bcb50ee5da",
    "b4ef3c41efb5e53b7ababc7bed5086c615fb9dda08871c826957f2a722daa4c8",
]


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
    require(path.is_file() and not path.is_symlink(),
            "not a regular pinned file: " + str(path))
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
    output_dir = batch / "LOCAL_ACCEPTANCE_PARTIAL_V1"
    require(not os.path.lexists(output_dir), "acceptance output already exists")

    package = (handoff / "runs" / CONTRACT / "local_engineering_batch3" /
               "POST_20261101_FULL_BATCH_LEDGER_IMPORT_LOCAL_V1")
    preflight = handoff / "runs" / CONTRACT / "preflight"
    ledger_dir = batch.parent / "ledgers" / ROLE
    base_plan_path = (batch.parent / "d0b09" / "LOCAL_ACCEPTANCE_V1" /
                      "D0B09_ACCEPTANCE_LEDGER_PLAN_SPEC_V1.json")

    runtime_plan, runtime_plan_pin = read_json(
        batch / "bundle" / "plan.json", FIXED["runtime_plan"])
    batch_summary, batch_summary_pin = read_json(attempt / "batch_summary.json")
    planned = [row["parent_log"] for row in runtime_plan["jobs"]]
    accepted = list(batch_summary["accepted_parents"])
    require(runtime_plan["contract_id"] == CONTRACT
            and runtime_plan["role"] == ROLE, "runtime identity differs")
    require(planned == batch_summary["planned_parents"],
            "runtime and summary planned order differs")
    require(accepted == planned[:len(accepted)] and 0 < len(accepted) < len(planned),
            "accepted parents are not a proper planned prefix")
    require(batch_summary["status"] == "STOPPED_AT_START_CUTOFF"
            and isinstance(batch_summary.get("reason"), str)
            and batch_summary["reason"], "batch is not a clean cutoff stop")
    require(batch_summary["unclosed_running_parent"] is None,
            "batch has an unclosed running parent")
    require(batch_summary["plan_sha256"] == FIXED["runtime_plan"],
            "summary plan differs")
    require(batch_summary["final_ledger"]["sha256"] == FIXED["post_ledger"],
            "post-ledger differs")

    pre_ledger, pre_ledger_pin = read_json(
        ledger_dir / "ledger_revision_000006.json", FIXED["pre_ledger"])
    post_ledger, post_ledger_pin = read_json(
        ledger_dir / "ledger_revision_000066.json", FIXED["post_ledger"])
    require(pre_ledger["role"] == post_ledger["role"] == ROLE,
            "ledger role differs")
    require(post_ledger["revision"] == pre_ledger["revision"] + 2 * len(accepted),
            "post-ledger revision differs from accepted-prefix transitions")
    post_states = {row["parent_log"]: row["state"] for row in post_ledger["entries"]}
    require(all(post_states[parent] == "ENGINEERING_ACCEPTED" for parent in accepted),
            "an accepted parent is not accepted in the post-ledger")
    require(all(post_states[parent] == "NOT_STARTED" for parent in planned[len(accepted):]),
            "a cutoff-deferred planned parent is not NOT_STARTED")

    runtime_policy_pin = pin(attempt / "policy_used.json", batch_summary["policy_sha256"])
    clock_pin = pin(attempt / "clock_measurement_used.json", FIXED["clock"])
    pin(attempt / "plan_used.json", FIXED["runtime_plan"])
    plan_tool_pin = pin(package / "formal_full_batch_ledger_plan_v3.py", FIXED["plan_tool"])
    ledger_tool_pin = pin(handoff / "tools" / "formal_extraction_ledger_v2.py",
                          FIXED["ledger_tool"])
    receipt_tool_pin = pin(handoff / "tools" / "formal_parent_receipt_v4.py",
                           FIXED["receipt_tool"])

    base_plan, base_plan_pin = read_json(base_plan_path, FIXED["base_plan"])
    derived_plan = copy.deepcopy(base_plan)
    derived_plan["role"] = ROLE
    derived_plan["authoritative_ledger"] = pre_ledger_pin
    derived_plan["batches"] = [{
        "batch_id": BATCH_ID,
        "parents": planned,
        "estimated_physical_read_bytes": 175111285674,
        "estimated_rchar_bytes": 1059695722496,
        "estimated_output_bytes": 8974761984,
        "estimated_peak_rss_kib": 1400000,
        "estimated_wall_seconds": 12176,
        "estimate_basis": (
            "v0b01 reviewed local planning metrics; these are planning values, "
            "not acceptance thresholds"
        ),
    }]
    planned_set = set(planned)
    derived_plan["deferred"] = []
    for row in pre_ledger["entries"]:
        parent = row["parent_log"]
        if parent in planned_set or row["state"] == "ENGINEERING_ACCEPTED":
            continue
        derived_plan["deferred"].append({
            "parent_log": parent,
            "state": row["state"],
            "reason": "deferred_from_v0b01_batch",
            "decision_reference": "user-approved v0b01 plan excludes this parent",
        })
    derived_plan["created_at_utc"] = datetime.now(timezone.utc).isoformat()
    plan_raw = canonical(derived_plan)
    plan_path = output_dir / "V0B01_ACCEPTANCE_LEDGER_PLAN_SPEC_V1.json"
    plan_pin = {"path": str(plan_path.resolve()), "sha256": digest_bytes(plan_raw)}

    timeline_pins = []
    timeline_index = {}
    for number, expected_sha in enumerate(TIMELINE_HASHES, 1):
        path = preflight / ("timeline_full_run01_b%dof4" % number) / "stdout.json"
        payload, payload_pin = read_json(path, expected_sha)
        timeline_pins.append(payload_pin)
        require(payload.get("schema") == "skillformer_nuplan_timeline_probe_v2",
                "timeline schema differs")
        for recording in payload.get("recordings", []):
            parent = recording.get("recording_id") if isinstance(recording, dict) else None
            if parent not in planned_set:
                continue
            require(parent not in timeline_index, "timeline parent duplicated")
            timeline = recording.get("timeline")
            require(timeline.get("status") == "ok"
                    and timeline["rule"]["stride_us"] == 5_000_000,
                    "timeline record differs")
            timeline_index[parent] = {
                "count": ((timeline["last_frame_us"] - timeline["origin_us"])
                          // 5_000_000 + 1),
                "source_sha256": expected_sha,
            }
    require(set(timeline_index) == planned_set, "timeline coverage differs")

    jobs = {row["parent_log"]: row for row in runtime_plan["jobs"]}
    events = {row["parent_log"]: row for row in batch_summary["events"]}
    grid_payloads = {}
    rows = []
    chain_rows = []
    for index, parent in enumerate(accepted, 1):
        job = jobs[parent]
        attempt_id = job["attempt_id"]
        evidence = attempt / ("%03d_%s_%s" % (index, parent, attempt_id))
        require(evidence.is_dir() and not evidence.is_symlink(),
                "evidence directory differs: " + parent)
        worker_request, worker_pin = read_json(
            batch / "bundle" / parent / "worker_request.json",
            job["worker_request"]["sha256"])
        worker_argv, _ = read_json(evidence / "worker_argv.json")
        remote_tokens = shlex.split(worker_argv["argv"][-1])
        triple = [runtime_plan["remote_worker"]["path"],
                  job["worker_request"]["path"], job["worker_request"]["sha256"]]
        require(any(remote_tokens[pos:pos + 3] == triple
                    for pos in range(max(0, len(remote_tokens) - 2))),
                "worker argv request chain differs: " + parent)
        extraction_argv = worker_request.get("extraction_argv")
        require(isinstance(extraction_argv, list), "extraction argv missing: " + parent)
        cuda = [token for token in extraction_argv
                if isinstance(token, str) and token.startswith("CUDA_VISIBLE_DEVICES=")]
        require(cuda == ["CUDA_VISIBLE_DEVICES="],
                "CUDA disable token differs: " + parent)

        grid = {
            "schema": "skillformer_extractor_grid_count_v1",
            "contract_id": CONTRACT,
            "role": ROLE,
            "parent_log": parent,
            "extractor_grid_count": timeline_index[parent]["count"],
            "source_kind": "fixed_sha_full_timeline_payload_v2",
            "source_sha256": timeline_index[parent]["source_sha256"],
        }
        grid_raw = canonical(grid)
        grid_path = output_dir / "extractor_grid" / (parent + ".json")
        grid_payloads[grid_path] = grid_raw
        grid_pin = {"path": str(grid_path.resolve()), "sha256": digest_bytes(grid_raw)}

        event = events[parent]
        require(event["attempt_id"] == attempt_id
                and event["status"] == "ENGINEERING_ACCEPTED",
                "event differs: " + parent)
        rows.append({
            "parent_log": parent,
            "attempt_id": attempt_id,
            "request_sha256": job["request_sha256"],
            "policy_sha256": job["policy_sha256"],
            "receipt": pin(evidence / "parent_receipt.json"),
            "worker_stdout": pin(evidence / "worker.stdout.bin"),
            "worker_stderr": pin(evidence / "worker.stderr.bin"),
            "handshake_timing": pin(evidence / "handshake_timing.json"),
            "limits": pin(evidence / "limits.json", event["limits"]["sha256"]),
            "extractor_grid": grid_pin,
        })
        chain_rows.append({
            "parent_log": parent,
            "attempt_id": attempt_id,
            "worker_request_path": job["worker_request"]["path"],
            "worker_request_sha256": worker_pin["sha256"],
            "cuda_visible_devices_tokens": cuda,
            "cuda_token_count": len(cuda),
            "cuda_value": "",
        })

    control_pins = {
        "summary": pin(control / "SUMMARY.json"),
        "stdout": pin(control / "001_control_upload.stdout.bin"),
        "stderr": pin(control / "001_control_upload.stderr.bin"),
        "outcome": pin(control / "001_control_upload.outcome.json"),
    }
    acceptance = {
        "schema": "skillformer_full_batch_acceptance_spec_v2",
        "contract_id": CONTRACT,
        "role": ROLE,
        "batch_id": BATCH_ID,
        "completion_mode": "PARTIAL_CUTOFF",
        "plan_tool": plan_tool_pin,
        "plan_spec": plan_pin,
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
    acceptance_raw = canonical(acceptance)
    acceptance_path = output_dir / "V0B01_FULL_BATCH_ACCEPTANCE_SPEC_V1.json"
    acceptance_pin = {"path": str(acceptance_path.resolve()),
                      "sha256": digest_bytes(acceptance_raw)}
    chain = {
        "schema": "skillformer_v0b01_worker_chain_check_v1",
        "contract_id": CONTRACT,
        "batch_id": BATCH_ID,
        "status": "PASS",
        "planned_parent_count": len(planned),
        "accepted_prefix_count": len(accepted),
        "remaining_not_started_count": len(planned) - len(accepted),
        "rows": chain_rows,
        "all_cuda_visible_devices_exactly_once_and_empty": True,
        "base_plan_spec": base_plan_pin,
        "derived_plan_spec": plan_pin,
        "runtime_plan": runtime_plan_pin,
        "batch_summary": batch_summary_pin,
        "acceptance_spec": acceptance_pin,
        "server_connected": False,
        "numeric_arrays_opened": False,
    }

    output_dir.mkdir(parents=False, exist_ok=False)
    (output_dir / "extractor_grid").mkdir(parents=False, exist_ok=False)
    for path, raw in grid_payloads.items():
        new_bytes(path, raw)
    new_bytes(plan_path, plan_raw)
    new_bytes(acceptance_path, acceptance_raw)
    chain_path = output_dir / "V0B01_WORKER_CHAIN_CHECK_V1.json"
    new_bytes(chain_path, canonical(chain))
    result = {
        "status": "PREPARED_FOR_REVIEWED_VALIDATOR",
        "completion_mode": "PARTIAL_CUTOFF",
        "planned_parent_count": len(planned),
        "accepted_prefix_count": len(accepted),
        "remaining_not_started_count": len(planned) - len(accepted),
        "acceptance_spec": acceptance_pin,
        "worker_chain_check": pin(chain_path),
        "derived_plan_spec": plan_pin,
        "grid_evidence_count": len(grid_payloads),
        "server_connected": False,
        "numeric_arrays_opened": False,
    }
    new_bytes(output_dir / "PREPARATION_RESULT_V1.json", canonical(result))
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
