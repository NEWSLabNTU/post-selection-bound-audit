"""Shell-free local runner v2 for post-091 tool upload and metadata stat.

The three actions are independently policy-gated.  SSH scripts are streamed as
raw bytes to ``bash -s`` and SCP receives direct argv with ``shell=False``.
There is no retry or automatic cleanup path.  The full-stat evidence directory
is selected by a positive attempt number bound in the policy.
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
PREP = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
        "local_engineering_batch3" / "POST_REVIEW_091_SCALEOUT_PREPARATION_20261031")
POLICY = HANDOFF / "config" / "execution_policy.json"
POLICY_ENTRY = "post_review_091_scaleout_preparation_20261031"
REQUEST_DOCUMENT = PREP / "SCALEOUT_FULL_STAT_ACTION3_EXECUTION_REQUEST_V2.md"
V3_RUNNER = TOOLS / "first_d0_server_request_runner_v3.py"
V3_RUNNER_SHA256 = "2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87"
HELPER = TOOLS / "formal_frozen_parents_v1.py"
HELPER_SHA256 = "fd4dd9f0fa9abf2055d28f546df89542a57c521929e394d96514f893cc2f7377"
STAT_TOOL = TOOLS / "stat_parent_shards_v3.py"
STAT_TOOL_SHA256 = "19f4238a5b6e62d0206ce92bd97e068b37063ab39e493c89f59ebc1974e66009"
MAP_TOOL = TOOLS / "verify_server_parent_map_v4.py"
MAP_TOOL_SHA256 = "3d49d6ca618cb8552ef1d5508ab843d06ab442139324c8eafee33103bf4b4368"
STAT_REQUEST = PREP / "FULL_STAT_REQUEST_V3_20261031.json"
STAT_REQUEST_SHA256 = "098d537442ecb117abe9461a546e59bff1049a0f552d6a4aebd6374c22c01647"
SCRIPTS = {
    "tools_prepare": (PREP / "scaleout_tools_upload_prepare_v1.sh",
                      "bdb9ea1f13be8939da1257b076c17fb553d3fcdcc7792f871238ad03e36e4618"),
    "tools_finalize": (PREP / "scaleout_tools_upload_finalize_v1.sh",
                       "408185af5160ef49b2344389bdd9de914a372dc2f44bd8cba6f878f3ed15534c"),
    "request_prepare": (PREP / "full_stat_request_upload_prepare_v1.sh",
                        "b26847054555c85b22b35ae4a41baa09c31b0434a9ec9ef1f244ebd13401794f"),
    "request_finalize": (PREP / "full_stat_request_upload_finalize_v1.sh",
                         "b317e84ad0a69bc0e6dae97791bb76a77e591b068aa3da5618874b86e9390972"),
    "stat": (PREP / "full_stat_execute_v1.sh",
             "114d7d687a47ca1cf666f69e4f0e066f55caf87766f73245e658c7487cc8bffe"),
}
WORK = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1"
REMOTE_TOOLS_PARTIAL = WORK + "/code/aris-handoff/tools_post091_v1.partial"
REMOTE_REQUEST_PARTIAL = WORK + "/requests/full_stat_v3_20261031.partial"
TOOLS_UPLOAD_RECORD = PREP / "SCALEOUT_TOOLS_UPLOAD_V1_ATTEMPT1"
REQUEST_UPLOAD_RECORD = PREP / "FULL_STAT_REQUEST_UPLOAD_V1_ATTEMPT1"
FULL_STAT_ATTEMPT_FIELD = "full_stat_attempt_number"
REVIEW_091_SHA256 = "f6614f42a9452441b2a97a5c60bc740f4ac12ff4351b7022d8424029691973b2"
SHA = re.compile(r"[0-9a-f]{64}")
MAX_SCRIPT_BYTES = 256 * 1024
MAX_REQUEST_BYTES = 16 << 20
TOOLS_REMOTE_RUNNER = (
    "/usr/bin/nice -n 19 /usr/bin/timeout -k 5 180 /usr/bin/env -i "
    "PATH=/usr/bin:/bin HOME=" + WORK + "/tmp/home LANG=C.UTF-8 LC_ALL=C.UTF-8 "
    "TMPDIR=" + WORK + "/tmp/t /bin/bash --noprofile --norc -s"
)
REQUEST_REMOTE_RUNNER = TOOLS_REMOTE_RUNNER
STAT_REMOTE_RUNNER = (
    "/usr/bin/nice -n 19 /usr/bin/timeout -k 5 900 /usr/bin/env -i "
    "PATH=/usr/bin:/bin HOME=" + WORK + "/tmp/home LANG=C.UTF-8 LC_ALL=C.UTF-8 "
    "TMPDIR=" + WORK + "/tmp/t PYTHONDONTWRITEBYTECODE=1 "
    "/bin/bash --noprofile --norc -s"
)


def require(condition, message):
    if not condition:
        raise Refused(message)


def sha256_file(path):
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("utf-8")


def load_frozen_v3():
    require(V3_RUNNER.is_file() and not V3_RUNNER.is_symlink(), "frozen v3 runner is unavailable")
    require(sha256_file(V3_RUNNER) == V3_RUNNER_SHA256, "frozen v3 runner SHA-256 differs")
    spec = importlib.util.spec_from_file_location("skillformer_v3_for_scaleout", V3_RUNNER)
    require(spec is not None and spec.loader is not None, "cannot load frozen v3 runner")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def read_policy():
    with open(POLICY, "r", encoding="utf-8") as handle:
        return json.load(handle)


def valid_sha(value):
    return isinstance(value, str) and SHA.fullmatch(value) is not None


def require_policy(action):
    entry = read_policy().get(POLICY_ENTRY, {})
    require(entry.get("review_091_response_sha256") == REVIEW_091_SHA256,
            "review 091 PASS is not pinned")
    require(entry.get("claude_review_status") == "PASS", "prepared package lacks Claude PASS")
    require(entry.get("runner_action_execution_authorized") is True,
            "runner action is not authorized")
    require(valid_sha(entry.get("approved_runner_sha256"))
            and entry["approved_runner_sha256"] == sha256_file(Path(__file__)),
            "runner bytes are not approved")
    require(valid_sha(entry.get("approved_request_document_sha256"))
            and entry["approved_request_document_sha256"] ==
            entry.get("reviewed_request_document_sha256") == sha256_file(REQUEST_DOCUMENT),
            "request document bytes are not approved and reviewed")
    expected = {"approved_helper_sha256": HELPER_SHA256,
                "approved_stat_tool_sha256": STAT_TOOL_SHA256,
                "approved_map_tool_sha256": MAP_TOOL_SHA256,
                "approved_full_stat_request_sha256": STAT_REQUEST_SHA256}
    for field, value in expected.items():
        require(entry.get(field) == value, "policy binding differs: " + field)
    for key, (_, value) in SCRIPTS.items():
        require(entry.get("approved_" + key + "_sha256") == value,
                "policy script binding differs: " + key)
    require(entry.get("server_connection_authorized") is True,
            "server connection is not authorized")
    require(entry.get("formal_extraction_authorized") is False
            and entry.get("real_data_content_read_authorized") is False
            and entry.get("map_content_read_authorized") is False
            and entry.get("mini_read_authorized") is False
            and entry.get("installation_authorized") is False
            and entry.get("gpu_authorized") is False
            and entry.get("loader_execution_authorized") is False
            and entry.get("model_execution_authorized") is False
            and entry.get("scientific_analysis_authorized") is False,
            "authorization is broader than metadata stat preparation")
    if action == "tools-upload":
        require(entry.get("tools_upload_authorized") is True
                and entry.get("stat_request_upload_authorized") is False
                and entry.get("full_stat_execution_authorized") is False
                and entry.get("server_write_authorized") is True
                and entry.get("metadata_identity_read_authorized") is False,
                "tools-upload authorization differs")
    elif action == "stat-request-upload":
        require(entry.get("tools_upload_authorized") is False
                and entry.get("stat_request_upload_authorized") is True
                and entry.get("full_stat_execution_authorized") is False
                and entry.get("server_write_authorized") is True
                and entry.get("metadata_identity_read_authorized") is False,
                "stat-request-upload authorization differs")
    elif action == "full-stat":
        require(entry.get("tools_upload_authorized") is False
                and entry.get("stat_request_upload_authorized") is False
                and entry.get("full_stat_execution_authorized") is True
                and entry.get("server_write_authorized") is False
                and entry.get("metadata_identity_read_authorized") is True
                and entry.get("tools_upload_status") == "PASS"
                and entry.get("stat_request_upload_status") == "PASS",
                "full-stat authorization or prerequisites differ")
    else:
        raise Refused("unknown action")
    return entry


def full_stat_record(entry):
    attempt = entry.get(FULL_STAT_ATTEMPT_FIELD)
    require(isinstance(attempt, int) and not isinstance(attempt, bool) and attempt > 0,
            "full-stat attempt number must be a positive integer")
    record = PREP / ("FULL_STAT_EXECUTE_V2_ATTEMPT%d" % attempt)
    require(not record.exists() and not record.is_symlink(),
            "full-stat attempt record already exists")
    return record


def validate_inputs(v3):
    v3.validate_runtime()
    inputs = {
        "frozen_v3_runner": v3.validate_plain_file(V3_RUNNER, V3_RUNNER_SHA256),
        "helper": v3.validate_plain_file(HELPER, HELPER_SHA256, MAX_SCRIPT_BYTES),
        "stat_tool": v3.validate_plain_file(STAT_TOOL, STAT_TOOL_SHA256, MAX_SCRIPT_BYTES),
        "map_tool": v3.validate_plain_file(MAP_TOOL, MAP_TOOL_SHA256, MAX_SCRIPT_BYTES),
        "stat_request": v3.validate_plain_file(STAT_REQUEST, STAT_REQUEST_SHA256, MAX_REQUEST_BYTES),
    }
    for key, (path, expected) in SCRIPTS.items():
        inputs[key] = v3.validate_plain_file(path, expected, MAX_SCRIPT_BYTES)
    inputs["request_document"] = v3.validate_plain_file(REQUEST_DOCUMENT, max_bytes=1 << 20)
    return inputs


def step_ok(step):
    return (step["returncode"] == 0 and step["transport_error"] is None
            and step["stream_complete"] is True)


def write_summary(v3, record, schema, action, status, inputs, steps, report=None):
    v3.write_json_new(record / "SUMMARY.json", {
        "schema": schema, "action": action, "status": status,
        "runtime": {"executable": sys.executable,
                    "implementation": platform.python_implementation(),
                    "version": platform.python_version()},
        "runner": v3.validate_plain_file(Path(__file__)), "inputs": inputs,
        "steps": [{"name": row["name"], "returncode": row["returncode"],
                   "transport_error": row["transport_error"],
                   "stream_complete": row["stream_complete"]} for row in steps],
        "report_summary": report, "shell": False, "retry_performed": False,
        "automatic_cleanup_performed": False, "private_key_path_recorded": False,
        "recorded_at_utc": v3.utc_now(),
    })


def tools_upload(v3):
    require_policy("tools-upload")
    inputs = validate_inputs(v3)
    record = v3.make_record(TOOLS_UPLOAD_RECORD)
    steps, status = [], "FAILED_BEFORE_REMOTE_PREPARE"
    try:
        step = v3.run_step(record, "001_tools_prepare", v3.ssh_argv(TOOLS_REMOTE_RUNNER), 240,
                           *SCRIPTS["tools_prepare"])
        steps.append(step)
        if not step_ok(step):
            status = "TOOLS_PREPARE_FAILED_NO_RETRY"
            return 2
        uploads = ((HELPER, "formal_frozen_parents_v1.py"),
                   (STAT_TOOL, "stat_parent_shards_v3.py"),
                   (MAP_TOOL, "verify_server_parent_map_v4.py"))
        for index, (source, name) in enumerate(uploads, 2):
            target = v3.HOST + ":" + REMOTE_TOOLS_PARTIAL + "/" + name + ".partial"
            step = v3.run_step(record, "%03d_scp_%s" % (index, name),
                               [v3.SCP] + v3.SCP_OPTIONS + [source, target], 240)
            steps.append(step)
            if step["returncode"] != 0 or step["transport_error"] is not None:
                status = "TOOLS_SCP_FAILED_PARTIAL_PRESERVED_NO_RETRY"
                return 2
        step = v3.run_step(record, "005_tools_finalize", v3.ssh_argv(TOOLS_REMOTE_RUNNER), 240,
                           *SCRIPTS["tools_finalize"])
        steps.append(step)
        if not step_ok(step):
            status = "TOOLS_FINALIZE_FAILED_PARTIAL_PRESERVED_NO_RETRY"
            return 2
        status = "TRANSPORT_PASS_REQUIRES_REQUEST_ACCEPTANCE"
        return 0
    finally:
        write_summary(v3, record, "skillformer_scaleout_tools_upload_runner_summary_v1",
                      "tools-upload", status, inputs, steps)


def request_upload(v3):
    require_policy("stat-request-upload")
    inputs = validate_inputs(v3)
    record = v3.make_record(REQUEST_UPLOAD_RECORD)
    steps, status = [], "FAILED_BEFORE_REMOTE_PREPARE"
    try:
        step = v3.run_step(record, "001_request_prepare", v3.ssh_argv(REQUEST_REMOTE_RUNNER), 240,
                           *SCRIPTS["request_prepare"])
        steps.append(step)
        if not step_ok(step):
            status = "REQUEST_PREPARE_FAILED_NO_RETRY"
            return 2
        target = v3.HOST + ":" + REMOTE_REQUEST_PARTIAL + "/request.json.partial"
        step = v3.run_step(record, "002_scp_request",
                           [v3.SCP] + v3.SCP_OPTIONS + [STAT_REQUEST, target], 300)
        steps.append(step)
        if step["returncode"] != 0 or step["transport_error"] is not None:
            status = "REQUEST_SCP_FAILED_PARTIAL_PRESERVED_NO_RETRY"
            return 2
        step = v3.run_step(record, "003_request_finalize", v3.ssh_argv(REQUEST_REMOTE_RUNNER), 240,
                           *SCRIPTS["request_finalize"])
        steps.append(step)
        if not step_ok(step):
            status = "REQUEST_FINALIZE_FAILED_PARTIAL_PRESERVED_NO_RETRY"
            return 2
        status = "TRANSPORT_PASS_REQUIRES_REQUEST_ACCEPTANCE"
        return 0
    finally:
        write_summary(v3, record, "skillformer_full_stat_request_upload_runner_summary_v1",
                      "stat-request-upload", status, inputs, steps)


def validate_stat_report(raw):
    require(len(raw) <= 32 << 20, "returned stat report exceeds local acceptance cap")
    report = json.loads(raw)
    require(canonical(report) == raw, "returned stat report is not canonical JSON")
    request = json.loads(STAT_REQUEST.read_bytes())
    require(report.get("schema") == "skillformer_parent_shard_stat_report_v3"
            and report.get("contract_id") == "SF-OBS-BOUNDARY-20261026-v1"
            and report.get("request_sha256") == STAT_REQUEST_SHA256
            and report.get("script_sha256") == STAT_TOOL_SHA256
            and report.get("parents_csv") == request["parents_csv"]
            and report.get("db_file_count") == 3295
            and len(report.get("parents", [])) == 352
            and len(report.get("map_files", [])) == 4
            and report.get("data_opened") is False
            and report.get("map_content_opened") is False
            and report.get("directory_listed") is False,
            "returned stat report identity/scope/counts differ")
    expected_parents = {row["parent_log"]: row for row in request["parents"]}
    actual_parents = {row.get("parent_log"): row for row in report["parents"]}
    require(set(actual_parents) == set(expected_parents), "returned stat parent set differs")
    for parent, expected in expected_parents.items():
        actual = actual_parents[parent]
        require(actual.get("role") == expected["role"]
                and actual.get("archive") == expected["archive"]
                and actual.get("city") == expected["city"]
                and actual.get("shard_count") == expected["expected_shard_count"]
                and actual.get("total_size_bytes") == expected["expected_total_size_bytes"],
                "returned stat parent identity differs")
        expected_files = {row["path"]: row["expected_size_bytes"] for row in expected["db_files"]}
        actual_files = {row.get("path"): row.get("size_bytes") for row in actual.get("db_files", [])}
        require(actual_files == expected_files, "returned DB path/size set differs")
    expected_maps = {(row["location"], row["version"]): row for row in request["map_files"]}
    actual_maps = {(row.get("location"), row.get("version")): row for row in report["map_files"]}
    require(set(actual_maps) == set(expected_maps), "returned map set differs")
    for key, expected in expected_maps.items():
        actual = actual_maps[key]
        require(actual.get("path") == expected["path"]
                and actual.get("size_bytes") == expected["expected_size_bytes"]
                and actual.get("approved_sha256") == expected["approved_sha256"]
                and actual.get("sha256_recomputed_this_run") is False,
                "returned map identity differs")
    return {"parents": 352, "db_files": 3295, "map_files": 4,
            "db_total_size_bytes": report["db_total_size_bytes"],
            "data_opened": False, "map_content_opened": False,
            "directory_listed": False}


def full_stat(v3):
    entry = require_policy("full-stat")
    inputs = validate_inputs(v3)
    record = v3.make_record(full_stat_record(entry))
    step = v3.run_step(record, "001_full_stat", v3.ssh_argv(STAT_REMOTE_RUNNER), 960,
                       *SCRIPTS["stat"])
    steps, report = [step], None
    if step_ok(step):
        try:
            report = validate_stat_report(Path(step["stdout_path"]).read_bytes())
            status = "REMOTE_REPORT_FIXED_PATH_GATE_PASS_PENDING_REQUEST_ACCEPTANCE"
        except (OSError, ValueError, KeyError, TypeError, Refused, json.JSONDecodeError) as exc:
            status = "REMOTE_EXIT_ZERO_BUT_REPORT_INVALID_NO_RETRY"
            report = {"parse_error": "%s: %s" % (type(exc).__name__, exc)}
    elif step["returncode"] == 255 or step["transport_error"] is not None:
        status = "SSH_OR_TRANSPORT_FAILED_REMOTE_STATE_INDETERMINATE_NO_RETRY"
    else:
        status = "REMOTE_STAT_FAILED_NO_RETRY"
    write_summary(v3, record, "skillformer_full_stat_runner_summary_v2",
                  "full-stat", status, inputs, steps, report)
    return 0 if status == "REMOTE_REPORT_FIXED_PATH_GATE_PASS_PENDING_REQUEST_ACCEPTANCE" else 2


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    v3 = None
    try:
        require(len(argv) == 1 and argv[0] in {"tools-upload", "stat-request-upload", "full-stat"},
                "usage: scaleout_server_request_runner_v2.py "
                "tools-upload|stat-request-upload|full-stat")
        v3 = load_frozen_v3()
        return {"tools-upload": tools_upload, "stat-request-upload": request_upload,
                "full-stat": full_stat}[argv[0]](v3)
    except Exception as exc:
        expected = isinstance(exc, (Refused, OSError, ValueError, KeyError, TypeError,
                                    json.JSONDecodeError, ImportError, AttributeError))
        if v3 is not None:
            expected = expected or isinstance(exc, v3.Refused)
        if not expected:
            raise
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
