"""Shell-free runner for three post-review-100 scale-out evidence actions.

The action set, server target and local inputs are fixed.  Every subprocess is
started with ``shell=False`` through the frozen raw-stdin transport helper.
There is no retry and no cleanup path.  This runner must itself be invoked with
host network escalation only after a separate reviewed user approval.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import platform
import re
import sys
from pathlib import Path


class Refused(Exception):
    pass


PROJECT = Path(r"D:\Codex\Skillformer")
HANDOFF = PROJECT / "aris-handoff"
TOOLS = HANDOFF / "tools"
PREVIOUS_PREP = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
                 "local_engineering_batch3" /
                 "POST_REVIEW_099_EVIDENCE_ACTIONS_PREPARATION_20261031")
PREP = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
        "local_engineering_batch3" /
        "POST_REVIEW_100_EVIDENCE_ACTIONS_REPAIR_20261031")
POLICY = HANDOFF / "config" / "execution_policy.json"
POLICY_ENTRY = "post_review_099_scaleout_evidence_actions_20261031"
ENTRY_SCHEMA = "skillformer_post_review_100_scaleout_evidence_actions_v2"
FROZEN_TRANSPORT = TOOLS / "first_d0_server_request_runner_v3.py"
FROZEN_TRANSPORT_SHA256 = "2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87"
REVIEW_099_SHA256 = "12196dc4e0511dab40b3b1b7be3b4198a37ef6cc6028674377f5735c3c466e98"
REVIEW_100_SHA256 = "ac3dbf6d5424ac33ce2cb62814be5d340aa0009718f9a8466cc3a98aab2eb5f5"
STAT_REPORT = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
               "local_engineering_batch3" / "POST_REVIEW_091_SCALEOUT_PREPARATION_20261031" /
               "FULL_STAT_EXECUTE_V2_ATTEMPT3" / "001_full_stat.stdout.bin")
STAT_REPORT_SHA256 = "b2de1b37e88bf7b2b3f3d4622d6c2e98a8a8f340114728c0d2cf0d17a46019d6"
STAT_REPORT_BYTES = 1093148
MAP_TOOL_SHA256 = "3d49d6ca618cb8552ef1d5508ab843d06ab442139324c8eafee33103bf4b4368"
WORK = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1"
SHA = re.compile(r"[0-9a-f]{64}")
PREFLIGHT = re.compile(
    rb"^PREFLIGHT load1=([0-9]+(?:\.[0-9]+)?) mem_available_kib=([0-9]+) "
    rb"io_some_avg60=([0-9]+(?:\.[0-9]+)?) io_full_avg60=([0-9]+(?:\.[0-9]+)?)$"
)
MAX_SCRIPT_BYTES = 256 * 1024
FSIZE_BYTES = 50331648

SCRIPTS = {
    "stat_prepare": (PREP / "stat_report_upload_prepare_v2.sh",
                     "6b4277659226debe33c558ab0d95a762d1dd7f00b6122558730004fbdff85558"),
    "stat_finalize": (PREP / "stat_report_upload_finalize_v2.sh",
                      "282c565a414fbb15828ae70219e2a9ccd2bab84473fea2bd7d3744194d8b2e90"),
    "map_prepare": (PREVIOUS_PREP / "map_recheck_prepare_v1.sh",
                    "ddc667b4d0df8ea17fd5e4c6dda9801d576dbcf4839fd4cf1e887ec0d8f9937b"),
    "map_execute": (PREP / "map_recheck_execute_v2.sh",
                    "b98a030ca4574c8838347b8970a25db913b753b4bdc778a754f1f9da02ec0b47"),
    "map_readback": (PREVIOUS_PREP / "map_reports_readback_v1.sh",
                     "95b0a28d4ca889225138a54f1026400f5c816da600b512c338742ab50716ff9c"),
}

CITY_ORDER = ("singapore", "boston", "pittsburgh", "las_vegas")
CITY = {
    "singapore": {
        "parent_log": "2021.09.10.07.07.06_veh-49",
        "request": PREVIOUS_PREP / "MAP_RECHECK_REQUEST_V4_SINGAPORE_20261031.json",
        "request_sha256": "cd37b326815c15f718da7e8cdafc19a666d1cacb3fc4dc7abe577fc350b9ee10",
        "request_bytes": 2544, "shard_bytes": 154406912, "map_bytes": 317575168,
    },
    "boston": {
        "parent_log": "2021.09.07.15.28.24_veh-40",
        "request": PREVIOUS_PREP / "MAP_RECHECK_REQUEST_V4_BOSTON_20261031.json",
        "request_sha256": "fb59b8be03cd5dc6bdf144f94b0bf0c3d9db454aef0f45028e9e17a75e5ad6e7",
        "request_bytes": 2524, "shard_bytes": 278966272, "map_bytes": 254087168,
    },
    "pittsburgh": {
        "parent_log": "2021.09.03.17.40.20_veh-42",
        "request": PREVIOUS_PREP / "MAP_RECHECK_REQUEST_V4_PITTSBURGH_20261031.json",
        "request_sha256": "0995da0c228571bc06c3ecc53980080232d28d9dfbdad92757f985533c9bf318",
        "request_bytes": 1863, "shard_bytes": 313593856, "map_bytes": 186761216,
    },
    "las_vegas": {
        "parent_log": "2021.05.14.18.15.19_veh-35",
        "request": PREVIOUS_PREP / "MAP_RECHECK_REQUEST_V4_LAS_VEGAS_20261031.json",
        "request_sha256": "8ccef3a52e3ff8c072adfede4132c9e5a059582036aa48197a419c0fa5c5068f",
        "request_bytes": 7630, "shard_bytes": 2883121152, "map_bytes": 523767808,
    },
}

AUTHORIZATION_SWITCHES = frozenset({
    "runner_action_execution_authorized", "server_connection_authorized",
    "server_write_authorized", "metadata_identity_read_authorized",
    "real_data_content_read_authorized", "map_content_read_authorized",
    "stat_report_upload_authorized", "map_recheck_authorized",
    "map_reports_readback_authorized", "real_data_read_authorized",
    "mini_read_authorized", "installation_authorized", "gpu_authorized",
    "formal_extraction_authorized", "loader_execution_authorized",
    "numeric_array_read_authorized", "model_execution_authorized",
    "scientific_analysis_authorized", "self_review_authorized",
    "automatic_retry_authorized", "automatic_cleanup_authorized",
})
ACTION_TRUE_SWITCHES = {
    "stat-report-upload": frozenset({
        "runner_action_execution_authorized", "server_connection_authorized",
        "server_write_authorized", "metadata_identity_read_authorized",
        "stat_report_upload_authorized",
    }),
    "map-recheck": frozenset({
        "runner_action_execution_authorized", "server_connection_authorized",
        "server_write_authorized", "metadata_identity_read_authorized",
        "real_data_content_read_authorized", "map_content_read_authorized",
        "map_recheck_authorized",
    }),
    "map-reports-readback": frozenset({
        "runner_action_execution_authorized", "server_connection_authorized",
        "metadata_identity_read_authorized", "map_reports_readback_authorized",
    }),
}
QUIET_WINDOW_MINUTES = {
    "stat-report-upload": 20,
    "map-recheck": 35,
    "map-reports-readback": 20,
}
REQUEST_DOCUMENTS = {
    "stat-report-upload": PREP / "STAT_REPORT_UPLOAD_EXECUTION_REQUEST_V2.md",
    "map-recheck": PREP / "FOUR_CITY_MAP_RECHECK_EXECUTION_REQUEST_V2.md",
    "map-reports-readback": PREP / "MAP_REPORTS_READBACK_EXECUTION_REQUEST_V2.md",
}
RECORD_PREFIX = {
    "stat-report-upload": "SCALEOUT_EVIDENCE_STAT_REPORT_UPLOAD_ATTEMPT",
    "map-recheck": "SCALEOUT_EVIDENCE_MAP_RECHECK_ATTEMPT",
    "map-reports-readback": "SCALEOUT_EVIDENCE_MAP_REPORTS_READBACK_ATTEMPT",
}


def require(condition, message):
    if not condition:
        raise Refused(message)


def sha256_file(path):
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def valid_sha(value):
    return isinstance(value, str) and SHA.fullmatch(value) is not None


def load_transport():
    require(FROZEN_TRANSPORT.is_file() and not FROZEN_TRANSPORT.is_symlink(),
            "frozen transport is unavailable")
    require(sha256_file(FROZEN_TRANSPORT) == FROZEN_TRANSPORT_SHA256,
            "frozen transport SHA-256 differs")
    spec = importlib.util.spec_from_file_location("skillformer_evidence_transport_v3",
                                                  FROZEN_TRANSPORT)
    require(spec is not None and spec.loader is not None, "cannot load frozen transport")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def read_policy():
    with open(POLICY, "r", encoding="utf-8") as handle:
        value = json.load(handle)
    require(isinstance(value, dict), "policy root is not an object")
    return value


def true_switches(entry):
    present = {key for key in entry if key.endswith("_authorized")}
    require(present == set(AUTHORIZATION_SWITCHES), "authorization switch set differs")
    require(all(isinstance(entry[key], bool) for key in present),
            "authorization switch is not boolean")
    return {key for key in present if entry[key] is True}


def first_pending_city(cities):
    for city in CITY_ORDER:
        if cities[city]["status"] != "PASS":
            return city
    return None


def require_policy(action):
    require(action in ACTION_TRUE_SWITCHES, "unknown action")
    entry = read_policy().get(POLICY_ENTRY)
    require(isinstance(entry, dict), "post-review-100 policy entry is absent")
    require(entry.get("schema") == ENTRY_SCHEMA, "policy entry schema differs")
    require(entry.get("review_099_response_sha256") == REVIEW_099_SHA256,
            "review 099 is not pinned")
    require(entry.get("review_100_response_sha256") == REVIEW_100_SHA256,
            "review 100 is not pinned")
    require(entry.get("minimum_quiet_window_minutes") == QUIET_WINDOW_MINUTES,
            "quiet-window registry differs")
    require(entry.get("active_action") == action, "active action differs")
    require(entry.get("execution_forbidden") is False, "execution remains forbidden")
    require(true_switches(entry) == set(ACTION_TRUE_SWITCHES[action]),
            "true authorization set differs for action")
    require(entry.get("approved_runner_sha256") == sha256_file(Path(__file__)),
            "runner bytes are not approved")
    actions = entry.get("actions")
    require(isinstance(actions, dict) and tuple(actions) == tuple(ACTION_TRUE_SWITCHES),
            "action registry differs")
    state = actions[action]
    attempt = state.get("attempt_number")
    require(type(attempt) is int and attempt > 0
            and state.get("attempt_limit") == attempt
            and state.get("attempts_started") == attempt,
            "active attempt counters differ")
    approval = state.get("active_approval")
    require(isinstance(approval, dict) and approval.get("action") == action
            and approval.get("attempt_number") == attempt,
            "active approval differs")
    request_document = REQUEST_DOCUMENTS[action]
    expected_document_sha = state.get("request_document_sha256")
    require(valid_sha(expected_document_sha)
            and expected_document_sha == approval.get("request_document_sha256")
            and expected_document_sha == sha256_file(request_document),
            "request document is not the reviewed approved file")
    require(approval.get("review_status") == "PASS"
            and valid_sha(approval.get("review_response_sha256")),
            "cross-family PASS is not pinned for the action")
    require(approval.get("other_mainline_server_action_running_user_confirmed") is False,
            "other-mainline idle confirmation differs")
    minutes = approval.get(
        "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed")
    minimum = QUIET_WINDOW_MINUTES[action]
    require(type(minutes) is int and minutes >= minimum,
            "quiet-window confirmation is below %d minutes" % minimum)

    city = entry.get("active_city")
    cities = entry.get("map_recheck_cities")
    require(isinstance(cities, dict) and tuple(cities) == CITY_ORDER,
            "map city registry/order differs")
    if action == "stat-report-upload":
        require(city is None, "stat upload must not bind a city")
        require(state.get("result_status") != "PASS",
                "accepted stat report is already uploaded")
    elif action == "map-recheck":
        require(entry["actions"]["stat-report-upload"].get("result_status") == "PASS",
                "accepted stat report is not uploaded")
        require(city == approval.get("city") == first_pending_city(cities),
                "map city is not the first non-PASS city")
        require(city in CITY and cities[city]["status"] in {"NOT_STARTED", "RETRY_APPROVED"},
                "map city status cannot be started")
    else:
        require(city == approval.get("city") and city in CITY, "readback city differs")
        row = cities[city]
        expected_remote = "%s/runs/map_recheck_v4_%s_attempt%d/report.json" % (
            WORK, city, row.get("map_attempt_number", 0))
        require(row.get("status") == "PASS" and valid_sha(row.get("report_sha256"))
                and type(row.get("map_attempt_number")) is int
                and row["map_attempt_number"] > 0
                and row.get("report_remote_path") == expected_remote,
                "readback city lacks a pinned PASS report")
    return entry, state, attempt, city


def validate_inputs(v3):
    v3.validate_runtime()
    values = {
        "frozen_transport": v3.validate_plain_file(FROZEN_TRANSPORT,
                                                    FROZEN_TRANSPORT_SHA256,
                                                    MAX_SCRIPT_BYTES),
        "runner": v3.validate_plain_file(Path(__file__), max_bytes=MAX_SCRIPT_BYTES),
        "stat_report": v3.validate_plain_file(STAT_REPORT, STAT_REPORT_SHA256, 2 << 20),
    }
    require(values["stat_report"]["size_bytes"] == STAT_REPORT_BYTES,
            "accepted stat report byte count differs")
    for name, (path, expected) in SCRIPTS.items():
        values[name] = v3.validate_plain_file(path, expected, MAX_SCRIPT_BYTES)
    for city, row in CITY.items():
        item = v3.validate_plain_file(row["request"], row["request_sha256"], 2 << 20)
        require(item["size_bytes"] == row["request_bytes"], "map request byte count differs")
        values["map_request_" + city] = item
    return values


def remote_bash(timeout_seconds, arguments=()):
    require(all(re.fullmatch(r"[0-9a-z_]+|[1-9][0-9]*|[0-9a-f]{64}", str(item))
                for item in arguments), "unsafe fixed bash argument")
    suffix = "" if not arguments else " -- " + " ".join(str(item) for item in arguments)
    return (
        "/usr/bin/nice -n 19 /usr/bin/timeout -k 5 %d /usr/bin/env -i "
        "PATH=/usr/bin:/bin HOME=%s/tmp/home LANG=C.UTF-8 LC_ALL=C.UTF-8 "
        "TMPDIR=%s/tmp/t /bin/bash --noprofile --norc -s%s"
        % (timeout_seconds, WORK, WORK, suffix)
    )


def step_ok(step):
    return (step["returncode"] == 0 and step["transport_error"] is None
            and step["stream_complete"] is True)


def record_path(action, attempt):
    return PREP / (RECORD_PREFIX[action] + str(attempt))


def write_execution_method(v3, record, action):
    v3.write_json_new(record / "EXECUTION_METHOD_REQUIRED.json", {
        "schema": "skillformer_host_execution_method_requirement_v1",
        "action": action,
        "sandbox_permissions_required": "require_escalated",
        "escalation_scope": "exact runner command only",
        "gate_open_and_close_escalated": False,
        "host_confirmation_visible": "must be recorded by the caller; runner cannot determine it",
        "private_key_path_recorded": False,
    })


def write_summary(v3, record, action, status, inputs, steps, result=None):
    v3.write_json_new(record / "SUMMARY.json", {
        "schema": "skillformer_scaleout_evidence_runner_summary_v2",
        "action": action, "status": status,
        "runtime": {"executable": sys.executable,
                    "implementation": platform.python_implementation(),
                    "version": platform.python_version()},
        "runner_sha256": sha256_file(Path(__file__)), "inputs": inputs,
        "steps": [{"name": row["name"], "returncode": row["returncode"],
                   "transport_error": row["transport_error"],
                   "stream_complete": row["stream_complete"]} for row in steps],
        "result": result, "shell": False, "retry_performed": False,
        "automatic_cleanup_performed": False, "private_key_path_recorded": False,
        "server_action_requires_host_network_escalation": True,
        "recorded_at_utc": v3.utc_now(),
    })


def stat_report_upload(v3):
    _, _, attempt, _ = require_policy("stat-report-upload")
    inputs = validate_inputs(v3)
    record = v3.make_record(record_path("stat-report-upload", attempt))
    write_execution_method(v3, record, "stat-report-upload")
    steps, status, result = [], "FAILED_BEFORE_PREPARE", None
    try:
        args = (attempt,)
        step = v3.run_step(record, "001_prepare", v3.ssh_argv(remote_bash(180, args)), 240,
                           *SCRIPTS["stat_prepare"])
        steps.append(step)
        if not step_ok(step):
            status = "PREPARE_FAILED_NO_RETRY_NO_CLEANUP"
            return 2
        remote_path = (WORK + "/evidence/full_stat_v3_attempt3_upload_attempt%d/"
                       "stat_report.json" % attempt)
        remote_partial = v3.HOST + ":" + remote_path + ".partial"
        step = v3.run_step(record, "002_scp_report",
                           [v3.SCP] + v3.SCP_OPTIONS + [STAT_REPORT, remote_partial], 300)
        steps.append(step)
        if step["returncode"] != 0 or step["transport_error"] is not None:
            status = "SCP_FAILED_PARTIAL_PRESERVED_NO_RETRY"
            return 2
        step = v3.run_step(record, "003_finalize", v3.ssh_argv(remote_bash(180, args)), 240,
                           *SCRIPTS["stat_finalize"])
        steps.append(step)
        if not step_ok(step):
            status = "FINALIZE_FAILED_PARTIAL_PRESERVED_NO_RETRY"
            return 2
        status = "FINALIZE_RETURNED_PENDING_LOCAL_VALIDATION"
        raw = Path(step["stdout_path"]).read_bytes()
        require((b"sha256=" + STAT_REPORT_SHA256.encode("ascii")) in raw
                and (b"bytes=" + str(STAT_REPORT_BYTES).encode("ascii")) in raw
                and b"mode=400 nlink=1" in raw
                and (b"attempt=" + str(attempt).encode("ascii")) in raw,
                "finalize readback does not prove attempt/SHA/bytes/mode/nlink")
        result = {"remote_path": remote_path, "remote_sha256": STAT_REPORT_SHA256,
                  "local_sha256": sha256_file(STAT_REPORT),
                  "bytes": STAT_REPORT_BYTES, "mode": "400", "hard_links": 1}
        status = "TRANSPORT_PASS_PENDING_REQUEST_ACCEPTANCE"
        return 0
    finally:
        write_summary(v3, record, "stat-report-upload", status, inputs, steps, result)


def parse_map_summary(raw, city):
    require(len(raw) <= 1 << 20, "map transport summary exceeds cap")
    value = json.loads(raw)
    row = CITY[city]
    require(value.get("schema") == "skillformer_map_recheck_transport_summary_v2"
            and value.get("city") == city
            and value.get("parent_log") == row["parent_log"]
            and value.get("aligned_by_precommitted_rule") is True
            and value.get("supervisor_status") == "completed"
            and value.get("retry_performed") is False,
            "map transport summary identity/verdict differs")
    limits = value.get("limits", {})
    expected_read = row["shard_bytes"] + row["map_bytes"] + 2147483648
    expected_rchar = 4 * (row["shard_bytes"] + row["map_bytes"]) + 536870912
    require(limits.get("read_bytes") == expected_read
            and limits.get("rchar") == expected_rchar
            and limits.get("output_bytes") == 67108864,
            "map supervisor limits differ")
    totals = value.get("final_cumulative", {})
    require(type(totals.get("read_bytes")) is int and totals["read_bytes"] <= expected_read
            and type(totals.get("rchar")) is int and totals["rchar"] <= expected_rchar,
            "map final read resources exceed limits")
    require(value.get("final_output_bytes") == 0
            and value.get("visible_output_root_exists") is False
            and value.get("fsize_bytes") == FSIZE_BYTES,
            "map visible-output/fsize accounting differs")
    sizes = value.get("artifact_sizes")
    require(isinstance(sizes, dict) and set(sizes) == {
        "report_bytes", "stdout_bytes", "stderr_bytes"},
        "map artifact-size record differs")
    require(all(type(size) is int and 0 <= size <= FSIZE_BYTES for size in sizes.values())
            and sizes["report_bytes"] == value.get("report_bytes")
            and sizes["stderr_bytes"] == 0,
            "map artifact sizes exceed fsize or disagree")
    expected_remote = "%s/runs/map_recheck_v4_%s_attempt%s/report.json" % (
        WORK, city, value.get("map_attempt_number", ""))
    # The shell does not add a separate map_attempt_number field.  Derive the
    # accepted suffix from the fixed remote path and validate its shape here.
    remote_path = value.get("report_remote_path")
    require(isinstance(remote_path, str)
            and re.fullmatch(re.escape(WORK + "/runs/map_recheck_v4_" + city + "_attempt")
                             + r"[1-9][0-9]*/report\.json", remote_path) is not None,
            "map report remote path differs")
    require(valid_sha(value.get("report_sha256")) and valid_sha(value.get("receipt_sha256")),
            "map report/receipt SHA is absent")
    return value


def map_recheck(v3):
    _, _, attempt, city = require_policy("map-recheck")
    inputs = validate_inputs(v3)
    row = CITY[city]
    record = v3.make_record(record_path("map-recheck", attempt))
    write_execution_method(v3, record, "map-recheck")
    steps, status, result = [], "FAILED_BEFORE_PREPARE", None
    try:
        args = (city, attempt)
        step = v3.run_step(record, "001_prepare", v3.ssh_argv(remote_bash(180, args)), 240,
                           *SCRIPTS["map_prepare"])
        steps.append(step)
        if not step_ok(step):
            status = "MAP_PREPARE_FAILED_NO_RETRY_NO_CLEANUP"
            return 2
        remote = (v3.HOST + ":" + WORK + "/runs/map_recheck_v4_%s_attempt%d/"
                  "request.json.partial" % (city, attempt))
        step = v3.run_step(record, "002_scp_request",
                           [v3.SCP] + v3.SCP_OPTIONS + [row["request"], remote], 300)
        steps.append(step)
        if step["returncode"] != 0 or step["transport_error"] is not None:
            status = "MAP_REQUEST_SCP_FAILED_PARTIAL_PRESERVED_NO_RETRY"
            return 2
        step = v3.run_step(record, "003_execute", v3.ssh_argv(remote_bash(1080, args)), 1200,
                           *SCRIPTS["map_execute"])
        steps.append(step)
        if not step_ok(step):
            status = "MAP_EXECUTION_FAILED_RUN_PRESERVED_NO_RETRY"
            return 2
        status = "MAP_EXECUTION_RETURNED_PENDING_LOCAL_SUMMARY_PARSE"
        result = parse_map_summary(Path(step["stdout_path"]).read_bytes(), city)
        expected_remote = "%s/runs/map_recheck_v4_%s_attempt%d/report.json" % (
            WORK, city, attempt)
        require(result["report_remote_path"] == expected_remote,
                "map report path does not match the active attempt")
        status = "MAP_ENGINEERING_GATE_PASS_PENDING_REQUEST_ACCEPTANCE"
        return 0
    finally:
        write_summary(v3, record, "map-recheck", status, inputs, steps, result)


def parse_readback(raw, city, expected_sha):
    first_end = raw.find(b"\n")
    second_end = raw.find(b"\n", first_end + 1)
    require(first_end > 0 and second_end > first_end, "readback framing is incomplete")
    preflight = raw[:first_end]
    match = PREFLIGHT.fullmatch(preflight)
    require(match is not None, "readback preflight framing differs")
    load1, memory, some, full = (float(match.group(1)), int(match.group(2)),
                                 float(match.group(3)), float(match.group(4)))
    require(load1 <= 24.0 and memory >= 8388608 and some <= 10.0 and full <= 5.0,
            "readback preflight exceeds a fixed threshold")
    header = raw[first_end + 1:second_end].decode("ascii").split()
    require(len(header) == 3 and header[0] == "SKILLFORMER_REPORT_V1"
            and header[1] == expected_sha and header[2].isdigit(),
            "readback report header differs")
    report_raw = raw[second_end + 1:]
    require(len(report_raw) == int(header[2]) and len(report_raw) <= 4 << 20,
            "readback report byte count differs")
    local_sha = hashlib.sha256(report_raw).hexdigest()
    require(local_sha == expected_sha, "transported report SHA differs")
    report = json.loads(report_raw)
    require(report.get("schema") == "skillformer_server_parent_map_report_v4"
            and report.get("city") == city and report.get("role") == "D0"
            and report.get("parent_log") == CITY[city]["parent_log"]
            and report.get("aligned_by_precommitted_rule") is True
            and report.get("future_target_or_label_read") is False
            and report.get("directory_listing") is False,
            "readback report identity/scope/verdict differs")
    return {"city": city, "server_sha256": header[1],
            "transported_report_sha256": local_sha, "local_recomputed_sha256": local_sha,
            "triple_sha_equal": True, "report_bytes": len(report_raw),
            "preflight": {"load1": load1, "mem_available_kib": memory,
                          "io_some_avg60": some, "io_full_avg60": full}}


def map_reports_readback(v3):
    entry, _, attempt, city = require_policy("map-reports-readback")
    inputs = validate_inputs(v3)
    pinned = entry["map_recheck_cities"][city]
    map_attempt = pinned["map_attempt_number"]
    expected_sha = pinned["report_sha256"]
    record = v3.make_record(record_path("map-reports-readback", attempt))
    write_execution_method(v3, record, "map-reports-readback")
    steps, status, result = [], "FAILED_BEFORE_READBACK", None
    try:
        args = (city, map_attempt, expected_sha)
        step = v3.run_step(record, "001_readback", v3.ssh_argv(remote_bash(180, args)), 240,
                           *SCRIPTS["map_readback"])
        steps.append(step)
        if not step_ok(step):
            status = "MAP_REPORT_READBACK_FAILED_NO_RETRY_NO_CLEANUP"
            return 2
        status = "MAP_REPORT_READBACK_RETURNED_PENDING_LOCAL_PARSE"
        result = parse_readback(Path(step["stdout_path"]).read_bytes(), city, expected_sha)
        status = "MAP_REPORT_TRIPLE_SHA_PASS_PENDING_REQUEST_ACCEPTANCE"
        return 0
    finally:
        write_summary(v3, record, "map-reports-readback", status, inputs, steps, result)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    transport = None
    try:
        require(len(argv) == 1 and argv[0] in ACTION_TRUE_SWITCHES,
                "usage: scaleout_evidence_runner_v2.py "
                "stat-report-upload|map-recheck|map-reports-readback")
        transport = load_transport()
        return {"stat-report-upload": stat_report_upload,
                "map-recheck": map_recheck,
                "map-reports-readback": map_reports_readback}[argv[0]](transport)
    except Exception as exc:
        expected = isinstance(exc, (Refused, OSError, ValueError, KeyError, TypeError,
                                    json.JSONDecodeError, ImportError, AttributeError))
        if transport is not None:
            expected = expected or isinstance(exc, transport.Refused)
        if not expected:
            raise
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
