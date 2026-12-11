"""Build exact local-only d0b09 SSH/gate timing evidence."""
from __future__ import annotations

import hashlib
import json
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path


SERVER_CLOCK_OFFSET_SECONDS = -242


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       allow_nan=False, separators=(",", ":")) + "\n").encode("utf-8")


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def local_time(value):
    return value.astimezone().isoformat()


def main():
    batch = Path(__file__).resolve().parent
    attempt = batch / "BATCH_EXTRACT_ATTEMPT1"
    output = batch / "LOCAL_ACCEPTANCE_V1" / "D0B09_SSH_GATE_TIMING_REPORT_V1.json"
    if os.path.lexists(output):
        raise RuntimeError("output already exists")

    rows = []
    for evidence in sorted(path for path in attempt.iterdir() if path.is_dir()):
        handshake_path = evidence / "handshake_timing.json"
        receipt_path = evidence / "parent_receipt.json"
        stdout_path = evidence / "worker.stdout.bin"
        stderr_path = evidence / "worker.stderr.bin"
        handshake = json.loads(handshake_path.read_bytes())
        receipt = json.loads(receipt_path.read_bytes())
        stdout_lines = stdout_path.read_text(encoding="utf-8").splitlines()
        if len(stdout_lines) != 2:
            raise RuntimeError("unexpected worker stdout line count: " + evidence.name)
        result = json.loads(stdout_lines[1])
        samples = result.get("server_gate_samples")
        if not isinstance(samples, list) or not samples:
            raise RuntimeError("missing server gate samples: " + evidence.name)
        start = datetime.fromisoformat(handshake["ssh_launch_utc"])
        end = datetime.fromisoformat(handshake["worker_returned_utc"])
        server_start = start + timedelta(seconds=SERVER_CLOCK_OFFSET_SECONDS)
        server_end = end + timedelta(seconds=SERVER_CLOCK_OFFSET_SECONDS)
        first_sample = datetime.fromisoformat(samples[0]["at_utc"])
        last_sample = datetime.fromisoformat(samples[-1]["at_utc"])
        resource = receipt["resource"]
        rows.append({
            "attempt_id": receipt["attempt_id"],
            "evidence_directory": str(evidence.resolve()),
            "exclusions": receipt["exclusion_count"],
            "gate_sample_count": len(samples),
            "gate_sample_span_seconds": (last_sample - first_sample).total_seconds(),
            "go_decision_utc": handshake["go_decision_utc"],
            "max_rss_kib": resource["max_rss_kib"],
            "output_bytes": resource["output_bytes"],
            "output_limit_ratio": resource["output_limit_ratio"],
            "parent_log": receipt["parent_log"],
            "rchar": resource["rchar"],
            "rchar_limit_ratio": resource["rchar_limit_ratio"],
            "read_bytes": resource["read_bytes"],
            "read_limit_ratio": resource["read_limit_ratio"],
            "receipt_sha256": sha256(receipt_path),
            "records": receipt["records"],
            "server_clock_offset_seconds": SERVER_CLOCK_OFFSET_SECONDS,
            "server_clock_ssh_launch_local": local_time(server_start),
            "server_clock_worker_returned_local": local_time(server_end),
            "server_gate_samples": samples,
            "ssh_elapsed_seconds": (end - start).total_seconds(),
            "ssh_launch_local": local_time(start),
            "ssh_launch_utc": handshake["ssh_launch_utc"],
            "worker_returned_local": local_time(end),
            "worker_returned_utc": handshake["worker_returned_utc"],
            "worker_stderr_bytes": stderr_path.stat().st_size,
            "worker_stdout_sha256": sha256(stdout_path),
        })

    report = {
        "batch_id": "d0b09",
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "numeric_arrays_opened": False,
        "rows": rows,
        "schema": "skillformer_d0b09_ssh_gate_timing_report_v1",
        "server_clock_basis": {
            "measurement_sha256": "58c013beed06f35d7ff3d8eefdcb84999dfa186e2331fd39b4be782ca509cbf4",
            "offset_seconds": SERVER_CLOCK_OFFSET_SECONDS,
            "method": "fixed offset applied locally; no additional server read",
        },
        "server_connected": False,
        "totals": {
            "exclusions": sum(row["exclusions"] for row in rows),
            "output_bytes": sum(row["output_bytes"] for row in rows),
            "parents": len(rows),
            "rchar": sum(row["rchar"] for row in rows),
            "read_bytes": sum(row["read_bytes"] for row in rows),
            "records": sum(row["records"] for row in rows),
            "server_gate_samples": sum(row["gate_sample_count"] for row in rows),
            "ssh_elapsed_seconds": sum(row["ssh_elapsed_seconds"] for row in rows),
        },
    }
    with open(output, "xb") as handle:
        handle.write(canonical(report))
    print(json.dumps({"path": str(output), "sha256": sha256(output),
                      "parents": len(rows), "gate_samples": report["totals"]["server_gate_samples"]},
                     sort_keys=True))


if __name__ == "__main__":
    main()
