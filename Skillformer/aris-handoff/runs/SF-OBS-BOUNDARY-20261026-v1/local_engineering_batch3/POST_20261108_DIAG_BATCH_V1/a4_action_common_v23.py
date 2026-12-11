"""Local plan and approval validation for one-shot A4 actions.

v16: stabilized A4 reruns under preregistration 0fa06289. One shared static bundle (stage v12),
then raw (launch, readback), then output_only (launch, readback). output_only launch requires the
registered terminal readback of this chain's raw task with ordinary COMPLETE on the same plan.
v17 (deployment review 1): training closure boundary v11 / run v11 / calibration v10 / prefix v2;
a task launch approval must contain the server-only prefix storage scope verbatim.
v18 (deployment re-review): closure boundary v12 / run v12 / calibration v11 / prefix v3; artifacts v3.
v19 (Codex review of fix2): closure boundary v13 / run v13 / calibration v12; artifacts v4, whose
LOG_SCOPE (required verbatim in readback approvals) names training/provenance.json.
v20 (Codex review of fix3): closure boundary v14 / run v14 / calibration v13; artifacts v5.
v23 (2026-11-08 diagnostic batch): this chain serves only the 18-run A4 stabilization diagnostic batch.
- Stage `diag_batch` (stage v17), the new bundle with trainer v6, native v4, recorder v1, boundary v15, run v15
  and the diagnostic gate.
- `task_config` checks the batch spec and every run's request and policy against the amendment's fixed grid,
  limits and recorder block.
- Batch caps on time, output and return.
- Readback approval scope `BATCH_EVIDENCE_SCOPE`; launch approval scope `batch_storage_scope`.
- Running alongside the other mainline's CL107 under the user's guarantee of 2026-11-08 ("另一主线的CL107训练是可以
  并行和共卡的...只要你不kill掉或者打断他的进程就可以了"): an approval may say an other-mainline GPU job runs only
  when the generic coexistence evidence validates, the server action is also confirmed, and the decision's
  sibling reply matches.
"""
from __future__ import annotations

import json
import math
import re
import sys
import types
from datetime import timedelta
from pathlib import Path, PurePosixPath

_LOCAL = Path(__file__).resolve().parent
sys.path[:0] = [str(_LOCAL), str(_LOCAL.parent / "POST_20261108_STABILIZED_DEPLOY_V1"),
                str(_LOCAL.parent / "POST_20261108_RAW_STAB_DIAG_V1"), str(_LOCAL.parent / "POST_20261106_SHARED_GPU_V1"),
                str(_LOCAL.parent / "POST_20261106_DETACHED_LAUNCH_V1"),
                str(_LOCAL.parents[3] / "tools")]

from a4_action_wire_v3 import (
    CONTRACT, FILE_CAP, PACKAGE_CAP, WIRE_CAP, WORK, canonical, digest, instant, now,
    read_file, require, timeouts,
)
from a4_remote_stage_v17 import REVIEWED, SHARED_KEYS as BATCH_SHARED_KEYS, SPEC_SCHEMA
import a4_action_common_v7 as previous
from a4_detached_process_v3 import times as detached_times
from formal_a4_calibration_plan_gate_v6 import PREREG_SHA, check_request, validate_raw_phase
from stabilization_artifacts_v6 import HEADS, prefix_storage_bytes
from a4_action_wire_v3 import GPU_OBSERVATION_CAP

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parents[3] / "tools"
LIVE_POLICY = TOOLS.parent / "config/execution_policy.json"
PROBE_PATH = HERE.parent / "POST_20261103_A4_EXEC_PREP_V1/a4_gpu_idle_probe_v1.py"
PROBE_SHA = "d518464441ed3b9c99bb0d9c30f04bb62f62fd2694e0bd0ec64f8b93aba4dc29"
VPN_METHOD = HERE.parent / "POST_20261103_D0B08_LOCAL_PREP_V1/D0B08_VPN_CHECK_METHOD_USER_VERBATIM_V2.md"
VPN_METHOD_SHA = "def3f8bafa3a742e638dd828045c9726f19bfee16f1d06f89d62b7f268e2d6b0"
GATE_WRITER_SHA = "febc3bd389309b985c5ae2b2811de5186733d2dcf0fa3c8755963a9cf94bd9a6"
TRANSPORT_SHA = "2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87"
COEXISTENCE_SHA = "c51cd450bf5b1386b23bb060ef62d7f42a248addcd10a1c43615d5a25fee1d75"
PLAN_SCHEMA = "skillformer_a4_detached_plan_v1"
APPROVAL_SCHEMA = "skillformer_a4_action_approval_v2"
ENTRY_SCHEMA = "skillformer_a4_detached_gate_entry_v1"
AUDIT_SCHEMA = "skillformer_a4_action_gate_audit_v1"
SUMMARY_SCHEMA = "skillformer_a4_detached_summary_v1"
RESULT_SCHEMA = "skillformer_a4_remote_result_v3"
HOLD = "read2-final-20261105-hold"
QUIET = "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"
RUNNING = "other_mainline_server_action_running_user_confirmed"
GPU_QUIET = "other_mainline_gpu_job_or_waiter_running_user_confirmed"
COEXISTENCE = (
    "coexistence_decision_path", "coexistence_decision_sha256", "coexistence_other_mainline_job_name",
    "coexistence_user_decision_verbatim", "coexistence_other_mainline_reply_sha256",
)
COMMON_AUTH = {"runner_action_execution_authorized", "server_connection_authorized"}
AUTH = {
    "upload": previous.AUTH["upload"],
    "task-launch": previous.AUTH["task"],
    "task-readback": COMMON_AUTH | {"server_task_evidence_read_authorized",
                                    "server_process_identity_read_authorized"},
}
ALL_AUTH = frozenset().union(previous.ALL_AUTH, *AUTH.values())
DEPLOY = HERE.parent / "POST_20261108_STABILIZED_DEPLOY_V1"
CHAIN = {
    "a4_action_common_v23.py": HERE, "a4_action_gate_v23.py": HERE, "a4_action_runner_v23.py": HERE,
    "a4_detached_remote_v15.py": HERE, "a4_detached_supervisor_v14.py": HERE, "stabilization_artifacts_v6.py": HERE,
    "a4_detached_accept_v14.py": HERE, "a4_remote_stage_v17.py": HERE,
    "a4_detached_supervisor_scan_v1.py": DEPLOY, "formal_a4_calibration_plan_gate_v6.py": DEPLOY,
}
SHARED = HERE.parent / "POST_20261106_SHARED_GPU_V1"
DETACHED = HERE.parent / "POST_20261106_DETACHED_LAUNCH_V1"
REMOTE_FILES = ("a4_action_remote_v7.py", "a4_action_wire_v3.py",
                 "a4_detached_process_v3.py", "a4_detached_supervisor_v14.py",
                 "a4_detached_supervisor_scan_v1.py", "stabilization_artifacts_v6.py")
HANDSHAKE_SECONDS = 300
LEGACY_RAW = "a4_raw_task_20261106_v1"
PROC_SCOPE = ("read /proc/<pid>/environ for all same-account processes; retain task matches, counts, "
              "and only pid, comm, ppid, starttime for excluded processes")
SIGNAL_SCOPE = "read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1"
UNKNOWN_SCOPE = "retain only pid, comm, ppid and starttime for unknown processes"
BUNDLE = "a4_diagb_bundle_1109"
TASKS = {"diag_batch": "a4_diagb_task_1109"}
READBACKS = {"diag_batch": "a4_diagb_readback_1109"}
STAGE = "diag_batch"
DIAG_ENTRY = "formal_diag_calibration_run_v1.py"
DIAG_PURPOSE = "A4_stabilization_diagnostic_batch"
VARIANT_RATES = {"B": 3e-4, "L": 1e-4, "Q": 3e-4}
RUN_GRID = {"%s%s%d" % (v.lower(), "raw" if h == "raw_waypoint" else "out", s): (v, h, s)
            for v in ("B", "L", "Q") for h in ("raw_waypoint", "output_only_frozen_D") for s in (1001, 1002, 1003)}
RUN_IDS = tuple(RUN_GRID)
UPDATES = 19200
RUN_LIMITS = {"seconds": 21600, "output_bytes": 46137344, "gpu_memory_cap_mib": 8192}  # 6 h: the user's ceiling
DIAGNOSTIC_BLOCK = {"recorder_byte_cap": 320 << 20, "diag_every": 100, "anomaly_norm": 100.0, "anomaly_gap": 10,
                    "snapshot_every": 960}
MAX_PARALLEL, POLL_SECONDS, MAX_ADMISSIONS = 3, 60, 5
MAX_BATCH_SECONDS = 72 * 3600  # user, 2026-11-09: "上限放宽到 72 小时（推荐）"
MAX_RUN_SECONDS = 6 * 3600  # user, 2026-11-09: "最多放宽到6小时（推荐）"
require(type(RUN_LIMITS["seconds"]) is int and 0 < RUN_LIMITS["seconds"] <= MAX_RUN_SECONDS, "run limit exceeds 6 h")
MAX_BATCH_OUTPUT_BYTES = 10 << 30
CHILD_LOG_BYTES = 1 << 20  # per stream and admission: stage v17 writes at most this (bounded copy plus its note)
POST_LOAD_WAITS_BYTES = 64 << 10  # run v15: at most 31 post-load observations, each well under 1 KiB
BATCH_METADATA_BYTES = 4 * (8 << 20)  # batch_state.json and batch_result.json, each with its atomic replacement
BATCH_WIRE_CAP = 512 << 20  # sanity round 3: a stable full run returns ~7-8 MB gzipped (~180 MB base64 for 18)
BATCH_READBACK_MIN = 64 << 20
SPEC_KEYS = {"schema", "status", "stage", "not_confirmatory", "per_task_user_execution_authorized", "module_root",
             "module_sha256", "plan", "predecessor", "reuse_conditions", "shared", "runs", "run_heads",
             "batch_output_dir", "max_parallel", "poll_seconds", "max_admissions", "a4_reuse_registration"}
A4_REUSE_TEXT = ("Pre-registered before the batch (user decision 2026-11-08, AMENDMENT_REQUEST.md): the seed-1001 "
                 "raw_waypoint and seed-1001 output_only_frozen_D runs of the candidate selected by amendment section "
                 "3.4 (gates and selection rule only, never head differences) serve as the two A4 calibration runs; U "
                 "follows the registered rule from their certified complete prefixes; disclosed in the paper.")
REUSE_SPEC = {"path": str(HERE.parent / "POST_20261108_STABILIZED_DEPLOY_V1/BINDINGS_V3/raw_task_spec.json"),
              "sha256": "a3b28a7d7fc65e9cef0b5176281c294c8e4be3837833864c504fc4534e2aa3cb"}


def _reuse_conditions():
    """The five codec-1 reuse entries of the reviewed raw task spec (the codec-1 reuse decision), carried as is."""
    raw = read_file(Path(REUSE_SPEC["path"]), 64 << 10)
    require(digest(raw) == REUSE_SPEC["sha256"], "reviewed raw task spec differs")
    conditions = json.loads(raw)["reuse_conditions"]
    require(isinstance(conditions, list) and [row["condition"] for row in conditions] == [1, 2, 3, 4, 5],
            "codec-1 reuse entries differ")
    return conditions


REUSE_CONDITIONS = _reuse_conditions()
BATCH_EVIDENCE_SCOPE = ("read, for each of the 18 diagnostic runs, training/completion.json, "
                        "training/gradient_norm_rescaled.jsonl, training/prefix/prefix_curve.json, "
                        "training/prefix/failure_record.json, a provenance summary computed from "
                        "training/provenance.json (record-ID lists replaced by count and SHA-256), "
                        "training/diagnostics/steps.jsonl, diagnostics.jsonl and TRUNCATED.json, the GPU observations "
                        "and child logs, within the approved caps; checkpoints and snapshots stay on the server")


def run_storage_bytes():
    """Every writer's own allowance for one run: the training output budget, the prefix allowance (two best-so-far
    checkpoints, curve, failure record: its replacement peak), the recorder cap (its peak), and per admission two
    bounded child logs, two GPU observations and the post-load wait log."""
    admission = 2 * CHILD_LOG_BYTES + 2 * GPU_OBSERVATION_CAP + POST_LOAD_WAITS_BYTES
    output = RUN_LIMITS["output_bytes"]
    return output + prefix_storage_bytes(output) + DIAGNOSTIC_BLOCK["recorder_byte_cap"] + MAX_ADMISSIONS * admission


def batch_output_bytes():
    return len(RUN_IDS) * run_storage_bytes() + BATCH_METADATA_BYTES


def batch_storage_scope(output_bytes):
    return ("server storage for the 18 diagnostic runs under the task root, at most %d bytes in total, the sum of "
            "every writer's own allowance: per run the training output budget (%d bytes), the prefix allowance (%d "
            "bytes: two best-so-far checkpoints, the curve and the failure record), the diagnostic recorder cap (%d "
            "bytes at peak), and per admission (at most %d) two child logs of at most %d bytes each, two GPU "
            "observations and the post-load wait log; plus the batch state and result files; nothing is deleted"
            % (output_bytes, RUN_LIMITS["output_bytes"], prefix_storage_bytes(RUN_LIMITS["output_bytes"]),
               DIAGNOSTIC_BLOCK["recorder_byte_cap"], MAX_ADMISSIONS, CHILD_LOG_BYTES))

ACTIVE = {"LAUNCHED", "LAUNCH_UNKNOWN", "RUNNING_BY_READBACK"}
RELEASE_OUTCOMES = {"COMPLETE", "FAILED", "GPU_INSUFFICIENT", "CHILD_HARD_KILLED",
                    "WATCHDOG_KILLED", "FAILED_CONFIRMED_BY_READBACK"}
BUNDLE_CONTROLS = {
    "freeze": "role_freeze.json", "parents": "parents.csv", "contract": "research_contract.md",
    "preregistration": "preregistration.json",
    "old_assets": "old_assets.json",
}
BUNDLE_MODELS = {key: "model_" + key + ".py" for key in ("utils", "fourier", "state", "codec")}
TASK_INPUTS = {"task_spec.json", "task_policy.json", "training_request.json"}
TRAINING_FILES = ("checkpoint.pt", "provenance.json", "completion.json")
GATE_OVERHEAD_SECONDS = 60
MAX_TASK_SECONDS = 24 * 3600  # Compiled ceiling, each approved action must set its own limit.
MAX_TASK_OUTPUT_BYTES = 48 << 20
SHA = re.compile(r"[0-9a-f]{64}")
ROOT_NAME = re.compile(r"a4_[a-z0-9][a-z0-9_]{0,46}")


def exact(value, keys, label):
    require(isinstance(value, dict) and set(value) == set(keys), label + " fields differ")


def valid_sha(value):
    return isinstance(value, str) and SHA.fullmatch(value) is not None


def sha(path, cap=FILE_CAP):
    return digest(read_file(Path(path).resolve(), cap))


def read_pin(pin, cap=FILE_CAP):
    exact(pin, {"path", "sha256"}, "pin")
    require(valid_sha(pin["sha256"]), "pin SHA malformed")
    raw = read_file(pin["path"], cap)
    require(digest(raw) == pin["sha256"], "pin SHA differs: " + Path(pin["path"]).name)
    return raw


def load_exact(path, expected, name):
    module = types.ModuleType(name)
    module.__file__ = str(path)
    raw = read_pin({"path": str(path), "sha256": expected})
    sys.modules[name] = module
    exec(compile(raw, str(path), "exec"), module.__dict__)
    return module


def json_pin(pin, cap=FILE_CAP, canonical_required=True):
    raw = read_pin(pin, cap)
    value = json.loads(raw)
    require(isinstance(value, dict) and (not canonical_required or canonical(value) == raw),
            "pin must bind canonical JSON: " + Path(pin["path"]).name)
    return value


def read_policy(path):
    raw = read_file(path, 16 << 20)
    value = json.loads(raw)
    require(isinstance(value, dict), "policy root differs")
    return value, digest(raw)


def chain_pins():
    return {**{name: sha(folder / name) for name, folder in CHAIN.items()},
            "a4_detached_process_v3.py": sha(DETACHED / "a4_detached_process_v3.py"),
            **{name: sha(SHARED / name) for name in (
                "a4_action_common_v7.py", "a4_action_runner_v7.py", "a4_action_remote_v7.py",
                "a4_action_common_v6.py", "a4_action_runner_v6.py", "a4_action_remote_v6.py",
                "a4_action_wire_v3.py")}}


def root_path(value):
    require(isinstance(value, str), "remote root absent")
    path = PurePosixPath(value)
    require(str(path.parent) == WORK and str(path) == value and ROOT_NAME.fullmatch(path.name),
            "remote root must be a unique child of our work root")
    return value


def entry_name(value):
    require(isinstance(value, str) and ROOT_NAME.fullmatch(value), "A4 policy entry name differs")
    return value


def file_name(value):
    require(isinstance(value, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,91}", value)
            and value.endswith((".py", ".json", ".csv", ".md")), "upload filename differs")


def path_for(root, name):
    return root + "/" + name


def bundle_pins():
    def folder(name):
        if name.startswith("a4_action_"):
            return SHARED
        if name == "a4_detached_process_v3.py":
            return DETACHED
        return DEPLOY if name == "a4_detached_supervisor_scan_v1.py" else HERE
    return {**REVIEWED, "a4_remote_stage_v17.py": sha(HERE / "a4_remote_stage_v17.py"),
            **{name: sha(folder(name) / name) for name in REMOTE_FILES}}


def file_shas(files):
    return {name: pin["sha256"] for name, pin in files.items()}


def bundle(files):
    reviewed = bundle_pins()
    required = set(reviewed) | set(BUNDLE_CONTROLS.values()) | set(BUNDLE_MODELS.values()) | {"phase_plan.json"}
    exact(files, required, "A4 static bundle")
    verify_files(files)
    require(all(files[name]["sha256"] == expected for name, expected in reviewed.items()),
            "A4 reviewed bundle module SHA differs")
    require(files["preregistration.json"]["sha256"] == PREREG_SHA, "diagnostic bundle preregistration pin differs")
    validate_raw_phase(json_pin(files["phase_plan.json"]))


def verify_files(files, *, max_files=64):
    require(isinstance(files, dict) and 0 < len(files) <= max_files, "upload file count differs")
    total = 0
    for name, pin in files.items():
        file_name(name)
        local = Path(pin["path"])
        require(local.is_relative_to(TOOLS.parents[1]) and local.suffix in {".py", ".json", ".csv", ".md"},
                "bundle sources must be local project code or metadata")
        total += len(read_pin(pin))
        require(total <= PACKAGE_CAP, "upload package exceeds cap")


def role_roots(roots):
    exact(roots, {"D0", "V0"}, "A4 role roots")
    for role, item in roots.items():
        exact(item, {"entry", "root", "manifests"}, "A4 role store")
        entry_name(item["entry"])
        require(item["root"].endswith("/" + role), "A4 role directory differs")
        root_path(str(PurePosixPath(item["root"]).parent))
        require(str(PurePosixPath(item["root"])) == item["root"], "A4 role root not normalized")
        exact(item["manifests"], {"inputs", "targets"}, "role manifest SHA")
        require(all(valid_sha(x) for x in item["manifests"].values()), "role manifest SHA differs")


def task_config(plan, *, ready=True):
    """Verify the diagnostic batch's exact spec, its 18 runs' requests and policies, and every remote path."""
    payload, root = plan["payload"], plan["remote_root"]
    exact(payload, {"stage", "bundle", "role_stores", "codec_task", "files"}, "batch payload")
    require(payload["stage"] == STAGE, "this action chain is limited to the diagnostic batch")
    b = payload["bundle"]
    exact(b, {"entry", "root", "files"}, "batch bundle link")
    entry_name(b["entry"])
    br = root_path(b["root"])
    require(b["entry"] == BUNDLE and br == path_for(WORK, BUNDLE) and br != root, "diagnostic bundle root differs")
    bundle(b["files"])
    role_roots(payload["role_stores"])
    files = payload["files"]
    expected_names = {"task_spec.json"} | {"policy_%s.json" % r for r in RUN_IDS} | {"request_%s.json" % r for r in RUN_IDS}
    exact(files, expected_names, "batch control files")
    verify_files(files, max_files=64)
    require(all(len(read_pin(item, 64 << 10)) <= 64 << 10 for item in files.values()), "batch control limit differs")
    spec = json_pin(files["task_spec.json"])
    shas = file_shas(b["files"])
    expected_plan = {"path": path_for(br, "phase_plan.json"), "sha256": shas["phase_plan.json"]}
    shared = {k: {"path": path_for(br, name), "sha256": shas[name]} for k, name in BUNDLE_CONTROLS.items()}
    exact(spec, SPEC_KEYS, "batch spec")
    require(spec["schema"] == SPEC_SCHEMA and spec["stage"] == STAGE
            and spec["status"] == ("READY_FOR_SEPARATE_USER_APPROVAL" if ready else "DRAFT")
            and spec["not_confirmatory"] is True and spec["per_task_user_execution_authorized"] is ready
            and spec["module_root"] == br and spec["module_sha256"] == REVIEWED and spec["plan"] == expected_plan
            and spec["shared"] == shared and set(shared) == BATCH_SHARED_KEYS
            and spec["batch_output_dir"] == path_for(root, "batch")
            and spec["max_parallel"] == MAX_PARALLEL and spec["poll_seconds"] == POLL_SECONDS
            and spec["max_admissions"] == MAX_ADMISSIONS and spec["a4_reuse_registration"] == A4_REUSE_TEXT
            and spec["reuse_conditions"] == REUSE_CONDITIONS, "batch spec identity, root or scheduler controls differ")
    require([row["run_id"] for row in spec["runs"]] == list(RUN_IDS)
            and spec["run_heads"] == {r: RUN_GRID[r][1] for r in RUN_IDS}, "batch run list differs")
    phase_plan = json_pin(b["files"]["phase_plan.json"])
    from formal_training_boundary_v15 import TRAINING_FILES
    previous_link = payload["codec_task"]
    exact(previous_link, {"entry", "root", "bundle_root"}, "codec producer link")
    entry_name(previous_link["entry"])
    pr, pb = root_path(previous_link["root"]), root_path(previous_link["bundle_root"])
    require(len({pr, pb, br, root}) == 4, "codec and task roots must be distinct")
    requests, auths = {}, {}
    for row in spec["runs"]:
        run_id = row["run_id"]
        exact(row, {"run_id", "policy", "request", "output_dir"}, "batch run entry")
        policy_pin, request_pin = files["policy_%s.json" % run_id], files["request_%s.json" % run_id]
        require(row["policy"] == {"path": path_for(root, "policy_%s.json" % run_id), "sha256": policy_pin["sha256"]}
                and row["request"] == {"path": path_for(root, "request_%s.json" % run_id), "sha256": request_pin["sha256"]}
                and row["output_dir"] == path_for(root, "runs/%s/training" % run_id), "run control or output path differs")
        request, policy = json_pin(request_pin), json_pin(policy_pin)
        variant, head, seed = RUN_GRID[run_id]
        require(request["training"] == {
            "kind": "s6", "head": head, "q": "full", "seed": seed, "learning_rate": VARIANT_RATES[variant],
            "updates": UPDATES, "device": "cuda:0", "shared_resource_timing": True, "resume": False,
            "codec_id": "codec-1", "diagnostic_variant": variant, "diagnostic_observation": True},
            "run training block differs: " + run_id)
        require(request["diagnostic"] == DIAGNOSTIC_BLOCK and request["diagnostic_observation"] is True
                and request["not_confirmatory"] is True and request["updates_are_provisional"] is True
                and request["a4_designated"] is (seed == 1001) and request["calibration_stage"] == "diagnostic"
                and request["attempt_id"] == TASKS[STAGE] + "_" + run_id
                and request["limits"] == RUN_LIMITS and request["output_dir"] == row["output_dir"]
                and request["a4_plan_sha256"] == expected_plan["sha256"]
                and request["preregistration_sha256"] == shas["preregistration.json"] == PREREG_SHA,
                "run diagnostic scope, identity or limits differ: " + run_id)
        require(request["training_code_sha256"] == {name: REVIEWED[name] for name in TRAINING_FILES}
                and request["calibration_code_sha256"] == {DIAG_ENTRY: REVIEWED[DIAG_ENTRY]},
                "run training closure differs: " + run_id)
        require(request["model_sources"] == {key: {"path": path_for(br, name), "sha256": shas[name]}
                                             for key, name in BUNDLE_MODELS.items()},
                "model sources must be from the uploaded bundle: " + run_id)
        exact(request["data_artifacts"], {"D0", "V0"}, "run data artifacts")
        for role, parts in request["data_artifacts"].items():
            exact(parts, {"inputs", "targets"}, "run data artifact types")
            store = payload["role_stores"][role]
            for kind, item in parts.items():
                require(item["path"] == path_for(store["root"], kind + "_manifest.json")
                        and item["sha256"] == store["manifests"][kind], "data artifacts must use the fixed role store")
        codec = request["codec"]
        require(codec["path"] == path_for(pr, "training/checkpoint.pt")
                and codec["provenance_path"] == path_for(pr, "training/provenance.json")
                and codec["completion_path"] == path_for(pr, "training/completion.json"),
                "codec files are outside the accepted producer output: " + run_id)
        auth = policy["calibration_pilot"]
        require(auth.get("authorized") is ready and auth.get("purpose") == DIAG_PURPOSE
                and auth.get("request_sha256") == request_pin["sha256"]
                and auth.get("preregistration_sha256") == PREREG_SHA and auth.get("limits") == RUN_LIMITS
                and auth.get("device") == "cuda:0" and auth.get("gpu_startup_queries_and_run_authorized") is ready
                and auth.get("training_tool_sha256") == request["training_code_sha256"]
                and auth.get("calibration_tool_sha256") == request["calibration_code_sha256"],
                "run projected authorization differs: " + run_id)
        requests[run_id], auths[run_id] = request, auth
    first = requests[RUN_IDS[0]]["codec"]
    require(all(r["codec"] == first for r in requests.values()), "all runs must reference one codec-1")
    require(len({a["expires_at"] for a in auths.values()}) == 1, "all runs share one authorization expiry")
    require(spec["predecessor"] == {
        "codec_plan": {"path": path_for(pb, "phase_plan.json"), "sha256": spec["predecessor"]["codec_plan"]["sha256"]},
        "codec_producer_request": {"path": path_for(pr, "training_request.json"),
                                   "sha256": first["producer_request_sha256"]},
        "codec_completion": {"path": first["completion_path"], "sha256": first["completion_sha256"]},
    }, "native predecessor paths differ")
    stage_limits = [row["limits"] for row in phase_plan["stages"] if row["stage"] == "raw"]
    require(len(stage_limits) == 1, "historical raw stage limits absent")
    return spec, requests, auths


def action_stage(plan):
    """Stage named by a launch payload or by a readback entry; None for the shared bundle upload."""
    if plan["action"] == "upload":
        return None
    if plan["action"] == "task-launch":
        stage = plan["payload"].get("stage") if isinstance(plan["payload"], dict) else None
    else:
        stage = next((name for name, entry in READBACKS.items() if entry == plan["entry"]), None)
    require(stage == STAGE, "diagnostic batch stage differs")
    return stage


def validate_plan(plan, ready=True):
    exact(plan, {"schema", "contract_id", "status", "entry", "action", "remote_root",
                 "chain_sha256", "limits", "payload"}, "A4 action plan")
    require(plan["schema"] == PLAN_SCHEMA and plan["contract_id"] == CONTRACT
            and plan["status"] == ("READY_FOR_SEPARATE_USER_APPROVAL" if ready else "DRAFT")
            and plan["action"] in AUTH, "A4 action identity/readiness differs")
    entry_name(plan["entry"])
    root_path(plan["remote_root"])
    require(plan["chain_sha256"] == chain_pins(), "A4 action chain SHA differs")
    limits = plan["limits"]
    exact(limits, {"action_seconds", "gate_overhead_seconds", "return_bytes", "output_bytes"}, "A4 limits")
    action = plan["action"]
    stage = action_stage(plan)
    expected_entry = BUNDLE if action == "upload" else (TASKS if action == "task-launch" else READBACKS)[stage]
    require(plan["entry"] == expected_entry, "A4 rerun action entry differs")
    expected_root = path_for(WORK, BUNDLE if action == "upload" else TASKS[stage])
    require(plan["remote_root"] == expected_root, "A4 rerun action root differs")
    if action == "task-readback":
        payload = plan["payload"]
        exact(payload, {"target_plan", "target_entry", "target_plan_sha256", "legacy", "proc_scope"},
              "readback payload")
        require(payload["legacy"] is False and payload["proc_scope"] == PROC_SCOPE
                and payload["target_entry"] == TASKS[stage], "readback process scope or target differs")
        target = readback_plan(plan, ready=ready)
    require(type(limits["action_seconds"]) is int and 1 <= limits["action_seconds"] <= MAX_BATCH_SECONDS
            and limits["gate_overhead_seconds"] == GATE_OVERHEAD_SECONDS
            and type(limits["return_bytes"]) is int and 512 <= limits["return_bytes"] <= BATCH_WIRE_CAP,
            "batch time/return caps differ")
    if action == "task-launch":
        require(type(limits["output_bytes"]) is int and limits["output_bytes"] == batch_output_bytes()
                <= MAX_BATCH_OUTPUT_BYTES, "batch output cap differs from the writers' allowances")
        require(limits["action_seconds"] >= HANDSHAKE_SECONDS, "task time cannot cover launch handshake")
        detached_times(0, timeouts(limits))
        task_config(plan, ready=ready)
    else:
        require(limits["output_bytes"] is None, "non-training action output cap must be null")
        payload = plan["payload"]
        if action == "upload":
            exact(payload, {"kind", "files"}, "upload payload")
            require(payload["kind"] == "a4_bundle", "upload scope differs")
            bundle(payload["files"])
        else:
            require(target["remote_root"] == plan["remote_root"] and target["entry"] != plan["entry"],
                    "readback must reference exactly one different task entry at its original root")
            # Batch readback returns compressed per-run evidence and provenance summaries, never products.
            require(limits["return_bytes"] >= BATCH_READBACK_MIN, "readback cap cannot cover the batch evidence")


def readback_plan(plan, *, ready=True):
    payload = plan["payload"]
    pin = payload["target_plan"]
    require(pin["sha256"] == payload["target_plan_sha256"], "readback target pin differs")
    target = json_pin(pin)
    require(target["entry"] == payload["target_entry"], "readback target entry differs")
    if payload["legacy"]:
        require(target["entry"] == LEGACY_RAW and target["action"] == "task",
                "legacy readback is limited to the original raw attempt")
        import a4_action_common_v6 as legacy
        legacy.validate_plan(target)
    else:
        require(target["action"] == "task-launch", "detached target action differs")
        validate_plan(target, ready=ready)
    return target


def load_plan(pin):
    plan = json_pin(pin)
    validate_plan(plan)
    return plan


def action_seconds(plan):
    return timeouts(plan["limits"])["local_hard"]


def transport_seconds(plan):
    return HANDSHAKE_SECONDS if plan["action"] == "task-launch" else timeouts(plan["limits"])["remote_term"]


def validate_approval(approval, plan, plan_sha, request_sha, *, at_open):
    exact(approval, {"schema", "contract_id", "attempt_number", "entry", "action", "plan_sha256",
                     "request_document_sha256", "review_status", "review_response", "user_approval_verbatim",
                     "occupancy_window_id", "occupancy_hold_user_guaranteed",
                     "occupancy_released_user_confirmed", "vpn_connected_user_confirmed", "vpn_evidence",
                     "local_awake_user_confirmed", "K_mainline_mutex_released_user_confirmed",
                     "expires_at", "server_expires_at", "clock_measurement", QUIET, RUNNING, GPU_QUIET, *COEXISTENCE},
          "A4 approval")
    require(approval["schema"] == APPROVAL_SCHEMA and approval["contract_id"] == CONTRACT
            and type(approval["attempt_number"]) is int and approval["attempt_number"] == 1
            and approval["entry"] == plan["entry"] and approval["action"] == plan["action"]
            and approval["plan_sha256"] == plan_sha and approval["request_document_sha256"] == request_sha
            and approval["review_status"] == "PASS" and approval["user_approval_verbatim"].strip(),
            "A4 approval identity/review differs")
    if approval[GPU_QUIET] is not False:
        require(approval[GPU_QUIET] is True and approval[RUNNING] is True,
                "an other-mainline GPU job is accepted only with the server action also confirmed")
        decision_path = Path(approval["coexistence_decision_path"])
        reply = decision_path.with_name("OTHER_MAINLINE_REPLY_V1.md")
        require(reply.is_file() and not reply.is_symlink() and 0 < reply.stat().st_size <= 1 << 20
                and sha(reply) == approval["coexistence_other_mainline_reply_sha256"],
                "coexistence reply file differs from the decision")
    review = read_pin(approval["review_response"])
    require(re.search(rb"(?im)^\s*\*{0,2}VERDICT\s*:\s*\*{0,2}PASS\b", review),
            "review response lacks PASS verdict")
    require(isinstance(approval["occupancy_window_id"], str) and approval["occupancy_window_id"].strip()
            and approval["occupancy_hold_user_guaranteed"] is True
            and approval["occupancy_released_user_confirmed"] is False
            and approval["vpn_connected_user_confirmed"] is True
            and approval["local_awake_user_confirmed"] is True
            and approval["K_mainline_mutex_released_user_confirmed"] is True
            and type(approval[QUIET]) is int and approval[QUIET] >= 60,
            "A4 hold/VPN/wake/mutex/quiet confirmations differ")
    when = now()
    vpn = json_pin(approval["vpn_evidence"])
    require(vpn["argv"] == ["rasdial"] and type(vpn["exit_code"]) is int and vpn["exit_code"] == 0
            and vpn["method_sha256"] == sha(VPN_METHOD) == VPN_METHOD_SHA and vpn["require_escalated"] is True
            and re.search(r"(?m)^\s*NEWSLAB442\s*$", vpn["stdout"]) is not None
            and 0 <= (when - instant(vpn["observed_at_utc"])).total_seconds() <= (300 if at_open else 900),
            "A4 no-argument rasdial evidence is missing or stale")
    evidence = load_exact(TOOLS / "generic_coexistence_evidence_v1.py", COEXISTENCE_SHA, "_a4_coexistence")
    evidence.validate_approval_fields(approval)
    clock = json_pin(approval["clock_measurement"], canonical_required=False)
    require(clock["schema"] == "skillformer_server_clock_offset_measurement_v1"
            and clock["contract_id"] == CONTRACT and type(clock["round_trip_seconds"]) in (int, float)
            and 0 <= clock["round_trip_seconds"] <= 10
            and type(clock["server_clock_offset_seconds"]) is int and abs(clock["server_clock_offset_seconds"]) <= 3600
            and 0 <= (when - instant(clock["local_before_utc"])).total_seconds() <= 86400,
            "A4 clock is stale or invalid")
    expiry, server = instant(approval["expires_at"]), instant(approval["server_expires_at"])
    require(abs((server - expiry).total_seconds() - clock["server_clock_offset_seconds"]) <= 1,
            "A4 expiry clock conversion differs")
    margin = math.ceil(clock["round_trip_seconds"]) + 330
    required_seconds = action_seconds(plan) + margin
    require((expiry - when).total_seconds() > required_seconds and approval[QUIET] * 60 >= required_seconds,
            "A4 approval expired or quiet/authorization window insufficient")
    cutoff = server - timedelta(seconds=margin)
    if plan["action"] == "task-launch":
        _, _, auths = task_config(plan)
        require(SIGNAL_SCOPE in approval["user_approval_verbatim"]
                and UNKNOWN_SCOPE in approval["user_approval_verbatim"],
                "user did not approve the signal and unknown-process evidence scope")
        require(batch_storage_scope(plan["limits"]["output_bytes"]) in approval["user_approval_verbatim"],
                "user did not approve the batch storage scope")
        for auth in auths.values():
            require(cutoff >= instant(auth["expires_at"])
                    > server - (expiry - when) + timedelta(seconds=action_seconds(plan)),
                    "projected run authorization expiry is outside the server authorization window")
    if plan["action"] == "task-readback":
        require(PROC_SCOPE in approval["user_approval_verbatim"]
                and UNKNOWN_SCOPE in approval["user_approval_verbatim"],
                "user did not approve the full same-account environ scan")
        require(BATCH_EVIDENCE_SCOPE in approval["user_approval_verbatim"],
                "user did not approve the batch evidence readback scope")
    return cutoff


def record_path(plan, plan_pin, policy):
    if policy == LIVE_POLICY.resolve():
        return HERE / "A4_ACTIONS" / plan["entry"] / "ATTEMPT1"
    # Reproducible copy tests place all attempt state alongside their pinned plan.
    path = Path(plan_pin["path"]).parent
    require(path.is_relative_to(HERE / "test-evidence"), "policy copies use only test-evidence")
    return path / "A4_ACTIONS" / plan["entry"] / "ATTEMPT1"


def conflict(policy, plan):
    previous.conflict(policy, plan)
    action = plan["action"]
    if action not in {"task-launch", "task-readback"}:
        return
    target = plan["payload"].get("target_entry") if action == "task-readback" else None
    for key, row in policy.items():
        if not isinstance(row, dict) or key in {plan["entry"], target}:
            continue
        legacy_unknown = (key == LEGACY_RAW and row.get("status") == "FAILED_NO_RETRY"
                          and row.get("remote_occupancy") != "RELEASED")
        require(row.get("remote_occupancy") not in ACTIVE and not legacy_unknown,
                "another A4 task has unresolved remote occupancy")


def readback_target(policy, plan):
    target = readback_plan(plan)
    payload = plan["payload"]
    row = policy.get(target["entry"], {})
    require(row.get("execution_forbidden") is True and row.get("attempts_started") == 1
            and not any(value is True for key, value in row.items() if key.endswith("_authorized"))
            and row.get("plan") == payload["target_plan"] and row.get("remote_root") == plan["remote_root"],
            "readback target not the original locked attempt")
    if payload["legacy"]:
        require(row.get("status") == "FAILED_NO_RETRY" and row.get("completed_action") == "task",
                "legacy target must be the retained original SSH failure")
        pin_path = SHARED / "A4_ACTIONS" / LEGACY_RAW / "ATTEMPT1" / "SUMMARY.json"
        summary = json_pin({"path": str(pin_path), "sha256": row["result_summary_sha256"]})
        require(summary["entry"] == LEGACY_RAW and summary["plan_sha256"] == payload["target_plan_sha256"]
                and summary["status"] == "FAILED_NO_RETRY"
                and (summary.get("ssh_exit") == 255 or "transport" in (summary.get("error") or "")),
                "legacy target failure not bound to the original transport")
        return target, None
    require(row.get("completed_action") == "task-launch" and row.get("remote_occupancy") in ACTIVE,
            "detached readback target does not have active occupancy")
    marker = row.get("task_marker")
    from a4_detached_process_v3 import selector
    selector(marker)
    require(marker.startswith(target["entry"] + ":1:"), "readback marker identity differs")
    return target, marker


def dependencies(policy, plan):
    if plan["action"] == "task-readback":
        readback_target(policy, plan)
        return
    if plan["action"] != "task-launch":
        return
    task = plan["payload"]
    bundle_link = task["bundle"]
    prior = policy.get(bundle_link["entry"], {})
    require(prior.get("status") == "PASS" and prior.get("completed_action") == "upload"
            and prior.get("remote_root") == bundle_link["root"]
            and prior.get("file_sha256") == file_shas(bundle_link["files"]), "task needs the exact bundle upload PASS")
    for item in task["role_stores"].values():
        role = policy.get(item["entry"], {})
        require(role.get("status") == "PASS" and role.get("completed_action") == "aggregate"
                and role.get("role_store") == {"root": item["root"], "manifests": item["manifests"]},
                "task needs an accepted complete role store")
    if task["stage"] == STAGE:
        spec, requests, _ = task_config(plan)
        link = task["codec_task"]
        producer = policy.get(link["entry"], {})
        codec = requests[RUN_IDS[0]]["codec"]
        require(producer.get("status") == "PASS" and producer.get("completed_action") == "task"
                and producer.get("stage") == "codec-1" and producer.get("remote_root") == link["root"]
                and producer.get("bundle_root") == link["bundle_root"]
                and producer.get("phase_plan_sha256") == spec["predecessor"]["codec_plan"]["sha256"]
                and producer.get("request_sha256") == codec["producer_request_sha256"]
                and producer.get("training_evidence_sha256") == {
                    "checkpoint.pt": codec["sha256"], "completion.json": codec["completion_sha256"],
                    "provenance.json": codec["provenance_sha256"]},
                "the batch needs the recorded accepted codec-1")
