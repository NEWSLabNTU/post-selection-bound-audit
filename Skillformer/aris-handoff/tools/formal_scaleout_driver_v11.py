"""Windows-local sequential driver for frozen-parent formal extraction batches.

Version 11 keeps the v3 full-role ledger, Windows CPython 3.9 runtime and one-SSH
timeout.  The plan records the true deadlines and the measured server clock offset,
and the start cutoff is computed once in code, on this machine's clock.  The driver
builds the one SSH command itself from the frozen transport and checked plan fields.
Each extraction start is authorized by a handshake: the worker prints READY when its
next step is ``Popen``, and this driver answers GO only if its own clock, wall and
monotonic, is still before the cutoff.  Evidence copies are compared across machines
by SHA, not by path.  A result failure after RUNNING takes the parent failure path;
if the ledger itself cannot be written, the summary names the unclosed parent.
"""
from __future__ import annotations

import hashlib
import base64
import binascii
import json
import math
import os
import platform
import re
import subprocess
import sys
import threading
import time
from datetime import datetime, timedelta, timezone
from fractions import Fraction
from pathlib import Path

import first_d0_server_request_runner_v3 as transport
import formal_extraction_ledger_v2 as ledger_v2
import formal_parent_receipt_v2 as receipt_v2
from formal_frozen_parents_v1 import load_frozen_parents, role_parents


CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
SHA = re.compile(r"[0-9a-f]{64}")
SERVER_TIME = re.compile(r"([0-9]{9,11})\.([0-9]{9})")
PIN_KEYS = frozenset({"path", "sha256"})
PLAN_KEYS = frozenset({"schema", "contract_id", "role", "work_root", "parents_csv",
                       "freeze_sha256", "stat_report", "map_reports", "role_ledger",
                       "jobs", "gates",
                       "true_start_deadline_utc", "true_next_mainline_action_utc",
                       "mainline_time_clock_basis", "server_clock_offset_seconds",
                       "clock_safety_margin_seconds", "clock_offset_measurement",
                       "remote_worker", "disk_reserve_bytes", "created_at_utc"})
JOB_KEYS = frozenset({"parent_log", "attempt_id", "request_sha256", "policy_sha256",
                      "worker_request"})
REMOTE_WORKER_KEYS = frozenset({"python", "path", "sha256"})
GATE_VALUES = {
    "hard_load1_max": 24.0,
    "mem_available_kib_min": 8 * 1024 * 1024,
    "hard_io_some_avg60_max": 10.0,
    "hard_io_full_avg60_max": 5.0,
    "start_io_some_avg60_max": 2.0,
    "start_io_full_avg60_max": 1.0,
    "consecutive_start_samples": 2,
    "sample_interval_seconds": 30,
    "minimum_cooldown_seconds": 60,
    "max_gate_wait_seconds": 1800,
    "parent_timeout_seconds": 1080,
    "stop_before_mainline_seconds": 2880,
}
PER_RECORD_BYTES = {"D0": 171208, "V0": 171208, "A": 170232}
JSON_LIMIT = 32 << 20
MIB = 1 << 20
GIB = 1 << 30
WINDOWS_SSH = r"C:\Windows\System32\OpenSSH\ssh.exe"
LOCAL_SSH_TIMEOUT_MARGIN_SECONDS = 120
LOCAL_SSH_TIMEOUT_SECONDS = (GATE_VALUES["max_gate_wait_seconds"]
                             + GATE_VALUES["parent_timeout_seconds"]
                             + LOCAL_SSH_TIMEOUT_MARGIN_SECONDS)
TRANSPORT_SHA256 = "2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87"
# OpenSSH hands the remote command to a shell, so only these characters may reach it.
SAFE_REMOTE_TOKEN = re.compile(r"[A-Za-z0-9_./:=+@%,-]+")
READY_PREFIX = b"SKILLFORMER_READY "
GO_LINE = b"SKILLFORMER_GO\n"
NO_GO_LINE = b"SKILLFORMER_NO\n"
MAX_READY_LINE_BYTES = 256
READER_JOIN_SECONDS = 10.0
CLOCK_SAFETY_MARGIN_SECONDS = 300
CLOCK_BASES = frozenset({"server", "local"})
CLOCK_MEASUREMENT_KEYS = frozenset({"schema", "contract_id", "server_clock_offset_seconds",
                                    "round_trip_seconds", "measured_at_utc", "server_output",
                                    "local_before_utc"})
MAX_FAST_CLOCK_OFFSET_SECONDS = 3600
MAX_CLOCK_ROUND_TRIP_SECONDS = 10
MAX_CLOCK_MEASUREMENT_AGE_SECONDS = 86400
CLOCK_ALLOWED_DRIFT_SECONDS = 30


class Refused(ValueError):
    pass


class StopBatch(Exception):
    def __init__(self, status, reason):
        super().__init__(reason)
        self.status = status
        self.reason = reason


def require(condition, message):
    if not condition:
        raise Refused(message)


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


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("utf-8")


def validate_windows_runtime():
    require(os.name == "nt" and platform.system() == "Windows",
            "scaleout driver v11 must run in Windows Python")
    require(sys.version_info[:2] == (3, 9),
            "scaleout driver v11 requires Windows Python 3.9")
    ssh = Path(WINDOWS_SSH)
    require(ssh.is_absolute() and ssh.is_file() and not ssh.is_symlink(),
            "Windows system OpenSSH client is unavailable")
    return str(ssh)


def write_new(path, value):
    path = Path(path)
    require(path.is_absolute() and path.parent.is_dir() and not os.path.lexists(path),
            "output must be a new absolute file")
    with open(path, "xb") as handle:
        handle.write(canonical(value))
    return {"path": str(path), "sha256": sha256_file(path)}


def read_pinned_json(pin, what, canonical_required=True):
    require(isinstance(pin, dict) and set(pin) == PIN_KEYS and valid_sha(pin.get("sha256")),
            what + " pin differs")
    path = Path(pin["path"])
    require(path.is_absolute() and path.is_file() and not path.is_symlink(),
            what + " must be an absolute plain file")
    raw = path.read_bytes()
    require(len(raw) <= JSON_LIMIT and digest(raw) == pin["sha256"], what + " SHA/size differs")
    value = json.loads(raw)
    if canonical_required:
        require(canonical(value) == raw, what + " is not canonical JSON")
    return value, raw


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
    """The only cutoff formula.  Offset is server minus local; both inputs are aware UTC."""
    mainline_local = true_mainline
    if basis == "server":
        mainline_local = true_mainline - timedelta(seconds=offset)
    return (min(true_start_deadline,
                mainline_local - timedelta(seconds=GATE_VALUES["stop_before_mainline_seconds"]))
            - timedelta(seconds=CLOCK_SAFETY_MARGIN_SECONDS))


def clock_binding_sha256(true_start_deadline, true_mainline, basis, offset, margin):
    """Bind every clock input, so a difference the cutoff hides is still refused."""
    return digest(canonical({"true_start_deadline_utc": true_start_deadline.isoformat(),
                             "true_next_mainline_action_utc": true_mainline.isoformat(),
                             "mainline_time_clock_basis": basis,
                             "server_clock_offset_seconds": offset,
                             "clock_safety_margin_seconds": margin}))


def validate_clock_measurement(pin, offset, now):
    value, _ = read_pinned_json(pin, "clock offset measurement")
    require(isinstance(value, dict) and set(value) == CLOCK_MEASUREMENT_KEYS
            and value["schema"] == "skillformer_server_clock_offset_measurement_v1"
            and value["contract_id"] == CONTRACT,
            "clock offset measurement identity differs")
    require(type(value["server_clock_offset_seconds"]) is int
            and value["server_clock_offset_seconds"] == offset,
            "clock offset measurement differs from the plan")
    round_trip = value["round_trip_seconds"]
    require(type(round_trip) in {int, float} and math.isfinite(round_trip)
            and 0 <= round_trip <= MAX_CLOCK_ROUND_TRIP_SECONDS,
            "clock offset measurement round trip is too long")
    # The true offset can be below the estimate by up to one round trip, and the
    # clock can move after the measurement.  Both must fit inside the margin.
    require(offset - math.ceil(round_trip) - CLOCK_ALLOWED_DRIFT_SECONDS
            >= -CLOCK_SAFETY_MARGIN_SECONDS,
            "clock offset measurement error does not fit inside the margin")
    # Recompute from the record's raw evidence, the same way the measuring tool does.
    match = SERVER_TIME.fullmatch(value["server_output"]) if isinstance(value["server_output"], str) else None
    require(match is not None, "clock measurement raw server output differs")
    local_before = parse_time(value["local_before_utc"], "clock measurement local start")
    midpoint = local_before + timedelta(seconds=round_trip / 2)
    require(parse_time(value["measured_at_utc"], "clock measurement time") == midpoint,
            "clock measurement time differs from its raw evidence")
    server = Fraction(int(match.group(1))) + Fraction(int(match.group(2)), 10 ** 9)
    epoch = datetime(1970, 1, 1, tzinfo=timezone.utc)
    local = Fraction((midpoint - epoch) // timedelta(microseconds=1), 10 ** 6)
    require(math.floor(server - local) == offset, "clock measurement offset differs from its raw evidence")
    age = (now - parse_time(value["measured_at_utc"], "clock measurement time")).total_seconds()
    require(0 <= age <= MAX_CLOCK_MEASUREMENT_AGE_SECONDS,
            "clock offset measurement is stale or in the future")
    return value


def ceil_mib(value):
    require(type(value) is int and value > 0, "byte value must be a positive integer")
    return ((value + MIB - 1) // MIB) * MIB


def derive_limits(role, grid_points, shard_bytes, map_bytes):
    require(role in PER_RECORD_BYTES and all(type(value) is int and value > 0
            for value in (grid_points, shard_bytes, map_bytes)), "limit inputs differ")
    margin = max(8, (5 * grid_points + 99) // 100)
    max_records = grid_points + margin
    fsize = ceil_mib(MIB + 153600 * max_records)
    payload = (5 * max_records * PER_RECORD_BYTES[role] + 3) // 4
    output_cap = ceil_mib(2 * MIB + payload)
    return {
        "max_records": max_records,
        "fsize_bytes": fsize,
        "output_cap_bytes": output_cap,
        "read_bytes_limit": shard_bytes + map_bytes + 2 * GIB,
        "rchar_limit": 4 * (shard_bytes + map_bytes) + 512 * MIB,
        "shard_bytes": shard_bytes,
        "map_bytes": map_bytes,
        "grid_points": grid_points,
        "per_record_bytes": PER_RECORD_BYTES[role],
    }


def load_plan(plan_path, plan_sha):
    require(valid_sha(plan_sha), "plan SHA-256 differs")
    path = Path(plan_path)
    require(path.is_absolute() and path.is_file() and not path.is_symlink(), "plan path differs")
    raw = path.read_bytes()
    require(len(raw) <= JSON_LIMIT and digest(raw) == plan_sha, "plan SHA/size differs")
    value = json.loads(raw)
    require(canonical(value) == raw, "plan is not canonical JSON")
    return value


def validate_policy(policy_path, policy_sha, entry_name, plan_sha, role):
    require(valid_sha(policy_sha) and isinstance(entry_name, str) and entry_name,
            "policy binding differs")
    path = Path(policy_path)
    require(path.is_absolute() and path.is_file() and not path.is_symlink(), "policy path differs")
    raw = path.read_bytes()
    require(digest(raw) == policy_sha, "policy changed or SHA-256 differs")
    value = json.loads(raw)
    entry = value.get(entry_name, {})
    require(entry.get("batch_driver_execution_authorized") is True
            and entry.get("formal_extraction_authorized") is True
            and entry.get("real_data_read_authorized") is True
            and entry.get("server_write_authorized") is True
            and entry.get("execution_forbidden") is False,
            "batch driver or extraction policy switch is closed")
    require(entry.get("approved_plan_sha256") == plan_sha
            and entry.get("approved_driver_sha256") == sha256_file(Path(__file__))
            and entry.get("approved_ledger_v2_sha256") == sha256_file(Path(ledger_v2.__file__))
            and entry.get("approved_role") == role,
            "policy does not bind this plan/driver/ledger/role")
    require(entry.get("B_access_authorized") is False
            and entry.get("mini_read_authorized") is False
            and entry.get("installation_authorized") is False
            and entry.get("gpu_authorized") is False
            and entry.get("loader_execution_authorized") is False
            and entry.get("model_execution_authorized") is False
            and entry.get("scientific_analysis_authorized") is False
            and entry.get("automatic_retry_authorized") is False
            and entry.get("automatic_cleanup_authorized") is False,
            "policy is broader than sequential extraction")
    return entry


def validate_plan(plan, plan_sha, policy_path, policy_sha, policy_entry, now):
    require(isinstance(plan, dict) and set(plan) == PLAN_KEYS
            and plan["schema"] == "skillformer_scaleout_batch_plan_v6"
            and plan["contract_id"] == CONTRACT and plan["role"] in {"D0", "V0", "A"},
            "plan schema/role differs")
    work_root = Path(plan["work_root"])
    require(work_root.is_absolute() and work_root.is_dir() and not work_root.is_symlink(),
            "work root differs")
    require(sha256_file(transport.__file__) == TRANSPORT_SHA256, "frozen SSH transport differs")
    validate_remote_worker(plan["remote_worker"])
    require(plan["gates"] == GATE_VALUES and plan["disk_reserve_bytes"] == 8 * GIB,
            "gate values or disk reserve differ from design v5")
    validate_clock_fields(plan["server_clock_offset_seconds"],
                          plan["clock_safety_margin_seconds"],
                          plan["mainline_time_clock_basis"])
    validate_clock_measurement(plan["clock_offset_measurement"],
                               plan["server_clock_offset_seconds"], now)
    start_deadline = parse_time(plan["true_start_deadline_utc"], "true start deadline")
    mainline = parse_time(plan["true_next_mainline_action_utc"], "true next mainline action")
    cutoff = compute_start_cutoff(start_deadline, mainline, plan["mainline_time_clock_basis"],
                                  plan["server_clock_offset_seconds"])
    binding = clock_binding_sha256(start_deadline, mainline, plan["mainline_time_clock_basis"],
                                   plan["server_clock_offset_seconds"],
                                   plan["clock_safety_margin_seconds"])
    frozen = load_frozen_parents(plan["parents_csv"], str(work_root), require)
    require(valid_sha(plan["parents_csv"].get("sha256")), "parents.csv binding differs")
    parents_sha = plan["parents_csv"]["sha256"]
    stat_report, _ = read_pinned_json(plan["stat_report"], "stat report")
    # The reports were written on the server, so their parents_csv path is a
    # server path.  The same evidence is identified across machines by SHA.
    require(stat_report.get("schema") == "skillformer_parent_shard_stat_report_v3"
            and stat_report.get("contract_id") == CONTRACT
            and isinstance(stat_report.get("parents_csv"), dict)
            and stat_report["parents_csv"].get("sha256") == parents_sha
            and stat_report.get("data_opened") is False
            and stat_report.get("map_content_opened") is False
            and stat_report.get("directory_listed") is False,
            "stat report identity/scope differs")
    stat_parents = {row.get("parent_log"): row for row in stat_report.get("parents", [])}
    stat_maps = {(row.get("location"), row.get("version")): row
                 for row in stat_report.get("map_files", [])}
    map_reports = {}
    require(isinstance(plan["map_reports"], dict) and plan["map_reports"],
            "map report pins are missing")
    for city, pin in plan["map_reports"].items():
        # The v4 map writer deliberately uses indent=2.  Identity is the exact
        # pinned SHA; canonical serialization is not part of that report's contract.
        value, _ = read_pinned_json(pin, "map report " + city, canonical_required=False)
        require(value.get("schema") == "skillformer_server_parent_map_report_v4"
                and value.get("contract_id") == CONTRACT and value.get("role") == "D0"
                and value.get("city") == city
                and value.get("aligned_by_precommitted_rule") is True
                and isinstance(value.get("parents_csv"), dict)
                and value["parents_csv"].get("sha256") == parents_sha,
                "map report identity/alignment differs: " + city)
        map_reports[city] = value
    ledger_pin = plan["role_ledger"]
    require(isinstance(ledger_pin, dict) and set(ledger_pin) == PIN_KEYS
            and valid_sha(ledger_pin.get("sha256")), "role ledger pin differs")
    ledger_path = Path(ledger_pin["path"])
    require(ledger_path.is_absolute() and ledger_path.is_file() and not ledger_path.is_symlink()
            and os.path.commonpath((str(ledger_path), str(work_root))) == str(work_root)
            and os.path.realpath(str(ledger_path)) == str(ledger_path),
            "role ledger path escapes the approved work root or uses a symlink")
    ledger = ledger_v2.validate_ledger_chain(ledger_pin["path"], ledger_pin["sha256"])
    complete_role_parents = role_parents(frozen, plan["role"])
    ledger_parents = [row["parent_log"] for row in ledger["entries"]]
    require(ledger["role"] == plan["role"]
            and ledger["freeze_sha256"] == plan["freeze_sha256"]
            and ledger["parents_sha256"] == plan["parents_csv"]["sha256"]
            and ledger_parents == complete_role_parents,
            "role ledger is not the single complete frozen-role ledger")
    ledger_states = {row["parent_log"]: row["state"] for row in ledger["entries"]}
    jobs = plan["jobs"]
    require(isinstance(jobs, list) and jobs, "plan jobs are empty")
    parents = [job.get("parent_log") for job in jobs]
    require(len(set(parents)) == len(parents), "plan parents are duplicated")
    limits = {}
    map_shas = {}
    for job in jobs:
        require(isinstance(job, dict) and set(job) == JOB_KEYS
                and isinstance(job["attempt_id"], str) and job["attempt_id"]
                and valid_sha(job["request_sha256"]) and valid_sha(job["policy_sha256"]),
                "job fields differ")
        parent = job["parent_log"]
        frozen_row = frozen.get(parent)
        require(frozen_row is not None and frozen_row["role"] == plan["role"],
                "planned parent is outside the selected frozen role")
        require(ledger_states.get(parent) == "NOT_STARTED",
                "planned parent is not NOT_STARTED in the pinned role ledger")
        stat_row = stat_parents.get(parent)
        require(isinstance(stat_row, dict) and stat_row.get("role") == plan["role"]
                and stat_row.get("archive") == frozen_row["archive"]
                and stat_row.get("city") == frozen_row["city"]
                and stat_row.get("shard_count") == frozen_row["db_shards"],
                "planned parent stat/frozen identity differs")
        city = frozen_row["city"]
        map_report = map_reports.get(city)
        require(map_report is not None, "planned city lacks an accepted D0 map gate")
        map_value = map_report.get("map", {})
        stat_map = stat_maps.get((map_value.get("location"), map_value.get("version")))
        require(isinstance(stat_map, dict)
                and stat_map.get("size_bytes") == map_value.get("size_bytes"),
                "map gate differs from the full stat report")
        require(isinstance(job["worker_request"], dict) and set(job["worker_request"]) == PIN_KEYS
                and valid_sha(job["worker_request"].get("sha256")),
                "worker request pin differs")
        limits[parent] = derive_limits(plan["role"], frozen_row["grid_points"],
                                       stat_row["total_size_bytes"], stat_map["size_bytes"])
        map_shas[parent] = plan["map_reports"][city]["sha256"]
        # Refuses a bad value here, before any local attempt or ledger change.
        build_worker_argv(plan, job, limits[parent], cutoff, plan["stat_report"]["sha256"],
                          map_shas[parent], binding)
    require(valid_sha(plan["freeze_sha256"])
            and isinstance(plan["created_at_utc"], str) and plan["created_at_utc"],
            "plan freeze/time binding differs")
    validate_policy(policy_path, policy_sha, policy_entry, plan_sha, plan["role"])
    return {"work_root": work_root, "frozen": frozen, "jobs": jobs, "limits": limits,
            "ledger": ledger, "ledger_pin": ledger_pin, "map_shas": map_shas,
            "clock_binding": binding,
            "cutoff": cutoff, "start_deadline": start_deadline, "mainline": mainline}


def wait_for_local_cooldown(before_cutoff, mono_deadline, last_end_mono, mono_fn, sleep_fn):
    """Keep the inter-parent cooldown local and monotonic; server gates run in each SSH worker."""
    ready = last_end_mono + GATE_VALUES["minimum_cooldown_seconds"]
    if ready > mono_deadline:
        raise StopBatch("STOPPED_AT_START_CUTOFF", "cooldown reaches the start cutoff")
    seconds = max(0.0, ready - mono_fn())
    if seconds:
        sleep_fn(seconds)
    if not before_cutoff():
        raise StopBatch("STOPPED_AT_START_CUTOFF", "start cutoff reached during cooldown")
    return seconds


def safe_remote_path(value, what):
    require(isinstance(value, str) and SAFE_REMOTE_TOKEN.fullmatch(value) is not None
            and value.startswith(transport.WORK + "/")
            and value.replace("\\", "/") == value and "/../" not in value and "/./" not in value,
            what + " is not a safe path under the server work root")
    return value


def validate_remote_worker(value):
    require(isinstance(value, dict) and set(value) == REMOTE_WORKER_KEYS and valid_sha(value.get("sha256")),
            "remote worker fields differ")
    safe_remote_path(value["python"], "remote python")
    safe_remote_path(value["path"], "remote worker")


def build_worker_argv(plan, job, limits, cutoff, stat_sha, map_sha, binding):
    """The one SSH command: fixed target and options, remote program and argument layout."""
    remote = plan["remote_worker"]
    tokens = ["/usr/bin/nice", "-n", "19", "/usr/bin/env", "-i", "PATH=/usr/bin:/bin",
              "HOME=%s/tmp/home" % transport.WORK, "LANG=C.UTF-8", "LC_ALL=C.UTF-8",
              "TMPDIR=%s/tmp/t" % transport.WORK, remote["python"], "-E", "-s", "-B", remote["path"],
              safe_remote_path(job["worker_request"]["path"], "worker request"),
              job["worker_request"]["sha256"], "--parent-log", job["parent_log"],
              "--attempt-id", job["attempt_id"], "--start-cutoff-utc", cutoff.isoformat(),
              "--stat-report-sha256", stat_sha, "--map-report-sha256", map_sha,
              "--clock-binding-sha256", binding]
    for name in ("max_records", "fsize_bytes", "output_cap_bytes", "read_bytes_limit", "rchar_limit",
                 "shard_bytes", "map_bytes", "grid_points", "per_record_bytes"):
        tokens += ["--" + name.replace("_", "-"), str(limits[name])]
    require(all(SAFE_REMOTE_TOKEN.fullmatch(token) for token in tokens),
            "a remote command argument contains a shell-unsafe character")
    argv = [str(item) for item in transport.ssh_argv(" ".join(tokens))]
    require(os.path.normcase(os.path.normpath(argv[0])) == os.path.normcase(os.path.normpath(WINDOWS_SSH)),
            "worker must use the fixed Windows system ssh.exe")
    return argv


def _copy_stdout(stream, output, ready_event, ready_line, errors):
    """Copy every stdout byte to the record file and expose the first line."""
    first = b""
    try:
        while True:
            chunk = stream.read(4096) if not ready_event.is_set() else stream.read(65536)
            if not chunk:
                return
            output.write(chunk)
            output.flush()
            if not ready_event.is_set():
                first += chunk
                if b"\n" in first or len(first) > MAX_READY_LINE_BYTES:
                    ready_line.append(first.split(b"\n", 1)[0] + b"\n")
                    ready_event.set()
    except (OSError, ValueError) as exc:
        errors.append("stdout copy failed: %s: %s" % (type(exc).__name__, exc))
    finally:
        ready_event.set()


def _send_line(process, line):
    try:
        process.stdin.write(line)
        process.stdin.flush()
        process.stdin.close()
    except OSError:
        pass  # The worker already left; its exit status decides the outcome.


def _kill_bounded(process, errors):
    try:
        process.kill()
    except OSError as exc:
        errors.append("process.kill failed: %s: %s" % (type(exc).__name__, exc))
    try:
        process.wait(timeout=10.0)
    except subprocess.TimeoutExpired:
        errors.append("worker remained alive after bounded Windows kill wait")


def run_worker(argv, stdout_path, stderr_path, timeout_seconds, before_go=None, expected_ready=None):
    """One SSH.  GO is sent only after READY names the pinned worker and before_go passes."""
    errors, ready_line, ready_event = [], [], threading.Event()
    deadline = time.monotonic() + timeout_seconds
    with open(stdout_path, "xb") as stdout, open(stderr_path, "xb") as stderr:
        process = subprocess.Popen(argv, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                   stderr=stderr, shell=False, bufsize=0)
        reader = threading.Thread(target=_copy_stdout, daemon=True,
                                  args=(process.stdout, stdout, ready_event, ready_line, errors))
        reader.start()
        timed_out = False
        refusal = None
        while not ready_event.wait(0.1):
            if time.monotonic() >= deadline:
                timed_out = True
                break
        if not timed_out:
            if ready_line and process.poll() is None:
                try:
                    if expected_ready is not None:
                        require(ready_line[0] == expected_ready,
                                "worker READY line does not name the pinned worker")
                    if before_go is not None:
                        before_go()
                    _send_line(process, GO_LINE)
                except Refused as exc:
                    refusal = exc
                    _send_line(process, NO_GO_LINE)
            else:
                # The worker ended, or printed nothing, without asking to start.
                _send_line(process, NO_GO_LINE)
            try:
                process.wait(timeout=max(0.0, deadline - time.monotonic()))
            except subprocess.TimeoutExpired:
                timed_out = True
        if timed_out:
            _kill_bounded(process, errors)
        reader.join(READER_JOIN_SECONDS)
        if reader.is_alive():
            errors.append("stdout reader did not finish after the worker ended")
        else:
            process.stdout.close()
        try:
            process.stdin.close()
        except OSError:
            pass
    if refusal is not None:
        raise refusal
    return process.returncode, timed_out, "; ".join(errors) or None


def make_transition(role, parent, from_state, to_state, job, when, record=None):
    return {"schema": "skillformer_extraction_ledger_transition_v2",
            "contract_id": CONTRACT, "role": role, "parent_log": parent,
            "from_state": from_state, "to_state": to_state,
            "attempt_id": job["attempt_id"], "occurred_at_utc": when,
            "request_sha256": job["request_sha256"],
            "policy_sha256": job["policy_sha256"], "record": record,
            "retry_approval": None}


def apply_transition(current_path, current_sha, change, ledger_dir):
    revision = json.loads(Path(current_path).read_bytes())["revision"] + 1
    change_path = ledger_dir / ("transition_%06d.json" % revision)
    output = ledger_dir / ("ledger_revision_%06d.json" % revision)
    pin = write_new(change_path, change)
    ledger_v2.transition(str(current_path), current_sha, pin["path"], pin["sha256"], str(output))
    return output, sha256_file(output)


def failure_record(role, parent, attempt, reason, exit_code, when):
    return {"schema": "skillformer_parent_failure_record_v1", "contract_id": CONTRACT,
            "role": role, "parent_log": parent, "attempt_id": attempt,
            "reason": reason, "worker_exit_code": exit_code,
            "recorded_at_utc": when}


def validate_remote_gate_samples(samples):
    require(isinstance(samples, list) and len(samples) >= 2,
            "worker result lacks two server gate samples")
    required = {"at_utc", "load1", "mem_available_kib", "io_some_avg60",
                "io_full_avg60", "hard_pass", "conservative_pass"}
    for sample in samples:
        require(isinstance(sample, dict) and set(sample) == required
                and sample["hard_pass"] is True
                and isinstance(sample["at_utc"], str) and sample["at_utc"],
                "server gate sample differs or failed the hard gate")
        require(sample["load1"] <= GATE_VALUES["hard_load1_max"]
                and sample["mem_available_kib"] >= GATE_VALUES["mem_available_kib_min"]
                and sample["io_some_avg60"] <= GATE_VALUES["hard_io_some_avg60_max"]
                and sample["io_full_avg60"] <= GATE_VALUES["hard_io_full_avg60_max"],
                "server gate sample values exceed the hard gate")
    require(all(sample["conservative_pass"] is True
                and sample["io_some_avg60"] <= GATE_VALUES["start_io_some_avg60_max"]
                and sample["io_full_avg60"] <= GATE_VALUES["start_io_full_avg60_max"]
                for sample in samples[-2:]),
            "last two server samples do not pass the conservative gate")
    return samples


def validate_worker_result(path, role, parent, job, attempt_dir, expected):
    raw = Path(path).read_bytes()
    require(len(raw) <= JSON_LIMIT, "worker result exceeds size limit")
    ready = READY_PREFIX + expected["worker_sha256"].encode("ascii") + b"\n"
    require(raw.startswith(ready), "worker stdout does not start with the pinned READY line")
    raw = raw[len(ready):]
    value = json.loads(raw)
    require(canonical(value) == raw
            and set(value) == {"schema", "contract_id", "role", "parent_log", "attempt_id",
                               "status", "receipt_b64", "receipt_sha256", "server_gate_samples",
                               "stderr_validation", "worker_sha256",
                               "ssh_connections", "retry_performed", "cleanup_performed"}
            and value["schema"] == "skillformer_scaleout_worker_result_v3"
            and value["contract_id"] == CONTRACT and value["role"] == role
            and value["parent_log"] == parent and value["attempt_id"] == job["attempt_id"]
            and value["status"] == "ENGINEERING_ACCEPTED"
            and isinstance(value["receipt_b64"], str) and valid_sha(value["receipt_sha256"])
            and value["worker_sha256"] == expected["worker_sha256"]
            and value["ssh_connections"] == 1 and value["retry_performed"] is False
            and value["cleanup_performed"] is False, "worker result differs")
    stderr = value["stderr_validation"]
    require(isinstance(stderr, dict)
            and set(stderr) == {"disposition", "warning_repetitions", "whitelist_sha256"}
            and stderr["disposition"] in {"EMPTY", "REVIEWED_NONFATAL"}
            and type(stderr["warning_repetitions"]) is int and stderr["warning_repetitions"] >= 0
            and valid_sha(stderr["whitelist_sha256"])
            and (stderr["disposition"] == "EMPTY") == (stderr["warning_repetitions"] == 0),
            "worker stderr validation differs")
    validate_remote_gate_samples(value["server_gate_samples"])
    try:
        receipt_raw = base64.b64decode(value["receipt_b64"], validate=True)
    except (binascii.Error, ValueError, TypeError) as exc:
        raise Refused("worker receipt base64 differs") from exc
    require(len(receipt_raw) <= JSON_LIMIT and digest(receipt_raw) == value["receipt_sha256"],
            "worker receipt payload SHA/size differs")
    receipt_value = json.loads(receipt_raw)
    require(receipt_v2.canonical(receipt_value) == receipt_raw,
            "worker receipt payload is not canonical")
    receipt_path = Path(attempt_dir) / "parent_receipt.json"
    require(not os.path.lexists(receipt_path), "local receipt path already exists")
    with open(receipt_path, "xb") as handle:
        handle.write(receipt_raw)
    receipt, _ = receipt_v2.load_receipt(str(receipt_path.resolve()), value["receipt_sha256"])
    require(receipt["role"] == role and receipt["parent_log"] == parent
            and receipt["attempt_id"] == job["attempt_id"]
            and receipt["control_sha256"]["request"] == job["request_sha256"]
            and receipt["control_sha256"]["policy"] == job["policy_sha256"]
            and receipt["stderr_disposition"] == stderr["disposition"],
            "worker receipt identity/control/stderr binding differs")
    require(receipt["control_sha256"]["freeze"] == expected["freeze_sha256"]
            and receipt["control_sha256"]["parents"] == expected["parents_sha256"],
            "worker receipt freeze/parents differ from the plan and ledger")
    require(receipt["stat_report"]["sha256"] == expected["stat_sha256"]
            and receipt["map_report"]["sha256"] == expected["map_sha256"],
            "worker receipt stat/map report differs from the plan")
    limits = expected["limits"]
    require(receipt["limits"] == {"shard_bytes": limits["shard_bytes"], "map_bytes": limits["map_bytes"],
                                  "read_bytes": limits["read_bytes_limit"], "rchar": limits["rchar_limit"],
                                  "output_bytes": limits["output_cap_bytes"]},
            "worker receipt limits differ from the derived limits")
    return {"path": str(receipt_path.resolve()), "sha256": value["receipt_sha256"]}, value


def run_batch(plan_path, plan_sha, policy_path, policy_sha, policy_entry, output_root,
              now_fn=None, sleep_fn=None, worker_fn=None, mono_fn=None):
    validate_windows_runtime()
    now_fn = now_fn or (lambda: datetime.now(timezone.utc))
    sleep_fn = sleep_fn or time.sleep
    worker_fn = worker_fn or run_worker
    mono_fn = mono_fn or time.monotonic
    plan = load_plan(plan_path, plan_sha)
    validated = validate_plan(plan, plan_sha, policy_path, policy_sha, policy_entry, now_fn())
    output_root = Path(output_root)
    require(output_root.is_absolute() and output_root.parent.is_dir()
            and os.path.normpath(str(output_root)) == str(output_root)
            and not os.path.lexists(output_root), "batch output root must be new and normalized")
    require(os.path.commonpath((str(output_root), str(validated["work_root"])))
            == str(validated["work_root"]), "batch output root escapes work root")
    output_root.mkdir(mode=0o700)
    for name, source in (("plan_used.json", plan_path), ("policy_used.json", policy_path),
                         ("clock_measurement_used.json", plan["clock_offset_measurement"]["path"])):
        with open(output_root / name, "xb") as handle:
            handle.write(Path(source).read_bytes())
    # A forward step of the wall clock can only stop early; a backward step cannot
    # extend the window, because this monotonic deadline is fixed once.
    mono_deadline = mono_fn() + (validated["cutoff"] - now_fn()).total_seconds()

    def before_cutoff():
        return now_fn() < validated["cutoff"] and mono_fn() < mono_deadline

    ledger_dir = Path(validated["ledger_pin"]["path"]).parent
    require(ledger_dir.is_absolute() and ledger_dir.is_dir() and not ledger_dir.is_symlink()
            and os.path.commonpath((str(ledger_dir), str(validated["work_root"])))
            == str(validated["work_root"]), "role ledger directory escapes the approved work root")
    events, accepted = [], []
    # A batch can start right after an earlier one ended, so its first parent cools down too.
    status, reason, last_end = "RUNNING", None, mono_fn()
    unclosed_parent = None
    ready_line = READY_PREFIX + plan["remote_worker"]["sha256"].encode("ascii") + b"\n"
    plan_parents = [job["parent_log"] for job in validated["jobs"]]
    current_path = Path(validated["ledger_pin"]["path"])
    current_sha = validated["ledger_pin"]["sha256"]
    limits_by_parent = validated["limits"]
    try:
        for index, job in enumerate(validated["jobs"]):
            parent = job["parent_log"]
            if not before_cutoff():
                raise StopBatch("STOPPED_AT_START_CUTOFF", "no new parent may start at/after cutoff")
            cooldown_seconds = wait_for_local_cooldown(before_cutoff, mono_deadline, last_end,
                                                       mono_fn, sleep_fn)
            if not before_cutoff():
                raise StopBatch("STOPPED_AT_START_CUTOFF", "cutoff reached after gate sampling")
            validate_policy(policy_path, policy_sha, policy_entry, plan_sha, plan["role"])
            validate_clock_measurement(plan["clock_offset_measurement"],
                                       plan["server_clock_offset_seconds"], now_fn())
            if not before_cutoff():
                raise StopBatch("STOPPED_AT_START_CUTOFF", "cutoff reached before the local attempt")
            attempt_dir = output_root / ("%03d_%s_%s" % (index + 1, parent, job["attempt_id"]))
            attempt_dir.mkdir(mode=0o700)
            limits = {"schema": "skillformer_parent_hard_limits_v1", "contract_id": CONTRACT,
                      "role": plan["role"], "parent_log": parent,
                      "attempt_id": job["attempt_id"], **limits_by_parent[parent]}
            limits_pin = write_new(attempt_dir / "limits.json", limits)
            start_time = now_fn().isoformat()
            current_path, current_sha = apply_transition(
                current_path, current_sha,
                make_transition(plan["role"], parent, "NOT_STARTED", "RUNNING", job,
                                start_time), ledger_dir)
            unclosed_parent = parent
            stdout_path, stderr_path = attempt_dir / "worker.stdout.bin", attempt_dir / "worker.stderr.bin"
            result_path = attempt_dir / "worker_result.json"
            launch_error = None
            timing = {"ssh_launch_utc": now_fn().isoformat()}
            try:
                validate_policy(policy_path, policy_sha, policy_entry, plan_sha, plan["role"])
                # RUNNING is already recorded, so a refusal here takes the failure-record path.
                require(before_cutoff(), "cutoff reached before the SSH started")
                argv = build_worker_argv(plan, job, limits, validated["cutoff"],
                                         plan["stat_report"]["sha256"],
                                         validated["map_shas"][parent], validated["clock_binding"])
                write_new(attempt_dir / "worker_argv.json", {"argv": argv})

                def before_go():
                    timing["go_decision_utc"] = now_fn().isoformat()
                    timing["seconds_left_at_go_decision"] = mono_deadline - mono_fn()
                    require(before_cutoff(),
                            "cutoff reached inside the runner before GO was sent")
                exit_code, timed_out, cleanup_error = worker_fn(
                    argv, stdout_path, stderr_path, LOCAL_SSH_TIMEOUT_SECONDS,
                    before_go, ready_line)
            except (Refused, OSError, ValueError, KeyError, TypeError,
                    subprocess.TimeoutExpired, json.JSONDecodeError) as exc:
                exit_code, timed_out, cleanup_error = None, False, None
                launch_error = "%s: %s" % (type(exc).__name__, exc)
            terminal_time = now_fn().isoformat()
            timing["worker_returned_utc"] = terminal_time
            write_new(attempt_dir / "handshake_timing.json", timing)
            failure_reason = None
            expected = {"worker_sha256": plan["remote_worker"]["sha256"],
                        "freeze_sha256": plan["freeze_sha256"],
                        "parents_sha256": plan["parents_csv"]["sha256"],
                        "stat_sha256": plan["stat_report"]["sha256"],
                        "map_sha256": validated["map_shas"][parent], "limits": limits}
            record_pin = None
            if launch_error is not None:
                failure_reason = "worker launch/policy failure: " + launch_error
            elif cleanup_error is not None:
                failure_reason = "worker cleanup failure: " + cleanup_error
            elif timed_out:
                failure_reason = "worker timeout"
            elif exit_code != 0:
                failure_reason = "worker exit code %s" % exit_code
            else:
                # Everything after RUNNING ends in a ledger state, including a failed read.
                try:
                    if Path(stderr_path).read_bytes() != b"":
                        failure_reason = "SSH/worker transport stderr was nonempty"
                    elif not stdout_path.is_file() or stdout_path.is_symlink():
                        failure_reason = "worker stdout result missing or symlink"
                    else:
                        record_pin, worker_result = validate_worker_result(
                            stdout_path, plan["role"], parent, job, attempt_dir, expected)
                        # worker.stdout.bin keeps the raw stream, READY line included.
                        with open(result_path, "xb") as handle:
                            handle.write(canonical(worker_result))
                except (Refused, OSError, ValueError, KeyError, TypeError,
                        UnicodeError, json.JSONDecodeError) as exc:
                    failure_reason = "worker result invalid: %s: %s" % (type(exc).__name__, exc)
            if failure_reason is None:
                current_path, current_sha = apply_transition(
                    current_path, current_sha,
                    make_transition(plan["role"], parent, "RUNNING", "ENGINEERING_ACCEPTED",
                                    job, terminal_time, record_pin), ledger_dir)
                unclosed_parent = None
                accepted.append(parent)
                events.append({"parent_log": parent, "status": "ENGINEERING_ACCEPTED",
                               "attempt_id": job["attempt_id"], "limits": limits_pin,
                               "server_gate_samples": worker_result["server_gate_samples"],
                               "local_cooldown_seconds": cooldown_seconds,
                               "worker_exit_code": exit_code})
                last_end = mono_fn()
                continue
            failure_pin = write_new(
                attempt_dir / "failure_record.json",
                failure_record(plan["role"], parent, job["attempt_id"], failure_reason,
                               exit_code, terminal_time))
            current_path, current_sha = apply_transition(
                current_path, current_sha,
                make_transition(plan["role"], parent, "RUNNING", "FAILED_PRESERVED",
                                job, terminal_time, failure_pin), ledger_dir)
            unclosed_parent = None
            events.append({"parent_log": parent, "status": "FAILED_PRESERVED",
                           "attempt_id": job["attempt_id"], "limits": limits_pin,
                           "local_cooldown_seconds": cooldown_seconds,
                           "worker_exit_code": exit_code,
                           "reason": failure_reason})
            raise StopBatch("STOPPED_PARENT_FAILURE", failure_reason)
        status = "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED"
    except StopBatch as exc:
        status, reason = exc.status, exc.reason
    except (Refused, OSError, ValueError, KeyError, TypeError, UnicodeError,
            json.JSONDecodeError) as exc:
        status, reason = "STOPPED_DRIVER_ERROR", "%s: %s" % (type(exc).__name__, exc)
    summary = {"schema": "skillformer_scaleout_batch_driver_summary_v6",
               "contract_id": CONTRACT, "status": status, "reason": reason,
               "role": plan["role"], "plan_sha256": plan_sha, "policy_sha256": policy_sha,
               "planned_parents": plan_parents, "accepted_parents": accepted,
               "events": events, "final_ledger": {"path": str(current_path),
                                                    "sha256": current_sha},
               "start_cutoff_utc": validated["cutoff"].isoformat(),
               "unclosed_running_parent": unclosed_parent,
               "server_clock_offset_seconds": plan["server_clock_offset_seconds"],
               "clock_safety_margin_seconds": plan["clock_safety_margin_seconds"],
               "mainline_time_clock_basis": plan["mainline_time_clock_basis"],
               "single_parent_concurrency": 1, "retry_performed": False,
               "local_ssh_timeout_seconds": LOCAL_SSH_TIMEOUT_SECONDS,
               "automatic_cleanup_performed": False,
               "recorded_at_utc": now_fn().isoformat()}
    write_new(output_root / "batch_summary.json", summary)
    return summary


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 6,
                "usage: formal_scaleout_driver_v11.py PLAN PLAN_SHA POLICY POLICY_SHA ENTRY OUT")
        summary = run_batch(argv[0], argv[1], argv[2], argv[3], argv[4], argv[5])
        print(json.dumps({"status": summary["status"],
                          "accepted": len(summary["accepted_parents"])}, sort_keys=True))
        return 0 if summary["status"] == "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED" else 2
    except (Refused, OSError, ValueError, KeyError, TypeError, UnicodeError,
            json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())


