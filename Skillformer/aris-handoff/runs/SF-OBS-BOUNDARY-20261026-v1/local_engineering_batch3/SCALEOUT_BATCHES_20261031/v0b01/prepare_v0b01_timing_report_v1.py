"""Create a local-only per-SSH timing and gate-sample report for v0b01."""
from __future__ import annotations

import hashlib
import json
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path


BATCH_SUMMARY_SHA256 = "70b7d9dd7aee7977a04879131a59394b99ed8832144c1e2763792929291e723a"
CLOCK_SHA256 = "58c013beed06f35d7ff3d8eefdcb84999dfa186e2331fd39b4be782ca509cbf4"
OFFSET_SECONDS = -242


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse(value: str) -> datetime:
    return datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(timezone.utc)


def local_text(value: datetime) -> str:
    return value.astimezone(timezone(timedelta(hours=8))).isoformat()


def server_text(value: datetime) -> str:
    return local_text(value + timedelta(seconds=OFFSET_SECONDS))


def canonical(value) -> bytes:
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       allow_nan=False, separators=(",", ":")) + "\n").encode("utf-8")


def main() -> None:
    batch = Path(__file__).resolve().parent
    attempt = batch / "BATCH_EXTRACT_ATTEMPT1"
    summary_path = attempt / "batch_summary.json"
    clock_path = attempt / "clock_measurement_used.json"
    if digest(summary_path) != BATCH_SUMMARY_SHA256:
        raise RuntimeError("batch-summary SHA-256 differs")
    if digest(clock_path) != CLOCK_SHA256:
        raise RuntimeError("clock SHA-256 differs")
    summary = json.loads(summary_path.read_bytes())
    events = {row["parent_log"]: row for row in summary["events"]}
    rows = []
    directories = sorted(path for path in attempt.iterdir() if path.is_dir())
    if len(directories) != len(summary["accepted_parents"]):
        raise RuntimeError("accepted-parent evidence directory count differs")
    for index, (parent, evidence) in enumerate(
            zip(summary["accepted_parents"], directories), 1):
        handshake_path = evidence / "handshake_timing.json"
        handshake = json.loads(handshake_path.read_bytes())
        launch = parse(handshake["ssh_launch_utc"])
        go = parse(handshake["go_decision_utc"])
        returned = parse(handshake["worker_returned_utc"])
        event = events[parent]
        rows.append({
            "index": index,
            "parent_log": parent,
            "attempt_id": event["attempt_id"],
            "ssh_local_start": local_text(launch),
            "ssh_local_end": local_text(returned),
            "ssh_server_clock_start_estimated": server_text(launch),
            "ssh_server_clock_end_estimated": server_text(returned),
            "ssh_wall_seconds": (returned - launch).total_seconds(),
            "gate_wait_until_go_seconds": (go - launch).total_seconds(),
            "go_decision_local": local_text(go),
            "seconds_left_at_go_decision": handshake["seconds_left_at_go_decision"],
            "gate_samples": event["server_gate_samples"],
            "gate_sample_count": len(event["server_gate_samples"]),
            "limits": event["limits"],
            "worker_exit_code": event["worker_exit_code"],
            "status": event["status"],
            "handshake_timing_sha256": digest(handshake_path),
        })
    report = {
        "schema": "skillformer_v0b01_ssh_gate_timing_report_v1",
        "contract_id": summary["contract_id"],
        "batch_id": "v0b01",
        "role": "V0",
        "status": "PARTIAL_CUTOFF_ACCEPTED_PREFIX_TIMING_REPORTED",
        "completion_status": summary["status"],
        "reason": summary["reason"],
        "planned_parent_count": len(summary["planned_parents"]),
        "accepted_parent_count": len(summary["accepted_parents"]),
        "remaining_not_started_count": (
            len(summary["planned_parents"]) - len(summary["accepted_parents"])),
        "server_clock_offset_seconds": OFFSET_SECONDS,
        "server_clock_values_are_fixed_offset_estimates": True,
        "batch_summary_sha256": BATCH_SUMMARY_SHA256,
        "clock_measurement_sha256": CLOCK_SHA256,
        "rows": rows,
        "numeric_arrays_opened": False,
        "server_connected": False,
    }
    output = batch / "LOCAL_ACCEPTANCE_PARTIAL_V1" / "V0B01_SSH_GATE_TIMING_REPORT_V1.json"
    if os.path.lexists(output):
        raise RuntimeError("output already exists")
    with open(output, "xb") as handle:
        handle.write(canonical(report))
    print(json.dumps({"rows": len(rows), "sha256": digest(output)}, sort_keys=True))


if __name__ == "__main__":
    main()
