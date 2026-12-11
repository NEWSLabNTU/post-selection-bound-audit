"""Actual gate/runner and v7 preflight on local copies; only SSH Popen is injected."""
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
NATIVE = HERE.parent / "POST_20261106_A4_NATIVE_PREP_V1"
DIAG = HERE.parent / "POST_20261106_RAW_DIVERGENCE_V1"
sys.path[:0] = [str(HERE), str(NATIVE), str(DIAG)]
import a4_action_common_v8 as c
import a4_action_gate_v8 as gate
import a4_action_runner_v8 as runner
import a4_detached_remote_v1 as remote
import a4_detached_supervisor_v1 as sup
import a4_remote_stage_v7 as stage
import formal_training_boundary_v6 as boundary
import formal_calibration_run_v5 as calibration
import test_a4_native_e1_e2_v1 as legacy
import test_a4_native_prep_v1 as preflight_fixture
from prepare_a4_native_v1 import pin, save
from prepare_a4_native_v2 import render
from a4_action_wire_v3 import canonical, digest, now, timeouts

EMPTY = {"matches": [], "unknown": 0, "unreadable": 0}
BUNDLE_ENTRY = "a4_test_detached_bundle"


def draft_task(folder, template, bundle, policy, entry, diagnostic=True):
    folder.mkdir()
    old = template["payload"]["files"]
    spec, req = (c.json_pin(old[name]) for name in ("task_spec.json", "training_request.json"))
    root, br = c.WORK + "/" + entry, bundle["remote_root"]
    files = bundle["payload"]["files"]
    req.update(attempt_id=entry + "_attempt1", output_dir=root + "/training")
    req["model_sources"] = {key: dict(path=br + "/" + name, sha256=files[name]["sha256"])
                            for key, name in c.BUNDLE_MODELS.items()}
    req["diagnostic_observation"] = diagnostic
    req["training_code_sha256"] = {name: c.REVIEWED[name] for name in boundary.training_files(req, "calibration_pilot")}
    req["calibration_code_sha256"] = {"formal_calibration_run_v5.py": c.REVIEWED["formal_calibration_run_v5.py"]}
    req_pin = save(folder / "training_request.json", req)
    controls = {key: dict(path=br + "/" + name, sha256=files[name]["sha256"]) for key, name in c.BUNDLE_CONTROLS.items()}
    controls["request"] = dict(path=root + "/training_request.json", sha256=req_pin["sha256"])
    projection = save(folder / "task_policy.json", legacy.task_projection(policy, req, controls, req_pin["sha256"]))
    controls["policy"] = dict(path=root + "/task_policy.json", sha256=projection["sha256"])
    spec.update(output_dir=req["output_dir"], module_root=br, module_sha256=c.REVIEWED, controls=controls,
                plan=dict(path=br + "/phase_plan.json", sha256=files["phase_plan.json"]["sha256"]))
    spec_pin = save(folder / "task_spec.json", spec)
    plan = dict(template, schema=c.PLAN_SCHEMA, entry=entry, action="task-launch", remote_root=root,
                chain_sha256=c.chain_pins())
    plan["payload"] = dict(template["payload"], bundle={"entry": bundle["entry"], "root": br, "files": files},
                           files={"task_spec.json": spec_pin, "task_policy.json": projection,
                                  "training_request.json": req_pin})
    c.validate_plan(plan)
    return plan


def fixture(base, policy):
    up, tasks, previous, producer, results = render(
        base / "orig", project_test_policy=lambda req, ctl, sha: legacy.task_projection(policy, req, ctl, sha))
    files = up["payload"]["files"]
    expected = c.bundle_pins()
    for name in list(files):
        if name in {"a4_remote_stage_v6.py", "formal_calibration_run_v4.py"}:
            del files[name]
    for name in expected:
        if name in files:
            assert files[name]["sha256"] == expected[name]
        else:
            path = next(folder / name for folder in (HERE, c.SHARED, DIAG) if (folder / name).is_file())
            files[name] = pin(path, expected[name])
    up.update(schema=c.PLAN_SCHEMA, entry=BUNDLE_ENTRY, remote_root=c.WORK + "/" + BUNDLE_ENTRY,
              chain_sha256=c.chain_pins())
    c.validate_plan(up)
    task = draft_task(base / "task", tasks["raw"], up, policy, "a4_test_detached_raw")
    other = draft_task(base / "other", tasks["raw"], up, policy, "a4_test_detached_other", diagnostic=False)
    output_only = draft_task(base / "out", tasks["output_only"], up, policy, "a4_test_detached_out", diagnostic=False)
    output_only["payload"]["raw_task_entry"] = task["entry"]
    return up, task, other, output_only, previous, producer, results


class Case(legacy.NativeV5Case):
    def action(self, mode, *args):
        return gate.main([mode, *self.args, "--before-sha256", c.read_policy(self.policy)[1],
                          "--audit", str(self.root / (mode + "_audit.json")), *args])

    def prepare(self, expected=0):
        expiry = (now() + timedelta(hours=12)).isoformat()
        self.approval.update(expires_at=expiry, server_expires_at=expiry)
        self.approval[c.QUIET] = 720
        if self.plan["action"] == "task-readback":
            self.approval["user_approval_verbatim"] += " " + c.PROC_SCOPE
        self.open(expected=expected)

    def invoke(self, response, *, ssh_exit=0, return_code=0, stderr=b""):
        inspected = []
        def popen(argv, **kwargs):
            assert kwargs["shell"] is False and argv[-1] == runner.command(self.plan)
            self.calls.append(argv)
            policy = json.loads(self.policy.read_bytes())
            def inspect(script):
                call = ast.parse(script).body[-1].exc.args[0]
                raw = ast.literal_eval(call.args[0].args[0])
                config = json.loads(raw)
                assert config["entry"] == self.plan["entry"] and config["plan_sha256"] == self.plan_pin["sha256"]
                if self.plan["action"] != "upload":
                    assert b"a4_detached_remote_v1.py" in script
                    if self.plan["action"] == "task-readback":
                        assert "package_b64" not in config and "role_roots" not in config
                inspected.append(True)
            return legacy.FakePopen(response(self, policy), stderr, ssh_exit, inspect)

        assert runner.main(self.args, popen=popen) == return_code and len(self.calls) == 1 and inspected == [True]
        opened = self.root / "open_audit.json"
        assert self.action("close", "--open-audit", str(opened), "--open-audit-sha256", c.sha(opened),
                           "--execution-started", "yes") == 0
        assert self.action("record-result") == 0
        return json.loads(self.policy.read_bytes())[self.plan["entry"]]


def read_plan(target_pin, entry, legacy_target=False):
    target = c.json_pin(target_pin)
    return {"schema": c.PLAN_SCHEMA, "contract_id": c.CONTRACT, "status": "READY_FOR_SEPARATE_USER_APPROVAL",
            "entry": entry, "action": "task-readback", "remote_root": target["remote_root"],
            "chain_sha256": c.chain_pins(), "limits": {"action_seconds": 120, "gate_overhead_seconds": 60,
                                                      "return_bytes": 64 << 20, "output_bytes": None},
            "payload": {"target_plan": target_pin, "target_entry": target["entry"],
                        "target_plan_sha256": target_pin["sha256"], "legacy": legacy_target,
                        "proc_scope": c.PROC_SCOPE}}


def wire(case, policy, **result):
    plan, sha = case.plan, case.plan_pin["sha256"]
    target, marker = c.readback_target(policy, plan) if plan["action"] == "task-readback" else (
        plan, policy[plan["entry"]].get("task_marker"))
    identity = runner.target_identity(plan, target, sha, marker)
    stamp = now().isoformat()
    return canonical(dict(schema=remote.WIRE_SCHEMA, entry=plan["entry"], action=plan["action"],
                          plan_sha256=sha, target=identity, started_at_utc=stamp, finished_at_utc=stamp, **result))


def file_evidence(plan):
    return {name: remote.base.encode_artifact(c.read_pin(item)) for name, item in plan["payload"]["files"].items()}


def legacy_result(case, policy):
    plan, _ = c.readback_target(policy, case.plan)
    evidence = file_evidence(plan)
    evidence.update({"stderr.bin": remote.base.encode_artifact(
        b"extraction child failed: RuntimeError: synthetic nonfinite norm\n"), "stdout.bin": remote.base.encode_artifact(b"")})
    return wire(case, policy, outcome="FAILED_CONFIRMED_BY_READBACK", evidence=evidence, census=EMPTY,
                completion_absent=True, failure_schema=sup.FAILURE_SCHEMA, state=None, terminal=None, watchdog=None,
                legacy_unknown={key: None for key in ("child_exit", "server_started_at", "server_finished_at",
                                                     "child_started_at", "child_finished_at", "verified_files")})


def startup():
    return {"schema": "skillformer_gpu_capacity_observation_v1", "phase": "startup", "checked_at_utc": now().isoformat(),
            "gpu_count": 1, "memory_total_mib": 32768, "memory_used_mib": 0, "free_mib": 32768,
            "utilization_gpu_pct": 0, "compute_process_count": 0, "cap_mib": 7168, "required_free_mib": 9216,
            "decision": "PASS", "reason": "capacity_sufficient", "unknown_fields": []}


def launch_receipt(plan, plan_sha, marker):
    return {"schema": remote.LAUNCH_SCHEMA, "entry": plan["entry"], "plan_sha256": plan_sha,
            "marker": marker, "attempt": 1, "remote_root": plan["remote_root"], "origin": 10.0,
            "limits": plan["limits"], "timeouts": timeouts(plan["limits"]),
            "files": c.file_shas(plan["payload"]["files"]),
            "verified_files": c.file_shas(plan["payload"]["bundle"]["files"])}


def launch_result(case, policy, *, busy=False):
    marker = policy[case.plan["entry"]]["task_marker"]
    obs = startup()
    if busy:
        obs.update(memory_used_mib=30000, free_mib=2768, decision="INSUFFICIENT", reason="insufficient_free_memory")
    state = {"schema": sup.STATE_SCHEMA, "entry": case.plan["entry"], "plan_sha256": case.plan_pin["sha256"],
             "marker": marker, "attempt": 1, "status": "GPU_INSUFFICIENT" if busy else "RUNNING",
             "seq": 2, "written_at_utc": now().isoformat(),
             "watchdog": {"pid": 10, "session": 10, "starttime": 1},
             "supervisor": {"pid": 11, "session": 10, "starttime": 2},
             "stage": {"pid": 12, "session": 10, "starttime": 3}, "startup": obs}
    receipt = launch_receipt(case.plan, case.plan_pin["sha256"], marker)
    return wire(case, policy, outcome="LAUNCH_TERMINAL" if busy else "LAUNCHED", state=state,
                state_sha256=digest(canonical(state)), launch_sha256=digest(canonical(receipt)),
                evidence={"gpu_checks/startup.json": remote.base.encode_artifact(canonical(obs))})


def completed(case, policy, producer_case, *, corrupt=False):
    plan, marker = c.readback_target(policy, case.plan)
    with patch.object(legacy, "c", c):
        task = producer_case.wire_value(checkpoint_size=64)
    task["action"] = "task"
    identity = {"entry": plan["entry"], "plan_sha256": case.plan["payload"]["target_plan_sha256"],
                "marker": marker, "attempt": 1}
    watchdog_id, supervisor_id = ({"pid": 10, "session": 10, "starttime": 1},
                                  {"pid": 11, "session": 10, "starttime": 2})
    cleanup = [{"census": dict(EMPTY, matches=[watchdog_id, supervisor_id]), "signals": []}]
    body = {"schema": sup.RESULT_SCHEMA, "task": task, "cleanup": cleanup}
    sha = digest(canonical(body))
    state = dict(identity, schema=sup.STATE_SCHEMA, status="COMPLETE", seq=3, written_at_utc=now().isoformat(),
                 watchdog=watchdog_id, supervisor=supervisor_id, result_sha256=sha, cleanup=cleanup)
    watchdog = dict(identity, schema=sup.WATCHDOG_SCHEMA, status="NOT_NEEDED",
                    scans=[{"phase": "cancel", "census": dict(EMPTY, matches=[watchdog_id])}], watchdog=watchdog_id,
                    written_monotonic=30.0)
    receipt = launch_receipt(plan, identity["plan_sha256"], marker)
    provenance = json.loads(base64.b64decode(task["artifacts"]["provenance.json"]["b64"]))
    evidence = file_evidence(plan)
    evidence.update({"gpu_checks/" + phase + ".json": remote.base.encode_artifact(canonical(obs))
                     for phase, obs in provenance["gpu_checks"].items()})
    if corrupt:
        body["task"]["artifacts"]["checkpoint.pt"]["sha256"] = "f" * 64
    return wire(case, policy, outcome="COMPLETE", evidence=evidence, census=EMPTY, state=state,
                state_sha256=digest(canonical(state)), watchdog=watchdog, terminal=body, terminal_sha256=sha,
                completion_absent=False, launch=receipt, launch_sha256=digest(canonical(receipt)))


def preflight(base, plan, policy, previous, producer, results, *, remove_flag=False):
    with patch.object(preflight_fixture, "c", c):
        spec, req = preflight_fixture.localize(base, plan, policy, previous, producer, results)
    if remove_flag:
        del req["diagnostic_observation"]
    req_pin = save(base / "request.json", req)
    spec["controls"]["request"] = req_pin
    spec["controls"]["policy"] = save(base / "projection.json", legacy.task_projection(
        policy, req, spec["controls"], req_pin["sha256"]))
    item = save(base / "spec.json", spec)
    done = subprocess.run([sys.executable, "-I", "-B", str(HERE / "a4_remote_stage_v7.py"), "raw",
                           "--spec", item["path"], "--spec-sha256", item["sha256"], "--preflight-only"],
                          capture_output=True, text=True, timeout=40)
    if remove_flag:
        assert done.returncode == 2 and "reviewed training-code authorization missing" in done.stderr, done.stderr
        return {"missing_diagnostic_flag": "REFUSED"}
    assert done.returncode == 0, done.stderr
    return json.loads(done.stdout)


def main():
    base = HERE / "test-evidence" / ("C32_" + str(time.time_ns()))
    base.mkdir(parents=True)
    live = c.LIVE_POLICY.read_bytes()
    policy = json.loads(live)
    up, task, other, output_only, old_phase, producer, results = fixture(base, policy)
    stage_tests = [preflight(base / "pf1", task, policy, old_phase, producer, results),
                   preflight(base / "pf2", other, policy, old_phase, producer, results),
                   preflight(base / "pf3", task, policy, old_phase, producer, results, remove_flag=True)]
    producer_request = c.json_pin(producer)
    request = c.json_pin(task["payload"]["files"]["training_request.json"])
    assert calibration.select_worker({"request": request}) is calibration.diagnostic_worker
    assert calibration.select_worker({"request": dict(request, diagnostic_observation=False)}) is calibration.standard_worker
    assert boundary.training_files(dict(request, diagnostic_observation=False), "calibration_pilot") != set(
        request["training_code_sha256"])
    assert stage.codec_training_compatible(producer_request["training_code_sha256"], producer_request, request)
    altered = copy.deepcopy(request)
    altered["training_code_sha256"]["formal_s6_train_v2.py"] = "f" * 64
    assert not stage.codec_training_compatible(producer_request["training_code_sha256"], producer_request, altered)

    historical = policy[c.LEGACY_RAW]
    rb = Case(base / "ad", live, read_plan(historical["plan"], "a4_test_legacy_read", True))
    rb.prepare()
    assert rb.invoke(legacy_result)["status"] == "READBACK_PASS"
    assert rb.action("reconcile") == 0
    recovered = json.loads(rb.policy.read_bytes())[c.LEGACY_RAW]
    assert all(recovered[key] == val for key, val in historical.items())
    assert recovered["terminal_by_readback"]["outcome"] == "FAILED_CONFIRMED_BY_READBACK"

    upload = Case(base / "up", rb.policy.read_bytes(), up)
    upload.prepare()
    assert upload.invoke(lambda case, _: canonical(case.wire_value()))["status"] == "PASS"
    launch = Case(base / "go", upload.policy.read_bytes(), task)
    launch.prepare()
    assert launch.invoke(launch_result)["remote_occupancy"] == "LAUNCHED"
    blocked = Case(base / "bl", launch.policy.read_bytes(), other)
    blocked.prepare(expected=2)
    assert not blocked.calls
    running = Case(base / "rn", launch.policy.read_bytes(), read_plan(launch.plan_pin, "a4_test_read_running"))
    running.prepare()
    def live_stage(case, policy):
        acknowledged = json.loads(launch_result(launch, policy))
        state = acknowledged["state"]
        return wire(case, policy, outcome="RUNNING_BY_READBACK", evidence=file_evidence(task),
                    state=state, state_sha256=acknowledged["state_sha256"],
                    census=dict(EMPTY, matches=[state["stage"], state["supervisor"]]))
    running.invoke(live_stage)
    assert running.action("reconcile") == 0
    uncertain = Case(base / "un", running.policy.read_bytes(), read_plan(launch.plan_pin, "a4_test_read_unknown"))
    uncertain.prepare()
    assert uncertain.invoke(lambda case, state: wire(case, state, outcome="UNRESOLVED"))["status"] == "READBACK_PASS"
    assert uncertain.action("reconcile") == 2
    bad = Case(base / "bad", uncertain.policy.read_bytes(), read_plan(launch.plan_pin, "a4_test_read_tampered"))
    bad.prepare()
    assert bad.invoke(lambda case, state: completed(case, state, launch, corrupt=True), return_code=2)[
        "status"] == "READBACK_FAILED"
    assert bad.action("reconcile") == 2
    assert json.loads(bad.policy.read_bytes())[task["entry"]]["remote_occupancy"] == "RUNNING_BY_READBACK"
    good = Case(base / "ok", bad.policy.read_bytes(), read_plan(launch.plan_pin, "a4_test_read_complete"))
    good.prepare()
    assert good.invoke(lambda case, state: completed(case, state, launch))["status"] == "READBACK_PASS"
    assert good.action("reconcile") == 0
    terminal = json.loads(good.policy.read_bytes())[task["entry"]]
    assert terminal["remote_occupancy"] == "RELEASED" and terminal["terminal_by_readback"]["eligible_for_u"] is False
    try:
        c.dependencies(json.loads(good.policy.read_bytes()), output_only)
    except ValueError as exc:
        assert "output_only requires raw PASS" in str(exc)
    else:
        raise AssertionError("diagnostic success unlocked output_only")
    fast = Case(base / "fast", good.policy.read_bytes(), other)
    fast.prepare()
    assert fast.invoke(lambda case, state: launch_result(case, state, busy=True), ssh_exit=3, return_code=3)[
        "remote_occupancy"] == "LAUNCH_UNKNOWN"
    unknown = Case(base / "lost", good.policy.read_bytes(), other)
    unknown.prepare()
    assert unknown.invoke(lambda *_: b"", ssh_exit=255, return_code=2, stderr=b"synthetic lost SSH")[
        "remote_occupancy"] == "LAUNCH_UNKNOWN"
    assert c.LIVE_POLICY.read_bytes() == live
    proof = save(base / "SUMMARY.json", {"status": "PASS", "preflight": stage_tests,
                 "legacy": recovered["terminal_by_readback"], "diagnostic": terminal["terminal_by_readback"],
                 "one_shot": True, "synthetic_ssh_loss_holds_occupancy": True, "quick_gpu_refusal_keeps_occupancy": True,
                 "running_readback_keeps_occupancy": True, "unresolved_readback_cannot_reconcile": True,
                 "diagnostic_cannot_unlock_output_only": True,
                 "live_policy_sha256": digest(live)})
    print(json.dumps(proof))


if __name__ == "__main__":
    main()
