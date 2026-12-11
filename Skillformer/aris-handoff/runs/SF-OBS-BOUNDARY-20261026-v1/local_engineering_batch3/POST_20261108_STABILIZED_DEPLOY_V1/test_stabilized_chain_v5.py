"""(v5: chain v20, artifacts v5, drafts V5, Codex fix3 review fixes.)
Local stabilized-chain tests with no network: real stage v12 preflight (raw and output_only) and the
real v16 gate/runner on policy copies, where only SSH Popen is injected.

Synthetic setup, stated in RESULTS.json: the live policy still shows the historical raw rerun
(a4_raw_task_20261107_v1) as LAUNCHED pending its ATTEMPT2 readback, so the copies used for the
positive flow mark only that copy's row RELEASED. A separate case on unmodified live bytes shows
the conflict rule refusing launch while that occupancy is unresolved.
"""
from __future__ import annotations

import ast
import base64
import copy
import json
import subprocess
import sys
import time
from datetime import timedelta
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v20 as c  # noqa: E402  (bind the v16 chain before the older fixtures)
import a4_action_gate_v20 as gate  # noqa: E402
import a4_action_runner_v20 as runner  # noqa: E402
import a4_detached_remote_v14 as remote  # noqa: E402
import a4_detached_supervisor_v13 as sup  # noqa: E402
import stabilization_artifacts_v5 as art  # noqa: E402
import test_a4_detached_chain_v1 as fixtures  # noqa: E402
import test_shared_gpu_gate_runner_v1 as template  # noqa: E402
from a4_action_wire_v3 import canonical, digest, now  # noqa: E402
from prepare_stabilized_deploy_v5 import OUT, pin, save  # noqa: E402

READY = "READY_FOR_SEPARATE_USER_APPROVAL"
EMPTY = {"matches": [], "unreadable": 0, "unknown": 0, "excluded": []}
HISTORICAL_RAW = "a4_raw_task_20261107_v1"
STALE_PREREG = (HERE.parent / "POST_20261107_STABILIZATION_V1/PREREG_WRITE_PACKAGE_V1/WRITE_RECORD_V1/"
                "preregistration_before_stabilization_20261107T134926641354Z.json")
EVENT = {"update": 9560, "total_gradient_norm_fp32": "+inf", "total_gradient_norm_fp64": 4.2e39,
         "clip_coefficient": 5.0 / 4.2e39, "top_parameter_norms": [{"parameter": "fourier.freqs", "norm": 4.2e39}]}
EVENT_BYTES = canonical(EVENT)
EARLY_EVENT = dict(EVENT, update=100)
EARLY_LOG = canonical(EARLY_EVENT)
CALLS = {"ssh_popen_injected": 0}
SHORT = {"bad_curve": "nc", "missing_curve": "nm", "bad_log": "nl", "valid": "f1", "lag_one": "f2",
         "other_attempt": "f3", "lag_two": "f4", "future_event": "f5", "no_record": "f6"}


class Case(template.Case):
    def action(self, mode, *args):
        return gate.main([mode, *self.args, "--before-sha256", c.sha(self.policy),
                          "--audit", str(self.root / (mode + ".json")), *args])

    def open_local(self, *, include_unknown=True, include_log=True, include_storage=True, extra=(), expected=0):
        expiry = (now() + timedelta(hours=12)).isoformat()
        scopes = [c.SIGNAL_SCOPE, c.PROC_SCOPE]
        if include_log:
            scopes.append(art.LOG_SCOPE)
        if include_unknown:
            scopes.append(c.UNKNOWN_SCOPE)
        scopes.extend(extra)
        if include_storage and self.plan["action"] == "task-launch":
            scopes.append(art.storage_scope(self.plan["limits"]["output_bytes"]))
        self.approval.update(expires_at=expiry, server_expires_at=expiry,
                             user_approval_verbatim="SYNTHETIC ONLY " + " ".join(scopes))
        self.approval[c.QUIET] = 720
        self.open(expected=expected)

    def exercise(self, response, *, expected=0):
        sizes = []

        def injected(argv, **kwargs):
            assert argv[-1] == runner.command(self.plan) and kwargs["shell"] is False
            self.calls.append(argv)
            CALLS["ssh_popen_injected"] += 1
            policy = c.read_policy(self.policy)[0]

            def inspect(script):
                parsed = ast.parse(script)
                if self.plan["action"] != "upload":
                    args = parsed.body[-1].exc.args[0].args
                    cfg = json.loads(ast.literal_eval(args[0].args[0]))
                    assert cfg["entry"] == self.plan["entry"] and cfg["plan_sha256"] == self.plan_pin["sha256"]
                    for name in (b"a4_detached_supervisor_v13.py", b"a4_detached_supervisor_scan_v1.py",
                                 b"stabilization_artifacts_v5.py", b"a4_detached_remote_v14.py"):
                        assert name in script, name
                    if self.plan["action"] == "task-launch":
                        files = remote.base.package(cfg)
                        request = json.loads(files["training_request.json"])
                        assert request["preregistration_sha256"] == c.PREREG_SHA == art_prereg()
                        assert request["training"]["updates"] == 19200 and request["diagnostic_observation"] is False
                        assert request["training"]["head"] == c.HEADS[cfg["stage"]]
                        assert cfg["transport_seconds"] == 300 and cfg["gpu_memory_cap_mib"] == 7168
                    else:
                        assert cfg["return_bytes"] == 64 << 20 and "package_b64" not in cfg
                else:
                    assert b"preregistration.json" in script and c.PREREG_SHA.encode() in script
                sizes.append(len(script))

            with patch.multiple(fixtures, c=c, runner=runner, remote=remote, sup=sup):
                raw = response(self, policy)
            return fixtures.legacy.FakePopen(raw, b"", 0, inspect)

        assert runner.main(self.args, popen=injected) == expected
        assert len(self.calls) == len(sizes) == 1
        opened = self.root / "open.json"
        assert self.action("close", "--open-audit", str(opened), "--open-audit-sha256", c.sha(opened),
                           "--execution-started", "yes") == 0
        assert self.action("record-result") == 0
        row = c.read_policy(self.policy)[0][self.plan["entry"]]
        assert row["execution_forbidden"] and row["hold_released_by_gate"] is False
        return row, sizes[0]


def art_prereg():
    return json.loads((OUT / "MANIFEST_V1.json").read_bytes())["preregistration_sha256"]


def ready_task(root, draft):
    root.mkdir()
    plan = copy.deepcopy(draft)
    plan["status"] = READY
    files = plan["payload"]["files"]
    spec, auth = (c.json_pin(files[name]) for name in ("task_spec.json", "task_policy.json"))
    auth["calibration_pilot"].update(authorized=True, gpu_startup_queries_and_run_authorized=True,
                                     expires_at=(now() + timedelta(hours=11)).isoformat())
    files["task_policy.json"] = save(root / "tp.json", auth)
    spec.update(status=READY, per_task_user_execution_authorized=True)
    spec["controls"]["policy"]["sha256"] = files["task_policy.json"]["sha256"]
    files["task_spec.json"] = save(root / "ts.json", spec)
    c.validate_plan(plan)
    return plan


def ready_readback(draft, launch_case):
    plan = copy.deepcopy(draft)
    plan["status"] = READY
    plan["payload"].update(target_plan=launch_case.plan_pin, target_plan_sha256=launch_case.plan_pin["sha256"])
    return plan


def preflight(root, launch, policy, stage):
    root.mkdir()
    spec, request, _ = c.task_config(launch)
    projection = c.json_pin(launch["payload"]["files"]["task_policy.json"])
    bundle = launch["payload"]["bundle"]
    spec.update(module_root=str((OUT / "bundle").resolve()), output_dir=str(root / "no_training"))
    spec["plan"] = bundle["files"]["phase_plan.json"]
    spec["controls"].update({key: bundle["files"][name] for key, name in c.BUNDLE_CONTROLS.items()})
    request.update(output_dir=spec["output_dir"], model_sources={key: bundle["files"][name]
                                                                for key, name in c.BUNDLE_MODELS.items()})
    codec_link = launch["payload"]["codec_task"]
    codec_plan = c.json_pin(policy[codec_link["entry"]]["plan"])
    returned = c.SHARED / "A4_ACTIONS" / codec_link["entry"] / "ATTEMPT1/RETURNED"
    codec = request["codec"]
    codec.update(path=str(returned / "checkpoint.pt"), provenance_path=str(returned / "provenance.json"),
                 completion_path=str(returned / "completion.json"))
    spec["predecessor"] = {"codec_plan": codec_plan["payload"]["bundle"]["files"]["phase_plan.json"],
                           "codec_producer_request": codec_plan["payload"]["files"]["training_request.json"],
                           "codec_completion": pin(returned / "completion.json", codec["completion_sha256"])}
    spec["controls"]["request"] = save(root / "request.json", request)
    projection["calibration_pilot"]["request_sha256"] = spec["controls"]["request"]["sha256"]
    spec["controls"]["policy"] = save(root / "policy.json", projection)

    def execute(item, expected, as_stage=stage):
        args = [sys.executable, "-I", "-B", str(OUT / "bundle/a4_remote_stage_v16.py"), as_stage,
                "--spec", item["path"], "--spec-sha256", item["sha256"], "--preflight-only"]
        done = subprocess.run(args, capture_output=True, timeout=60)
        assert done.returncode == expected, done.stderr
        assert not Path(spec["output_dir"]).exists()
        return json.loads(done.stdout) if done.stdout else done.stderr.decode().strip()

    good = save(root / "spec.json", spec)
    accepted = execute(good, 0)
    assert accepted == {"status": "A4_PREFLIGHT_ONLY_NO_EXECUTION", "stage": stage,
                        "arrays_read": False, "gpu_used": False}, accepted
    bad = copy.deepcopy(spec)
    bad["controls"]["preregistration"] = pin(STALE_PREREG)
    stale = execute(save(root / "stale.json", bad), 2)
    assert "A4 rerun preregistration differs" in stale, stale
    other = "output_only" if stage == "raw" else "raw"
    crossed = execute(good, 2, as_stage=other)
    assert "differs" in crossed, crossed
    return {"accepted": accepted, "stale_preregistration_refused": stale[-160:],
            "wrong_stage_argument_refused": crossed[-160:]}


BASE_RECEIPT = fixtures.launch_receipt


def receipt(plan, plan_sha, marker):
    value = BASE_RECEIPT(plan, plan_sha, marker)
    value.update(stage=plan["payload"]["stage"], bundle_root=plan["payload"]["bundle"]["root"],
                 gpu_memory_cap_mib=7168, server_started_at=now().isoformat())
    return value


def upload_result(case, _policy):
    value = json.loads(case.envelope())
    value["task_stderr"] = None
    return canonical(value)


def worker_identity(request, spec, updates):
    """Independent copy of run v10's identity (lines 152-154, 192-195): codec only when loaded."""
    training = request["training"]
    return {"attempt_id": request["attempt_id"], "head": training["head"], "q": training["q"],
            "seed": training["seed"], "learning_rate": training["learning_rate"], "updates": updates,
            "interval": updates // 20, "preregistration_sha256": spec["controls"]["preregistration"]["sha256"],
            "codec_sha256": None if training["head"] == "raw_waypoint" else request["codec"]["sha256"]}


def prefix_curve(identity, validations, checkpoint):
    best = min(validations, key=lambda item: item["V0_ADE"])
    point = {"name": "prefix_best_checkpoint_u%d.pt" % best["update"], "sha256": digest(checkpoint),
             "bytes": len(checkpoint), "best_update": best["update"]}
    return canonical({"schema": "skillformer_calibration_prefix_v1", "status": "CALIBRATION_PREFIX_ONLY",
                      "identity": identity, "validations": validations, "best_update": best["update"],
                      "best_V0_ADE": best["V0_ADE"], "rescaled_count": 1, "ordinary_clip_count": 3,
                      "checkpoint": point}), point


def completion_fixture(launch_case, *, curve_checkpoint=None):
    plan = launch_case.plan
    spec, request, _ = c.task_config(plan)
    training = request["training"]
    stamp = now().isoformat()
    check = fixtures.startup()
    checks = {name: dict(check, phase=name, checked_at_utc=stamp) for name in ("startup", "post_load")}
    validations = [{"update": step, "V0_ADE": float(20 - index)} for index, step in enumerate(range(960, 19201, 960))]
    checkpoint = b"SYNTHETIC CHECKPOINT " + training["head"].encode()
    curve, point = prefix_curve(worker_identity(request, spec, 19200), validations, curve_checkpoint or checkpoint)
    result = {"actual_updates": 19200, "q": training["q"], "head": training["head"], "seed": training["seed"],
              "learning_rate": training["learning_rate"], "batch_size": 32, "precision": "fp32",
              "scheduler_horizon": 19200, "ordinary_clip_count": 3, "validations": validations,
              "best_update": 19200, "best_V0_ADE": 1.0, "gradient_norm_rescaled_count": 1,
              "gradient_norm_rescaled_steps": [EVENT], "gradient_norm_rescaled_log": {
                  "name": art.LOG, "bytes": len(EVENT_BYTES), "sha256": digest(EVENT_BYTES)}}
    ids = {"attempt_id": request["attempt_id"], "request_sha256": spec["controls"]["request"]["sha256"],
           "contract_id": c.CONTRACT, "freeze_sha256": spec["controls"]["freeze"]["sha256"],
           "checkpoint_sha256": digest(checkpoint)}
    prov = canonical(dict(ids, schema="skillformer_training_provenance_v3", status="PENDING_PARENT_ACCEPTANCE",
                authorization_key="calibration_pilot", training_request=training, codec_asset=request.get("codec"),
                input_control_sha256={key: row["sha256"] for key, row in spec["controls"].items()},
                code_sha256=request["training_code_sha256"], R03_code_sha256=request["code_sha256"],
                model_sources=request["model_sources"], data_sha256={
                    role: c.file_shas(items) for role, items in request["data_artifacts"].items()},
                result=result, gpu_checks=checks, peak_allocated_bytes=1, peak_reserved_bytes=2,
                gpu_memory_cap_mib=7168, shared_resource_timing=True,
                prefix={"curve": {"name": art.CURVE, "bytes": len(curve), "sha256": digest(curve)},
                        "checkpoint": dict(point, name="prefix/" + point["name"])}))
    completion = canonical(dict(ids, schema="skillformer_training_completion_v3", status="ACCEPTED_BY_PARENT_SUPERVISOR",
                                parent_supervision="SUCCESS", child_exit_code=0, provenance_sha256=digest(prov)))
    details = {"kind": "s6", "status": "COMPLETE", "producer_attempt_id": ids["attempt_id"],
               "producer_request_sha256": ids["request_sha256"], "checkpoint_sha256": digest(checkpoint),
               "provenance_sha256": digest(prov), "completion_sha256": digest(completion),
               "artifact_bytes": len(checkpoint) + len(prov) + len(EVENT_BYTES),
               "gpu_checks_sha256": {key: digest(canonical(obs)) for key, obs in checks.items()}}
    task = {"schema": c.RESULT_SCHEMA, "entry": plan["entry"], "action": "task",
            "plan_sha256": launch_case.plan_pin["sha256"], "remote_root": plan["remote_root"],
            "server_started_at": stamp, "server_finished_at": stamp, "child_started_at": stamp,
            "child_finished_at": stamp, "child_exit": 0, "status": "TASK_COMPLETE", "error": None,
            "details": details, "verified_files": c.file_shas(plan["payload"]["bundle"]["files"]),
            "task_stderr": None}
    files = {"checkpoint.pt": checkpoint, "provenance.json": prov, "completion.json": completion,
             art.LOG: EVENT_BYTES, art.CURVE: curve}
    return task, files, checks


LAUNCH_RECEIPTS = {}


def recording_launch_result(case, policy):
    """Launch wire whose receipt (with stage) is kept, so readback can return the registered receipt."""
    def keep(plan, plan_sha, marker):
        value = receipt(plan, plan_sha, marker)
        LAUNCH_RECEIPTS[digest(canonical(value))] = value
        return value
    with patch.object(fixtures, "launch_receipt", keep):
        return fixtures.launch_result(case, policy)


def terminal_identity(policy, case, launch_case):
    target, marker = c.readback_target(policy, case.plan)
    identity = {"entry": target["entry"], "plan_sha256": launch_case.plan_pin["sha256"], "marker": marker, "attempt": 1}
    rec = LAUNCH_RECEIPTS[policy[target["entry"]]["launch_result"]["launch_sha256"]]
    return target, identity, rec


def completed(case, policy, launch_case, *, mutate=None):
    target, identity, rec = terminal_identity(policy, case, launch_case)
    task, files, checks = completion_fixture(launch_case)
    if mutate:
        mutate(files)
    task["artifacts"] = {name: remote.base.encode_artifact(raw) for name, raw in files.items()}
    watch, supervisor = {"pid": 10, "session": 10, "starttime": 1}, {"pid": 11, "session": 10, "starttime": 2}
    trace = [{"census": dict(EMPTY, matches=[watch, supervisor]), "signals": [], "round": 1,
              "unknown_details": [], "unknown_details_omitted": 0}]
    body = {"schema": sup.RESULT_SCHEMA, "task": task, "cleanup": trace}
    sha = digest(canonical(body))
    state = dict(identity, schema=sup.STATE_SCHEMA, status="COMPLETE", seq=3, written_at_utc=now().isoformat(),
                 watchdog=watch, supervisor=supervisor, result_sha256=sha, cleanup=trace)
    watchdog = dict(identity, schema=sup.WATCHDOG_SCHEMA, status="NOT_NEEDED", watchdog=watch,
                    scans=[{"census": dict(EMPTY, matches=[watch])}], written_monotonic=30.0)
    evidence = fixtures.file_evidence(target)
    evidence.update({"gpu_checks/" + key + ".json": remote.base.encode_artifact(canonical(obs))
                     for key, obs in checks.items()})
    return fixtures.wire(case, policy, outcome="COMPLETE", evidence=evidence, census=EMPTY, state=state,
                         state_sha256=digest(canonical(state)), watchdog=watchdog, terminal=body, terminal_sha256=sha,
                         completion_absent=False, launch=rec, launch_sha256=digest(canonical(rec)))


def failure_files(launch_case, *, attempt=None, lag=0, future=False):
    last = 4800 if lag else 4801  # lag: the commit of validation 4800 failed, so update 4800 is the last
    """Run v11 failure record (exact schema) whose log reference matches the returned log."""
    spec, request, _ = c.task_config(launch_case.plan)
    identity = worker_identity(request, spec, 19200)
    record_validations = [{"update": step, "V0_ADE": float(9 - index)} for index, step in
                          enumerate(range(960, 4801, 960))]
    curve_validations = record_validations[:len(record_validations) - lag]
    curve, _ = prefix_curve(identity, curve_validations, b"SYNTHETIC PREFIX CHECKPOINT")
    log = EVENT_BYTES if future else EARLY_LOG  # 9560 is beyond the 4801 + 1 updates reached
    record = {"status": "FAILED_RUN_PROGRESS", "identity": dict(identity, attempt_id=attempt or identity["attempt_id"]),
              "error": "nonfinite S6 gradient element", "phase": "training", "last_completed_update": last,
              "scheduler_horizon": 19200, "losses": [{"update": step, "loss": 1.0, "learning_rate_used": 3e-4,
                                                      "beta1_used": 0.9} for step in range(1, last + 1)],
              "validations": record_validations, "rescaled_count": 1,
              "rescaled_log": {"name": art.LOG, "count": 1, "complete_bytes": len(log), "bytes": len(log),
                               "sha256": digest(log), "events_match_log": True}, "unlogged_event": None,
              "ordinary_clip_count": 3, "training_seconds": 1.0, "job_seconds": 2.0,
              "accounting": {"fixed_batch_forward_backward_flops": 1000, "fixed_batch_size": 32,
                             "total_parameters": 180, "trainable_parameters": 180, "method": "m",
                             "inference_flops": "n"},
              "worker_seconds": 3.0}
    return curve, canonical(record), log


def failure_provenance(launch_case, *, attempt=None):
    """A finished worker's provenance (complete histories) as returned on a later failure."""
    _, files, _ = completion_fixture(launch_case)
    value = json.loads(files["provenance.json"])
    value["result"]["losses"] = [{"update": step, "loss": 1.0, "learning_rate_used": 3e-4, "beta1_used": 0.9}
                                 for step in range(1, 19201)]
    value["result"]["accounting"] = {"fixed_batch_forward_backward_flops": 1000, "fixed_batch_size": 32,
                                     "total_parameters": 180, "trainable_parameters": 180, "method": "m",
                                     "inference_flops": "n", "actual_updates": 19200,
                                     "training_flops_proxy": 1000 * 19200}
    value["result"]["training_seconds"] = 1.0
    if attempt:
        value["attempt_id"] = attempt
    return canonical(value)


def failed(case, policy, launch_case, *, curve=None, record=None, log=EVENT_BYTES + b'{"partial":',
           provenance=None):
    target, identity, rec = terminal_identity(policy, case, launch_case)
    watch = {"pid": 10, "session": 10, "starttime": 1}
    watchdog = dict(identity, schema=sup.WATCHDOG_SCHEMA, status="CLEARED", watchdog=watch,
                    scans=[{"census": dict(EMPTY, matches=[watch])}], written_monotonic=30.0,
                    signals=[{"pid": 11, "starttime": 2, "status": "SENT", "signal": "TERM"}])
    evidence = fixtures.file_evidence(target)
    for name, raw in ((art.LOG_PATH, log), (art.CURVE_PATH, curve), (art.FAILURE_PATH, record),
                      (art.PROVENANCE_PATH, provenance)):
        if raw is not None:
            evidence[name] = remote.base.encode_artifact(raw)
    return fixtures.wire(case, policy, outcome="WATCHDOG_KILLED", evidence=evidence, census=EMPTY, state=None,
                         watchdog=watchdog, terminal=None, completion_absent=True, launch=rec,
                         launch_sha256=digest(canonical(rec)), failure_schema=sup.FAILURE_SCHEMA)


def expect_refusal(label, call, needle):
    try:
        call()
    except (ValueError, KeyError, TypeError) as exc:
        assert needle in str(exc), (label, str(exc))
        return str(exc)[:200]
    raise AssertionError(label + " was accepted")


def supervisor_finish(root, launch_case, stage):
    report = {}

    def setup(name, *, curve_checkpoint=None):
        folder = root / name
        (folder / "training" / "prefix").mkdir(parents=True)
        (folder / "gpu_checks").mkdir()
        task, made, checks = completion_fixture(launch_case, curve_checkpoint=curve_checkpoint)
        for key, raw in made.items():
            (folder / "training" / key).write_bytes(raw)
        for key, obs in checks.items():
            (folder / "gpu_checks" / f"{key}.json").write_bytes(canonical(obs))
        (folder / "stdout.bin").write_bytes(canonical(task["details"]))
        (folder / "stderr.bin").write_bytes(b"")
        return folder, task, made

    launch = {"gpu_memory_cap_mib": 7168, "limits": launch_case.plan["limits"], "stage": stage}
    folder, task, made = setup("ok")
    assert sup.finish_stage(folder, launch, task) == "COMPLETE"
    assert base64.b64decode(task["artifacts"][art.CURVE]["b64"]) == made[art.CURVE]
    assert task["details"]["artifact_bytes"] == sum(len(made[n]) for n in ("checkpoint.pt", "provenance.json", art.LOG))
    report["pass"] = True
    folder, task, _ = setup("missing_curve")
    (folder / "training" / art.CURVE).unlink()
    report["missing_curve"] = expect_refusal("missing curve", lambda: sup.finish_stage(folder, launch, task),
                                             "prefix curve path differs")
    folder, task, made = setup("tampered_curve")
    (folder / "training" / art.CURVE).write_bytes(made[art.CURVE].replace(b'"V0_ADE":1.0', b'"V0_ADE":1.5'))
    report["tampered_curve"] = expect_refusal("tampered curve", lambda: sup.finish_stage(folder, launch, task),
                                              "prefix curve pin differs")
    folder, task, _ = setup("curve_checkpoint", curve_checkpoint=b"OTHER CHECKPOINT")
    report["curve_checkpoint"] = expect_refusal("curve checkpoint", lambda: sup.finish_stage(folder, launch, task),
                                                "prefix checkpoint differs from the final product")
    folder, task, _ = setup("wrong_stage")
    report["wrong_stage"] = expect_refusal(
        "wrong stage", lambda: sup.finish_stage(folder, dict(launch, stage="raw" if stage == "output_only"
                                                              else "output_only"), task), "V0 curve")
    return report


def released_copy(live):
    policy = json.loads(live)
    policy[HISTORICAL_RAW] = dict(policy[HISTORICAL_RAW], remote_occupancy="RELEASED",
                                  SYNTHETIC_TEST_COPY_ONLY="historical ATTEMPT2 readback pending in the live policy")
    return json.dumps(policy, indent=2, sort_keys=True).encode("utf-8") + b"\n"


def main():
    # Short names: RETURNED paths must stay under the Windows 260-character limit (LongPathsEnabled=0).
    while True:
        work = HERE / "test-evidence" / ("T%03x" % (time.time_ns() % 0xfff))
        try:
            work.mkdir(parents=True)
            break
        except FileExistsError:
            continue
    live = c.LIVE_POLICY.read_bytes()
    policy = json.loads(live)
    manifest = c.json_pin(pin(OUT / "MANIFEST_V1.json"))
    plans = {name: c.json_pin(item) for name, item in manifest["plans"].items()}
    for plan in plans.values():
        c.validate_plan(plan, ready=False)
    results = {"synthetic_policy_copy": "historical raw row RELEASED in copies only", "preflight": {}}
    launches = {stage: ready_task(work / ("controls_" + stage), plans[stage + "_launch"]) for stage in c.HEADS}
    for stage in c.HEADS:
        results["preflight"][stage] = preflight(work / ("pre_" + stage), launches[stage], policy, stage)
    bad_link = copy.deepcopy(launches["output_only"])
    bad_link["payload"]["raw_task_entry"] = HISTORICAL_RAW
    results["output_only_old_raw_link_refused"] = expect_refusal(
        "old raw link", lambda: c.validate_plan(bad_link), "output_only raw predecessor differs")
    base = released_copy(live)
    upload = dict(plans["upload"], status=READY)
    with patch.object(template, "c", c):
        up = Case(work / "up", base, upload)
        up.open_local()
        uploaded, up_bytes = up.exercise(upload_result)
        assert uploaded["status"] == "PASS" and uploaded["file_sha256"] == c.file_shas(upload["payload"]["files"])
        blocked = Case(work / "bl", live, launches["raw"])  # unmodified live bytes: historical raw active
        assert blocked.action("init", "--request", str(blocked.request), "--request-sha256",
                              c.sha(blocked.request)) == 0
        blocked_ap = save(blocked.root / "approval.json", blocked.approval)
        assert blocked.action("open", "--approval", blocked_ap["path"], "--approval-sha256",
                              blocked_ap["sha256"]) == 2
        results["historical_occupancy_blocks_open"] = True
        denied = Case(work / "sc", up.policy.read_bytes(), launches["raw"])
        denied.open_local(include_unknown=False, expected=2)
        nostore = Case(work / "ns", up.policy.read_bytes(), launches["raw"])
        nostore.open_local(include_storage=False, expected=2)
        results["launch_without_storage_scope_refused"] = True
        early = Case(work / "eo", up.policy.read_bytes(), launches["output_only"])
        early.open_local(expected=2)  # raw has not run: output_only dependency refuses
        raw_task = Case(work / "rt", up.policy.read_bytes(), launches["raw"])
        raw_task.open_local()
        launched, launch_bytes = raw_task.exercise(recording_launch_result)
        assert launched["status"] == launched["remote_occupancy"] == "LAUNCHED"
        results["supervisor_raw"] = supervisor_finish(work / "fr", raw_task, "raw")
        raw_readback = ready_readback(plans["raw_readback"], raw_task)
        scope = Case(work / "rs", raw_task.policy.read_bytes(), raw_readback)
        scope.open_local(include_log=False, expected=2)
        old_scope = Case(work / "os", raw_task.policy.read_bytes(), raw_readback)  # v3 text lacks provenance
        old_scope.open_local(include_log=False, expected=2, extra=(
            "read training/gradient_norm_rescaled.jsonl, training/prefix/prefix_curve.json and "
            "training/prefix/failure_record.json as optional raw evidence within the approved caps",))
        results["readback_old_scope_without_provenance_refused"] = True
        for label, mutate in (
                ("bad_curve", lambda f: f.__setitem__(art.CURVE, f[art.CURVE].replace(b'"V0_ADE":1.0', b'"V0_ADE":0.5'))),
                ("missing_curve", lambda f: f.pop(art.CURVE)),
                ("bad_log", lambda f: f.__setitem__(art.LOG, canonical(dict(EVENT, update=9561))))):
            negative = Case(work / SHORT[label], raw_task.policy.read_bytes(), raw_readback)
            negative.open_local()
            row, _ = negative.exercise(lambda case, p, m=mutate: completed(case, p, raw_task, mutate=m), expected=2)
            assert row["status"] == "READBACK_FAILED" and negative.action("reconcile") == 2, label
            results["readback_" + label + "_refused"] = True
        raw_ok = Case(work / "rr", raw_task.policy.read_bytes(), raw_readback)
        raw_ok.open_local()
        row, rb_bytes = raw_ok.exercise(lambda case, p: completed(case, p, raw_task))
        verified = row["readback_result"]
        _, files, _ = completion_fixture(raw_task)
        assert verified["outcome"] == "COMPLETE" and verified["prefix_curve_sha256"] == digest(files[art.CURVE])
        assert verified["gradient_norm_rescaled_log_status"] == "VERIFIED_COMPLETE"
        record = c.record_path(raw_readback, raw_ok.plan_pin, raw_ok.policy)
        assert (record / "RETURNED" / art.CURVE_PATH).read_bytes() == files[art.CURVE]
        assert raw_ok.action("reconcile") == 0
        assert c.read_policy(raw_ok.policy)[0][c.RAW_TASK]["remote_occupancy"] == "RELEASED"
        results["raw_complete"] = {key: verified[key] for key in ("outcome", "prefix_curve_sha256", "eligible_for_u")}

        prefix_cases = {}
        for label, kwargs, status in (
                ("valid", {}, "FAILURE_PREFIX_EVIDENCE"),
                ("lag_one", {"lag": 1}, "FAILURE_PREFIX_EVIDENCE"),
                ("other_attempt", {"attempt": "other_attempt"}, "FAILURE_PREFIX_EVIDENCE_INVALID"),
                ("lag_two", {"lag": 2}, "FAILURE_PREFIX_EVIDENCE_INVALID"),
                ("future_event", {"future": True}, "FAILURE_PREFIX_EVIDENCE_INVALID"),
                ("no_record", {}, "FAILURE_PREFIX_EVIDENCE")):
            curve, rec, log = failure_files(raw_task, **kwargs)
            if label == "no_record":  # killed writer: no failure record, partial last log line
                rec, log = None, log + b'{"update":'

            case = Case(work / SHORT[label], raw_task.policy.read_bytes(), raw_readback)
            case.open_local()
            row, _ = case.exercise(lambda cs, p, a=curve, b=rec, g=log: failed(cs, p, raw_task, curve=a, record=b,
                                                                               log=g))
            result = row["readback_result"]
            assert result["outcome"] == "WATCHDOG_KILLED" and "eligible_for_u" not in result
            assert result["prefix_evidence"]["status"] == status, (label, result["prefix_evidence"])
            assert result["gradient_norm_rescaled_log_status"] == "FAILURE_RAW_BYTES"
            assert case.action("reconcile") == 0
            prefix_cases[label] = result["prefix_evidence"]["status"]
            if label == "valid":
                failed_policy = case.policy.read_bytes()
        oversize = Case(work / "fo", raw_task.policy.read_bytes(), raw_readback)
        oversize.open_local()
        row, _ = oversize.exercise(lambda cs, p: failed(cs, p, raw_task, curve=b"x" * (art.CURVE_CAP + 1)),
                                   expected=2)
        assert row["status"] == "READBACK_FAILED"
        prefix_cases["curve_over_cap"] = "READBACK_FAILED"
        for label, attempt, status in (("prov_ok", None, "FAILURE_PROVENANCE_EVIDENCE"),
                                       ("prov_bad", "other_attempt", "FAILURE_PROVENANCE_EVIDENCE_INVALID")):
            case = Case(work / label[-2:], raw_task.policy.read_bytes(), raw_readback)
            case.open_local()
            prov = failure_provenance(raw_task, attempt=attempt)
            row, _ = case.exercise(lambda cs, p, g=prov: failed(cs, p, raw_task, log=None, provenance=g))
            result = row["readback_result"]
            assert result["outcome"] == "WATCHDOG_KILLED"
            evidence = result["prefix_evidence"]
            assert evidence["status"] == {"FAILURE_PROVENANCE_EVIDENCE": "FAILURE_PREFIX_EVIDENCE",
                                          "FAILURE_PROVENANCE_EVIDENCE_INVALID": "FAILURE_PREFIX_EVIDENCE_INVALID"}[
                                              status], evidence
            assert status.endswith("INVALID") or evidence["provenance"]["actual_updates"] == 19200, evidence
            assert case.action("reconcile") == 0
            prefix_cases[label] = status
        results["failure_readback"] = prefix_cases

        after_failure = Case(work / "oa", failed_policy, launches["output_only"])
        after_failure.open_local(expected=2)
        results["output_only_refused_after_raw_failure"] = True
        oo_task = Case(work / "ot", raw_ok.policy.read_bytes(), launches["output_only"])
        oo_task.open_local()
        launched, oo_launch_bytes = oo_task.exercise(recording_launch_result)
        assert launched["remote_occupancy"] == "LAUNCHED"
        results["supervisor_output_only"] = supervisor_finish(work / "fq", oo_task, "output_only")
        oo_readback = ready_readback(plans["output_only_readback"], oo_task)
        oo_ok = Case(work / "ro", oo_task.policy.read_bytes(), oo_readback)
        oo_ok.open_local()
        row, _ = oo_ok.exercise(lambda case, p: completed(case, p, oo_task))
        assert row["readback_result"]["outcome"] == "COMPLETE" and row["readback_result"]["stage"] == "output_only"
        assert oo_ok.action("reconcile") == 0
        results["output_only_complete"] = {key: row["readback_result"][key] for key in ("outcome", "stage")}
    assert c.LIVE_POLICY.read_bytes() == live
    results.update(status="PASS_LOCAL_ONLY", ssh_popen_injected=CALLS["ssh_popen_injected"],
                   payload_bytes={"upload": up_bytes, "raw_launch": launch_bytes, "readback": rb_bytes,
                                  "output_only_launch": oo_launch_bytes},
                   manifest_sha256=c.sha(OUT / "MANIFEST_V1.json"), live_policy_sha256=digest(live),
                   python=sys.version.split()[0])
    print(save(work / "RESULTS.json", results))
    print(json.dumps(results, indent=1))


if __name__ == "__main__":
    main()
