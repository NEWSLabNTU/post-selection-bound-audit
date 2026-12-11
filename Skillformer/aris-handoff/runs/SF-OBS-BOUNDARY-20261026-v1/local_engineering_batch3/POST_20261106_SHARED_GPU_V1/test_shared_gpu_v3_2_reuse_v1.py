"""Local v4 one-upload/two-task verification, using policy copies and injected SSH only."""
import ast
import base64
import copy
import io
import json
import shutil
import subprocess
import sys
import time
from contextlib import redirect_stderr
from pathlib import Path

HERE = Path(__file__).resolve().parent
DRAFTS = HERE / "CODEC1_SHARED_GPU_V3_2_DRAFTS_V1"
sys.path.insert(0, str(HERE))

import a4_action_common_v4 as c
import a4_action_gate_v4 as gate
import a4_action_remote_v4 as remote
import a4_action_runner_v4 as runner
from a4_action_wire_v3 import GPU_STAGE_STATUS, GPU_STATUS, canonical, digest, gpu_artifact_name
from test_shared_gpu_gate_runner_v1 import Case, FakePopen, authorization, save


def draft(name):
    return json.loads((DRAFTS / name).read_bytes())


def ready_task(base, original_policy, plan, *, name=None):
    base.mkdir()
    task = copy.deepcopy(plan)
    spec, request = (c.json_pin(task["payload"]["files"][n]) for n in ("task_spec.json", "training_request.json"))
    task["status"] = "READY_FOR_SEPARATE_USER_APPROVAL"
    if name:
        root = c.WORK + "/" + name
        task.update(entry=name, remote_root=root)
        request.update(attempt_id=name + "_attempt1", output_dir=root + "/training")
        spec["output_dir"] = request["output_dir"]
    req = save(base / "training_request.json", request)
    spec["controls"]["request"] = dict(req, path=task["remote_root"] + "/training_request.json")
    projection = save(base / "task_policy.json", authorization(original_policy, request, spec["controls"], req["sha256"]))
    spec["controls"]["policy"] = dict(projection, path=task["remote_root"] + "/task_policy.json")
    spec.update(status="READY_FOR_SEPARATE_USER_APPROVAL", per_task_user_execution_authorized=True)
    task["payload"]["files"] = {"task_spec.json": save(base / "task_spec.json", spec),
                                "task_policy.json": projection, "training_request.json": req}
    c.validate_plan(task)
    return task


def local_preflight(base, task, original_policy):
    spec, request, _ = c.task_config(task)
    bundle = task["payload"]["bundle"]["files"]
    modules = base / "modules"
    modules.mkdir()
    for name, expected in c.REVIEWED.items():
        source = Path(bundle[name]["path"])
        assert c.sha(source) == expected
        shutil.copyfile(source, modules / name)
    spec.update(module_root=str(modules), output_dir=str(base / "training"), plan=bundle["phase_plan.json"])
    for key, name in c.BUNDLE_CONTROLS.items():
        spec["controls"][key] = bundle[name]
    request["output_dir"] = spec["output_dir"]
    reuse = draft("CODEC1_REUSE_CONDITION2_V3_2_PINS_V1.json")
    for role, parts in request["data_artifacts"].items():
        for kind, row in parts.items():
            pin = reuse["role_stores"][role]["local_manifest_pins"][kind]
            assert pin["sha256"] == row["sha256"]
            c.read_pin(pin)
            row["path"] = pin["path"]
    request["model_sources"] = {k: bundle[n] for k, n in c.BUNDLE_MODELS.items()}
    req = save(base / "preflight_request.json", request)
    spec["controls"]["request"] = req
    spec["controls"]["policy"] = save(base / "preflight_projection.json",
                                       authorization(original_policy, request, spec["controls"], req["sha256"]))
    spec_pin = save(base / "preflight_spec.json", spec)
    result = subprocess.run([sys.executable, "-I", "-B", str(HERE / "a4_remote_stage_v6.py"), "codec-1",
                             "--spec", spec_pin["path"], "--spec-sha256", spec_pin["sha256"], "--preflight-only"],
                            capture_output=True, text=True, timeout=45)
    assert result.returncode == 0, result.stderr
    value = json.loads(result.stdout)
    assert value == {"status": "A4_PREFLIGHT_ONLY_NO_EXECUTION", "stage": "codec-1",
                     "arrays_read": False, "gpu_used": False}
    assert not (base / "training").exists()
    return value


class V4Case(Case):
    def action(self, mode, *args):
        return gate.main([mode, *self.args, "--before-sha256", c.sha(self.policy),
                          "--audit", str(self.root / (mode + "_audit.json")), *args])

    def envelope(self, *, refusal=False):
        old = json.loads(super().envelope(refusal=refusal))
        if refusal:
            obs = old["details"]["observation"]
            obs.update(cap_mib=2048, required_free_mib=4096, memory_used_mib=28673, free_mib=4095)
            raw = canonical(obs)
            old["artifacts"][gpu_artifact_name("startup")] = {
                "size_bytes": len(raw), "sha256": digest(raw), "b64": base64.b64encode(raw).decode("ascii")}
        return canonical(old)

    def check_payload(self, payload):
        assert b"a4_action_remote_v4.py" in payload and b"a4_codec1_bundle_20261106_v6" in payload
        tree = ast.parse(payload)
        config = json.loads(ast.literal_eval(tree.body[-1].exc.args[0].args[0].args[0]))
        packaged = remote.package(config)
        files = self.plan["payload"]["files"]
        assert {name: digest(raw) for name, raw in packaged.items()} == c.file_shas(files)
        if self.plan["action"] == "task":
            assert config["gpu_memory_cap_mib"] == 2048 and set(packaged) == c.TASK_INPUTS
            req = json.loads(packaged["training_request.json"])
            spec = json.loads(packaged["task_spec.json"])
            projection = json.loads(packaged["task_policy.json"])
            assert req["output_dir"] == self.plan["remote_root"] + "/training"
            assert spec["controls"]["request"] == {
                "path": self.plan["remote_root"] + "/training_request.json",
                "sha256": digest(packaged["training_request.json"])}
            assert projection["calibration_pilot"]["request_sha256"] == spec["controls"]["request"]["sha256"]
            assert config["bundle_files"] == c.file_shas(self.plan["payload"]["bundle"]["files"])
        else:
            assert len(packaged) == 31 and "training_request.json" not in packaged

    def run(self, return_code, wire):
        def popen(argv, **kw):
            assert kw["shell"] is False and argv[-1] == runner.command(self.plan)
            self.calls.append(argv)
            return FakePopen(wire, b"", return_code, self.check_payload)
        assert runner.main(self.args, popen=popen) == return_code
        assert len(self.calls) == 1
        opened = self.root / "open_audit.json"
        assert self.action("close", "--open-audit", str(opened), "--open-audit-sha256", c.sha(opened),
                           "--execution-started", "yes") == 0
        assert self.action("record-result") == 0
        entry = json.loads(self.policy.read_bytes())[self.plan["entry"]]
        assert entry["execution_forbidden"] and not any(entry[key] for key in c.ALL_AUTH)
        return entry

    def refuse_reopen(self):
        ap = self.root / "approval.json"
        before = self.policy.read_bytes()
        stderr = io.StringIO()
        with redirect_stderr(stderr):
            code = gate.main(["open", *self.args, "--before-sha256", c.sha(self.policy),
                              "--audit", str(self.root / "reopen_should_not_exist.json"),
                              "--approval", str(ap), "--approval-sha256", c.sha(ap)])
        assert code == 2 and "one-shot action is not unused and locked" in stderr.getvalue()
        assert self.policy.read_bytes() == before and not (self.root / "reopen_should_not_exist.json").exists()
        return stderr.getvalue().strip()


def native_producer_binding(base, task, policy):
    """Inspect a synthetic native task's gate without running it or choosing a native cap."""
    base.mkdir()
    candidate = copy.deepcopy(task)
    spec, req, _ = c.task_config(candidate)
    b = candidate["payload"]["bundle"]
    producer_root = c.WORK + "/a4_test_codec1_producer"
    producer_bundle = c.WORK + "/a4_test_codec1_producer_bundle"
    producer = {"entry": "a4_test_codec1_producer", "root": producer_root, "bundle_root": producer_bundle}
    candidate["payload"].update(stage="raw", codec_task=producer)
    phase = c.json_pin(b["files"]["phase_plan.json"])
    phase["stages"][0]["stage"] = "raw"
    b["files"]["phase_plan.json"] = save(base / "phase.json", phase)
    spec.update(stage="raw", plan=dict(b["files"]["phase_plan.json"], path=b["root"] + "/phase_plan.json"))
    req["a4_plan_sha256"] = spec["plan"]["sha256"]
    req["codec"] = {"path": producer_root + "/training/checkpoint.pt",
                    "provenance_path": producer_root + "/training/provenance.json",
                    "completion_path": producer_root + "/training/completion.json",
                    "producer_request_sha256": "a" * 64, "completion_sha256": "b" * 64,
                    "sha256": "c" * 64, "provenance_sha256": "d" * 64}
    spec["predecessor"] = {
        "codec_plan": {"path": producer_bundle + "/phase_plan.json", "sha256": "e" * 64},
        "codec_producer_request": {"path": producer_root + "/training_request.json", "sha256": "a" * 64},
        "codec_completion": {"path": req["codec"]["completion_path"], "sha256": "b" * 64},
    }
    request = save(base / "native_request.json", req)
    spec["controls"]["request"]["sha256"] = request["sha256"]
    projection = save(base / "native_projection.json",
                      authorization(policy, req, spec["controls"], request["sha256"]))
    spec["controls"]["policy"]["sha256"] = projection["sha256"]
    candidate["payload"]["files"] = {"training_request.json": request, "task_policy.json": projection,
                                    "task_spec.json": save(base / "native_spec.json", spec)}
    c.task_config(candidate)
    fake_policy = copy.deepcopy(policy)
    fake_policy[b["entry"]]["file_sha256"] = c.file_shas(b["files"])
    fake_policy[producer["entry"]] = {
        "status": "PASS", "completed_action": "task", "stage": "codec-1", "remote_root": producer_root,
        "bundle_root": producer_bundle, "phase_plan_sha256": "e" * 64, "request_sha256": "a" * 64,
        "training_evidence_sha256": {"checkpoint.pt": "c" * 64, "completion.json": "b" * 64, "provenance.json": "d" * 64},
    }
    c.dependencies(fake_policy, candidate)
    spec["predecessor"]["codec_producer_request"]["path"] = producer_bundle + "/training_request.json"
    candidate["payload"]["files"]["task_spec.json"] = save(base / "native_wrong_request_root.json", spec)
    try:
        c.task_config(candidate)
    except ValueError as exc:
        assert "native predecessor paths differ" in str(exc)
    else:
        raise AssertionError("obsolete producer bundle request path accepted")


def main():
    base = HERE / "test-evidence" / ("V3_2_REUSE_" + str(time.time_ns()))
    base.mkdir(parents=True)
    live = c.LIVE_POLICY.read_bytes()
    policy = json.loads(live)
    upload_plan = draft("UPLOAD_PLAN_V4_BUNDLE_V6_DRAFT_V1.json")
    upload_plan["status"] = "READY_FOR_SEPARATE_USER_APPROVAL"
    task_draft = draft("TASK_PLAN_V4_CODEC1_TASK_V4_DRAFT_V1.json")
    task_a = ready_task(base / "files_a", policy, task_draft)
    task_b = ready_task(base / "files_b", policy, task_draft, name="a4_test_codec1_delta_retry_b")
    assert task_a["payload"]["bundle"] == task_b["payload"]["bundle"]
    assert task_a["payload"]["files"]["training_request.json"]["sha256"] != task_b["payload"]["files"]["training_request.json"]["sha256"]
    pre = local_preflight(base, task_a, policy)
    up = V4Case(base / "upload", live, upload_plan)
    up.open()
    uploaded = up.run(0, up.envelope())
    assert uploaded["status"] == "PASS" and len(uploaded["file_sha256"]) == 31
    a = V4Case(base / "task_a", up.policy.read_bytes(), task_a)
    a.approval["user_approval_verbatim"] = "SYNTHETIC ONLY independent approval A"
    a.open()
    a_result = a.run(3, a.envelope(refusal=True))
    assert a_result["status"] == GPU_STATUS and a_result["attempts_started"] == 1
    reopen = a.refuse_reopen()
    a_record = c.record_path(task_a, a.plan_pin, a.policy)
    evidence_a = {str(path): digest(path.read_bytes()) for path in a_record.rglob("*") if path.is_file()}
    assert a_result["gpu_observation_sha256"][gpu_artifact_name("startup")]
    after_a = a.policy.read_bytes()
    b = V4Case(base / "task_b", after_a, task_b)
    b.approval["user_approval_verbatim"] = "SYNTHETIC ONLY independent approval B"
    b.open()
    b_result = b.run(3, b.envelope(refusal=True))
    assert b_result["status"] == GPU_STATUS and b_result["attempts_started"] == 1
    assert c.sha(a.root / "approval.json") != c.sha(b.root / "approval.json")
    after_b = json.loads(b.policy.read_bytes())
    assert after_b[task_a["entry"]] == a_result and after_b[upload_plan["entry"]] == uploaded
    assert {str(path): digest(path.read_bytes()) for path in a_record.rglob("*") if path.is_file()} == evidence_a

    refusals = {}
    for tag in ("missing_pass", "wrong_file_sha"):
        altered = json.loads(after_a)
        receipt = altered[upload_plan["entry"]]
        if tag == "missing_pass":
            receipt["status"] = "FAILED_NO_RETRY"
        else:
            first = next(iter(receipt["file_sha256"]))
            receipt["file_sha256"][first] = "0" * 64
        denied = V4Case(base / tag, canonical(altered), task_b)
        stderr = io.StringIO()
        with redirect_stderr(stderr):
            denied.open(expected=2)
        assert "task needs the exact bundle upload PASS" in stderr.getvalue() and not denied.calls
        refusals[tag] = stderr.getvalue().strip()
    native_producer_binding(base / "native_binding", task_a, after_b)
    assert c.LIVE_POLICY.read_bytes() == live
    results = {"status": "PASS_LOCAL_ONLY", "real_v6_preflight": pre, "live_policy_before_after_sha256": digest(live),
               "upload_popen_calls": len(up.calls), "task_a_popen_calls": len(a.calls), "task_b_popen_calls": len(b.calls),
               "static_file_count": len(uploaded["file_sha256"]), "a_refusal_preserved": True,
               "a_reopen_refused": reopen, "b_independent_approval": True, "predecessor_refusals": refusals,
               "native_producer_task_request_binding": "PASS",
               "a_refusal_evidence": evidence_a}
    save(base / "RESULTS.json", results)
    print(json.dumps({"evidence": str(base), **results}))


if __name__ == "__main__":
    main()
