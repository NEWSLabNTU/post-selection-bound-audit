"""Exercise the reviewed v4 chain and v6 native preflight entirely locally."""
import ast
import base64
import copy
import json
import shutil
import subprocess
import sys
import time
from contextlib import redirect_stderr
from io import StringIO
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from prepare_a4_native_v1 import NULL_LIMITS, STAGES, c, render, save
from a4_action_wire_v3 import GPU_PHASES, canonical, digest
from test_shared_gpu_v3_2_reuse_v1 import V4Case, authorization, draft, remote

TEST_LIMITS = {"seconds": 1800, "output_bytes": 16 << 20, "gpu_memory_cap_mib": 8192}
TEST_RETURN = 24 << 20


class NativeCase(V4Case):
    def check_payload(self, payload):
        tree = ast.parse(payload)
        config = json.loads(ast.literal_eval(tree.body[-1].exc.args[0].args[0].args[0]))
        packaged = remote.package(config)
        action = self.plan["payload"]
        assert config["remote_root"] == self.plan["remote_root"]
        assert {name: digest(raw) for name, raw in packaged.items()} == c.file_shas(action["files"])
        if self.plan["action"] == "upload":
            assert len(packaged) == 31 and "training_request.json" not in packaged
        else:
            assert set(packaged) == c.TASK_INPUTS
            assert config["stage"] == action["stage"] and config["gpu_memory_cap_mib"] == TEST_LIMITS["gpu_memory_cap_mib"]
            assert config["bundle_root"] == action["bundle"]["root"]
            assert config["bundle_files"] == c.file_shas(action["bundle"]["files"])
            assert config["codec_roots"] == [action["codec_task"][key] for key in ("root", "bundle_root")]
            assert config["role_roots"] == [action["role_stores"][role]["root"] for role in ("D0", "V0")]
        self.wire_bytes = len(payload)

    def success_wire(self):
        value = json.loads(self.envelope())
        if self.plan["action"] == "upload":
            return canonical(value)
        spec, request, _ = c.task_config(self.plan)
        hashes = c.file_shas(spec["controls"])
        stamp = value["server_started_at"]
        cap = TEST_LIMITS["gpu_memory_cap_mib"]
        observations = {phase: {
            "schema": "skillformer_gpu_capacity_observation_v1", "phase": phase,
            "checked_at_utc": stamp, "cap_mib": cap, "required_free_mib": cap + 2048,
            "gpu_count": 1, "memory_used_mib": 0, "memory_total_mib": 32768,
            "utilization_gpu_pct": 0, "compute_process_count": 0, "free_mib": 32768,
            "decision": "PASS", "reason": "capacity_sufficient", "unknown_fields": [],
        } for phase in GPU_PHASES}
        checkpoint = b"SYNTHETIC ONLY -- no native weights\n"
        binding = {"attempt_id": request["attempt_id"], "request_sha256": hashes["request"],
                   "contract_id": c.CONTRACT, "freeze_sha256": hashes["freeze"],
                   "checkpoint_sha256": digest(checkpoint)}
        provenance = canonical(dict(binding, schema="skillformer_training_provenance_v3",
            status="PENDING_PARENT_ACCEPTANCE", authorization_key="calibration_pilot",
            input_control_sha256=hashes, training_request=request["training"],
            code_sha256=request["training_code_sha256"], R03_code_sha256=request["code_sha256"],
            model_sources=request["model_sources"], data_sha256={
                role: c.file_shas(group) for role, group in request["data_artifacts"].items()},
            gpu_checks=observations, gpu_memory_cap_mib=cap, peak_allocated_bytes=1,
            peak_reserved_bytes=1, shared_resource_timing=True, synthetic_test_only=True))
        completion = canonical(dict(binding, schema="skillformer_training_completion_v3",
            status="ACCEPTED_BY_PARENT_SUPERVISOR", parent_supervision="SUCCESS", child_exit_code=0,
            provenance_sha256=digest(provenance)))
        artifacts = {"checkpoint.pt": checkpoint, "provenance.json": provenance, "completion.json": completion}
        value.update(status="TASK_COMPLETE", child_started_at=stamp, child_finished_at=stamp, child_exit=0,
                     verified_files=c.file_shas(self.plan["payload"]["bundle"]["files"]),
                     artifacts={name: {"size_bytes": len(raw), "sha256": digest(raw),
                                       "b64": base64.b64encode(raw).decode("ascii")}
                                for name, raw in artifacts.items()},
                     details={"status": "COMPLETE", "checkpoint_sha256": digest(checkpoint),
                              "provenance_sha256": digest(provenance), "completion_sha256": digest(completion),
                              "kind": "s6", "artifact_bytes": len(checkpoint) + len(provenance),
                              "producer_attempt_id": request["attempt_id"],
                              "producer_request_sha256": hashes["request"],
                              "gpu_checks_sha256": {p: digest(canonical(obs)) for p, obs in observations.items()}})
        return canonical(value)


def localize(base, task, policy, previous, producer, results):
    base.mkdir()
    spec, request, _ = c.task_config(task)
    bundle = task["payload"]["bundle"]["files"]
    modules = base / "modules"
    modules.mkdir()
    for name, expected in c.REVIEWED.items():
        assert bundle[name]["sha256"] == expected
        shutil.copyfile(bundle[name]["path"], modules / name)
    spec.update(module_root=str(modules), output_dir=str(base / "unused_training"), plan=bundle["phase_plan.json"])
    for key, name in c.BUNDLE_CONTROLS.items():
        spec["controls"][key] = bundle[name]
    request["output_dir"] = spec["output_dir"]
    role_pins = draft("CODEC1_REUSE_CONDITION2_V3_2_PINS_V1.json")["role_stores"]
    for role, parts in request["data_artifacts"].items():
        for kind, row in parts.items():
            pin = role_pins[role]["local_manifest_pins"][kind]
            assert pin["sha256"] == row["sha256"]
            c.read_pin(pin)
            row["path"] = pin["path"]
    request["model_sources"] = {k: bundle[name] for k, name in c.BUNDLE_MODELS.items()}
    request["codec"].update(path=results["checkpoint.pt"]["path"],
                            completion_path=results["completion.json"]["path"],
                            provenance_path=results["provenance.json"]["path"])
    spec["predecessor"] = {"codec_plan": previous, "codec_producer_request": producer,
                           "codec_completion": results["completion.json"]}
    return spec, request


def preflight(base, spec, request, policy, label, expected_error=None):
    req = save(base / f"{label}_request.json", request)
    spec["controls"]["request"] = req
    spec["controls"]["policy"] = save(base / f"{label}_projection.json",
                                      authorization(policy, request, spec["controls"], req["sha256"]))
    spec_pin = save(base / f"{label}_spec.json", spec)
    command = [sys.executable, "-I", "-B", str(c.HERE / "a4_remote_stage_v6.py"), spec["stage"],
               "--spec", spec_pin["path"], "--spec-sha256", spec_pin["sha256"], "--preflight-only"]
    result = subprocess.run(command, capture_output=True, timeout=45)
    log = {"label": label, "exit": result.returncode, "command": command,
           "stdout": result.stdout.decode("utf-8", errors="replace"),
           "stderr": result.stderr.decode("utf-8", errors="replace")}
    save(base / f"{label}_result.json", log)
    if expected_error is None:
        assert result.returncode == 0, log
        assert json.loads(result.stdout) == {"status": "A4_PREFLIGHT_ONLY_NO_EXECUTION", "stage": spec["stage"],
                                            "arrays_read": False, "gpu_used": False}
    else:
        assert result.returncode == 2 and expected_error in log["stderr"], log
    assert not Path(spec["output_dir"]).exists()
    return log


def tamper(base, spec, req, policy, target):
    spec, req = copy.deepcopy(spec), copy.deepcopy(req)
    folder = base / ("tampered_" + target)
    folder.mkdir()
    if target == "checkpoint":
        item = Path(req["codec"]["path"])
    else:
        key = {"completion": "codec_completion", "producer_request": "codec_producer_request"}[target]
        item = Path(spec["predecessor"][key]["path"])
    changed = folder / ("training_request.json" if target == "producer_request" else item.name)
    data = bytearray(item.read_bytes())
    data[len(data) // 2] ^= 1
    changed.write_bytes(data)
    if target == "checkpoint":
        req["codec"]["path"] = str(changed)
    else:
        spec["predecessor"][key]["path"] = str(changed)
        if target == "completion":
            req["codec"]["completion_path"] = str(changed)
    return preflight(base, spec, req, policy, "bad_" + target, "A4 pin SHA/size differs: " + changed.name)


def confirm_draft_separation(base):
    live_drafts = HERE / "DRAFTS_V1"
    draft_phase = json.loads((live_drafts / "phase_plan.json").read_bytes())
    fixture_phase = json.loads((base / "fixture" / "phase_plan.json").read_bytes())
    for stage in fixture_phase["stages"]:
        assert stage["limits"] == TEST_LIMITS
        stage["limits"] = NULL_LIMITS
    assert draft_phase == fixture_phase
    for stage in STAGES:
        task = json.loads((live_drafts / stage / "task_plan.json").read_bytes())
        spec = c.json_pin(task["payload"]["files"]["task_spec.json"])
        req = c.json_pin(task["payload"]["files"]["training_request.json"])
        projection = c.json_pin(task["payload"]["files"]["task_policy.json"])["calibration_pilot"]
        assert task["status"] == spec["status"] == "DRAFT" and req["limits"] == NULL_LIMITS
        assert spec["per_task_user_execution_authorized"] is False and projection["authorized"] is False
        assert all(task["limits"][key] is None for key in ("action_seconds", "output_bytes", "return_bytes"))


def show_transport_limits(base, wire_root, live, task):
    too_large = copy.deepcopy(task)
    too_large["limits"]["output_bytes"] = 44 << 20
    case = NativeCase(wire_root / "cap", live, too_large)
    stderr = StringIO()
    with redirect_stderr(stderr):
        code = case.action("init", "--request", str(case.request), "--request-sha256", c.sha(case.request))
    assert code == 2 and "task output cap differs" in stderr.getvalue()
    assert case.policy.read_bytes() == live and not case.calls

    warning_case = base / "local_torch_warning"
    warning_case.mkdir()
    (warning_case / "stderr.bin").write_bytes(
        b"UserWarning: The PyTorch API of nested tensors is in prototype stage\n")
    try:
        remote.check_task_child(warning_case, 0, [])
    except ValueError as exc:
        assert "remote task stderr or bounded child failure" in str(exc)
    else:
        raise AssertionError("a nonempty task stderr was accepted")
    return {"oversize_gate_exit": code, "oversize_gate_error": stderr.getvalue().strip(),
            "exit_zero_with_nonempty_stderr": "REJECTED_BY_REVIEWED_REMOTE_CHECK"}


def main():
    test_id = str(time.time_ns())
    base = HERE / "test-evidence" / ("NATIVE_WALKTHROUGH_" + test_id)
    base.mkdir(parents=True)
    live = c.LIVE_POLICY.read_bytes()
    policy = json.loads(live)
    upload, tasks, previous, producer, results = render(
        base / "fixture", test_limits=TEST_LIMITS, test_return_bytes=TEST_RETURN,
        project_test_policy=lambda request, controls, sha: authorization(policy, request, controls, sha))
    confirm_draft_separation(base)
    proofs = []
    for stage, task in tasks.items():
        directory = base / ("preflight_" + stage)
        spec, req = localize(directory, task, policy, previous, producer, results)
        proofs.append(preflight(directory, copy.deepcopy(spec), req, policy, "accepted"))
        for target in ("checkpoint", "completion", "producer_request"):
            proofs.append(tamper(directory, spec, req, policy, target))

    state = live
    actions = []
    # The pinned gate routes policy-copy attempts beneath its own test-evidence root.
    wire_root = c.HERE / "test-evidence" / ("NAT_" + test_id)
    wire_root.mkdir(parents=True)
    findings = show_transport_limits(base, wire_root, live, tasks["raw"])
    for label, plan in zip(("upload", "raw", "output"), (upload, *tasks.values())):
        case = NativeCase(wire_root / label, state, plan)
        case.open()
        result = case.run(0, case.success_wire())
        assert result["status"] == "PASS"
        actions.append({"entry": plan["entry"], "status": "SYNTHETIC_PASS", "ssh_popen_calls": len(case.calls),
                        "wire_payload_bytes": case.wire_bytes, "evidence_root": str(case.root),
                        "policy_after_sha256": c.sha(case.policy)})
        state = case.policy.read_bytes()
    assert c.LIVE_POLICY.read_bytes() == live
    summary = save(base / "SUMMARY.json", {"status": "PASS", "synthetic_ssh": True,
                   "actions": actions, "live_policy_unchanged": True, "preflight": proofs,
                   "transport_limit_checks": findings})
    print(json.dumps(summary))


if __name__ == "__main__":
    main()
