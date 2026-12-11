"""One-parent remote worker v5 for formal scale-out extraction.

The local driver starts this program through exactly one SSH process.  The
worker samples the server gates, runs the already SHA-pinned extraction argv,
accepts only the exact warning bytes observed in the first accepted D0 run,
creates the engineering decision and parent receipt, and returns one canonical
JSON envelope on stdout.  It never retries or deletes a failed attempt.

The request records the true deadlines and server clock offset; the worker computes
the same cutoff and clock binding as the driver and refuses any difference, before
it creates its remote attempt.  The cutoff is compared on the server clock without
applying the offset, so a server slow by up to the margin still stops before the
fixed 2,880-second rule would be violated.  The worker also checks its live clock
against the driver's launch time, sampled before any request or report is read, and
rechecks the cutoff after the disk gate and inside the runner, after the output
files are open and immediately before ``Popen``.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import importlib.util
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path


CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
SHA = re.compile(r"[0-9a-f]{64}")
PARENT = re.compile(r"\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+")
PIN_KEYS = frozenset({"path", "sha256"})
LIMIT_KEYS = frozenset({"max_records", "fsize_bytes", "output_cap_bytes",
                        "read_bytes_limit", "rchar_limit", "shard_bytes",
                        "map_bytes", "grid_points", "per_record_bytes"})
EVIDENCE_KEYS = frozenset({"supervisor_receipt", "stdout", "stderr", "gnu_time", "exit_code"})
REQUEST_KEYS = frozenset({
    "schema", "contract_id", "role", "parent_log", "attempt_id", "work_root",
    "attempt_root", "role_output_dir", "expected_limits", "extraction_argv",
    "evidence", "stat_report", "map_report", "control_sha256",
    "parent_receipt_tool", "supervisor_tool", "gates", "true_start_deadline_utc",
    "true_next_mainline_action_utc", "mainline_time_clock_basis",
    "server_clock_offset_seconds", "clock_safety_margin_seconds",
    "disk_reserve_bytes", "created_at_utc",
})
GATES = {
    "hard_load1_max": 24.0,
    "mem_available_kib_min": 8 * 1024 * 1024,
    "hard_io_some_avg60_max": 10.0,
    "hard_io_full_avg60_max": 5.0,
    "start_io_some_avg60_max": 2.0,
    "start_io_full_avg60_max": 1.0,
    "consecutive_start_samples": 2,
    "sample_interval_seconds": 30,
    "max_gate_wait_seconds": 1800,
    "parent_timeout_seconds": 1080,
    "stop_before_mainline_seconds": 2880,
}
WARNING_BLOCK = (
    b"/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/lib/python3.9/"
    b"site-packages/nuplan/common/maps/nuplan_map/utils.py:413: RuntimeWarning: invalid value encountered in cast\n"
    b"  return elements.iloc[np.where(elements[column_label].to_numpy().astype(int) == int(desired_value))]\n"
)
WARNING_BLOCK_SHA256 = hashlib.sha256(WARNING_BLOCK).hexdigest()
MAX_JSON = 16 << 20
MAX_STDERR = 8 << 20
ADDRESS_SPACE_LIMIT_BYTES = 8 * (1 << 30)
INNER_TIMEOUT_KILL_AFTER_SECONDS = 5
INNER_TIMEOUT_SECONDS = 900
FIXED_DISK_RESERVE_BYTES = 8 * (1 << 30)
CLOCK_SAFETY_MARGIN_SECONDS = 300
CLOCK_BASES = frozenset({"server", "local"})
MAX_FAST_CLOCK_OFFSET_SECONDS = 3600
MAX_SSH_START_LATENCY_SECONDS = 30
MAX_LIVE_OFFSET_DIFFERENCE_SECONDS = 60


class Refused(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise Refused(message)


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("utf-8")


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def sha256_file(path):
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def valid_sha(value):
    return isinstance(value, str) and SHA.fullmatch(value) is not None


def parse_time(value, what):
    require(isinstance(value, str) and value, what + " is missing")
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    require(parsed.tzinfo is not None, what + " must be timezone-aware")
    return parsed.astimezone(timezone.utc)


def validate_clock_fields(offset, margin, basis):
    require(type(offset) is int and offset >= -CLOCK_SAFETY_MARGIN_SECONDS,
            "server clock offset is missing, non-integer or slower than the margin")
    require(offset <= MAX_FAST_CLOCK_OFFSET_SECONDS, "server clock offset is implausibly fast")
    require(type(margin) is int and margin == CLOCK_SAFETY_MARGIN_SECONDS,
            "clock safety margin differs")
    require(basis in CLOCK_BASES, "mainline time clock basis differs")


def compute_start_cutoff(true_start_deadline, true_mainline, basis, offset):
    """Same formula as driver v6.  Offset is server minus local; inputs are aware UTC."""
    mainline_local = true_mainline
    if basis == "server":
        mainline_local = true_mainline - timedelta(seconds=offset)
    return (min(true_start_deadline,
                mainline_local - timedelta(seconds=GATES["stop_before_mainline_seconds"]))
            - timedelta(seconds=CLOCK_SAFETY_MARGIN_SECONDS))


def clock_binding_sha256(true_start_deadline, true_mainline, basis, offset, margin):
    """Same binding as driver v6."""
    return digest(canonical({"true_start_deadline_utc": true_start_deadline.isoformat(),
                             "true_next_mainline_action_utc": true_mainline.isoformat(),
                             "mainline_time_clock_basis": basis,
                             "server_clock_offset_seconds": offset,
                             "clock_safety_margin_seconds": margin}))


def check_live_clock(driver_now, server_now, recorded_offset):
    """Time from the driver's stamp to this sample makes the live offset read too fast."""
    live = (server_now - driver_now).total_seconds()
    require(live - MAX_SSH_START_LATENCY_SECONDS >= -CLOCK_SAFETY_MARGIN_SECONDS,
            "live server clock may be slower than the margin")
    require(abs(live - recorded_offset) <= MAX_LIVE_OFFSET_DIFFERENCE_SECONDS,
            "live server clock differs from the recorded offset")
    return live


def new_file(path, raw, what):
    path = Path(path)
    require(path.is_absolute() and path.parent.is_dir() and not os.path.lexists(path),
            what + " must be a new absolute file")
    with open(path, "xb") as handle:
        handle.write(raw)
    return {"path": str(path), "sha256": digest(raw)}


def pinned_json(path, expected_sha, what):
    path = Path(path)
    require(path.is_absolute() and path.is_file() and not path.is_symlink()
            and valid_sha(expected_sha), what + " path/SHA differs")
    raw = path.read_bytes()
    require(len(raw) <= MAX_JSON and digest(raw) == expected_sha,
            what + " SHA/size differs")
    value = json.loads(raw)
    require(canonical(value) == raw, what + " is not canonical JSON")
    return value, raw


def under(path, root, what, must_exist=False):
    path, root = Path(path), Path(root)
    require(path.is_absolute() and root.is_absolute()
            and os.path.commonpath((str(path), str(root))) == str(root),
            what + " escapes work root")
    if must_exist:
        require(path.exists() and not path.is_symlink(), what + " is missing or a symlink")
    return path


def option_value(argv, option):
    positions = [index for index, value in enumerate(argv) if value == option]
    require(len(positions) == 1 and positions[0] + 1 < len(argv), option + " occurs incorrectly")
    return argv[positions[0] + 1]


def validate_request(value, supplied, expected_cutoff, expected_stat_sha, expected_map_sha,
                     expected_clock_binding):
    require(isinstance(value, dict) and set(value) == REQUEST_KEYS
            and value["schema"] == "skillformer_scaleout_remote_worker_request_v4"
            and value["contract_id"] == CONTRACT and value["role"] in {"D0", "V0", "A"}
            and PARENT.fullmatch(value["parent_log"] or "")
            and isinstance(value["attempt_id"], str) and value["attempt_id"],
            "request schema/identity differs")
    limits = value["expected_limits"]
    require(isinstance(limits, dict) and set(limits) == LIMIT_KEYS
            and all(type(item) is int and item > 0 for item in limits.values()),
            "expected limits differ")
    require(limits == supplied, "driver-supplied limits differ from the pinned remote request")
    require(limits["read_bytes_limit"] == limits["shard_bytes"] + limits["map_bytes"] + (2 << 30)
            and limits["rchar_limit"] == 4 * (limits["shard_bytes"] + limits["map_bytes"]) + (512 << 20),
            "read limit formula differs")
    require(value["gates"] == GATES
            and value["disk_reserve_bytes"] == FIXED_DISK_RESERVE_BYTES,
            "gate or disk reserve differs")
    work = Path(value["work_root"])
    require(work.is_absolute() and work.is_dir() and not work.is_symlink(), "work root differs")
    attempt = under(value["attempt_root"], work, "attempt root")
    require(not os.path.lexists(attempt), "attempt root already exists")
    role_dir = under(value["role_output_dir"], attempt, "role output directory")
    require(role_dir.name == value["role"], "role output directory name differs")
    evidence = value["evidence"]
    require(isinstance(evidence, dict) and set(evidence) == EVIDENCE_KEYS,
            "evidence paths differ")
    for name, path in evidence.items():
        under(path, attempt, name + " evidence")
    require(all(isinstance(value[name], dict) and set(value[name]) == PIN_KEYS
                and valid_sha(value[name].get("sha256"))
                for name in ("stat_report", "map_report", "parent_receipt_tool", "supervisor_tool")),
            "pinned tool/report fields differ")
    require(value["stat_report"]["sha256"] == expected_stat_sha
            and value["map_report"]["sha256"] == expected_map_sha,
            "driver stat/map report SHA differs from the pinned remote request")
    for name in ("stat_report", "map_report"):
        report = under(value[name]["path"], work, name, must_exist=True)
        require(report.is_file() and sha256_file(report) == value[name]["sha256"],
                name + " server copy SHA differs")
    require(isinstance(value["control_sha256"], dict)
            and set(value["control_sha256"]) == {"policy", "freeze", "parents", "request", "contract"}
            and all(valid_sha(item) for item in value["control_sha256"].values()),
            "control SHA fields differ")
    argv = value["extraction_argv"]
    require(isinstance(argv, list) and argv and all(isinstance(item, str) and item
            and "\n" not in item and "\r" not in item for item in argv), "extraction argv differs")
    require(Path(argv[0]).is_absolute() and "-I" not in argv, "extraction argv executable/flags differ")
    supervisor_path = Path(value["supervisor_tool"]["path"])
    require(supervisor_path.is_absolute() and supervisor_path.is_file() and not supervisor_path.is_symlink()
            and sha256_file(supervisor_path) == value["supervisor_tool"]["sha256"]
            and str(supervisor_path) in argv, "supervisor tool binding differs")
    require(option_value(argv, "--record") == evidence["supervisor_receipt"]
            and int(option_value(argv, "--shard-bytes")) == limits["shard_bytes"]
            and int(option_value(argv, "--map-bytes")) == limits["map_bytes"]
            and int(option_value(argv, "--output-bytes-limit")) == limits["output_cap_bytes"],
            "supervisor argv limit/evidence binding differs")
    require("--fsize=%d" % limits["fsize_bytes"] in argv,
            "prlimit fsize does not match the derived parent limit")
    require(argv.count("--as=%d" % ADDRESS_SPACE_LIMIT_BYTES) == 1,
            "prlimit address-space limit differs")
    timeout_positions = [index for index, token in enumerate(argv)
                         if token == "/usr/bin/timeout"]
    require(len(timeout_positions) == 1
            and argv[timeout_positions[0] + 1:timeout_positions[0] + 4]
            == ["-k", str(INNER_TIMEOUT_KILL_AFTER_SECONDS),
                str(INNER_TIMEOUT_SECONDS)],
            "inner timeout values differ")
    for token in ("/usr/bin/nice", "/usr/bin/timeout", "/usr/bin/env", "/usr/bin/choom",
                  "/usr/bin/prlimit", "/usr/bin/time"):
        require(token in argv, "full wrapper token missing: " + token)
    tool = Path(value["parent_receipt_tool"]["path"])
    require(tool.is_absolute() and tool.is_file() and not tool.is_symlink()
            and sha256_file(tool) == value["parent_receipt_tool"]["sha256"],
            "parent receipt tool binding differs")
    validate_clock_fields(value["server_clock_offset_seconds"],
                          value["clock_safety_margin_seconds"],
                          value["mainline_time_clock_basis"])
    start_deadline = parse_time(value["true_start_deadline_utc"], "true start deadline")
    mainline = parse_time(value["true_next_mainline_action_utc"], "true next mainline action")
    cutoff = compute_start_cutoff(start_deadline, mainline, value["mainline_time_clock_basis"],
                                  value["server_clock_offset_seconds"])
    require(cutoff == parse_time(expected_cutoff, "driver start cutoff"),
            "driver start cutoff differs from the pinned remote request")
    require(expected_clock_binding == clock_binding_sha256(
                start_deadline, mainline, value["mainline_time_clock_basis"],
                value["server_clock_offset_seconds"], value["clock_safety_margin_seconds"]),
            "driver clock binding differs from the pinned remote request")
    require(isinstance(value["created_at_utc"], str) and value["created_at_utc"],
            "created time is missing")
    return work, attempt, role_dir, cutoff


def read_pressure():
    load1 = float(Path("/proc/loadavg").read_text(encoding="ascii").split()[0])
    fields = {}
    for line in Path("/proc/meminfo").read_text(encoding="ascii").splitlines():
        if line.startswith("MemAvailable:"):
            fields["mem_available_kib"] = int(line.split()[1])
    for line in Path("/proc/pressure/io").read_text(encoding="ascii").splitlines():
        parts = line.split()
        if parts and parts[0] in {"some", "full"}:
            for item in parts[1:]:
                if item.startswith("avg60="):
                    fields["io_" + parts[0] + "_avg60"] = float(item.split("=", 1)[1])
    require(set(fields) == {"mem_available_kib", "io_some_avg60", "io_full_avg60"},
            "server pressure files are incomplete")
    return {"load1": load1, **fields}


def gate_flags(sample):
    required = {"load1", "mem_available_kib", "io_some_avg60", "io_full_avg60"}
    require(isinstance(sample, dict) and set(sample) == required, "pressure sample fields differ")
    hard = (sample["load1"] <= GATES["hard_load1_max"]
            and sample["mem_available_kib"] >= GATES["mem_available_kib_min"]
            and sample["io_some_avg60"] <= GATES["hard_io_some_avg60_max"]
            and sample["io_full_avg60"] <= GATES["hard_io_full_avg60_max"])
    conservative = (sample["io_some_avg60"] <= GATES["start_io_some_avg60_max"]
                    and sample["io_full_avg60"] <= GATES["start_io_full_avg60_max"])
    return hard, conservative


def wait_for_gate(cutoff, now_fn, sleep_fn, pressure_fn):
    begun, consecutive, samples = now_fn(), 0, []
    while True:
        now = now_fn()
        require(now < cutoff, "server start cutoff reached before gate passed")
        sample = pressure_fn()
        sample_time = now_fn()
        hard, conservative = gate_flags(sample)
        samples.append({"at_utc": sample_time.isoformat(), **sample,
                        "hard_pass": hard, "conservative_pass": conservative})
        require(hard, "server hard resource gate failed")
        consecutive = consecutive + 1 if conservative else 0
        if consecutive >= GATES["consecutive_start_samples"]:
            return samples
        require((sample_time - begun).total_seconds() < GATES["max_gate_wait_seconds"],
                "server conservative gate wait limit reached")
        sleep_fn(min(GATES["sample_interval_seconds"],
                     max(0.0, (cutoff - sample_time).total_seconds())))


def bounded_process(argv, stdout_path, stderr_path, timeout_seconds, before_start=None):
    process = None
    with open(stdout_path, "xb") as stdout, open(stderr_path, "xb") as stderr:
        if before_start is not None:
            before_start()
        try:
            process = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=stdout, stderr=stderr,
                                       shell=False, start_new_session=True)
            try:
                return process.wait(timeout=timeout_seconds), False, None
            except subprocess.TimeoutExpired:
                errors = []
                for sig, wait_seconds in ((signal.SIGTERM, 5.0), (signal.SIGKILL, 5.0)):
                    try:
                        os.killpg(process.pid, sig)
                    except OSError as exc:
                        errors.append("%s failed: %s: %s" % (signal.Signals(sig).name,
                                                              type(exc).__name__, exc))
                    try:
                        process.wait(timeout=wait_seconds)
                        break
                    except subprocess.TimeoutExpired:
                        errors.append("%s bounded wait expired" % signal.Signals(sig).name)
                return process.returncode, True, "; ".join(errors) or None
        except OSError:
            if process is not None and process.poll() is None:
                try:
                    os.killpg(process.pid, signal.SIGKILL)
                except OSError:
                    pass
                try:
                    process.wait(timeout=5.0)
                except subprocess.TimeoutExpired:
                    pass
            raise


def validate_stderr(raw):
    require(len(raw) <= MAX_STDERR, "stderr exceeds its fixed size limit")
    if not raw:
        return {"disposition": "EMPTY", "warning_repetitions": 0,
                "whitelist_sha256": WARNING_BLOCK_SHA256}
    count, remainder = divmod(len(raw), len(WARNING_BLOCK))
    require(remainder == 0 and count > 0 and raw == WARNING_BLOCK * count,
            "stderr contains bytes outside the exact first-D0 warning whitelist")
    return {"disposition": "REVIEWED_NONFATAL", "warning_repetitions": count,
            "whitelist_sha256": WARNING_BLOCK_SHA256}


def load_receipt_module(pin):
    path = Path(pin["path"])
    spec = importlib.util.spec_from_file_location("formal_parent_receipt_pinned", path)
    require(spec is not None and spec.loader is not None, "receipt tool import spec failed")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run(request_path, request_sha, supplied_limits, *, expected_start_cutoff,
        expected_stat_sha, expected_map_sha, expected_clock_binding, driver_now,
        expected_parent=None,
        expected_attempt=None, now_fn=None, sleep_fn=None,
        pressure_fn=None, disk_free_fn=None, process_fn=None):
    now_fn = now_fn or (lambda: datetime.now(timezone.utc))
    sleep_fn = sleep_fn or time.sleep
    pressure_fn = pressure_fn or read_pressure
    disk_free_fn = disk_free_fn or (lambda path: shutil.disk_usage(path).free)
    process_fn = process_fn or bounded_process
    # Sampled first, so reading the request and reports does not widen the live check.
    server_started = now_fn()
    request, request_raw = pinned_json(request_path, request_sha, "remote worker request")
    if expected_parent is not None:
        require(request.get("parent_log") == expected_parent,
                "driver parent differs from the pinned remote request")
    if expected_attempt is not None:
        require(request.get("attempt_id") == expected_attempt,
                "driver attempt differs from the pinned remote request")
    work, attempt, role_dir, cutoff = validate_request(
        request, supplied_limits, expected_start_cutoff, expected_stat_sha, expected_map_sha,
        expected_clock_binding)
    check_live_clock(parse_time(driver_now, "driver launch time"), server_started,
                     request["server_clock_offset_seconds"])
    gate_samples = wait_for_gate(cutoff, now_fn, sleep_fn, pressure_fn)
    require(now_fn() < cutoff, "server start cutoff reached after gate sampling")
    require(disk_free_fn(work) >= supplied_limits["output_cap_bytes"] + FIXED_DISK_RESERVE_BYTES,
            "server free space is below one parent cap plus reserve")
    require(now_fn() < cutoff, "server start cutoff reached after the disk gate")
    attempt.mkdir(mode=0o700)
    request_copy = new_file(attempt / "remote_worker_request.json", request_raw,
                            "remote worker request copy")
    evidence = request["evidence"]
    require(now_fn() < cutoff, "server start cutoff reached before the extraction started")
    def final_cutoff_check():
        require(now_fn() < cutoff, "server start cutoff reached inside the runner")
    exit_code, timed_out, cleanup_error = process_fn(
        request["extraction_argv"], evidence["stdout"], evidence["stderr"],
        GATES["parent_timeout_seconds"], final_cutoff_check)
    new_file(evidence["exit_code"], (str(exit_code) + "\n").encode("ascii"), "exit code")
    require(not timed_out, "extraction wrapper timed out")
    require(cleanup_error is None, "extraction wrapper cleanup failed: " + str(cleanup_error))
    require(exit_code == 0, "extraction wrapper exit code differs: %s" % exit_code)
    stderr_raw = Path(evidence["stderr"]).read_bytes()
    stderr_validation = validate_stderr(stderr_raw)
    decision = {
        "schema": "skillformer_parent_engineering_acceptance_decision_v1",
        "contract_id": CONTRACT, "role": request["role"],
        "parent_log": request["parent_log"], "attempt_id": request["attempt_id"],
        "decision": "PASS", "stderr_disposition": stderr_validation["disposition"],
        "arrays_checked": False,
        "review_reference": "automatic exact-byte first-D0 warning whitelist; no scientific review",
    }
    decision_pin = new_file(attempt / "acceptance_decision.json", canonical(decision),
                            "acceptance decision")
    evidence_pins = {}
    for name, path in evidence.items():
        raw = Path(path).read_bytes()
        evidence_pins[name] = {"path": path, "sha256": digest(raw)}
    receipt_spec = {
        "schema": "skillformer_parent_receipt_spec_v3", "contract_id": CONTRACT,
        "role": request["role"], "parent_log": request["parent_log"],
        "attempt_id": request["attempt_id"], "role_output_dir": str(role_dir),
        "evidence": evidence_pins,
        "expected_limits": {
            "shard_bytes": supplied_limits["shard_bytes"],
            "map_bytes": supplied_limits["map_bytes"],
            "read_bytes": supplied_limits["read_bytes_limit"],
            "rchar": supplied_limits["rchar_limit"],
            "output_bytes": supplied_limits["output_cap_bytes"],
        },
        "stat_report": request["stat_report"], "map_report": request["map_report"],
        "control_sha256": request["control_sha256"],
        "acceptance_decision": decision_pin,
    }
    receipt_spec_pin = new_file(attempt / "parent_receipt_spec.json", canonical(receipt_spec),
                                "parent receipt spec")
    receipt_path = attempt / "parent_receipt.json"
    receipt_tool = load_receipt_module(request["parent_receipt_tool"])
    receipt_tool.run(receipt_spec_pin["path"], receipt_spec_pin["sha256"], str(receipt_path))
    receipt_raw = receipt_path.read_bytes()
    envelope = {
        "schema": "skillformer_scaleout_worker_result_v3", "contract_id": CONTRACT,
        "role": request["role"], "parent_log": request["parent_log"],
        "attempt_id": request["attempt_id"], "status": "ENGINEERING_ACCEPTED",
        "receipt_b64": base64.b64encode(receipt_raw).decode("ascii"),
        "receipt_sha256": digest(receipt_raw), "server_gate_samples": gate_samples,
        "stderr_validation": stderr_validation, "ssh_connections": 1,
        "retry_performed": False, "cleanup_performed": False,
    }
    # The copy pin is deliberately checked after all work, so a request-copy
    # failure or mutation cannot be hidden by a successful extraction.
    require(request_copy["sha256"] == request_sha, "request copy SHA differs")
    return envelope


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("request")
    parser.add_argument("request_sha256")
    parser.add_argument("--parent-log", required=True)
    parser.add_argument("--attempt-id", required=True)
    parser.add_argument("--start-cutoff-utc", required=True)
    parser.add_argument("--stat-report-sha256", required=True)
    parser.add_argument("--map-report-sha256", required=True)
    parser.add_argument("--clock-binding-sha256", required=True)
    parser.add_argument("--driver-now-utc", required=True)
    for name in ("max_records", "fsize_bytes", "output_cap_bytes", "read_bytes_limit",
                 "rchar_limit", "shard_bytes", "map_bytes", "grid_points", "per_record_bytes"):
        parser.add_argument("--" + name.replace("_", "-"), type=int, required=True)
    args = parser.parse_args(argv)
    supplied = {name: getattr(args, name) for name in LIMIT_KEYS}
    try:
        envelope = run(args.request, args.request_sha256, supplied,
                       expected_start_cutoff=args.start_cutoff_utc,
                       expected_stat_sha=args.stat_report_sha256,
                       expected_map_sha=args.map_report_sha256,
                       expected_clock_binding=args.clock_binding_sha256,
                       driver_now=args.driver_now_utc,
                       expected_parent=args.parent_log, expected_attempt=args.attempt_id)
    except (Refused, OSError, ValueError, KeyError, TypeError, UnicodeError,
            json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(canonical(envelope))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

