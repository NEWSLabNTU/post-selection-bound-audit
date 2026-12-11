"""Prepare the local-only a0b01 A-input acceptance specification.

This helper reads only already-saved JSON/text engineering evidence and the
four fixed timeline metadata captures.  It never opens numeric arrays and it
does not connect to the server.
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


HERE = Path(__file__).resolve().parent
ATTEMPT = HERE / "BATCH_EXTRACT_ATTEMPT1"
ROOT = HERE.parents[2]
HANDOFF = HERE.parents[4]
TOOLS = HANDOFF / "tools"
PREFLIGHT = ROOT / "preflight"
OUT = HERE / "A0B01_ACCEPTANCE_LOCAL_V1"
GRID_DIR = OUT / "EXTRACTOR_GRID"

CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
PLAN_SHA = "f81d7c62748f111f46997b8e478ed0ad0eb0d4de7acb0412837bacc996b392d3"
PRE_LEDGER_SHA = "35d2aaa7ce72d66d366464318665f1ae05d92981ea4c1aa7520cc67c29a97e6c"
LEDGER_TOOL_SHA = "e5ef502fa7e5945e9b17dc39d5d3c8dd71b196b2f2dc350172422dbb23f41bc5"
RECEIPT_TOOL_SHA = "4c226983129fc221c22fd6dc8e882aef47a007ec2ab2455d9a2f379edf70d863"
TIMELINES = (
    ("timeline_full_run01_b1of4", "9188c1516e122c675e8316bce16dab208bba5ff6f16dc84da47bb2e5be108f67"),
    ("timeline_full_run01_b2of4", "8d5e4dd6cd8fd506677ce42881b6f75751e9e55d23c18926c76cb5d771a85eba"),
    ("timeline_full_run01_b3of4", "d79eda1069980a6ff8f0a2b9ffb8d70f8f421649cb23a94589e110bcb50ee5da"),
    ("timeline_full_run01_b4of4", "b4ef3c41efb5e53b7ababc7bed5086c615fb9dda08871c826957f2a722daa4c8"),
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def pin(path: Path) -> dict:
    require(path.is_file(), "missing evidence: %s" % path)
    return {"path": str(path.resolve()), "sha256": sha(path)}


def load(path: Path):
    return json.loads(path.read_bytes())


def canonical(value) -> bytes:
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       separators=(",", ":")) + "\n").encode("ascii")


def write_new(path: Path, value) -> None:
    require(not path.exists(), "refusing to overwrite: %s" % path)
    path.write_bytes(canonical(value))


def main() -> None:
    require(not OUT.exists(), "acceptance output directory already exists")
    GRID_DIR.mkdir(parents=True)

    plan_path = HERE / "bundle" / "plan.json"
    require(sha(plan_path) == PLAN_SHA, "plan SHA differs")
    plan = load(plan_path)
    jobs = plan.get("jobs")
    require(isinstance(jobs, list) and len(jobs) == 22,
            "expected exactly 22 plan jobs")
    parents = [job.get("parent_log") for job in jobs]
    require(len(set(parents)) == 22, "plan parents are duplicated")

    summary_path = ATTEMPT / "batch_summary.json"
    summary = load(summary_path)
    require(summary.get("status") ==
            "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED"
            and summary.get("accepted_parents") == parents
            and summary.get("planned_parents") == parents
            and summary.get("unclosed_running_parent") is None,
            "batch summary is not complete for all 22 parents")

    timeline_pins = []
    grid_index = {}
    for folder, expected_sha in TIMELINES:
        path = PREFLIGHT / folder / "stdout.json"
        require(sha(path) == expected_sha, "fixed timeline SHA differs")
        timeline_pins.append(pin(path))
        payload = load(path)
        require(payload.get("schema") == "skillformer_nuplan_timeline_probe_v2"
                and payload.get("contract_id") == CONTRACT,
                "timeline envelope differs")
        for recording in payload.get("recordings", []):
            if not isinstance(recording, dict):
                continue
            parent = recording.get("recording_id")
            if parent not in parents:
                continue
            require(parent not in grid_index,
                    "parent duplicated across timeline captures")
            timeline = recording.get("timeline")
            require(isinstance(timeline, dict)
                    and timeline.get("status") == "ok"
                    and type(timeline.get("origin_us")) is int
                    and type(timeline.get("last_frame_us")) is int
                    and timeline["last_frame_us"] >= timeline["origin_us"]
                    and timeline.get("rule", {}).get("stride_us") == 5_000_000,
                    "timeline grid metadata differs")
            grid_index[parent] = {
                "count": ((timeline["last_frame_us"] - timeline["origin_us"])
                          // 5_000_000 + 1),
                "source_sha256": expected_sha,
            }
    require(set(grid_index) == set(parents),
            "not all parents are present in fixed timeline captures")

    ledger_dir = HERE.parent / "ledgers" / "A"
    pre_ledger = ledger_dir / "ledger_revision_000002.json"
    post_ledger = ledger_dir / "ledger_revision_000046.json"
    require(sha(pre_ledger) == PRE_LEDGER_SHA,
            "pre-ledger revision 2 SHA differs")
    latest = sorted(ledger_dir.glob("ledger_revision_*.json"))[-1]
    require(latest == post_ledger, "post-ledger is not the latest A revision")

    rows = []
    for index, job in enumerate(jobs, 1):
        parent = job["parent_log"]
        attempt_id = job["attempt_id"]
        run_dir = ATTEMPT / ("%03d_%s_%s" % (index, parent, attempt_id))
        require(run_dir.is_dir(), "missing parent attempt directory")
        worker_request = HERE / "bundle" / parent / "worker_request.json"
        require(sha(worker_request) == job["worker_request"]["sha256"],
                "local worker request differs from plan")

        grid = {
            "schema": "skillformer_extractor_grid_count_v1",
            "contract_id": CONTRACT,
            "role": "A",
            "parent_log": parent,
            "extractor_grid_count": grid_index[parent]["count"],
            "source_kind": "fixed_sha_full_timeline_payload_v2",
            "source_sha256": grid_index[parent]["source_sha256"],
        }
        grid_path = GRID_DIR / (parent + ".json")
        write_new(grid_path, grid)
        rows.append({
            "parent_log": parent,
            "attempt_id": attempt_id,
            "request_sha256": job["request_sha256"],
            "policy_sha256": job["policy_sha256"],
            "worker_request": pin(worker_request),
            "receipt": pin(run_dir / "parent_receipt.json"),
            "worker_stdout": pin(run_dir / "worker.stdout.bin"),
            "worker_stderr": pin(run_dir / "worker.stderr.bin"),
            "handshake_timing": pin(run_dir / "handshake_timing.json"),
            "limits": pin(run_dir / "limits.json"),
            "extractor_grid": pin(grid_path),
        })

    control = HERE / "CONTROL_UPLOAD_ATTEMPT1"
    spec = {
        "schema": "skillformer_a_batch_acceptance_spec_v2",
        "contract_id": CONTRACT,
        "role": "A",
        "batch_id": "a0b01",
        "completion_mode": "COMPLETE",
        "ledger_tool": pin(TOOLS / "formal_extraction_ledger_v2.py"),
        "receipt_tool": pin(TOOLS / "formal_parent_receipt_v4.py"),
        "pre_ledger": pin(pre_ledger),
        "post_ledger": pin(post_ledger),
        "runtime_plan": pin(plan_path),
        "runtime_policy": pin(ATTEMPT / "policy_used.json"),
        "clock_measurement": pin(ATTEMPT / "clock_measurement_used.json"),
        "timeline_payloads": timeline_pins,
        "batch_summary": pin(summary_path),
        "control_upload": {
            "summary": pin(control / "SUMMARY.json"),
            "stdout": pin(control / "001_control_upload.stdout.bin"),
            "stderr": pin(control / "001_control_upload.stderr.bin"),
            "outcome": pin(control / "001_control_upload.outcome.json"),
        },
        "receipts": rows,
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
    }
    require(spec["ledger_tool"]["sha256"] == LEDGER_TOOL_SHA,
            "ledger tool SHA differs")
    require(spec["receipt_tool"]["sha256"] == RECEIPT_TOOL_SHA,
            "receipt tool SHA differs")
    spec_path = OUT / "A0B01_A_ACCEPTANCE_SPEC_V2.json"
    write_new(spec_path, spec)
    write_new(OUT / "SPEC_PREPARATION_SUMMARY_V1.json", {
        "schema": "skillformer_a0b01_acceptance_spec_preparation_v1",
        "batch_id": "a0b01",
        "parent_count": len(rows),
        "spec_path": str(spec_path.resolve()),
        "spec_sha256": sha(spec_path),
        "post_ledger_revision": 46,
        "post_ledger_sha256": sha(post_ledger),
        "timeline_payload_sha256": [row["sha256"] for row in timeline_pins],
        "numeric_arrays_opened": False,
        "server_connected": False,
    })
    print(json.dumps({"status": "PREPARED", "parents": len(rows),
                      "spec_sha256": sha(spec_path)}, sort_keys=True))


if __name__ == "__main__":
    main()
