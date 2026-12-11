"""Assemble pinned, local-only acceptance evidence for completed d0b05.

This mechanical helper does not contain acceptance rules.  It creates the
canonical input consumed by the reviewed validate_full_batch_acceptance_v4.py,
pins already-written local evidence, derives extractor-grid counts only from
the four fixed timeline captures, and checks the exact worker-request/CUDA
chain.  It never connects to the server or opens numeric arrays.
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
BATCH_ID = "d0b05"
PARENTS = [
    "2021.05.14.16.44.42_veh-35",
    "2021.05.14.17.13.58_veh-30",
    "2021.05.14.18.15.19_veh-35",
    "2021.05.14.22.06.56_veh-30",
    "2021.05.17.17.32.24_veh-30",
    "2021.05.17.22.28.24_veh-30",
    "2021.05.18.17.16.52_veh-30",
    "2021.05.18.21.31.22_veh-30",
    "2021.05.20.16.52.07_veh-35",
    "2021.05.20.17.51.23_veh-24",
    "2021.05.20.19.08.30_veh-35",
    "2021.05.20.19.10.19_veh-24",
    "2021.05.21.11.47.54_veh-27",
    "2021.05.21.13.48.27_veh-27",
    "2021.05.21.19.37.23_veh-27",
    "2021.05.24.12.22.13_veh-47",
    "2021.05.24.14.25.02_veh-47",
    "2021.05.26.12.29.50_veh-35",
    "2021.05.26.17.56.15_veh-35",
    "2021.08.23.12.33.24_veh-42",
    "2021.08.23.13.17.08_veh-42",
    "2021.08.23.16.51.29_veh-42",
    "2021.08.23.17.05.22_veh-40",
    "2021.08.23.17.36.45_veh-42",
    "2021.08.23.18.02.44_veh-40",
    "2021.08.23.18.16.02_veh-42",
    "2021.08.23.18.38.30_veh-40",
    "2021.08.23.19.08.29_veh-42",
]
FIXED = {
    "runtime_plan": "143da067d650b6715ac959fa6317ba49c93da7056156a89f5a6ae137a3f01745",
    "pre_ledger": "b1eb2287a1cb5d9df1b2d95f2d1dcd7ddf9f0f4d06349cda63cf229abdb56813",
    "post_ledger": "b2f829357c4efc040696f5bc66340317a47fc872fa024a83c99cfb348739a2e7",
    "clock": "88db68b656b738c9b4bc42a2cff4399bdebbab4fbb694226720a09a910b07a03",
    "plan_tool": "fd4a29a008d2911f112e5270c3737ac3ba70f79b3ea25379b16f484ede16e069",
    "ledger_tool": "e5ef502fa7e5945e9b17dc39d5d3c8dd71b196b2f2dc350172422dbb23f41bc5",
    "receipt_tool": "4c226983129fc221c22fd6dc8e882aef47a007ec2ab2455d9a2f379edf70d863",
    "worker": "0d3bed79c2d58ac18e9ccecdee8c457c1ed31122330538a210f07c8b23013ab0",
    "base_plan": "053f4b128dcdec1b98af4922ed6012e2d809ef1c4169a7d3fa09cb6e837be0e7",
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
    require(path.is_file() and not path.is_symlink(), "not a regular pinned file: " + str(path))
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
    preflight = handoff / "runs" / CONTRACT / "preflight"
    ledger_dir = batch.parent / "ledgers" / "D0"
    d0b04 = batch.parent / "d0b04" / "LOCAL_ACCEPTANCE_V1"

    runtime_plan, runtime_plan_pin = read_json(batch / "bundle" / "plan.json", FIXED["runtime_plan"])
    batch_summary, batch_summary_pin = read_json(attempt / "batch_summary.json")
    require(runtime_plan["contract_id"] == CONTRACT and runtime_plan["role"] == "D0", "runtime identity differs")
    require([row["parent_log"] for row in runtime_plan["jobs"]] == PARENTS, "runtime parent order differs")
    require(batch_summary["status"] == "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED", "batch incomplete")
    require(batch_summary["accepted_parents"] == batch_summary["planned_parents"] == PARENTS, "accepted order differs")
    require(batch_summary["unclosed_running_parent"] is None and batch_summary["reason"] is None, "unclean close")
    require(batch_summary["plan_sha256"] == FIXED["runtime_plan"], "summary plan differs")
    require(batch_summary["final_ledger"]["sha256"] == FIXED["post_ledger"], "post-ledger differs")

    pre_ledger_pin = pin(ledger_dir / "ledger_revision_000048.json", FIXED["pre_ledger"])
    post_ledger_pin = pin(ledger_dir / "ledger_revision_000104.json", FIXED["post_ledger"])
    runtime_policy_pin = pin(attempt / "policy_used.json", batch_summary["policy_sha256"])
    clock_pin = pin(attempt / "clock_measurement_used.json", FIXED["clock"])
    pin(attempt / "plan_used.json", FIXED["runtime_plan"])
    plan_tool_pin = pin(plan_package / "formal_full_batch_ledger_plan_v3.py", FIXED["plan_tool"])
    ledger_tool_pin = pin(handoff / "tools" / "formal_extraction_ledger_v2.py", FIXED["ledger_tool"])
    receipt_tool_pin = pin(handoff / "tools" / "formal_parent_receipt_v4.py", FIXED["receipt_tool"])

    # Derive the next-batch planning envelope from the already validated d0b03
    # envelope.  Only the authoritative ledger, next batch, creation time and
    # the now-planned parents' deferred rows change.
    base_plan, base_plan_pin = read_json(
        d0b04 / "D0B04_ACCEPTANCE_LEDGER_PLAN_SPEC_V1.json", FIXED["base_plan"])
    derived_plan = copy.deepcopy(base_plan)
    derived_plan["authoritative_ledger"] = pre_ledger_pin
    limits = [read_json(event["limits"]["path"], event["limits"]["sha256"])[0]
              for event in batch_summary["events"]]
    derived_plan["batches"] = [{
        "batch_id": BATCH_ID,
        "parents": PARENTS,
        "estimated_physical_read_bytes": 93782030585,
        "estimated_rchar_bytes": sum(row["rchar_limit"] for row in limits),
        "estimated_output_bytes": sum(row["output_cap_bytes"] for row in limits),
        "estimated_peak_rss_kib": 1400000,
        "estimated_wall_seconds": 7483,
        "estimate_basis": (
            "d0b05 reviewed local plan: physical read and wall are the frozen planning values; "
            "rchar and output use the sum of per-parent fixed hard caps solely for this local "
            "acceptance-plan envelope; estimates are not acceptance thresholds"
        ),
    }]
    parent_set = set(PARENTS)
    derived_plan["deferred"] = [row for row in derived_plan["deferred"]
                                if row["parent_log"] not in parent_set]
    derived_plan["created_at_utc"] = datetime.now(timezone.utc).isoformat()
    plan_raw = canonical(derived_plan)
    plan_path = output_dir / "D0B05_ACCEPTANCE_LEDGER_PLAN_SPEC_V1.json"
    plan_pin = {"path": str(plan_path.resolve()), "sha256": digest_bytes(plan_raw)}

    timeline_pins = []
    timeline_index = {}
    for number, expected_sha in enumerate(TIMELINE_HASHES, 1):
        path = preflight / ("timeline_full_run01_b%dof4" % number) / "stdout.json"
        payload, payload_pin = read_json(path, expected_sha)
        timeline_pins.append(payload_pin)
        require(payload.get("schema") == "skillformer_nuplan_timeline_probe_v2", "timeline schema differs")
        for recording in payload.get("recordings", []):
            parent = recording.get("recording_id") if isinstance(recording, dict) else None
            if parent not in parent_set:
                continue
            require(parent not in timeline_index, "timeline parent duplicated")
            timeline = recording.get("timeline")
            require(timeline.get("status") == "ok" and timeline["rule"]["stride_us"] == 5_000_000,
                    "timeline record differs")
            timeline_index[parent] = {
                "count": ((timeline["last_frame_us"] - timeline["origin_us"]) // 5_000_000 + 1),
                "source_sha256": expected_sha,
            }
    require(set(timeline_index) == parent_set, "timeline coverage differs")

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
        local_worker = batch / "bundle" / parent / "worker_request.json"
        worker_request, worker_pin = read_json(local_worker, job["worker_request"]["sha256"])
        worker_argv, _ = read_json(evidence / "worker_argv.json")
        remote_tokens = shlex.split(worker_argv["argv"][-1])
        triple = [runtime_plan["remote_worker"]["path"], job["worker_request"]["path"],
                  job["worker_request"]["sha256"]]
        require(any(remote_tokens[pos:pos + 3] == triple
                    for pos in range(max(0, len(remote_tokens) - 2))),
                "worker argv request chain differs: " + parent)
        extraction_argv = worker_request.get("extraction_argv")
        require(isinstance(extraction_argv, list), "extraction argv missing: " + parent)
        cuda = [token for token in extraction_argv
                if isinstance(token, str) and token.startswith("CUDA_VISIBLE_DEVICES=")]
        require(cuda == ["CUDA_VISIBLE_DEVICES="], "CUDA disable token differs: " + parent)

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
        grid_payloads[grid_path] = grid_raw
        grid_pin = {"path": str(grid_path.resolve()), "sha256": digest_bytes(grid_raw)}

        event = events[parent]
        require(event["attempt_id"] == attempt_id and event["status"] == "ENGINEERING_ACCEPTED",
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
        "role": "D0",
        "batch_id": BATCH_ID,
        "completion_mode": "COMPLETE",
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
    acceptance_path = output_dir / "D0B05_FULL_BATCH_ACCEPTANCE_SPEC_V1.json"
    acceptance_pin = {"path": str(acceptance_path.resolve()), "sha256": digest_bytes(acceptance_raw)}
    chain = {
        "schema": "skillformer_d0b05_worker_chain_check_v1",
        "contract_id": CONTRACT,
        "batch_id": BATCH_ID,
        "status": "PASS",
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
    chain_path = output_dir / "D0B05_WORKER_CHAIN_CHECK_V1.json"
    new_bytes(chain_path, canonical(chain))
    result = {
        "status": "PREPARED_FOR_REVIEWED_VALIDATOR",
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

