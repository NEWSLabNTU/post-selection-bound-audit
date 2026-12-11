"""Fail-closed local validator for complete or cutoff-partial full batches.

v1 is preserved.  v2 adds the runtime evidence required by generic batch
request v4 section 4.  It validates, but never creates or changes, ledgers.
It does not decide whether the shared-server hold may be released; that remains
a separate section-5 judgment over every connection in the hold window.
"""
from __future__ import annotations

import base64
import binascii
import json
import math
import os
import re
import stat
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path, PurePosixPath

import validate_full_batch_acceptance_v1 as v1


CONTRACT = v1.CONTRACT
Refused = v1.Refused
PIN_KEYS = v1.PIN_KEYS
PARENT = v1.PARENT
SHA = v1.SHA
MAX_BYTES = 8 << 20
MAX_WORKER_STDOUT = 32 << 20
MODES = {"COMPLETE", "PARTIAL_CUTOFF"}
SPEC_KEYS = frozenset({
    "schema", "contract_id", "role", "batch_id", "completion_mode",
    "plan_tool", "plan_spec", "ledger_tool", "receipt_tool",
    "pre_ledger", "post_ledger", "runtime_plan", "runtime_policy",
    "clock_measurement", "timeline_payloads", "batch_summary",
    "control_upload", "receipts", "created_at_utc",
})
CONTROL_KEYS = frozenset({"summary", "stdout", "stderr", "outcome"})
RECEIPT_ROW_KEYS = frozenset({
    "parent_log", "attempt_id", "request_sha256", "policy_sha256",
    "receipt", "worker_stdout", "worker_stderr", "handshake_timing",
    "limits", "extractor_grid",
})
GRID_KEYS = frozenset({
    "schema", "contract_id", "role", "parent_log", "extractor_grid_count",
    "source_kind", "source_sha256",
})


def require(condition, message):
    v1.require(condition, message)


def digest(raw):
    return v1.digest(raw)


def valid_pin(pin):
    return v1.valid_pin(pin)


def read_raw(pin, what, *, allow_empty=False, max_bytes=MAX_BYTES):
    require(valid_pin(pin), what + " pin differs")
    path = Path(pin["path"])
    require(not path.is_symlink(), what + " path differs")
    try:
        info = os.lstat(path)
    except OSError as exc:
        raise Refused(what + " is unavailable: " + str(exc)) from exc
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1
            and info.st_size <= max_bytes
            and (allow_empty or info.st_size > 0),
            what + " must be a bounded single-link regular file")
    raw = path.read_bytes()
    require(digest(raw) == pin["sha256"], what + " SHA-256 differs")
    return raw


def read_json(pin, what, *, canonical_required=True):
    raw = read_raw(pin, what)
    value = json.loads(raw)
    if canonical_required:
        require(v1.canonical(value) == raw, what + " is not canonical JSON")
    return value, raw


def parse_time(value, what):
    require(isinstance(value, str) and value, what + " is missing")
    try:
        result = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise Refused(what + " is invalid") from exc
    require(result.tzinfo is not None, what + " lacks a timezone")
    return result.astimezone(timezone.utc)


def wall_seconds(value):
    require(isinstance(value, str) and value, "GNU wall clock is missing")
    parts = value.split(":")
    require(len(parts) in {2, 3}, "GNU wall clock format differs")
    try:
        numbers = [float(item) for item in parts]
    except ValueError as exc:
        raise Refused("GNU wall clock format differs") from exc
    if len(numbers) == 2:
        return numbers[0] * 60 + numbers[1]
    return numbers[0] * 3600 + numbers[1] * 60 + numbers[2]


def validate_spec_shape(spec):
    require(isinstance(spec, dict) and set(spec) == SPEC_KEYS
            and spec["schema"] == "skillformer_full_batch_acceptance_spec_v2"
            and spec["contract_id"] == CONTRACT
            and spec["role"] in {"D0", "V0"}
            and spec["completion_mode"] in MODES
            and isinstance(spec["batch_id"], str) and spec["batch_id"]
            and isinstance(spec["created_at_utc"], str) and spec["created_at_utc"],
            "acceptance spec v2 identity differs")
    for name in (
        "plan_tool", "plan_spec", "ledger_tool", "receipt_tool",
        "pre_ledger", "post_ledger", "runtime_plan", "runtime_policy",
        "clock_measurement", "batch_summary",
    ):
        require(valid_pin(spec[name]), name + " pin differs")
    require(isinstance(spec["control_upload"], dict)
            and set(spec["control_upload"]) == CONTROL_KEYS
            and all(valid_pin(spec["control_upload"][name])
                    for name in CONTROL_KEYS),
            "control-upload evidence pins differ")
    require(isinstance(spec["timeline_payloads"], list)
            and 1 <= len(spec["timeline_payloads"]) <= 4
            and all(valid_pin(pin) for pin in spec["timeline_payloads"])
            and len({pin["sha256"] for pin in spec["timeline_payloads"]})
            == len(spec["timeline_payloads"]),
            "fixed timeline payload pins differ")
    rows = spec["receipts"]
    require(isinstance(rows, list), "receipt rows differ")
    if spec["completion_mode"] == "COMPLETE":
        require(rows, "a complete batch requires receipt rows")
    for row in rows:
        require(isinstance(row, dict) and set(row) == RECEIPT_ROW_KEYS
                and PARENT.fullmatch(row["parent_log"] or "")
                and isinstance(row["attempt_id"], str) and row["attempt_id"]
                and v1.valid_sha(row["request_sha256"])
                and v1.valid_sha(row["policy_sha256"])
                and all(valid_pin(row[name]) for name in
                        ("receipt", "worker_stdout", "worker_stderr",
                         "handshake_timing", "limits", "extractor_grid")),
                "receipt runtime-evidence row differs")


def validate_control_upload(control, runtime_plan):
    summary, _ = read_json(control["summary"], "control-upload summary",
                           canonical_required=False)
    outcome, _ = read_json(control["outcome"], "control-upload outcome",
                           canonical_required=False)
    stdout = read_raw(control["stdout"], "control-upload stdout").decode("utf-8")
    stderr = read_raw(control["stderr"], "control-upload stderr", allow_empty=True)
    require(stderr == b"", "control-upload stderr is not empty")
    require(summary.get("schema") == "skillformer_scaleout_batch_control_summary_v1"
            and summary.get("action") == "control-upload"
            and summary.get("status") == "CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE"
            and summary.get("retry_performed") is False
            and summary.get("automatic_cleanup_performed") is False,
            "control-upload summary status differs")
    require(outcome.get("returncode") == 0
            and outcome.get("stream_complete") is True
            and outcome.get("transport_error") is None
            and outcome.get("stream_errors") == []
            and outcome.get("stderr_bytes") == 0
            and outcome.get("retry_performed") is False,
            "control-upload connection outcome differs")
    steps = summary.get("steps")
    require(isinstance(steps, list) and len(steps) == 1
            and steps[0].get("returncode") == 0
            and steps[0].get("stream_complete") is True
            and steps[0].get("transport_error") is None
            and steps[0].get("stderr_bytes") == 0,
            "control-upload summary step differs")

    expected = {}
    for job in runtime_plan["jobs"]:
        worker_path = job.get("worker_request", {}).get("path")
        require(isinstance(worker_path, str) and worker_path.startswith("/")
                and PurePosixPath(worker_path).name == "worker_request.json",
                "runtime worker-request path differs")
        parent = PurePosixPath(worker_path).parent
        expected[str(parent / "extraction_request.json")] = job["request_sha256"]
        expected[str(parent / "control_policy.json")] = job["policy_sha256"]
        expected[str(parent / "worker_request.json")] = job["worker_request"]["sha256"]
    files = summary.get("result", {}).get("files")
    require(isinstance(files, list) and len(files) == len(expected)
            and all(isinstance(row, dict)
                    and set(row) == {"remote", "sha256"} for row in files)
            and {row["remote"]: row["sha256"] for row in files} == expected,
            "control-upload returned file set differs")
    for remote, file_sha in expected.items():
        pattern = re.compile(
            r"^FINAL\s+" + re.escape(remote) + r"\s+"
            + re.escape(file_sha) + r"\s+mode=400\s+nlink=1$",
            re.MULTILINE,
        )
        require(pattern.search(stdout) is not None,
                "control-upload path/mode/link/SHA evidence differs for " + remote)
    require(("CONTROL_UPLOAD_COMPLETE files=%d" % len(expected)) in stdout,
            "control-upload completion count differs")
    return {
        "status": "PASS",
        "connection_returncode": 0,
        "stream_complete": True,
        "uploaded_file_count": len(expected),
    }


def compute_cutoff(plan):
    start = parse_time(plan["true_start_deadline_utc"], "true start deadline")
    mainline = parse_time(plan["true_next_mainline_action_utc"], "true next mainline action")
    offset = plan["server_clock_offset_seconds"]
    basis = plan["mainline_time_clock_basis"]
    require(type(offset) is int and basis in {"local", "server"},
            "runtime plan clock basis differs")
    mainline_local = mainline if basis == "local" else mainline - timedelta(seconds=offset)
    return min(
        start,
        mainline_local - timedelta(seconds=plan["gates"]["stop_before_mainline_seconds"]),
    ) - timedelta(seconds=plan["clock_safety_margin_seconds"])


def validate_plan_clock(spec, batch_summary):
    runtime_plan, plan_raw = read_json(spec["runtime_plan"], "runtime plan")
    runtime_policy, _ = read_json(spec["runtime_policy"], "runtime policy",
                                  canonical_required=False)
    clock, _ = read_json(spec["clock_measurement"], "clock measurement")
    require(runtime_plan.get("schema") == "skillformer_scaleout_batch_plan_v6"
            and runtime_plan.get("contract_id") == CONTRACT
            and runtime_plan.get("role") == spec["role"],
            "runtime plan identity differs")
    require(digest(plan_raw) == batch_summary.get("plan_sha256"),
            "batch summary does not bind runtime plan bytes")
    require(isinstance(runtime_policy, dict), "runtime policy is not a JSON object")
    require(batch_summary.get("policy_sha256") == spec["runtime_policy"]["sha256"],
            "batch summary does not bind runtime policy bytes")
    require(runtime_plan.get("clock_offset_measurement", {}).get("sha256")
            == spec["clock_measurement"]["sha256"]
            and clock.get("schema") == "skillformer_server_clock_offset_measurement_v1"
            and clock.get("contract_id") == CONTRACT
            and clock.get("server_clock_offset_seconds")
            == runtime_plan.get("server_clock_offset_seconds"),
            "runtime clock measurement binding differs")
    require(batch_summary.get("server_clock_offset_seconds")
            == runtime_plan["server_clock_offset_seconds"]
            and batch_summary.get("clock_safety_margin_seconds")
            == runtime_plan["clock_safety_margin_seconds"]
            and batch_summary.get("mainline_time_clock_basis")
            == runtime_plan["mainline_time_clock_basis"],
            "batch summary clock inputs differ from runtime plan")
    cutoff = compute_cutoff(runtime_plan)
    require(parse_time(batch_summary.get("start_cutoff_utc"), "batch start cutoff")
            == cutoff,
            "batch start cutoff differs from the fixed formula")
    return runtime_plan, clock, cutoff


def parse_worker_stdout(raw, expected_worker_sha):
    lines = raw.splitlines(keepends=True)
    require(len(lines) == 2 and lines[0] == (
        "SKILLFORMER_READY " + expected_worker_sha + "\n").encode("ascii"),
        "worker READY line differs")
    require(lines[1].endswith(b"\n"), "worker result lacks its canonical LF")
    result = json.loads(lines[1])
    require(v1.canonical(result) == lines[1], "worker result is not canonical JSON")
    return result


def validate_gate_samples(samples, gates):
    count = gates["consecutive_start_samples"]
    require(isinstance(samples, list) and len(samples) >= count,
            "server gate samples are missing")
    selected = samples[-count:]
    previous = None
    for sample in selected:
        require(sample.get("conservative_pass") is True
                and sample.get("hard_pass") is True
                and sample.get("load1") <= gates["hard_load1_max"]
                and sample.get("mem_available_kib") >= gates["mem_available_kib_min"]
                and sample.get("io_full_avg60") <= gates["start_io_full_avg60_max"]
                and sample.get("io_some_avg60") <= gates["start_io_some_avg60_max"],
                "a required server gate sample did not pass")
        current = parse_time(sample.get("at_utc"), "server gate sample time")
        if previous is not None:
            require((current - previous).total_seconds()
                    >= gates["sample_interval_seconds"],
                    "server gate samples are too close")
        previous = current
    return selected


def timeline_grid_index(pins, expected_parents):
    expected_parents = set(expected_parents)
    result = {}
    for number, pin in enumerate(pins, 1):
        payload, _ = read_json(
            pin, "fixed timeline payload %d" % number, canonical_required=False)
        require(isinstance(payload, dict)
                and payload.get("schema") == "skillformer_nuplan_timeline_probe_v2"
                and payload.get("contract_id") == CONTRACT
                and isinstance(payload.get("recordings"), list),
                "fixed timeline payload envelope differs")
        for record in payload["recordings"]:
            # The fixed files also contain other roles.  Only inspect their
            # recording_id; do not validate or retain their timeline bodies.
            if not isinstance(record, dict):
                continue
            parent = record.get("recording_id")
            if parent not in expected_parents:
                continue
            require(parent not in result,
                    "a planned parent is duplicated across fixed timeline payloads")
            timeline = record.get("timeline")
            require(isinstance(timeline, dict)
                    and timeline.get("status") == "ok"
                    and type(timeline.get("origin_us")) is int
                    and type(timeline.get("last_frame_us")) is int
                    and timeline["last_frame_us"] >= timeline["origin_us"]
                    and timeline.get("rule", {}).get("stride_us") == 5_000_000,
                    "fixed timeline grid metadata differs")
            result[parent] = {
                "count": ((timeline["last_frame_us"] - timeline["origin_us"])
                          // 5_000_000 + 1),
                "source_sha256": pin["sha256"],
            }
    require(set(result) == expected_parents,
            "a planned parent is missing from the fixed timeline payloads")
    return result


def validate_grid(row, role, parent, timeline_index):
    grid, _ = read_json(row["extractor_grid"], "extractor grid evidence")
    require(isinstance(grid, dict) and set(grid) == GRID_KEYS
            and grid["schema"] == "skillformer_extractor_grid_count_v1"
            and grid["contract_id"] == CONTRACT
            and grid["role"] == role and grid["parent_log"] == parent
            and type(grid["extractor_grid_count"]) is int
            and grid["extractor_grid_count"] > 0
            and grid["source_kind"] == "fixed_sha_full_timeline_payload_v2"
            and v1.valid_sha(grid["source_sha256"]),
            "extractor grid evidence differs")
    observed = timeline_index.get(parent)
    require(observed is not None
            and grid["source_sha256"] == observed["source_sha256"]
            and grid["extractor_grid_count"] == observed["count"],
            "extractor grid does not match the fixed timeline payload")
    return grid["extractor_grid_count"], grid["source_sha256"]


def validate_limits_and_receipt(row, receipt, role, parent):
    limits, _ = read_json(row["limits"], "hard limits")
    required_limits = {
        "schema", "contract_id", "role", "parent_log", "attempt_id",
        "fsize_bytes", "grid_points", "map_bytes", "max_records",
        "output_cap_bytes", "per_record_bytes", "rchar_limit",
        "read_bytes_limit", "shard_bytes",
    }
    require(isinstance(limits, dict) and set(limits) == required_limits
            and limits["schema"] == "skillformer_parent_hard_limits_v1"
            and limits["contract_id"] == CONTRACT and limits["role"] == role
            and limits["parent_log"] == parent
            and limits["attempt_id"] == row["attempt_id"],
            "hard-limit identity differs")
    expected = receipt.get("limits")
    resource = receipt.get("resource")
    require(isinstance(expected, dict) and isinstance(resource, dict)
            and expected.get("rchar") == limits["rchar_limit"]
            and expected.get("read_bytes") == limits["read_bytes_limit"]
            and expected.get("output_bytes") == limits["output_cap_bytes"]
            and expected.get("shard_bytes") == limits["shard_bytes"]
            and expected.get("map_bytes") == limits["map_bytes"],
            "receipt limits differ from the pinned hard limits")
    ratios = (
        ("rchar", "rchar_limit_ratio", limits["rchar_limit"]),
        ("read_bytes", "read_limit_ratio", limits["read_bytes_limit"]),
        ("output_bytes", "output_limit_ratio", limits["output_cap_bytes"]),
    )
    checked = {}
    for actual_key, ratio_key, limit in ratios:
        actual = resource.get(actual_key)
        ratio = resource.get(ratio_key)
        require(type(actual) is int and 0 <= actual <= limit
                and type(ratio) in {int, float} and math.isfinite(ratio)
                and 0 <= ratio <= 1
                and math.isclose(ratio, actual / limit, rel_tol=1e-12, abs_tol=1e-12),
                ratio_key + " differs or exceeds its limit")
        checked[ratio_key] = ratio
    gnu = resource.get("gnu_time")
    require(isinstance(gnu, dict) and gnu.get("exit_status") == 0
            and type(resource.get("max_rss_kib")) is int
            and resource["max_rss_kib"] > 0,
            "GNU-time or RSS evidence differs")
    return limits, checked, wall_seconds(gnu["wall_clock_text"])


def validate_runtime_row(row, receipt_tool, runtime_plan, batch_summary,
                         cutoff, event, timeline_index):
    parent = row["parent_log"]
    jobs = {job["parent_log"]: job for job in runtime_plan["jobs"]}
    job = jobs.get(parent)
    require(job is not None
            and job["attempt_id"] == row["attempt_id"]
            and job["request_sha256"] == row["request_sha256"]
            and job["policy_sha256"] == row["policy_sha256"],
            "runtime plan job differs from the accepted parent")
    receipt, receipt_raw = receipt_tool.load_receipt(
        row["receipt"]["path"], row["receipt"]["sha256"])
    worker_raw = read_raw(row["worker_stdout"], "worker stdout",
                          max_bytes=MAX_WORKER_STDOUT)
    worker_stderr = read_raw(row["worker_stderr"], "worker stderr", allow_empty=True)
    require(worker_stderr == b"", "worker stderr is not empty")
    result = parse_worker_stdout(worker_raw, runtime_plan["remote_worker"]["sha256"])
    require(result.get("schema") == "skillformer_scaleout_worker_result_v3"
            and result.get("status") == "ENGINEERING_ACCEPTED"
            and result.get("role") == runtime_plan["role"]
            and result.get("parent_log") == parent
            and result.get("attempt_id") == row["attempt_id"]
            and result.get("worker_sha256") == runtime_plan["remote_worker"]["sha256"]
            and result.get("receipt_sha256") == row["receipt"]["sha256"]
            and result.get("retry_performed") is False
            and result.get("cleanup_performed") is False
            and result.get("ssh_connections") == 1,
            "worker canonical result differs")
    try:
        decoded = base64.b64decode(result["receipt_b64"], validate=True)
    except (KeyError, ValueError) as exc:
        raise Refused("worker receipt_b64 differs") from exc
    require(decoded == receipt_raw, "worker result does not embed the pinned receipt")

    handshake, _ = read_json(row["handshake_timing"], "handshake timing")
    launch = parse_time(handshake.get("ssh_launch_utc"), "SSH launch time")
    go = parse_time(handshake.get("go_decision_utc"), "GO decision time")
    returned = parse_time(handshake.get("worker_returned_utc"), "worker return time")
    seconds_left = handshake.get("seconds_left_at_go_decision")
    expected_seconds_left = (cutoff - go).total_seconds()
    require(launch <= go < returned and go < cutoff
            and type(seconds_left) in {int, float}
            and math.isfinite(seconds_left) and seconds_left > 0
            and math.isclose(seconds_left, expected_seconds_left,
                             rel_tol=0.0, abs_tol=2.0),
            "worker handshake did not complete before the fixed cutoff")

    samples = validate_gate_samples(result.get("server_gate_samples"),
                                    runtime_plan["gates"])
    require(event.get("server_gate_samples") == result["server_gate_samples"]
            and event.get("status") == "ENGINEERING_ACCEPTED"
            and event.get("worker_exit_code") == 0
            and event.get("attempt_id") == row["attempt_id"]
            and event.get("limits") == row["limits"],
            "batch-summary event differs from worker evidence")
    grid_count, grid_source_sha = validate_grid(
        row, runtime_plan["role"], parent, timeline_index)
    require(type(receipt.get("records")) is int
            and type(receipt.get("exclusion_count")) is int
            and receipt["records"] + receipt["exclusion_count"] == grid_count,
            "records plus exclusions do not equal the pinned extractor grid")
    limits, ratios, wall = validate_limits_and_receipt(
        row, receipt, runtime_plan["role"], parent)
    require(wall <= runtime_plan["gates"]["parent_timeout_seconds"],
            "GNU wall time exceeds the per-parent timeout")
    return {
        "parent_log": parent,
        "records": receipt["records"],
        "exclusions": receipt["exclusion_count"],
        "extractor_grid_count": grid_count,
        "extractor_grid_source_sha256": grid_source_sha,
        "limit_ratios": ratios,
        "max_rss_kib": receipt["resource"]["max_rss_kib"],
        "gnu_wall_seconds": wall,
        "gate_sample_count": len(samples),
        "limits_sha256": row["limits"]["sha256"],
        "receipt_sha256": row["receipt"]["sha256"],
    }


def validate(spec_path, spec_sha, output):
    spec, _ = read_json({"path": str(Path(spec_path)), "sha256": spec_sha},
                        "acceptance spec")
    validate_spec_shape(spec)
    plan_tool = v1.load_tool(spec["plan_tool"], "pinned_batch_plan",
                             ("validate_full_plan",))
    ledger_tool = v1.load_tool(spec["ledger_tool"], "pinned_ledger",
                               ("validate_ledger_chain", "validate_ledger"))
    receipt_tool = v1.load_tool(spec["receipt_tool"], "pinned_receipt",
                                ("load_receipt",))
    plan_spec, _ = read_json(spec["plan_spec"], "full-batch plan spec")
    require(plan_spec.get("ledger_tool") == spec["ledger_tool"]
            and plan_spec.get("authoritative_ledger") == spec["pre_ledger"],
            "full-batch plan does not bind the acceptance ledger/tool")
    plan_result = plan_tool.validate_full_plan(plan_spec, spec["plan_spec"]["sha256"])
    require(plan_result["status"] == "PREPARED_LOCAL_ONLY_NOT_EXECUTABLE",
            "full-batch plan validation status differs")
    batch = plan_spec["batches"][0]
    require(batch["batch_id"] == spec["batch_id"],
            "accepted batch is not the plan's next batch")
    planned = batch["parents"]
    rows = spec["receipts"]
    accepted = [row["parent_log"] for row in rows]
    require(accepted == planned[:len(accepted)] and len(accepted) == len(set(accepted)),
            "accepted parents are not an exact planned prefix")
    if spec["completion_mode"] == "COMPLETE":
        require(accepted == planned, "complete batch omits planned parents")
    else:
        require(len(accepted) < len(planned), "partial cutoff batch is not partial")

    pre, post, segment = v1.chain_segment(
        ledger_tool, spec["pre_ledger"], spec["post_ledger"])
    require(pre["role"] == spec["role"] and post["role"] == spec["role"],
            "acceptance role differs from ledger role")
    require(len(segment) == 1 + 2 * len(rows)
            and post["revision"] == pre["revision"] + 2 * len(rows),
            "ledger segment does not contain exactly two transitions per accepted parent")
    for index, row in enumerate(rows):
        v1.validate_parent_pair(
            receipt_tool, row, segment[2 * index][2],
            segment[2 * index + 1][2], segment[2 * index + 2][2])

    batch_summary, _ = read_json(spec["batch_summary"], "batch summary")
    require(batch_summary.get("schema") == "skillformer_scaleout_batch_driver_summary_v6"
            and batch_summary.get("contract_id") == CONTRACT
            and batch_summary.get("role") == spec["role"]
            and batch_summary.get("planned_parents") == planned
            and batch_summary.get("accepted_parents") == accepted
            and batch_summary.get("retry_performed") is False
            and batch_summary.get("automatic_cleanup_performed") is False
            and batch_summary.get("single_parent_concurrency") == 1
            and batch_summary.get("unclosed_running_parent") is None,
            "batch summary identity or fail-closed fields differ")
    if spec["completion_mode"] == "COMPLETE":
        require(batch_summary.get("status")
                == "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED"
                and batch_summary.get("reason") is None,
                "complete batch summary status differs")
    else:
        require(batch_summary.get("status") == "STOPPED_AT_START_CUTOFF"
                and isinstance(batch_summary.get("reason"), str)
                and batch_summary["reason"],
                "partial batch is not a clean cutoff stop")

    runtime_plan, clock, cutoff = validate_plan_clock(spec, batch_summary)
    runtime_parents = [job.get("parent_log") for job in runtime_plan.get("jobs", [])]
    require(runtime_parents == planned, "runtime plan jobs differ from full-batch plan")
    control_result = validate_control_upload(spec["control_upload"], runtime_plan)
    fixed_timeline_index = timeline_grid_index(
        spec["timeline_payloads"], planned)
    events = batch_summary.get("events")
    require(isinstance(events, list) and len(events) == len(rows),
            "batch summary events differ from the accepted prefix")
    parent_results = []
    for row, event in zip(rows, events):
        require(event.get("parent_log") == row["parent_log"],
                "batch event order differs")
        parent_results.append(validate_runtime_row(
            row, receipt_tool, runtime_plan, batch_summary, cutoff, event,
            fixed_timeline_index))

    status = ("BATCH_ENGINEERING_ACCEPTANCE_VALIDATED_LOCAL_ONLY"
              if spec["completion_mode"] == "COMPLETE"
              else "PARTIAL_BATCH_ACCEPTED_PREFIX_VALIDATED_LOCAL_ONLY")
    result = {
        "schema": "skillformer_full_batch_acceptance_validation_v2",
        "contract_id": CONTRACT,
        "status": status,
        "role": spec["role"],
        "batch_id": spec["batch_id"],
        "completion_mode": spec["completion_mode"],
        "planned_parents": planned,
        "accepted_parents": accepted,
        "remaining_not_started_parents": planned[len(accepted):],
        "acceptance_spec_sha256": spec_sha,
        "plan_spec_sha256": spec["plan_spec"]["sha256"],
        "runtime_plan_sha256": spec["runtime_plan"]["sha256"],
        "runtime_policy_sha256": spec["runtime_policy"]["sha256"],
        "clock_measurement_sha256": spec["clock_measurement"]["sha256"],
        "timeline_payload_sha256": [
            pin["sha256"] for pin in spec["timeline_payloads"]
        ],
        "batch_summary_sha256": spec["batch_summary"]["sha256"],
        "control_upload": control_result,
        "parent_evidence": parent_results,
        "pre_ledger_sha256": spec["pre_ledger"]["sha256"],
        "post_ledger_sha256": spec["post_ledger"]["sha256"],
        "post_ledger_revision": post["revision"],
        "partial_completion_path": {
            "clean_cutoff_prefix_may_validate": True,
            "failed_or_unclosed_parent_is_refused": True,
            "next_step": (
                "generate a new plan from the validated post-ledger head; keep the "
                "remaining parents NOT_STARTED; no retry or automatic cleanup"
            ),
        },
        "release_decision": {
            "decided_by_this_validator": False,
            "status": "NOT_JUDGED_BY_THIS_VALIDATOR",
            "reason": (
                "generic request v4 section 5 requires a separate judgment over "
                "every SSH connection in the entire hold window"
            ),
        },
        "numeric_arrays_opened": False,
        "loader_run": False,
        "scientific_analysis": False,
        "authorizes_loader": False,
        "authorizes_next_batch": False,
        "server_connected": False,
        "created_at_utc": spec["created_at_utc"],
    }
    output = v1.new_output(output)
    with open(output, "xb") as handle:
        handle.write(v1.canonical(result))
    return result


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 3,
                "usage: validate_full_batch_acceptance_v2.py SPEC SHA OUTPUT")
        result = validate(argv[0], argv[1], argv[2])
    except (Refused, OSError, ValueError, KeyError, TypeError, UnicodeError,
            json.JSONDecodeError, binascii.Error) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2
    print(json.dumps({"status": result["status"], "batch_id": result["batch_id"],
                      "accepted_parent_count": len(result["accepted_parents"])},
                     sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
