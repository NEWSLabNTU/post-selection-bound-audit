"""Derive the stabilized detached action chain from the reviewed raw (v14) chain.

One chain serves both A4 reruns (raw first, then output_only) and one shared static bundle:
  supervisor v9   <- supervisor v7   (+ prefix curve on success; stage raw|output_only)
  remote v10      <- remote v8       (+ curve in success scope; optional prefix failure evidence)
  training_accept v4 <- v2           (+ stage-aware curve, prefix success check)
  accept v9       <- accept v7       (+ optional prefix failure evidence, launch stage binding from v8)
  common v16      <- common v14      (+ stage-aware entries, output_only raw-terminal rule from v15)
  gate v16 / runner v16 <- v14       (imports and remote sources only)
a4_detached_supervisor_scan_v1.py is copied byte-for-byte.

Every replacement asserts exactly one match. Output files are refused if they exist (no --force).
"""
import hashlib
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIAG = HERE.parent / "POST_20261107_RAW_REPLAY_DIAG_V1"
OUT = {}


def rep(text, old, new):
    assert text.count(old) == 1, ("expected one match", old[:100], text.count(old))
    return text.replace(old, new)


def src(name):
    return (DIAG / name).read_text(encoding="utf-8")


# ---------------------------------------------------------------- supervisor v9
s = src("a4_detached_supervisor_v7.py")
s = rep(s, '"""Detached A4 supervisor and independent pidfd watchdog."""',
        '"""Detached A4 supervisor and independent pidfd watchdog.\n\n'
        'v9: stage v12 (raw or output_only); on success the prefix curve is read, checked against the\n'
        'provenance and final checkpoint, and returned with the products (outside the output byte count).\n"""')
s = rep(s, "from raw_rerun_artifacts_v1 import LOG, validate_curve, validate_log\n",
        "from stabilization_artifacts_v1 import (CURVE, CURVE_CAP, HEADS, LOG, validate_curve, validate_log,\n"
        "                                        validate_prefix_success)\n")
s = rep(s, '''        proc.require(log_path.resolve() == log_path and log_path.is_file(), "zeroed-gradient log path differs")''',
        '''        proc.require(log_path.resolve() == log_path and log_path.is_file(), "rescale log path differs")''')
s = rep(s, '''    validate_curve(provenance["result"], provenance["training_request"])
    proc.require(value["artifact_bytes"] == sum(artifacts[name]["size_bytes"]
                                                for name in artifacts if name != "completion.json"),
                 "training artifact byte accounting differs")
''', '''    validate_curve(provenance["result"], provenance["training_request"], launch["stage"])
    proc.require(value["artifact_bytes"] == sum(artifacts[name]["size_bytes"]
                                                for name in artifacts if name != "completion.json"),
                 "training artifact byte accounting differs")
    curve_path = root / "training" / CURVE
    proc.require(os.path.lexists(curve_path) and curve_path.resolve() == curve_path and curve_path.is_file(),
                 "prefix curve path differs")
    curve = read_file(curve_path, CURVE_CAP)
    validate_prefix_success(provenance, curve, artifacts["checkpoint.pt"]["sha256"],
                            provenance["input_control_sha256"]["preregistration"])
    artifacts[CURVE] = remote.encode_artifact(curve)
''')
s = rep(s, '''                 and launch["remote_root"] == str(root)
''', '''                 and launch["remote_root"] == str(root) and launch["stage"] in HEADS
''')
s = rep(s, '"a4_remote_stage_v10.py"', '"a4_remote_stage_v12.py"')
OUT["a4_detached_supervisor_v9.py"] = s

# ---------------------------------------------------------------- remote v10
r = src("a4_detached_remote_v8.py")
r = rep(r, '"""One SSH-side launch, or independent read-only collection of one task."""',
        '"""One SSH-side launch, or independent read-only collection of one task.\n\n'
        'v10: supervisor v9; the success scope includes the prefix curve; a failed, hard-killed or\n'
        'watchdog-killed task may return the rescale log, prefix curve and failure record as optional\n'
        'evidence, each read independently under its own cap and dropped (log first) to fit the return cap.\n"""')
r = rep(r, '''import a4_detached_supervisor_v7 as sup
from raw_rerun_artifacts_v1 import FAILURE_LOG_CAP, LOG_PATH, PRODUCTS
''', '''import a4_detached_supervisor_v9 as sup
from stabilization_artifacts_v1 import (CURVE_CAP, CURVE_PATH, FAILURE_LOG_CAP, FAILURE_PATH, FAILURE_RECORD_CAP,
                                        HEADS, LOG_PATH, PRODUCTS)
''')
r = rep(r, '''OLD_FAILURE = re.compile(rb"extraction child failed: [A-Za-z_][A-Za-z0-9_.]*: [^\\r\\n]+")
''', '''OLD_FAILURE = re.compile(rb"extraction child failed: [A-Za-z_][A-Za-z0-9_.]*: [^\\r\\n]+")
OPTIONAL_DROP_ORDER = (LOG_PATH, FAILURE_PATH, CURVE_PATH)  # largest and most redundant first


def failure_evidence_caps(config):
    """Optional raw evidence of a failed task; the prefix checkpoint itself is never returned."""
    return ((LOG_PATH, min(FAILURE_LOG_CAP, config["output_bytes"])), (CURVE_PATH, CURVE_CAP),
            (FAILURE_PATH, FAILURE_RECORD_CAP))
''')
r = rep(r, '''def launch(config, origin, deadline):
    target = config["target"]
''', '''def launch(config, origin, deadline):
    proc.require(config["stage"] in HEADS, "detached launch is limited to the A4 raw/output_only reruns")
    target = config["target"]
''')
r = rep(r, '"a4_detached_supervisor_v7.py"', '"a4_detached_supervisor_v9.py"')
r = rep(r, '''        proc.require(set(success) in (products, products | {LOG_PATH})
                     and sum(item["size_bytes"] for item in success.values()) <= config["output_bytes"],
                     "detached success artifact scope differs")''',
        '''        proc.require(set(success) in (products | {CURVE_PATH}, products | {LOG_PATH, CURVE_PATH})
                     and success[CURVE_PATH]["size_bytes"] <= CURVE_CAP
                     and sum(item["size_bytes"] for name, item in success.items() if name != CURVE_PATH)
                     <= config["output_bytes"], "detached success artifact scope differs")''')
r = rep(r, '''        root = base.own_root(config["target"]["remote_root"])
        try:
            response["evidence"].update(collect(root, {LOG_PATH: min(FAILURE_LOG_CAP, config["output_bytes"])},
                                                deadline - 1))
        except (OSError, ValueError):
            pass  # Optional failure log does not change the certified outcome.
    response["finished_at_utc"] = sup.stamp()
    raw = canonical(response)
    if len(raw) > config["return_bytes"] and LOG_PATH in response.get("evidence", {}):
        del response["evidence"][LOG_PATH]
        raw = canonical(response)
''', '''        root = base.own_root(config["target"]["remote_root"])
        for name, cap in failure_evidence_caps(config):
            try:
                response["evidence"].update(collect(root, {name: cap}, deadline - 1))
            except (OSError, ValueError):
                pass  # Optional failure evidence does not change the certified outcome.
    response["finished_at_utc"] = sup.stamp()
    raw = canonical(response)
    for name in OPTIONAL_DROP_ORDER:
        if len(raw) > config["return_bytes"] and name in response.get("evidence", {}):
            del response["evidence"][name]
            raw = canonical(response)
''')
OUT["a4_detached_remote_v10.py"] = r

# ---------------------------------------------------------------- training_accept v4
t = src("a4_detached_training_accept_v2.py")
t = rep(t, '"""Existing A4 result checks, bound to detached stage v7 task configuration."""',
        '"""Existing A4 result checks for the stabilized raw/output_only reruns (v4): stage-aware V0 curve,\n'
        'rescale log, and the prefix curve that must match the provenance and the final checkpoint."""')
t = rep(t, "import a4_action_common_v14 as c\n", "import a4_action_common_v16 as c\n")
t = rep(t, "from raw_rerun_artifacts_v1 import LOG, validate_curve, validate_log\n",
        "from stabilization_artifacts_v1 import CURVE, LOG, validate_curve, validate_log, validate_prefix_success\n")
t = rep(t, '''            and details["artifact_bytes"] == sum(len(raw) for name, raw in artifacts.items()
                                                 if name != "completion.json"),''',
        '''            and details["artifact_bytes"] == sum(len(raw) for name, raw in artifacts.items()
                                                 if name not in {"completion.json", CURVE}),''')
t = rep(t, '''    require(spec["stage"] == "raw", "raw rerun received a different stage")
    validate_log(provenance, artifacts.get(LOG))
    validate_curve(provenance["result"], request["training"])''',
        '''    stage = plan["payload"]["stage"]
    require(spec["stage"] == stage, "A4 rerun received a different stage")
    validate_log(provenance, artifacts.get(LOG))
    validate_curve(provenance["result"], request["training"], stage)
    require(provenance["input_control_sha256"]["preregistration"] == c.PREREG_SHA,
            "training provenance preregistration differs")
    validate_prefix_success(provenance, artifacts.get(CURVE), digest(artifacts["checkpoint.pt"]), c.PREREG_SHA)''')
OUT["a4_detached_training_accept_v4.py"] = t

# ---------------------------------------------------------------- accept v9
a = src("a4_detached_accept_v7.py")
a = rep(a, '"""Verify detached receipts locally without promoting transport success to task success."""',
        '"""Verify detached receipts locally without promoting transport success to task success.\n\n'
        'v9: stabilized raw/output_only chain. Success returns the prefix curve (decoded under its own cap).\n'
        'Failure may return the rescale log, prefix curve and failure record; they never establish a product.\n'
        'Prefix failure evidence that does not validate is kept as raw bytes and marked invalid; it never\n'
        'changes the certified terminal outcome.\n"""')
a = rep(a, '''import a4_action_common_v14 as c
''', '''import a4_action_common_v16 as c
''')
a = rep(a, '''import a4_detached_remote_v8 as remote
import a4_detached_supervisor_v7 as sup
from a4_detached_training_accept_v2 import returned_gpu_checks, validate_training
from raw_rerun_artifacts_v1 import LOG, LOG_PATH
''', '''import a4_detached_remote_v10 as remote
import a4_detached_supervisor_v9 as sup
from a4_detached_training_accept_v4 import returned_gpu_checks, validate_training
from stabilization_artifacts_v1 import (CURVE, CURVE_CAP, CURVE_PATH, FAILURE_LOG_CAP, FAILURE_PATH,
                                        FAILURE_RECORD_CAP, LOG, LOG_PATH, validate_prefix_failure)
''')
a = rep(a, '''    if outcome in {"FAILED", "CHILD_HARD_KILLED", "WATCHDOG_KILLED"}:
        allowed[LOG_PATH] = plan["limits"]["output_bytes"]
''', '''    if outcome in {"FAILED", "CHILD_HARD_KILLED", "WATCHDOG_KILLED"}:
        allowed.update({LOG_PATH: min(FAILURE_LOG_CAP, plan["limits"]["output_bytes"]),
                        CURVE_PATH: CURVE_CAP, FAILURE_PATH: FAILURE_RECORD_CAP})
''')
a = rep(a, '"raw rerun cannot return diagnostic task evidence"', '"A4 rerun cannot return diagnostic task evidence"')
a = rep(a, '''    if LOG_PATH in data:
        result["zeroed_gradient_log_sha256"] = digest(data[LOG_PATH])
        result["zeroed_gradient_log_status"] = "VERIFIED_COMPLETE" if outcome == "COMPLETE" else "FAILURE_RAW_BYTES"
    return result, data
''', '''    if LOG_PATH in data:
        result["gradient_norm_rescaled_log_sha256"] = digest(data[LOG_PATH])
        result["gradient_norm_rescaled_log_status"] = (
            "VERIFIED_COMPLETE" if outcome == "COMPLETE" else "FAILURE_RAW_BYTES")
    if outcome == "COMPLETE":
        result["prefix_curve_sha256"] = digest(data[CURVE_PATH])
    elif CURVE_PATH in data or FAILURE_PATH in data:
        result["prefix_evidence"] = failure_prefix(data, request)
    return result, data


def failure_prefix(data, request):
    """Summarize optional prefix bytes of a failed task; invalid bytes stay raw and are never usable."""
    try:
        summary = validate_prefix_failure(data.get(CURVE_PATH), data.get(FAILURE_PATH), request["training"],
                                          request["preregistration_sha256"], request["attempt_id"],
                                          request.get("codec"))
    except (ValueError, KeyError, TypeError, AttributeError, IndexError) as exc:
        return {"status": "FAILURE_PREFIX_EVIDENCE_INVALID", "error": (str(exc) or type(exc).__name__)[:512],
                "sha256": {name: digest(data[name]) for name in (CURVE_PATH, FAILURE_PATH) if name in data}}
    return dict(summary, status="FAILURE_PREFIX_EVIDENCE")
''')
a = rep(a, '''            and launch["limits"] == plan["limits"] and launch["timeouts"] == timeouts(plan["limits"])''',
        '''            and launch["stage"] == plan["payload"]["stage"]
            and launch["limits"] == plan["limits"] and launch["timeouts"] == timeouts(plan["limits"])''')
a = rep(a, '''    names = set(c.TRAINING_FILES)
    if LOG in task["artifacts"]:
        names.add(LOG)
    artifacts = sync_runner.decode_artifacts(task["artifacts"], names, plan["limits"]["output_bytes"])
''', '''    names = set(c.TRAINING_FILES)
    if LOG in task["artifacts"]:
        names.add(LOG)
    require(isinstance(task["artifacts"], dict) and CURVE in task["artifacts"], "task success lacks the prefix curve")
    products = {name: item for name, item in task["artifacts"].items() if name != CURVE}
    artifacts = sync_runner.decode_artifacts(products, names, plan["limits"]["output_bytes"])
    artifacts[CURVE] = sync_runner.decode_artifacts({CURVE: task["artifacts"][CURVE]}, {CURVE}, CURVE_CAP)[CURVE]
''')
a = rep(a, '"raw rerun cannot return diagnostic evidence"', '"A4 rerun cannot return diagnostic evidence"')
OUT["a4_detached_accept_v9.py"] = a

# ---------------------------------------------------------------- common v16
c = src("a4_action_common_v14.py")
c = rep(c, '"""Local plan and approval validation for one-shot A4 actions."""',
        '"""Local plan and approval validation for one-shot A4 actions.\n\n'
        'v16: stabilized A4 reruns under preregistration 0fa06289. One shared static bundle (stage v12),\n'
        'then raw (launch, readback), then output_only (launch, readback). output_only launch requires the\n'
        'registered terminal readback of this chain\'s raw task with ordinary COMPLETE on the same plan.\n"""')
c = rep(c, "from a4_remote_stage_v10 import CONTROL_KEYS, REVIEWED, SPEC_SCHEMA\n",
        "from a4_remote_stage_v12 import CONTROL_KEYS, REVIEWED, SPEC_SCHEMA\n")
c = rep(c, "from formal_a4_calibration_plan_gate_v5 import PREREG_SHA, check_request, validate_raw_phase\n"
           "from raw_rerun_artifacts_v1 import LOG_SCOPE\n",
        "from formal_a4_calibration_plan_gate_v6 import PREREG_SHA, check_request, validate_raw_phase\n"
        "from stabilization_artifacts_v1 import HEADS, LOG_SCOPE\n")
c = rep(c, '''CHAIN = (
    "a4_action_common_v14.py", "a4_action_gate_v14.py", "a4_action_runner_v14.py",
    "a4_detached_remote_v8.py", "a4_detached_supervisor_v7.py",
    "a4_detached_supervisor_scan_v1.py", "raw_rerun_artifacts_v1.py", "formal_a4_calibration_plan_gate_v5.py",
    "a4_detached_accept_v7.py", "a4_detached_training_accept_v2.py", "a4_remote_stage_v10.py",
)''', '''CHAIN = (
    "a4_action_common_v16.py", "a4_action_gate_v16.py", "a4_action_runner_v16.py",
    "a4_detached_remote_v10.py", "a4_detached_supervisor_v9.py",
    "a4_detached_supervisor_scan_v1.py", "stabilization_artifacts_v1.py", "formal_a4_calibration_plan_gate_v6.py",
    "a4_detached_accept_v9.py", "a4_detached_training_accept_v4.py", "a4_remote_stage_v12.py",
)''')
c = rep(c, '''                 "a4_detached_process_v3.py", "a4_detached_supervisor_v7.py",
                 "a4_detached_supervisor_scan_v1.py", "raw_rerun_artifacts_v1.py")''',
        '''                 "a4_detached_process_v3.py", "a4_detached_supervisor_v9.py",
                 "a4_detached_supervisor_scan_v1.py", "stabilization_artifacts_v1.py")''')
c = rep(c, '''RAW_BUNDLE = "a4_raw_bundle_20261107_v1"
RAW_TASK = "a4_raw_task_20261107_v1"
RAW_READBACK = "a4_raw_readback_20261107_v1"
RAW_ENTRIES = {"upload": RAW_BUNDLE, "task-launch": RAW_TASK, "task-readback": RAW_READBACK}
''', '''BUNDLE = "a4_stab_bundle_20261108_v1"
TASKS = {"raw": "a4_raw_task_20261108_v1", "output_only": "a4_output_only_task_20261108_v1"}
READBACKS = {"raw": "a4_raw_readback_20261108_v1", "output_only": "a4_output_only_readback_20261108_v1"}
RAW_TASK, RAW_READBACK = TASKS["raw"], READBACKS["raw"]
''')
c = rep(c, '''    return {**REVIEWED, "a4_remote_stage_v10.py": sha(HERE / "a4_remote_stage_v10.py"),''',
        '''    return {**REVIEWED, "a4_remote_stage_v12.py": sha(HERE / "a4_remote_stage_v12.py"),''')
c = rep(c, '"raw bundle preregistration pin differs"', '"A4 rerun bundle preregistration pin differs"')
c = rep(c, '''    require(task == "raw", "this action chain is limited to the ordinary raw rerun")''',
        '''    require(task in HEADS, "this action chain is limited to the A4 raw and output_only reruns")''')
c = rep(c, '''    require(b["entry"] == RAW_BUNDLE and br == path_for(WORK, RAW_BUNDLE)
            and br != root, "raw rerun bundle root differs")''',
        '''    require(b["entry"] == BUNDLE and br == path_for(WORK, BUNDLE)
            and br != root, "A4 rerun bundle root differs")''')
c = rep(c, '''    from formal_training_boundary_v9 import TRAINING_FILES
    require(request.get("diagnostic_observation") is False, "raw rerun cannot use diagnostic training")''',
        '''    from formal_training_boundary_v10 import TRAINING_FILES
    require(request.get("diagnostic_observation") is False and request.get("not_confirmatory") is True
            and request["training"]["head"] == HEADS[task], "A4 rerun calibration scope or head differs")''')
c = rep(c, '''                 "formal_calibration_run_v8.py": REVIEWED["formal_calibration_run_v8.py"]}''',
        '''                 "formal_calibration_run_v9.py": REVIEWED["formal_calibration_run_v9.py"]}''')
c = rep(c, '''            "stage v7 training closure authorization differs")''',
        '''            "stage v12 training closure authorization differs")''')
start = c.index('''    previous = payload["codec_task"]
    if task == "codec-1":''')
end = c.index("    return spec, request, auth\n", start)
old_tail = c[start:end]
assert old_tail.count('if task == "codec-1":') == 1 and old_tail.count("entry_name(payload[\"raw_task_entry\"])") == 1
c = c[:start] + '''    # Both reruns are native tasks with the accepted codec-1 predecessor (no codec-1 stage here).
    previous = payload["codec_task"]
    exact(previous, {"entry", "root", "bundle_root"}, "A4 producer link")
    entry_name(previous["entry"])
    pr = root_path(previous["root"])
    pb = root_path(previous["bundle_root"])
    require(len({pr, pb, br, root}) == 4, "codec and task roots must be distinct")
    codec = request["codec"]
    require(codec["path"] == path_for(pr, "training/checkpoint.pt")
            and codec["provenance_path"] == path_for(pr, "training/provenance.json")
            and codec["completion_path"] == path_for(pr, "training/completion.json"),
            "native codec files are outside the accepted producer output")
    require(spec["predecessor"] == {
        "codec_plan": {"path": path_for(pb, "phase_plan.json"),
                       "sha256": spec["predecessor"]["codec_plan"]["sha256"]},
        "codec_producer_request": {"path": path_for(pr, "training_request.json"),
                                   "sha256": codec["producer_request_sha256"]},
        "codec_completion": {"path": codec["completion_path"], "sha256": codec["completion_sha256"]},
    }, "native predecessor paths differ")
    if task == "output_only":
        require(payload["raw_task_entry"] == RAW_TASK, "output_only raw predecessor differs")
    else:
        require(payload["raw_task_entry"] is None, "raw must be the first native task")
''' + c[end:]
dedented = "\n".join(line[4:] if line.startswith("        ") else line
                     for line in old_tail.split("else:\n", 1)[1].splitlines())
for line in dedented.splitlines()[:-4]:  # v14 native lines up to the raw_task_entry branch, dedented
    assert line in c, ("native branch line lost", line)
c = rep(c, '''def validate_plan(plan, ready=True):''', '''def action_stage(plan):
    """Stage named by a launch payload or by a readback entry; None for the shared bundle upload."""
    if plan["action"] == "upload":
        return None
    if plan["action"] == "task-launch":
        stage = plan["payload"].get("stage") if isinstance(plan["payload"], dict) else None
    else:
        stage = next((name for name, entry in READBACKS.items() if entry == plan["entry"]), None)
    require(stage in HEADS, "A4 rerun stage differs")
    return stage


def validate_plan(plan, ready=True):''')
c = rep(c, '''    require(plan["entry"] == RAW_ENTRIES[action], "raw rerun action entry differs")
    expected_root = path_for(WORK, RAW_TASK if action == "task-readback" else plan["entry"])
    require(plan["remote_root"] == expected_root, "raw rerun action root differs")''',
        '''    stage = action_stage(plan)
    expected_entry = BUNDLE if action == "upload" else (TASKS if action == "task-launch" else READBACKS)[stage]
    require(plan["entry"] == expected_entry, "A4 rerun action entry differs")
    expected_root = path_for(WORK, BUNDLE if action == "upload" else TASKS[stage])
    require(plan["remote_root"] == expected_root, "A4 rerun action root differs")''')
c = rep(c, '''        require(payload["legacy"] is False and payload["proc_scope"] == PROC_SCOPE,
                "readback process scope differs")''',
        '''        require(payload["legacy"] is False and payload["proc_scope"] == PROC_SCOPE
                and payload["target_entry"] == TASKS[stage], "readback process scope or target differs")''')
c = rep(c, '''                "user did not approve the zeroed-gradient log")''',
        '''                "user did not approve the rescale log and prefix evidence scope")''')
c = rep(c, '''def dependencies(policy, plan):''', '''def registered_raw_terminal(policy):
    """Require this chain's registered raw readback and its terminal reconciliation (from v15)."""
    raw = policy.get(RAW_TASK, {})
    readback = policy.get(RAW_READBACK, {})
    terminal = raw.get("terminal_by_readback", {})
    result = readback.get("readback_result", {})
    require(raw.get("execution_forbidden") is True and raw.get("completed_action") == "task-launch"
            and raw.get("remote_occupancy") == "RELEASED"
            and readback.get("execution_forbidden") is True and readback.get("status") == "READBACK_PASS"
            and readback.get("completed_action") == "task-readback"
            and result.get("outcome") in RELEASE_OUTCOMES
            and valid_sha(readback.get("result_summary_sha256"))
            and terminal == {"readback_entry": RAW_READBACK,
                             "summary_sha256": readback["result_summary_sha256"], **result},
            "output_only requires registered terminal raw readback and released raw occupancy")
    accepted = load_plan(readback["plan"])
    require(accepted["entry"] == RAW_READBACK and accepted["payload"]["target_plan"] == raw["plan"],
            "registered raw readback does not bind the raw launch")
    return result


def dependencies(policy, plan):''')
c = rep(c, '''        if task["stage"] == "output_only":
            raw = policy.get(task["raw_task_entry"], {})
            recovered = raw.get("terminal_by_readback", {})
            synchronous = (raw.get("status") == "PASS" and raw.get("completed_action") == "task"
                           and raw.get("diagnostic_observation") is not True and raw.get("stage") == "raw"
                           and raw.get("phase_plan_sha256") == spec["plan"]["sha256"])
            detached = (raw.get("remote_occupancy") == "RELEASED" and recovered.get("outcome") == "COMPLETE"
                        and recovered.get("eligible_for_u") is True and recovered.get("diagnostic_observation") is False
                        and recovered.get("stage") == "raw"
                        and recovered.get("phase_plan_sha256") == spec["plan"]["sha256"])
            require(synchronous or detached,
                    "output_only requires raw PASS on the same native plan")''',
        '''        if task["stage"] == "output_only":
            raw_result = registered_raw_terminal(policy)
            require(task["raw_task_entry"] == RAW_TASK and raw_result.get("outcome") == "COMPLETE"
                    and raw_result.get("eligible_for_u") is True and raw_result.get("diagnostic_observation") is False
                    and raw_result.get("stage") == "raw"
                    and raw_result.get("phase_plan_sha256") == spec["plan"]["sha256"],
                    "output_only requires ordinary raw COMPLETE on the same native plan")''')
assert "RAW_ENTRIES" not in c and "RAW_BUNDLE" not in c and "_v14" not in c, "stale raw-chain name"
OUT["a4_action_common_v16.py"] = c

# ---------------------------------------------------------------- gate v16 / runner v16
g = src("a4_action_gate_v14.py")
g = rep(g, "import a4_action_common_v14 as c\n", "import a4_action_common_v16 as c\n")
assert g.count("import a4_action_runner_v14 as runner") == 2
g = g.replace("import a4_action_runner_v14 as runner", "import a4_action_runner_v16 as runner")
OUT["a4_action_gate_v16.py"] = g

u = src("a4_action_runner_v14.py")
u = rep(u, "import a4_action_common_v14 as c\n", "import a4_action_common_v16 as c\n")
u = rep(u, "import a4_detached_accept_v7 as accept\n", "import a4_detached_accept_v9 as accept\n")
u = rep(u, '''    "raw_rerun_artifacts_v1": HERE / "raw_rerun_artifacts_v1.py",
    "a4_detached_supervisor_v7": HERE / "a4_detached_supervisor_v7.py",
    "a4_detached_remote_v8": HERE / "a4_detached_remote_v8.py",''',
        '''    "stabilization_artifacts_v1": HERE / "stabilization_artifacts_v1.py",
    "a4_detached_supervisor_v9": HERE / "a4_detached_supervisor_v9.py",
    "a4_detached_remote_v10": HERE / "a4_detached_remote_v10.py",''')
OUT["a4_action_runner_v16.py"] = u

for name, text in OUT.items():
    for stale in ("raw_rerun_artifacts", "supervisor_v7", "remote_v8", "accept_v7", "training_accept_v2",
                  "stage_v10", "gate_v5", "common_v14", "runner_v14", "zeroed"):
        assert stale not in text, (name, stale)
    compile(text, name, "exec")
for name in OUT:
    assert not (HERE / name).exists(), name + " exists"
scan = HERE / "a4_detached_supervisor_scan_v1.py"
assert not scan.exists()
shutil.copyfile(DIAG / "a4_detached_supervisor_scan_v1.py", scan)
assert scan.read_bytes() == (DIAG / "a4_detached_supervisor_scan_v1.py").read_bytes()
for name, text in OUT.items():
    with open(HERE / name, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(text)
for name in [*OUT, scan.name]:
    print(name, hashlib.sha256((HERE / name).read_bytes()).hexdigest())
