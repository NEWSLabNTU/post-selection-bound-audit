"""Audit a0b01 worker bindings and summarize saved metadata-only evidence.

No server access is performed and numeric arrays are never opened.
"""
from __future__ import annotations

import hashlib
import json
import os
import shlex
from datetime import datetime, timedelta, timezone
from pathlib import Path


HERE = Path(__file__).resolve().parent
ATTEMPT = HERE / "BATCH_EXTRACT_ATTEMPT1"
ACCEPTANCE = (HERE / "A0B01_ACCEPTANCE_LOCAL_V1" / "VALIDATOR_ATTEMPT1" /
              "A0B01_A_ACCEPTANCE_RESULT_V1.json")
OUTPUT = HERE / "A0B01_ACCEPTANCE_LOCAL_V1" / "A0B01_ENGINEERING_SUMMARY_V1.json"
PLAN_SHA = "f81d7c62748f111f46997b8e478ed0ad0eb0d4de7acb0412837bacc996b392d3"
WORKER_SHA = "0d3bed79c2d58ac18e9ccecdee8c457c1ed31122330538a210f07c8b23013ab0"
LOCAL = timezone(timedelta(hours=8))


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(path: Path):
    return json.loads(path.read_bytes())


def parse_time(value: str) -> datetime:
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def local_time(value: str) -> str:
    return parse_time(value).astimezone(LOCAL).isoformat()


def canonical(value) -> bytes:
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       separators=(",", ":")) + "\n").encode("ascii")


def main() -> None:
    require(not os.path.lexists(OUTPUT), "summary output already exists")
    plan_path = HERE / "bundle" / "plan.json"
    require(sha(plan_path) == PLAN_SHA, "plan SHA differs")
    plan = load(plan_path)
    acceptance = load(ACCEPTANCE)
    require(acceptance.get("status") ==
            "A_INPUT_ONLY_FULL_CHAIN_ENGINEERING_ACCEPTED_LOCAL_ONLY",
            "reviewed validator result is not PASS")
    evidence = {row["parent_log"]: row
                for row in acceptance["parent_evidence"]}
    jobs = plan["jobs"]
    require([job["parent_log"] for job in jobs] ==
            acceptance["accepted_parents"], "accepted parent order differs")

    rows = []
    totals = {"records": 0, "exclusions": 0, "extractor_grid": 0,
              "rchar": 0, "read_bytes": 0, "output_bytes": 0,
              "gnu_wall_seconds": 0.0, "remote_stderr_bytes": 0,
              "warning_repetitions": 0, "gate_samples": 0}
    maxima = {"rchar_limit_ratio": 0.0, "read_limit_ratio": 0.0,
              "output_limit_ratio": 0.0, "max_rss_kib": 0,
              "gate_wait_seconds": 0.0, "load1": 0.0,
              "io_some_avg60": 0.0, "io_full_avg60": 0.0}
    minima = {"mem_available_kib": None}
    all_cuda_ok = True
    all_outer_stderr_empty = True
    all_inputs_only = True

    for index, job in enumerate(jobs, 1):
        parent = job["parent_log"]
        attempt_id = job["attempt_id"]
        run_dir = ATTEMPT / ("%03d_%s_%s" % (index, parent, attempt_id))
        worker_argv = load(run_dir / "worker_argv.json")
        require(set(worker_argv) == {"argv"}
                and isinstance(worker_argv["argv"], list),
                "worker argv shape differs")
        remote_tokens = shlex.split(worker_argv["argv"][-1])
        expected = [plan["remote_worker"]["path"],
                    job["worker_request"]["path"],
                    job["worker_request"]["sha256"]]
        require(any(remote_tokens[pos:pos + 3] == expected
                    for pos in range(max(0, len(remote_tokens) - 2))),
                "worker argv to worker-request chain differs")

        request_path = HERE / "bundle" / parent / "worker_request.json"
        require(sha(request_path) == job["worker_request"]["sha256"],
                "local worker request SHA differs")
        request = load(request_path)
        require(request.get("role") == "A"
                and request.get("parent_log") == parent
                and request.get("attempt_id") == attempt_id,
                "worker request identity differs")
        extraction_argv = request.get("extraction_argv")
        require(isinstance(extraction_argv, list),
                "extraction argv is missing")
        cuda = [token for token in extraction_argv
                if isinstance(token, str)
                and token.startswith("CUDA_VISIBLE_DEVICES=")]
        cuda_ok = cuda == ["CUDA_VISIBLE_DEVICES="]
        require(cuda_ok, "CUDA_VISIBLE_DEVICES is not exactly once and empty")
        all_cuda_ok = all_cuda_ok and cuda_ok

        stdout_lines = (run_dir / "worker.stdout.bin").read_text(
            encoding="ascii").splitlines()
        require(len(stdout_lines) == 2
                and stdout_lines[0] == "SKILLFORMER_READY " + WORKER_SHA,
                "worker stdout handshake differs")
        worker_result = json.loads(stdout_lines[1])
        require(worker_result.get("status") == "ENGINEERING_ACCEPTED"
                and worker_result.get("parent_log") == parent
                and worker_result.get("attempt_id") == attempt_id
                and worker_result.get("ssh_connections") == 1
                and worker_result.get("retry_performed") is False
                and worker_result.get("cleanup_performed") is False,
                "worker result differs")
        samples = worker_result.get("server_gate_samples")
        require(isinstance(samples, list) and samples,
                "server gate samples are missing")

        handshake = load(run_dir / "handshake_timing.json")
        launch = parse_time(handshake["ssh_launch_utc"])
        go = parse_time(handshake["go_decision_utc"])
        returned = parse_time(handshake["worker_returned_utc"])
        require(launch <= go <= returned, "handshake order differs")
        wait_seconds = (go - launch).total_seconds()
        ssh_wall_seconds = (returned - launch).total_seconds()

        receipt = load(run_dir / "parent_receipt.json")
        require(receipt.get("role") == "A"
                and receipt.get("status") == "ENGINEERING_ACCEPTED"
                and set(receipt.get("manifests", {})) == {"inputs"}
                and receipt.get("provenance", {}).get(
                    "target_validity_source") == "UNCHECKED_A_INPUT_ONLY"
                and receipt.get("numeric_arrays_read_by_receipt") is False
                and receipt.get("arrays_checked") is False
                and receipt.get("scientific_conclusion") is False
                and all("/inputs/" in item.get("path", "")
                        for item in receipt.get("numeric_artifacts", [])),
                "A inputs-only receipt boundary differs")
        parent_evidence = evidence[parent]
        require(parent_evidence["inputs_only"] is True
                and parent_evidence["targets_absent"] is True
                and receipt["records"] == parent_evidence["records"]
                and receipt["exclusion_count"] == parent_evidence["exclusions"]
                and receipt["records"] + receipt["exclusion_count"]
                    == parent_evidence["extractor_grid_count"],
                "A count or targets boundary differs")
        outer_stderr_bytes = (run_dir / "worker.stderr.bin").stat().st_size
        require(outer_stderr_bytes == 0, "outer worker stderr is not empty")
        all_outer_stderr_empty = all_outer_stderr_empty and outer_stderr_bytes == 0
        all_inputs_only = all_inputs_only and set(receipt["manifests"]) == {"inputs"}

        resource = receipt["resource"]
        ratio = parent_evidence["limit_ratios"]
        validation = worker_result.get("stderr_validation", {})
        sample_rows = [{
            "at_server_utc": sample["at_utc"],
            "hard_pass": sample["hard_pass"],
            "conservative_pass": sample["conservative_pass"],
            "load1": sample["load1"],
            "mem_available_kib": sample["mem_available_kib"],
            "io_some_avg60": sample["io_some_avg60"],
            "io_full_avg60": sample["io_full_avg60"],
        } for sample in samples]
        row = {
            "index": index,
            "parent_log": parent,
            "attempt_id": attempt_id,
            "ssh_start_local": launch.astimezone(LOCAL).isoformat(),
            "go_decision_local": go.astimezone(LOCAL).isoformat(),
            "ssh_end_local": returned.astimezone(LOCAL).isoformat(),
            "gate_wait_seconds": wait_seconds,
            "ssh_wall_seconds": ssh_wall_seconds,
            "gate_samples": sample_rows,
            "records": receipt["records"],
            "exclusions": receipt["exclusion_count"],
            "extractor_grid": parent_evidence["extractor_grid_count"],
            "rchar": resource["rchar"],
            "read_bytes": resource["read_bytes"],
            "output_bytes": resource["output_bytes"],
            "max_rss_kib": resource["max_rss_kib"],
            "gnu_wall_seconds": parent_evidence["gnu_wall_seconds"],
            "rchar_limit_ratio": ratio["rchar_limit_ratio"],
            "read_limit_ratio": ratio["read_limit_ratio"],
            "output_limit_ratio": ratio["output_limit_ratio"],
            "remote_extractor_stderr_bytes": receipt["stderr"]["bytes"],
            "remote_extractor_stderr_disposition": receipt["stderr_disposition"],
            "warning_repetitions": validation.get("warning_repetitions"),
            "worker_outer_stderr_bytes": outer_stderr_bytes,
            "worker_request_sha256": job["worker_request"]["sha256"],
            "cuda_visible_devices_tokens": cuda,
            "inputs_manifest_only": True,
            "targets_absent_evidence": True,
        }
        rows.append(row)
        totals["records"] += row["records"]
        totals["exclusions"] += row["exclusions"]
        totals["extractor_grid"] += row["extractor_grid"]
        totals["rchar"] += row["rchar"]
        totals["read_bytes"] += row["read_bytes"]
        totals["output_bytes"] += row["output_bytes"]
        totals["gnu_wall_seconds"] += row["gnu_wall_seconds"]
        totals["remote_stderr_bytes"] += row["remote_extractor_stderr_bytes"]
        totals["warning_repetitions"] += row["warning_repetitions"]
        totals["gate_samples"] += len(samples)
        maxima["rchar_limit_ratio"] = max(maxima["rchar_limit_ratio"],
                                           row["rchar_limit_ratio"])
        maxima["read_limit_ratio"] = max(maxima["read_limit_ratio"],
                                          row["read_limit_ratio"])
        maxima["output_limit_ratio"] = max(maxima["output_limit_ratio"],
                                            row["output_limit_ratio"])
        maxima["max_rss_kib"] = max(maxima["max_rss_kib"], row["max_rss_kib"])
        maxima["gate_wait_seconds"] = max(maxima["gate_wait_seconds"], wait_seconds)
        for sample in samples:
            maxima["load1"] = max(maxima["load1"], sample["load1"])
            maxima["io_some_avg60"] = max(maxima["io_some_avg60"],
                                           sample["io_some_avg60"])
            maxima["io_full_avg60"] = max(maxima["io_full_avg60"],
                                           sample["io_full_avg60"])
            value = sample["mem_available_kib"]
            minima["mem_available_kib"] = (value if minima["mem_available_kib"]
                                             is None else min(
                                                 minima["mem_available_kib"], value))

    require(totals["records"] + totals["exclusions"] == totals["extractor_grid"],
            "aggregate grid identity differs")
    result = {
        "schema": "skillformer_a0b01_engineering_summary_v1",
        "status": "PASS_METADATA_ONLY",
        "batch_id": "a0b01",
        "parent_count": len(rows),
        "first_ssh_start_local": rows[0]["ssh_start_local"],
        "last_ssh_end_local": rows[-1]["ssh_end_local"],
        "ssh_span_seconds": (parse_time(rows[-1]["ssh_end_local"])
                             - parse_time(rows[0]["ssh_start_local"])).total_seconds(),
        "totals": totals,
        "maxima": maxima,
        "minima": minima,
        "all_worker_chains_match": True,
        "all_cuda_visible_devices_exactly_once_and_empty": all_cuda_ok,
        "all_worker_outer_stderr_empty": all_outer_stderr_empty,
        "all_receipts_inputs_manifest_only": all_inputs_only,
        "all_records_plus_exclusions_equal_extractor_grid": True,
        "future_read_boundary": acceptance["A_future_read_field_meaning"],
        "future_timestamp_metadata_disclosure":
            acceptance["future_timestamp_metadata_disclosure"],
        "targets_absent_evidence_boundary": (
            "pinned extractor-v5 A branch, new per-parent output roots, and "
            "pinned receipt-v4 validation exposing only inputs manifests and "
            "input artifacts; receipts do not enumerate remote directories"
        ),
        "rows": rows,
        "numeric_arrays_opened": False,
        "loader_run": False,
        "scientific_analysis": False,
        "server_connected_by_this_summary": False,
    }
    OUTPUT.write_bytes(canonical(result))
    print(json.dumps({"status": result["status"],
                      "parents": len(rows), "totals": totals}, sort_keys=True))


if __name__ == "__main__":
    main()
