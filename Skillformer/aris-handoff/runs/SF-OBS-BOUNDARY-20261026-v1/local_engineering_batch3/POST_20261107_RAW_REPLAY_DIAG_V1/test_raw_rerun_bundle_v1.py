"""Local raw rerun preflight and v14 upload/launch/readback tests with no network."""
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
import a4_action_common_v14 as c
import a4_action_gate_v14 as gate
import a4_action_runner_v14 as runner
import a4_detached_remote_v8 as remote
import a4_detached_supervisor_v7 as sup
import test_a4_detached_chain_v1 as fixtures
import test_shared_gpu_gate_runner_v1 as template
from a4_action_wire_v3 import canonical, digest, now
from prepare_raw_rerun_v1 import BASELINE, BASELINE_SHA, OUT, pin, save
from raw_rerun_artifacts_v1 import LOG, LOG_PATH, LOG_SCOPE, validate_log

READY = "READY_FOR_SEPARATE_USER_APPROVAL"
EMPTY = {"matches": [], "unreadable": 0, "unknown": 0, "excluded": []}
EVENT = {"update": 14676, "total_gradient_norm": "+inf", "top_parameter_norms": [{"parameter": "p", "norm": 1e20}]}
EVENT_BYTES = canonical(EVENT)


class Case(template.Case):
    def action(self, mode, *args):
        return gate.main([mode, *self.args, "--before-sha256", c.sha(self.policy),
                          "--audit", str(self.root / (mode + ".json")), *args])

    def open_local(self, *, include_unknown=True, include_log=True, expected=0):
        expiry = (now() + timedelta(hours=12)).isoformat()
        scopes = [c.SIGNAL_SCOPE, c.PROC_SCOPE]
        if include_log:
            scopes.append(LOG_SCOPE)
        if include_unknown:
            scopes.append(c.UNKNOWN_SCOPE)
        self.approval.update(expires_at=expiry, server_expires_at=expiry,
                             user_approval_verbatim="SYNTHETIC ONLY " + " ".join(scopes))
        self.approval[c.QUIET] = 720
        self.open(expected=expected)

    def exercise(self, response, *, expected=0):
        sizes = []

        def injected(argv, **kwargs):
            assert argv[-1] == runner.command(self.plan) and kwargs["shell"] is False
            self.calls.append(argv)
            policy = c.read_policy(self.policy)[0]

            def inspect(script):
                parsed = ast.parse(script)
                if self.plan["action"] != "upload":
                    args = parsed.body[-1].exc.args[0].args
                    cfg = json.loads(ast.literal_eval(args[0].args[0]))
                    assert cfg["entry"] == self.plan["entry"] and cfg["plan_sha256"] == self.plan_pin["sha256"]
                    assert b"a4_detached_supervisor_v7.py" in script and b"a4_detached_supervisor_scan_v1.py" in script
                    if self.plan["action"] == "task-launch":
                        files = remote.base.package(cfg)
                        request = json.loads(files["training_request.json"])
                        assert request["preregistration_sha256"] == c.PREREG_SHA
                        assert request["training"]["updates"] == 19200 and request["diagnostic_observation"] is False
                        assert [Path(path).name for path in cfg["role_roots"]] == ["D0", "V0"]
                        assert cfg["transport_seconds"] == 300 and cfg["gpu_memory_cap_mib"] == 7168
                    else:
                        assert cfg["return_bytes"] == 64 << 20 and "package_b64" not in cfg and "role_roots" not in cfg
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


def preflight(root, launch, policy):
    root.mkdir()
    spec, request, auth = c.task_config(launch)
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

    def execute(item, expected):
        args = [sys.executable, "-I", "-B", str(OUT / "bundle/a4_remote_stage_v10.py"), "raw",
                "--spec", item["path"], "--spec-sha256", item["sha256"], "--preflight-only"]
        done = subprocess.run(args, capture_output=True, timeout=30)
        assert done.returncode == expected, done.stderr
        assert not Path(spec["output_dir"]).exists()
        return json.loads(done.stdout) if done.stdout else done.stderr.decode().strip()

    accepted = execute(save(root / "spec.json", spec), 0)
    assert accepted == {"status": "A4_PREFLIGHT_ONLY_NO_EXECUTION", "stage": "raw",
                        "arrays_read": False, "gpu_used": False}
    bad = copy.deepcopy(spec)
    baseline, = (HERE / "NONFINITE_PREREG_WRITE_PACKAGE_V1/WRITE_RECORD_V1").glob("preregistration_before*.json")
    bad["controls"]["preregistration"] = pin(baseline)
    failure = execute(save(root / "stale.json", bad), 2)
    assert "raw rerun preregistration differs" in failure, failure
    return {"actual_stage_v10": accepted, "stale_preregistration_refused": failure}


def upload_result(case, _policy):
    value = json.loads(case.envelope())
    value["task_stderr"] = None
    return canonical(value)


def completion_fixture(launch_case):
    plan = launch_case.plan
    spec, request, _ = c.task_config(plan)
    stamp = now().isoformat()
    check = fixtures.startup()
    checks = {name: dict(check, phase=name, checked_at_utc=stamp) for name in ("startup", "post_load")}
    curve = [{"update": step, "V0_ADE": float(20 - index)} for index, step in
             enumerate(range(960, 19201, 960))]
    result = {"actual_updates": 19200, "q": "full", "head": "raw_waypoint", "seed": 1001,
              "learning_rate": 3e-4, "batch_size": 32, "precision": "fp32", "validations": curve,
              "best_update": 19200, "best_V0_ADE": 1.0, "gradient_norm_zeroed_count": 1,
              "gradient_norm_zeroed_steps": [EVENT], "gradient_norm_zeroed_log": {
                  "name": LOG, "bytes": len(EVENT_BYTES), "sha256": digest(EVENT_BYTES)}}
    checkpoint = b"SYNTHETIC CHECKPOINT"
    ids = {"attempt_id": request["attempt_id"], "request_sha256": spec["controls"]["request"]["sha256"],
           "contract_id": c.CONTRACT, "freeze_sha256": spec["controls"]["freeze"]["sha256"],
           "checkpoint_sha256": digest(checkpoint)}
    prov = canonical(dict(ids, schema="skillformer_training_provenance_v3", status="PENDING_PARENT_ACCEPTANCE",
                authorization_key="calibration_pilot", training_request=request["training"],
                input_control_sha256={key: row["sha256"] for key, row in spec["controls"].items()},
                code_sha256=request["training_code_sha256"], R03_code_sha256=request["code_sha256"],
                model_sources=request["model_sources"], data_sha256={
                    role: c.file_shas(items) for role, items in request["data_artifacts"].items()},
                result=result, gpu_checks=checks, peak_allocated_bytes=1, peak_reserved_bytes=2,
                gpu_memory_cap_mib=7168, shared_resource_timing=True))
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
    raw_files = {"checkpoint.pt": checkpoint, "provenance.json": prov, "completion.json": completion,
                 LOG: EVENT_BYTES}
    return task, raw_files, checks


def completed(case, policy, launch_case, *, corrupt=False):
    target, marker = c.readback_target(policy, case.plan)
    task, files, checks = completion_fixture(launch_case)
    if corrupt:
        files[LOG] = canonical(dict(EVENT, update=1))
    task["artifacts"] = {name: remote.base.encode_artifact(raw) for name, raw in files.items()}
    identity = {"entry": target["entry"], "plan_sha256": launch_case.plan_pin["sha256"], "marker": marker, "attempt": 1}
    watch, supervisor = {"pid": 10, "session": 10, "starttime": 1}, {"pid": 11, "session": 10, "starttime": 2}
    trace = [{"census": dict(EMPTY, matches=[watch, supervisor]), "signals": [], "round": 1,
              "unknown_details": [], "unknown_details_omitted": 0}]
    body = {"schema": sup.RESULT_SCHEMA, "task": task, "cleanup": trace}
    sha = digest(canonical(body))
    state = dict(identity, schema=sup.STATE_SCHEMA, status="COMPLETE", seq=3, written_at_utc=now().isoformat(),
                 watchdog=watch, supervisor=supervisor, result_sha256=sha, cleanup=trace)
    watchdog = dict(identity, schema=sup.WATCHDOG_SCHEMA, status="NOT_NEEDED", watchdog=watch,
                    scans=[{"census": dict(EMPTY, matches=[watch])}], written_monotonic=30.0)
    receipt = fixtures.launch_receipt(target, identity["plan_sha256"], marker)
    evidence = fixtures.file_evidence(target)
    evidence.update({"gpu_checks/" + key + ".json": remote.base.encode_artifact(canonical(obs))
                     for key, obs in checks.items()})
    return fixtures.wire(case, policy, outcome="COMPLETE", evidence=evidence, census=EMPTY, state=state,
                         state_sha256=digest(canonical(state)), watchdog=watchdog, terminal=body, terminal_sha256=sha,
                         completion_absent=False, launch=receipt, launch_sha256=digest(canonical(receipt)))


def supervisor_finish(root, launch_case):
    root.mkdir()
    (root / "training").mkdir()
    (root / "gpu_checks").mkdir()
    task, files, checks = completion_fixture(launch_case)
    for name, raw in files.items():
        (root / "training" / name).write_bytes(raw)
    for key, obs in checks.items():
        (root / "gpu_checks" / f"{key}.json").write_bytes(canonical(obs))
    (root / "stdout.bin").write_bytes(canonical(task["details"]))
    (root / "stderr.bin").write_bytes(b"")
    launch = {"gpu_memory_cap_mib": 7168, "limits": launch_case.plan["limits"]}
    assert sup.finish_stage(root, launch, task) == "COMPLETE"
    assert base64.b64decode(task["artifacts"][LOG]["b64"]) == EVENT_BYTES
    no_log = {"result": {"gradient_norm_zeroed_count": 0, "gradient_norm_zeroed_steps": [],
                         "gradient_norm_zeroed_log": None}}
    validate_log(no_log, None)
    try:
        validate_log(no_log, EVENT_BYTES)
    except ValueError as exc:
        assert "unexpected zeroed-gradient log" in str(exc)
    else:
        raise AssertionError("unexpected log was accepted")
    (root / "training" / LOG).write_bytes(canonical(dict(EVENT, update=1)))
    try:
        sup.finish_stage(root, launch, task)
    except ValueError as exc:
        assert "log/provenance differs" in str(exc)
    else:
        raise AssertionError("supervisor accepted changed log")


def failed_after_zeroing(case, policy, launch_case):
    target, marker = c.readback_target(policy, case.plan)
    identity = {"entry": target["entry"], "plan_sha256": launch_case.plan_pin["sha256"],
                "marker": marker, "attempt": 1}
    watch = {"pid": 10, "session": 10, "starttime": 1}
    watchdog = dict(identity, schema=sup.WATCHDOG_SCHEMA, status="CLEARED", watchdog=watch,
                    scans=[{"census": dict(EMPTY, matches=[watch])}], written_monotonic=30.0,
                    signals=[{"pid": 11, "starttime": 2, "status": "SENT", "signal": "TERM"}])
    receipt = fixtures.launch_receipt(target, identity["plan_sha256"], marker)
    evidence = fixtures.file_evidence(target)
    evidence[LOG_PATH] = remote.base.encode_artifact(EVENT_BYTES + b'{"partial":')
    return fixtures.wire(case, policy, outcome="WATCHDOG_KILLED", evidence=evidence, census=EMPTY, state=None,
                         watchdog=watchdog, terminal=None, completion_absent=True, launch=receipt,
                         launch_sha256=digest(canonical(receipt)), failure_schema=sup.FAILURE_SCHEMA)


def main():
    work = HERE / "test-evidence" / f"RR_{time.time_ns():x}"
    work.mkdir()
    live = c.LIVE_POLICY.read_bytes()
    policy = json.loads(live)
    plans = {mode: c.json_pin(pin(OUT / f"{mode.upper()}_DRAFT.json")) for mode in ("upload", "launch", "readback")}
    for plan in plans.values():
        c.validate_plan(plan, ready=False)
    old = c.json_pin(pin(BASELINE, BASELINE_SHA))
    assert plans["launch"]["limits"] == old["limits"]
    old_request = c.json_pin(old["payload"]["files"]["training_request.json"])
    assert c.json_pin(plans["launch"]["payload"]["files"]["training_request.json"])["training"] == old_request["training"]
    launch = ready_task(work / "controls", plans["launch"])
    pre = preflight(work / "pre", launch, policy)
    upload = dict(plans["upload"], status=READY)
    with patch.object(template, "c", c):
        up = Case(work / "up", live, upload)
        up.open_local()
        uploaded, up_bytes = up.exercise(upload_result)
        assert uploaded["status"] == "PASS"
        assert uploaded["file_sha256"] == c.file_shas(upload["payload"]["files"])
        denied = Case(work / "scope", up.policy.read_bytes(), launch)
        denied.open_local(include_unknown=False, expected=2)
        task = Case(work / "task", up.policy.read_bytes(), launch)
        task.open_local()
        launched, launch_bytes = task.exercise(fixtures.launch_result)
        assert launched["status"] == launched["remote_occupancy"] == "LAUNCHED"
        supervisor_finish(work / "finish", task)
        readback = copy.deepcopy(plans["readback"])
        readback["status"] = READY
        readback["payload"].update(target_plan=task.plan_pin, target_plan_sha256=task.plan_pin["sha256"])
        read_scope = Case(work / "logscope", task.policy.read_bytes(), readback)
        read_scope.open_local(include_log=False, expected=2)
        negative = Case(work / "badlog", task.policy.read_bytes(), readback)
        negative.open_local()
        failed, _ = negative.exercise(lambda case, p: completed(case, p, task, corrupt=True), expected=2)
        assert failed["status"] == "READBACK_FAILED" and negative.action("reconcile") == 2
        positive = Case(work / "read", task.policy.read_bytes(), readback)
        positive.open_local()
        row, rb_bytes = positive.exercise(lambda case, p: completed(case, p, task))
        assert row["readback_result"]["outcome"] == "COMPLETE"
        assert row["readback_result"]["zeroed_gradient_log_sha256"] == digest(EVENT_BYTES)
        assert row["readback_result"]["zeroed_gradient_log_status"] == "VERIFIED_COMPLETE"
        record = c.record_path(readback, positive.plan_pin, positive.policy)
        assert (record / "RETURNED" / LOG_PATH).read_bytes() == EVENT_BYTES
        assert positive.action("reconcile") == 0
        assert c.read_policy(positive.policy)[0][c.RAW_TASK]["remote_occupancy"] == "RELEASED"
        failure = Case(work / "partial", task.policy.read_bytes(), readback)
        failure.open_local()
        row, _ = failure.exercise(lambda case, p: failed_after_zeroing(case, p, task))
        result = row["readback_result"]
        assert result["outcome"] == "WATCHDOG_KILLED" and result["zeroed_gradient_log_status"] == "FAILURE_RAW_BYTES"
        assert result["zeroed_gradient_log_sha256"] == digest(EVENT_BYTES + b'{"partial":')
        assert "eligible_for_u" not in result
        assert failure.action("reconcile") == 0
    assert c.LIVE_POLICY.read_bytes() == live
    outcome = {"status": "PASS_LOCAL_ONLY", "preflight": pre, "synthetic_policy_copy": True,
               "ssh_popen_injected": 5, "upload_files": len(upload["payload"]["files"]),
               "payload_bytes": {"upload": up_bytes, "launch": launch_bytes, "readback": rb_bytes},
               "bad_log_refused": True, "unknown_scope_required": True, "readback_log_scope_required": True,
               "failure_partial_log_preserved": True, "supervisor_finish_pass": True,
               "zeroed_gradient_log_sha256": digest(EVENT_BYTES), "live_policy_sha256": digest(live)}
    print(save(work / "RESULTS.json", outcome))
    print(json.dumps(outcome))


if __name__ == "__main__":
    main()
