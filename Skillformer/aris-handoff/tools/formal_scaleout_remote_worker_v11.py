"""One-parent remote worker v11 for formal scale-out extraction.

The local driver starts this program through exactly one SSH process.  The
worker samples the server gates, runs the already SHA-pinned extraction argv,
accepts only the exact warning bytes observed in the first accepted D0 run,
creates the engineering decision and parent receipt, and returns one canonical
JSON envelope on stdout.  It never retries or deletes a failed attempt.

The request records the true deadlines and server clock offset; the worker computes
the same cutoff and clock binding as the driver and refuses any difference, before
it creates its remote attempt.  The start is authorized by a handshake: with its
output files open and ``Popen`` next, the worker prints a READY line and waits a fixed
few seconds for GO, which the driver sends only while its own clock is before the
cutoff.  So neither the server clock nor SSH start time can extend the start window.
The server's wall-clock cutoff stays as a second stop.  The extraction argv must equal
the one fixed command built from the request, and the pinned extraction request must
name the same role, parent, limits, DB files and map as the accepted reports.  The
work root is this deployment's fixed root, never a value the request can choose.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import importlib.util
import json
import os
import re
import select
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
    "parent_receipt_tool", "supervisor_tool", "extraction_tool", "extraction_controls", "gates", "true_start_deadline_utc",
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
WORK_ROOT = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1"
CONTROL_NAMES = ("policy", "freeze", "parents", "request", "contract")
EXTRACTION_TOOL_NAME = "formal_data_extract_v5.py"
INTERNAL_ATTEMPT_FILES = frozenset({"remote_worker_request.json", "gate_samples.json",
                                    "acceptance_decision.json", "parent_receipt_spec.json",
                                    "parent_receipt.json"})
CLOCK_SAFETY_MARGIN_SECONDS = 300
CLOCK_BASES = frozenset({"server", "local"})
MAX_FAST_CLOCK_OFFSET_SECONDS = 3600
READY_PREFIX = b"SKILLFORMER_READY "
GO_LINE = b"SKILLFORMER_GO\n"
HANDSHAKE_WAIT_SECONDS = 10.0
# Long enough for the supervisor's own bounded TERM, residual and KILL path.
SUPERVISOR_STOP_WAIT_SECONDS = 30.0
SUPERVISOR_KILL_WAIT_SECONDS = 5.0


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
    """Same formula as driver v11.  Offset is server minus local; inputs are aware UTC."""
    mainline_local = true_mainline
    if basis == "server":
        mainline_local = true_mainline - timedelta(seconds=offset)
    return (min(true_start_deadline,
                mainline_local - timedelta(seconds=GATES["stop_before_mainline_seconds"]))
            - timedelta(seconds=CLOCK_SAFETY_MARGIN_SECONDS))


def clock_binding_sha256(true_start_deadline, true_mainline, basis, offset, margin):
    """Same binding as driver v11."""
    return digest(canonical({"true_start_deadline_utc": true_start_deadline.isoformat(),
                             "true_next_mainline_action_utc": true_mainline.isoformat(),
                             "mainline_time_clock_basis": basis,
                             "server_clock_offset_seconds": offset,
                             "clock_safety_margin_seconds": margin}))


def stdio_handshake(worker_sha):
    """Announce readiness on stdout, then accept GO on stdin only within a fixed time."""
    deadline = time.monotonic() + HANDSHAKE_WAIT_SECONDS
    sys.stdout.buffer.write(READY_PREFIX + worker_sha.encode("ascii") + b"\n")
    sys.stdout.buffer.flush()
    received = b""
    while len(received) < len(GO_LINE):
        remaining = deadline - time.monotonic()
        require(remaining > 0, "driver GO did not arrive within the handshake wait")
        ready, _, _ = select.select([0], [], [], remaining)
        if not ready:
            continue
        chunk = os.read(0, len(GO_LINE) - len(received))
        require(chunk, "driver closed the handshake without GO")
        received += chunk
    require(received == GO_LINE, "driver refused the start")
    # A pause after select returned must not turn an expired GO into a start.
    require(time.monotonic() < deadline, "driver GO did not arrive within the handshake wait")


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
    raw, root = str(path), str(root)
    require(os.path.isabs(raw) and os.path.isabs(root) and os.path.normpath(raw) == raw,
            what + " must be absolute and normalized")
    require(os.path.commonpath((raw, root)) == root, what + " escapes work root")
    real_root = os.path.realpath(root)
    require(os.path.commonpath((os.path.realpath(raw), real_root)) == real_root,
            what + " resolves outside work root")
    path = Path(raw)
    if must_exist:
        require(path.exists() and not path.is_symlink(), what + " is missing or a symlink")
    return path


def expected_extraction_argv(value, limits, work, attempt, role_dir, evidence):
    """The one fixed command, in the order of the accepted first D0 run."""
    python = str(work / "env" / "sf_server_cu128" / "bin" / "python")
    controls = []
    for name in CONTROL_NAMES:
        pin = value["extraction_controls"][name]
        controls += ["--" + name, pin["path"], "--" + name + "-sha256", pin["sha256"]]
    return [
        "/usr/bin/nice", "-n", "19", python, "-E", "-s", "-B", value["supervisor_tool"]["path"],
        "--record", evidence["supervisor_receipt"], "--output-root", str(role_dir.parent),
        "--work-root", str(attempt), "--shard-bytes", str(limits["shard_bytes"]),
        "--map-bytes", str(limits["map_bytes"]),
        "--output-bytes-limit", str(limits["output_cap_bytes"]),
        "--poll-seconds", "0.1", "--term-grace-seconds", "5",
        "--residual-grace-seconds", "2", "--kill-grace-seconds", "2", "--",
        "/usr/bin/nice", "-n", "19",
        "/usr/bin/timeout", "-k", str(INNER_TIMEOUT_KILL_AFTER_SECONDS), str(INNER_TIMEOUT_SECONDS),
        "/usr/bin/env", "-i", "PATH=%s/env/sf_server_cu128/bin:/usr/bin:/bin" % work,
        "LANG=C.UTF-8", "LC_ALL=C.UTF-8", "HOME=%s/tmp/home" % work, "TMPDIR=%s/tmp/t" % work,
        "CUDA_VISIBLE_DEVICES=", "OMP_NUM_THREADS=1", "MKL_NUM_THREADS=1", "OPENBLAS_NUM_THREADS=1",
        "/usr/bin/choom", "-n", "1000", "--",
        "/usr/bin/prlimit", "--as=%d" % ADDRESS_SPACE_LIMIT_BYTES,
        "--fsize=%d" % limits["fsize_bytes"], "--",
        "/usr/bin/time", "-v", "-o", evidence["gnu_time"],
        python, "-E", "-s", "-B", value["extraction_tool"]["path"],
    ] + controls + ["--output", str(role_dir.parent)]


def validate_scope_against_reports(scope, stat, map_report, role, parent, limits):
    """The extractor opens exactly what this request lists, so compare it item by item."""
    require(isinstance(scope, dict) and scope.get("role") == role
            and scope.get("parent_logs") == [parent]
            and scope.get("max_records") == limits["max_records"]
            and scope.get("all_registered_shards_included") is True,
            "extraction request role/parent/record limit differs from the worker request")
    rows = [row for row in stat.get("parents", []) if row.get("parent_log") == parent]
    require(len(rows) == 1 and rows[0].get("role") == role
            and rows[0].get("archive") == scope.get("archive"),
            "extraction request parent differs from the stat report")
    requested = sorted((row["path"], row["size_bytes"], row["mtime_ns"], row["parent_log"])
                       for row in scope["db_files"])
    accepted = sorted((row["path"], row["size_bytes"], row["mtime_ns"], parent)
                      for row in rows[0]["db_files"])
    require(requested == accepted, "extraction request DB files differ from the stat report")
    require(sum(row[1] for row in requested) == limits["shard_bytes"],
            "extraction request DB bytes differ from the derived limits")
    map_row = map_report.get("map", {})
    location = map_row.get("location")
    requested_map = scope.get("map_files")
    require(isinstance(requested_map, dict) and set(requested_map) == {location}
            and all(row.get("map_name") == location for row in scope["db_files"]),
            "extraction request map location differs from the map report")
    item = requested_map[location]
    identity = ("path", "size_bytes", "mtime_ns", "version")
    require(all(item.get(key) == map_row.get(key) for key in identity),
            "extraction request map differs from the map report")
    stat_maps = [row for row in stat.get("map_files", [])
                 if row.get("location") == location and row.get("version") == item.get("version")]
    require(len(stat_maps) == 1 and all(stat_maps[0].get(key) == item.get(key) for key in identity),
            "extraction request map differs from the stat report")
    require(item["size_bytes"] == limits["map_bytes"],
            "extraction request map bytes differ from the derived limits")


def validate_extraction_scope(value, limits, work):
    """The pinned control files and tool, then the request they carry."""
    controls = value["extraction_controls"]
    require(isinstance(controls, dict) and set(controls) == set(CONTROL_NAMES),
            "extraction controls differ")
    for name in CONTROL_NAMES:
        pin = controls[name]
        require(isinstance(pin, dict) and set(pin) == PIN_KEYS and valid_sha(pin.get("sha256"))
                and pin["sha256"] == value["control_sha256"][name],
                "extraction control SHA differs: " + name)
        path = under(pin["path"], work, "extraction control " + name, must_exist=True)
        require(path.is_file() and sha256_file(path) == pin["sha256"],
                "extraction control file SHA differs: " + name)
    tool = under(value["extraction_tool"]["path"], work, "extraction tool", must_exist=True)
    require(tool.name == EXTRACTION_TOOL_NAME and tool.is_file()
            and sha256_file(tool) == value["extraction_tool"]["sha256"],
            "extraction tool binding differs")
    validate_scope_against_reports(
        json.loads(Path(controls["request"]["path"]).read_bytes()),
        json.loads(Path(value["stat_report"]["path"]).read_bytes()),
        json.loads(Path(value["map_report"]["path"]).read_bytes()),
        value["role"], value["parent_log"], limits)


def option_value(argv, option):
    positions = [index for index, value in enumerate(argv) if value == option]
    require(len(positions) == 1 and positions[0] + 1 < len(argv), option + " occurs incorrectly")
    return argv[positions[0] + 1]


def validate_request(value, supplied, expected_cutoff, expected_stat_sha, expected_map_sha,
                     expected_clock_binding):
    require(isinstance(value, dict) and set(value) == REQUEST_KEYS
            and value["schema"] == "skillformer_scaleout_remote_worker_request_v6"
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
    require(value["work_root"] == WORK_ROOT, "work root differs from this deployment's fixed root")
    work = Path(WORK_ROOT)
    require(work.is_dir() and not work.is_symlink(), "work root differs")
    attempt = under(value["attempt_root"], work, "attempt root")
    require(not os.path.lexists(attempt), "attempt root already exists")
    role_dir = under(value["role_output_dir"], attempt, "role output directory")
    require(role_dir.name == value["role"] and role_dir.parent.parent == attempt,
            "role output directory layout differs")
    evidence = value["evidence"]
    require(isinstance(evidence, dict) and set(evidence) == EVIDENCE_KEYS,
            "evidence paths differ")
    for name, path in evidence.items():
        under(path, attempt, name + " evidence")
        require(Path(path).name not in INTERNAL_ATTEMPT_FILES,
                name + " evidence path collides with a worker file")
    require(len({str(path) for path in evidence.values()}) == len(evidence),
            "evidence paths are duplicated")
    require(all(isinstance(value[name], dict) and set(value[name]) == PIN_KEYS
                and valid_sha(value[name].get("sha256"))
                for name in ("stat_report", "map_report", "parent_receipt_tool", "supervisor_tool",
                             "extraction_tool")),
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
    require(isinstance(argv, list) and all(isinstance(item, str) for item in argv),
            "extraction argv differs")
    supervisor_path = under(value["supervisor_tool"]["path"], work, "supervisor tool", must_exist=True)
    require(supervisor_path.is_file()
            and sha256_file(supervisor_path) == value["supervisor_tool"]["sha256"],
            "supervisor tool binding differs")
    validate_extraction_scope(value, limits, work)
    require(argv == expected_extraction_argv(value, limits, work, attempt, role_dir, evidence),
            "extraction argv differs from the one fixed command")
    tool = under(value["parent_receipt_tool"]["path"], work, "parent receipt tool", must_exist=True)
    require(tool.is_file() and sha256_file(tool) == value["parent_receipt_tool"]["sha256"],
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


def wait_for_gate(check_start, cutoff, now_fn, mono_fn, sleep_fn, pressure_fn, samples=None):
    """``samples`` lets the caller keep what was read when this refuses."""
    samples = [] if samples is None else samples
    begun, consecutive = mono_fn(), 0
    gate_deadline = begun + GATES["max_gate_wait_seconds"]
    while True:
        check_start("before gate passed")
        require(mono_fn() < gate_deadline, "server conservative gate wait limit reached")
        sample = pressure_fn()
        sample_time = now_fn()
        hard, conservative = gate_flags(sample)
        samples.append({"at_utc": sample_time.isoformat(), **sample,
                        "hard_pass": hard, "conservative_pass": conservative})
        require(hard, "server hard resource gate failed")
        # Checked before a pass is accepted, so the limit also binds the success path.
        now_mono = mono_fn()
        require(now_mono < gate_deadline, "server conservative gate wait limit reached")
        consecutive = consecutive + 1 if conservative else 0
        if consecutive >= GATES["consecutive_start_samples"]:
            return samples
        sleep_fn(min(GATES["sample_interval_seconds"], gate_deadline - now_mono,
                     max(0.0, (cutoff - sample_time).total_seconds())))


def signal_supervisor(pid, sig, errors):
    """Only called while the supervisor is unreaped, so its group number is still its own."""
    try:
        os.killpg(pid, sig)
    except OSError as exc:
        errors.append("%s failed: %s: %s" % (signal.Signals(sig).name, type(exc).__name__, exc))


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
                # SIGTERM makes the supervisor stop the extraction's own process group.  This
                # group holds only the supervisor, so once it has been reaped nothing here
                # needs a signal, and its old group number could already belong to another task.
                signal_supervisor(process.pid, signal.SIGTERM, errors)
                try:
                    process.wait(timeout=SUPERVISOR_STOP_WAIT_SECONDS)
                except subprocess.TimeoutExpired:
                    errors.append("SIGTERM bounded wait expired")
                    signal_supervisor(process.pid, signal.SIGKILL, errors)
                    try:
                        process.wait(timeout=SUPERVISOR_KILL_WAIT_SECONDS)
                    except subprocess.TimeoutExpired:
                        errors.append("SIGKILL bounded wait expired")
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
        expected_stat_sha, expected_map_sha, expected_clock_binding, expected_parent=None,
        expected_attempt=None, now_fn=None, sleep_fn=None,
        pressure_fn=None, disk_free_fn=None, process_fn=None, mono_fn=None, handshake_fn=None):
    now_fn = now_fn or (lambda: datetime.now(timezone.utc))
    sleep_fn = sleep_fn or time.sleep
    pressure_fn = pressure_fn or read_pressure
    disk_free_fn = disk_free_fn or (lambda path: shutil.disk_usage(path).free)
    process_fn = process_fn or bounded_process
    mono_fn = mono_fn or time.monotonic
    worker_sha = sha256_file(__file__)
    handshake_fn = handshake_fn or (lambda: stdio_handshake(worker_sha))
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

    def check_start(stage):
        require(now_fn() < cutoff, "server start cutoff reached " + stage)

    gate_samples = []
    try:
        wait_for_gate(check_start, cutoff, now_fn, mono_fn, sleep_fn, pressure_fn, gate_samples)
    except (Refused, OSError, ValueError, KeyError, TypeError) as exc:
        # No attempt exists yet, so the failure output is where these samples survive.
        raise Refused("%s; gate samples: %s" % (exc, json.dumps(gate_samples, sort_keys=True))) from exc
    check_start("after gate sampling")
    require(disk_free_fn(work) >= supplied_limits["output_cap_bytes"] + FIXED_DISK_RESERVE_BYTES,
            "server free space is below one parent cap plus reserve")
    check_start("after the disk gate")
    batch_dir = attempt.parent
    if not os.path.lexists(batch_dir):
        # The first parent of a new batch; the pinned path is already proved under the work root.
        batch_dir.mkdir(mode=0o700)
    require(batch_dir.is_dir() and not batch_dir.is_symlink(), "attempt parent is not a plain directory")
    attempt.mkdir(mode=0o700)
    request_copy = new_file(attempt / "remote_worker_request.json", request_raw,
                            "remote worker request copy")
    new_file(attempt / "gate_samples.json", canonical(gate_samples), "gate samples")
    evidence = request["evidence"]
    check_start("before the extraction started")
    def final_cutoff_check():
        check_start("inside the runner")
        handshake_fn()
        check_start("after the handshake")
    exit_code, timed_out, cleanup_error = process_fn(
        request["extraction_argv"], evidence["stdout"], evidence["stderr"],
        GATES["parent_timeout_seconds"], final_cutoff_check)
    new_file(evidence["exit_code"], (str(exit_code) + "\n").encode("ascii"), "exit code")
    require(not timed_out, "extraction wrapper timed out"
            + ("; stop failure: " + cleanup_error if cleanup_error else ""))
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
        "worker_sha256": worker_sha,
        "stderr_validation": stderr_validation, "ssh_connections": 1,
        "retry_performed": False, "cleanup_performed": False,
    }
    # The copy is read back after all work, so a request-copy failure or mutation
    # cannot be hidden by a successful extraction.
    require(Path(request_copy["path"]).read_bytes() == request_raw,
            "request copy bytes differ")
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
    for name in ("max_records", "fsize_bytes", "output_cap_bytes", "read_bytes_limit",
                 "rchar_limit", "shard_bytes", "map_bytes", "grid_points", "per_record_bytes"):
        parser.add_argument("--" + name.replace("_", "-"), type=int, required=True)
    args = parser.parse_args(argv)
    supplied = {name: getattr(args, name) for name in LIMIT_KEYS}
    try:
        # The extraction inherits this; it must not run from the SSH login directory.
        os.chdir(WORK_ROOT)
        envelope = run(args.request, args.request_sha256, supplied,
                       expected_start_cutoff=args.start_cutoff_utc,
                       expected_stat_sha=args.stat_report_sha256,
                       expected_map_sha=args.map_report_sha256,
                       expected_clock_binding=args.clock_binding_sha256,
                       expected_parent=args.parent_log, expected_attempt=args.attempt_id)
    except (Refused, OSError, ValueError, KeyError, TypeError, UnicodeError,
            json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(canonical(envelope))
    sys.stdout.buffer.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

