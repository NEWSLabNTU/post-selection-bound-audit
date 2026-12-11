"""Fixed read-only runner for first-D0 engineering acceptance evidence.

The only remote action streams one reviewed shell record as raw stdin to a fixed
OpenSSH argv with shell=False.  The server writes no file.  Fourteen exact,
non-array evidence files are returned in a length-framed bundle, verified and
saved locally.  Exit zero remains engineering evidence, not scientific analysis
or loader authorization.
"""
from __future__ import annotations

from collections import Counter
import hashlib
import importlib.util
import json
import os
import platform
import re
import struct
import sys
from pathlib import Path


class Refused(Exception):
    pass


PROJECT = Path(r"D:\Codex\Skillformer")
HANDOFF = PROJECT / "aris-handoff"
TOOLS = HANDOFF / "tools"
REQUEST_ROOT = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
                "local_engineering_batch3" / "FIRST_D0_PREP_20261030" /
                "server_requests_20261030")
POLICY = HANDOFF / "config" / "execution_policy.json"
POLICY_ENTRY = "first_D0_readonly_acceptance_preparation_20261031"
EXTRACTION_ENTRY = "first_D0_extraction_v2_local_repair_20261031"
V3_RUNNER = TOOLS / "first_d0_server_request_runner_v3.py"
V3_RUNNER_SHA256 = "2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87"
V6_RUNNER = TOOLS / "first_d0_server_request_runner_v6.py"
V6_RUNNER_SHA256 = "51bc68c19b22000b0e44514814585f216a3e63cec9990ddc14ce2af5d82d76a8"
SCRIPT = REQUEST_ROOT / "first_d0_readonly_acceptance_v1.sh"
SCRIPT_SHA256 = "61b7b086ee8841df8e3b05007e6b6c31e85d8d015409abe7fb95e92348e6c1f8"
REQUEST_DOCUMENT = REQUEST_ROOT / "FIRST_D0_READONLY_ACCEPTANCE_REQUEST_V1.md"
EXTRACTION_STDOUT = REQUEST_ROOT / "FIRST_D0_EXTRACTION_V6_ATTEMPT1" / "001_first_d0_extract.stdout.bin"
EXTRACTION_STDOUT_SHA256 = "e544d6999f21252540469d169034c0adf24e30398fa0b9aa2eca54064da22875"
RECORD = REQUEST_ROOT / "FIRST_D0_READONLY_ACCEPTANCE_V1_ATTEMPT1"
RUN_ROOT = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/runs/first_d0_extract_v1_20261031_attempt1"
PARENT = "2021.05.14.00.01.18_veh-30"
MAGIC = b"SKILLFORMER_READONLY_BUNDLE_V1\n"
TOTAL_CAP = 32 * 1024 * 1024
HEADER_CAP = 1024 * 1024
SHA = re.compile(r"[0-9a-f]{64}")
SHA_LINE = re.compile(r"^([0-9a-f]{64})  (/.+)$")
PRESSURE_LINE = re.compile(
    r"^(PREFLIGHT|POSTFLIGHT) load1=([0-9]+(?:\.[0-9]+)?) "
    r"mem_available_kib=([0-9]+) io_some_avg60=([0-9]+(?:\.[0-9]+)?) "
    r"io_full_avg60=([0-9]+(?:\.[0-9]+)?)$")

WHITELIST = (
    ("supervisor_receipt.json", "supervisor_receipt.json", 2 * 1024 * 1024),
    ("stderr.bin", "stderr.bin", 4 * 1024 * 1024),
    ("stdout.bin", "stdout.bin", 4 * 1024 * 1024),
    ("gnu_time.txt", "gnu_time.txt", 64 * 1024),
    ("preflight.txt", "preflight.txt", 64 * 1024),
    ("postflight.txt", "postflight.txt", 64 * 1024),
    ("supervisor_exit_code.txt", "supervisor_exit_code.txt", 4 * 1024),
    ("hard_limits.txt", "hard_limits.txt", 64 * 1024),
    ("output_sha256.txt", "output_sha256.txt", 2 * 1024 * 1024),
    ("control_sha256.txt", "control_sha256.txt", 1024 * 1024),
    ("summary.json", "formal_output/D0/summary.json", 1024 * 1024),
    ("inputs_manifest.json", "formal_output/D0/inputs_manifest.json", 2 * 1024 * 1024),
    ("targets_manifest.json", "formal_output/D0/targets_manifest.json", 2 * 1024 * 1024),
    ("exclusions.json", "formal_output/D0/exclusions/" + PARENT + ".json", 4 * 1024 * 1024),
)
ENGINEERING_LABELS = tuple(row[0] for row in WHITELIST[:10])
MANDATORY_EXTRACTION_SHA_LABELS = (
    "supervisor_receipt.json", "stdout.bin", "stderr.bin", "gnu_time.txt",
    "output_sha256.txt", "control_sha256.txt",
)
OUTPUT_LABELS = ("summary.json", "inputs_manifest.json", "targets_manifest.json", "exclusions.json")
EXPECTED_CONTROL_SHA = {
    "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/requests/first_d0_extract_v1/request.json":
        "51a9eb19fca32dec6a3b79a1461e9a9e46e60540a08e460cf01a1a48b4f79e79",
    "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/requests/first_d0_extract_v1/policy.json":
        "f28110e5c29bffb055bcdba496df931324922188b2101c7e94dc97fc75ee3223",
    "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/code/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/roles/ROLE_FREEZE_RECORD_RUN03_20261028_224554.json":
        "e3450a0ca1ba49d74c8bd1ec5c4b30751d2807de89d38270d7e07cfee7944392",
    "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/code/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/roles/role_allocation_run03/parents.csv":
        "ff525b696b2e1cae5876a0576ba560f8c578712e47b5f44ac4bcf67b1424b4ca",
    "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/code/aris-handoff/idea-stage/docs/research_contract.md":
        "7889bf9af8e8760266f991658c8479226a122c2e30ef2feb7cc7ad66bf674354",
    "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/first_d0_gate_v1/proc_io_supervisor_v4.py":
        "cb9c70905eebe0176c966a24aa8082629b906b53b275eeac4029a45c32bc279f",
    "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/runs/first_d0_map_recheck_v2_20261031/report.json":
        "bf725af6b60fdee9d4264764fbffd140674ca357b9c6314b154b369e877656f2",
}
REMOTE_RUNNER = (
    "/usr/bin/nice -n 19 /usr/bin/timeout -k 5 300 /usr/bin/env -i "
    "PATH=/usr/bin:/bin HOME=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tmp/home "
    "LANG=C.UTF-8 LC_ALL=C.UTF-8 TMPDIR=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tmp/t "
    "/usr/bin/choom -n 1000 -- /bin/bash --noprofile --norc -s"
)


def require(condition, message):
    if not condition:
        raise Refused(message)


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha256_file(path):
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def read_json(path):
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def load_frozen_v3():
    require(V3_RUNNER.is_file() and not V3_RUNNER.is_symlink(), "frozen v3 runner is not plain")
    require(sha256_file(V3_RUNNER) == V3_RUNNER_SHA256, "frozen v3 runner SHA differs")
    spec = importlib.util.spec_from_file_location("skillformer_first_d0_runner_v3_for_readback_v1", V3_RUNNER)
    require(spec is not None and spec.loader is not None, "cannot load frozen v3 runner")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def sha_field(entry, name):
    value = entry.get(name)
    require(isinstance(value, str) and SHA.fullmatch(value), "missing or invalid policy SHA: " + name)
    return value


def require_policy():
    policy = read_json(POLICY)
    extraction = policy.get(EXTRACTION_ENTRY, {})
    entry = policy.get(POLICY_ENTRY, {})
    require(extraction.get("first_D0_extraction_status") ==
            "REMOTE_COMMAND_EXIT_ZERO_PENDING_SEPARATE_READONLY_ACCEPTANCE",
            "extraction is not awaiting separate read-only acceptance")
    require(extraction.get("action2_output_loader_authorized") is False,
            "loader must remain unauthorized")
    require(extraction.get("runner_action_execution_authorized") is False
            and extraction.get("first_D0_extraction_execution_authorized") is False
            and extraction.get("server_connection_authorized") is False
            and extraction.get("server_write_authorized") is False
            and extraction.get("real_data_read_authorized") is False
            and extraction.get("formal_extraction_authorized") is False,
            "extraction action must remain locked")
    require(entry.get("claude_review_status") == "PASS", "Claude read-only request review PASS is absent")
    require(entry.get("runner_action_execution_authorized") is True
            and entry.get("readonly_acceptance_execution_authorized") is True,
            "read-only runner action is not authorized")
    require(entry.get("server_connection_authorized") is True
            and entry.get("server_write_authorized") is False,
            "exact read-only server authorization is absent")
    require(entry.get("real_data_read_authorized") is False
            and entry.get("formal_extraction_authorized") is False
            and entry.get("loader_authorized") is False
            and entry.get("numeric_array_read_authorized") is False
            and entry.get("db_read_authorized") is False
            and entry.get("map_read_authorized") is False,
            "authorization permits forbidden data or loader access")
    for name in ("upload_authorized", "stat_execution_authorized", "map_execution_authorized",
                 "mini_read_authorized", "installation_authorized", "gpu_authorized",
                 "extraction_control_upload_authorized", "first_D0_extraction_execution_authorized"):
        require(entry.get(name) is False, "authorization is broader than read-only acceptance: " + name)
    require(entry.get("execution_forbidden") is False, "read-only action remains globally locked")
    require(sha_field(entry, "approved_runner_sha256") == sha256_file(Path(__file__)),
            "current runner differs from approved runner")
    require(sha_field(entry, "approved_script_sha256") == SCRIPT_SHA256 == sha256_file(SCRIPT),
            "read-only script differs from approved bytes")
    require(sha_field(entry, "approved_extraction_stdout_sha256") == EXTRACTION_STDOUT_SHA256,
            "extraction stdout binding differs")
    require(sha_field(entry, "approved_request_document_sha256") ==
            entry.get("reviewed_request_document_sha256") == sha256_file(REQUEST_DOCUMENT),
            "approved and reviewed request document differ")
    return entry


def extraction_stdout_expectations():
    require(sha256_file(EXTRACTION_STDOUT) == EXTRACTION_STDOUT_SHA256,
            "first-D0 extraction stdout SHA differs")
    text = EXTRACTION_STDOUT.read_bytes().decode("utf-8", errors="strict")
    hashes, actual_records = {}, None
    for line in text.splitlines():
        match = SHA_LINE.fullmatch(line)
        if match:
            require(match.group(2) not in hashes, "duplicate extraction SHA path")
            hashes[match.group(2)] = match.group(1)
        if line.startswith("ACTUAL_RECORDS="):
            require(actual_records is None, "duplicate ACTUAL_RECORDS")
            actual_records = int(line.split("=", 1)[1])
    require(actual_records is not None, "ACTUAL_RECORDS missing from extraction stdout")
    expected = {}
    for label, relative, _cap in WHITELIST[:10]:
        path = RUN_ROOT + "/" + relative
        require(path in hashes, "extraction stdout lacks SHA for " + relative)
        expected[label] = hashes[path]
    for label in MANDATORY_EXTRACTION_SHA_LABELS:
        require(label in expected, "mandatory extraction SHA missing: " + label)
    return expected, actual_records


def parse_sha_listing(data, name):
    result = {}
    text = data.decode("utf-8", errors="strict")
    require(text.endswith("\n"), name + " lacks final newline")
    for line in text.splitlines():
        match = SHA_LINE.fullmatch(line)
        require(match is not None, name + " contains malformed line")
        path = match.group(2)
        require(path not in result, name + " contains duplicate path")
        result[path] = match.group(1)
    require(result, name + " is empty")
    return result


def parse_pressure(data, expected_label):
    text = data.decode("utf-8", errors="strict").strip()
    match = PRESSURE_LINE.fullmatch(text)
    require(match is not None and match.group(1) == expected_label, expected_label + " pressure is malformed")
    return {"load1": float(match.group(2)), "mem_available_kib": int(match.group(3)),
            "io_some_avg60": float(match.group(4)), "io_full_avg60": float(match.group(5))}


def parse_key_values(data, name):
    values = {}
    for line in data.decode("utf-8", errors="strict").splitlines():
        require("=" in line, name + " contains malformed line")
        key, value = line.split("=", 1)
        require(key and key not in values, name + " contains duplicate/empty key")
        values[key] = value
    return values


def parse_gnu_elapsed(value):
    parts = value.strip().split(":")
    require(len(parts) in (2, 3), "GNU elapsed time has unknown format")
    numbers = [float(part) for part in parts]
    return numbers[0] * 60 + numbers[1] if len(numbers) == 2 else numbers[0] * 3600 + numbers[1] * 60 + numbers[2]


def parse_gnu_time(data):
    text = data.decode("utf-8", errors="strict")
    fields = {}
    elapsed_key = "Elapsed (wall clock) time (h:mm:ss or m:ss)"
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith(elapsed_key + ":"):
            key, value = elapsed_key, stripped[len(elapsed_key) + 1:].strip()
        elif ":" in stripped:
            key, value = stripped.split(":", 1)
        else:
            continue
        if key:
            fields[key] = value.strip()
    rss_key = "Maximum resident set size (kbytes)"
    require(rss_key in fields and elapsed_key in fields, "GNU time lacks RSS or elapsed time")
    return {"raw_text": text, "maximum_rss_kib": int(fields[rss_key]),
            "elapsed_text": fields[elapsed_key], "elapsed_seconds": parse_gnu_elapsed(fields[elapsed_key])}


def decode_bundle(path, expected_extraction_sha, actual_records_from_launch):
    size = path.stat().st_size
    require(size <= len(MAGIC) + 8 + HEADER_CAP + TOTAL_CAP, "bundle exceeds local hard cap")
    raw = path.read_bytes()
    require(raw.startswith(MAGIC) and len(raw) >= len(MAGIC) + 8, "bundle magic/header missing")
    offset = len(MAGIC)
    header_size = struct.unpack(">Q", raw[offset:offset + 8])[0]
    offset += 8
    require(0 < header_size <= HEADER_CAP and offset + header_size <= len(raw), "bundle header length invalid")
    header = json.loads(raw[offset:offset + header_size].decode("utf-8", errors="strict"))
    offset += header_size
    require(header.get("schema") == "skillformer_first_d0_readonly_bundle_v1", "bundle schema differs")
    require(header.get("run_root") == RUN_ROOT and header.get("parent_log") == PARENT,
            "bundle run or parent identity differs")
    expected_rows = [{"label": label, "relative_path": relative, "size_cap_bytes": cap}
                     for label, relative, cap in WHITELIST]
    rows = header.get("files")
    require(isinstance(rows, list) and len(rows) == len(expected_rows)
            and header.get("file_count") == len(expected_rows), "bundle file count differs")
    payloads, total = {}, 0
    for expected, row in zip(expected_rows, rows):
        for key, value in expected.items():
            require(row.get(key) == value, "bundle whitelist metadata differs: " + expected["label"])
        size_bytes = row.get("size_bytes")
        require(isinstance(size_bytes, int) and 0 <= size_bytes <= expected["size_cap_bytes"],
                "bundle file size invalid: " + expected["label"])
        end = offset + size_bytes
        require(end <= len(raw), "bundle file truncated: " + expected["label"])
        data = raw[offset:end]
        offset = end
        require(sha256_bytes(data) == row.get("sha256"), "bundle file SHA differs from header")
        payloads[expected["label"]] = data
        total += size_bytes
    require(offset == len(raw), "bundle contains unframed trailing bytes")
    require(total == header.get("content_bytes") and total <= TOTAL_CAP
            and header.get("total_cap_bytes") == TOTAL_CAP, "bundle total differs")
    require(header.get("server_write_performed") is False
            and header.get("directory_listing_performed") is False
            and header.get("numeric_array_read") is False
            and header.get("db_or_map_read") is False
            and header.get("loader_run") is False, "bundle declares forbidden remote action")
    pending = header.get("pending_paths_exist")
    require(isinstance(pending, dict) and len(pending) == 3 and not any(pending.values()),
            "pending output exists or pending evidence is incomplete")
    preflight = header.get("preflight")
    require(isinstance(preflight, dict)
            and preflight.get("load1", 1e9) <= 24.0
            and preflight.get("mem_available_kib", -1) >= 8388608
            and preflight.get("io_some_avg60", 1e9) <= 10.0
            and preflight.get("io_full_avg60", 1e9) <= 5.0,
            "bundle preflight gate failed")
    for label in ENGINEERING_LABELS:
        require(sha256_bytes(payloads[label]) == expected_extraction_sha[label],
                "readback SHA differs from extraction stdout: " + label)

    output_hashes = parse_sha_listing(payloads["output_sha256.txt"], "output_sha256.txt")
    for label, relative, _cap in WHITELIST[10:]:
        absolute = RUN_ROOT + "/" + relative
        require(output_hashes.get(absolute) == sha256_bytes(payloads[label]),
                "output SHA listing differs: " + label)
    control_hashes = parse_sha_listing(payloads["control_sha256.txt"], "control_sha256.txt")
    require(control_hashes == EXPECTED_CONTROL_SHA, "control SHA listing differs")

    receipt = json.loads(payloads["supervisor_receipt.json"].decode("utf-8", errors="strict"))
    summary = json.loads(payloads["summary.json"].decode("utf-8", errors="strict"))
    inputs_manifest = json.loads(payloads["inputs_manifest.json"].decode("utf-8", errors="strict"))
    targets_manifest = json.loads(payloads["targets_manifest.json"].decode("utf-8", errors="strict"))
    exclusions = json.loads(payloads["exclusions.json"].decode("utf-8", errors="strict"))

    require(receipt.get("schema") == "skillformer_proc_io_supervisor_receipt_v4"
            and receipt.get("status") == "completed" and receipt.get("leader_exit_code") == 0,
            "supervisor completion identity differs")
    require(receipt.get("shard_bytes") == 765145088 and receipt.get("map_bytes") == 523767808,
            "receipt S/M differs")
    limits = receipt.get("limits")
    require(limits == {"read_bytes": 3436396544, "rchar": 5692522496, "output_bytes": 67108864},
            "receipt limits differ")
    require(receipt.get("group_clear") is True
            and receipt.get("final_measurement_complete") is True
            and receipt.get("final_measurement_error") is False,
            "final measurement is incomplete")
    require(receipt.get("early_stop_trigger") is None
            and receipt.get("final_limit_trigger") is None
            and receipt.get("monitor_error") is None and receipt.get("errors") == [],
            "receipt records a trigger or error")
    require(receipt.get("partial_output_deleted") is False and receipt.get("retry_performed") is False,
            "receipt records deletion or retry")
    require(receipt.get("killpg_pid_reuse_risk_disclosed") is True and "pid_max" in receipt,
            "pid_max or PID-reuse disclosure missing")
    final_cumulative = receipt.get("final_cumulative")
    require(isinstance(final_cumulative, dict), "final cumulative counters missing")
    final_read = final_cumulative.get("read_bytes")
    final_rchar = final_cumulative.get("rchar")
    final_output = receipt.get("final_output_bytes")
    require(all(isinstance(value, int) and value >= 0 for value in (final_read, final_rchar, final_output)),
            "final counters are invalid")
    require(final_read <= limits["read_bytes"] and final_rchar <= limits["rchar"]
            and final_output <= limits["output_bytes"], "final counter exceeds limit")
    final_records = receipt.get("final_records")
    require(isinstance(final_records, list) and final_records, "per-process final records missing")
    for row in final_records:
        require(row.get("final_measurement") ==
                "waitid_WNOWAIT + preopened_/proc/PID/io + wait4_before_reap",
                "per-process final measurement method differs")
        require(isinstance(row.get("proc_io"), dict) and isinstance(row.get("wait4"), dict),
                "per-process counters missing")
        require(row.get("physical_io_crosscheck") in {"both_zero", "both_nonzero"},
                "per-process physical I/O crosscheck failed")

    require(summary.get("schema") == "skillformer_formal_extract_summary_v5"
            and summary.get("role") == "D0" and summary.get("parents") == 1
            and summary.get("records") == actual_records_from_launch,
            "summary identity/count differs")
    require(summary.get("A_future_read") is False and summary.get("B_access") is False
            and summary.get("sampling_rule") == "nearest_grid_v3", "summary boundary differs")
    for manifest, kind in ((inputs_manifest, "inputs"), (targets_manifest, "targets")):
        require(manifest.get("schema") == "skillformer_formal_manifest_v5"
                and manifest.get("kind") == kind and manifest.get("role") == "D0"
                and manifest.get("record_count") == actual_records_from_launch,
                kind + " manifest identity/count differs")
    exclusion_rows = exclusions.get("exclusions")
    require(exclusions.get("parent_log") == PARENT and isinstance(exclusion_rows, list),
            "exclusions identity/list differs")
    exact_exclusions = len(exclusion_rows)
    require(summary.get("exclusions") == exact_exclusions, "summary exclusion count differs")
    reasons = Counter()
    for row in exclusion_rows:
        require(isinstance(row, dict) and row.get("parent_log") == PARENT
                and isinstance(row.get("reason"), str), "exclusion row is malformed")
        reasons[row["reason"]] += 1

    exit_code_text = payloads["supervisor_exit_code.txt"].decode("ascii", errors="strict").strip()
    require(exit_code_text == "0", "supervisor exit code file differs")
    hard_limits = parse_key_values(payloads["hard_limits.txt"], "hard_limits.txt")
    require(hard_limits == {"S": "765145088", "M": "523767808",
                            "physical_read_limit": "3436396544",
                            "logical_rchar_limit": "5692522496"}, "hard limits file differs")
    preflight = parse_pressure(payloads["preflight.txt"], "PREFLIGHT")
    postflight = parse_pressure(payloads["postflight.txt"], "POSTFLIGHT")
    gnu_time = parse_gnu_time(payloads["gnu_time.txt"])
    stderr_text = payloads["stderr.bin"].decode("utf-8", errors="strict")
    stdout_text = payloads["stdout.bin"].decode("utf-8", errors="strict")
    max_wait4_rss = max(row["wait4"]["ru_maxrss_kib"] for row in final_records)
    checklist = {
        "supervisor_v4_sha_and_schema": True,
        "status_completed_and_leader_exit_zero": True,
        "group_clear_and_final_measurement_complete": True,
        "no_trigger_monitor_error_or_errors": True,
        "per_process_waitid_proc_io_wait4_complete": True,
        "physical_io_zero_nonzero_crosschecks_pass": True,
        "read_rchar_output_within_limits": True,
        "no_partial_delete_or_retry_and_pid_risk_disclosed": True,
        "gnu_stdout_stderr_summary_manifests_exclusions_and_sha_records_present": True,
        "preflight_and_postflight_present": True,
        "no_pending_outputs": True,
        "numeric_arrays_db_map_and_loader_not_read_or_run": True,
    }
    metrics = {
        "schema": "skillformer_first_d0_readonly_engineering_metrics_v1",
        "run_root": RUN_ROOT,
        "parent_log": PARENT,
        "records": summary["records"],
        "exclusions": exact_exclusions,
        "exclusion_reason_distribution": dict(sorted(reasons.items())),
        "requested_max_records": 248,
        "max_minus_records": 248 - summary["records"],
        "exclusions_equal_max_minus_records": exact_exclusions == 248 - summary["records"],
        "final_read_bytes": final_read,
        "final_rchar": final_rchar,
        "final_output_bytes": final_output,
        "limits": limits,
        "limit_ratios": {"read_bytes": final_read / limits["read_bytes"],
                         "rchar": final_rchar / limits["rchar"],
                         "output_bytes": final_output / limits["output_bytes"]},
        "per_process_final_records": final_records,
        "maximum_wait4_ru_maxrss_kib": max_wait4_rss,
        "gnu_time": gnu_time,
        "preflight": preflight,
        "postflight": postflight,
        "stderr_text_complete": stderr_text,
        "stderr_empty": stderr_text == "",
        "stderr_judgment": "REQUIRES_CONTEXTUAL_ENGINEERING_JUDGMENT_IN_FINAL_REPORT",
        "stdout_text_complete": stdout_text,
        "pid_max": receipt.get("pid_max"),
        "pid_max_read_error": receipt.get("pid_max_read_error"),
        "hard_limit_plan_v4_section7": checklist,
        "output_sha256_entries": output_hashes,
        "control_sha256_entries": control_hashes,
        "bundle_preflight": header["preflight"],
        "remote_flags": {key: header[key] for key in
                         ("server_write_performed", "directory_listing_performed", "numeric_array_read",
                          "db_or_map_read", "loader_run")},
    }
    return header, payloads, metrics


def write_bytes_new(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "xb") as handle:
        handle.write(data)


def execute(v3):
    require_policy()
    v3.validate_runtime()
    inputs = {
        "frozen_v3_runner": v3.validate_plain_file(V3_RUNNER, V3_RUNNER_SHA256),
        "preserved_v6_runner": v3.validate_plain_file(V6_RUNNER, V6_RUNNER_SHA256),
        "readonly_script": v3.validate_plain_file(SCRIPT, SCRIPT_SHA256, 256 * 1024),
        "request_document": v3.validate_plain_file(REQUEST_DOCUMENT, max_bytes=256 * 1024),
        "extraction_stdout": v3.validate_plain_file(EXTRACTION_STDOUT, EXTRACTION_STDOUT_SHA256, 256 * 1024),
    }
    expected_sha, actual_records = extraction_stdout_expectations()
    record = v3.make_record(RECORD)
    step = v3.run_step(record, "001_readonly_acceptance", v3.ssh_argv(REMOTE_RUNNER), 360,
                       SCRIPT, SCRIPT_SHA256)
    status = "REMOTE_READBACK_FAILED_NO_RETRY"
    validation_error = None
    header = metrics = None
    try:
        require(step["returncode"] == 0 and step["transport_error"] is None
                and step["stream_complete"] is True, "read-only transport did not complete")
        header, payloads, metrics = decode_bundle(record / "001_readonly_acceptance.stdout.bin",
                                                   expected_sha, actual_records)
        readback = record / "readback"
        require(not readback.exists(), "readback directory already exists")
        for label, _relative, _cap in WHITELIST:
            write_bytes_new(readback / label, payloads[label])
        v3.write_json_new(record / "ENGINEERING_METRICS.json", metrics)
        status = "READBACK_AND_DETERMINISTIC_GATES_PASS_PENDING_SECTION7_REPORT"
    except Exception as exc:
        validation_error = "%s: %s" % (type(exc).__name__, exc)
    finally:
        v3.write_json_new(record / "SUMMARY.json", {
            "schema": "skillformer_first_d0_readonly_acceptance_v1_summary",
            "status": status,
            "validation_error": validation_error,
            "runtime": {"executable": sys.executable, "implementation": platform.python_implementation(),
                        "version": platform.python_version()},
            "runner": v3.validate_plain_file(Path(__file__)),
            "inputs": inputs,
            "step": {key: step[key] for key in ("returncode", "transport_error", "stream_complete",
                                                  "streamed_bytes", "streamed_sha256")},
            "bundle_header": header,
            "metrics_path": str(record / "ENGINEERING_METRICS.json") if metrics is not None else None,
            "shell": False,
            "server_write_performed": False,
            "retry_performed": False,
            "automatic_cleanup_performed": False,
            "private_key_path_recorded": False,
            "scientific_analysis_performed": False,
            "loader_authorized_or_run": False,
            "recorded_at_utc": v3.utc_now(),
        })
    return 0 if status == "READBACK_AND_DETERMINISTIC_GATES_PASS_PENDING_SECTION7_REPORT" else 2


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    v3 = None
    try:
        require(argv == ["first-d0-readonly-acceptance"],
                "usage: first_d0_readonly_acceptance_runner_v1.py first-d0-readonly-acceptance")
        v3 = load_frozen_v3()
        return execute(v3)
    except Exception as exc:
        expected = isinstance(exc, (Refused, OSError, ValueError, KeyError, json.JSONDecodeError,
                                    UnicodeDecodeError, ImportError, AttributeError, struct.error))
        if v3 is not None:
            expected = expected or isinstance(exc, v3.Refused)
        if not expected:
            raise
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
