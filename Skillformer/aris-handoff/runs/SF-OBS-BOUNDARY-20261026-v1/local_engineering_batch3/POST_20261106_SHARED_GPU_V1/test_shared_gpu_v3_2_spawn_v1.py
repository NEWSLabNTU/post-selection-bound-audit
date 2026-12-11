"""Local POSIX integration. Real remote/stage/worker and synthetic data/GPU only."""
import base64
import copy
import io
import json
import os
import shutil
import subprocess
import sys
import time
from datetime import timedelta
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parents[3] / "tools"
GAPS = HERE.parent / "POST_20261106_A4_GAPS_V1"
DRAFTS = HERE / "CODEC1_SHARED_GPU_V3_2_DRAFTS_V1"
FIXTURES = HERE / "synthetic_shared_gpu"
sys.path[:0] = [str(HERE), str(TOOLS), str(GAPS)]

import a4_action_common_v4 as c
import a4_action_remote_v4 as remote
import a4_action_runner_v4 as runner
import formal_a4_calibration_plan_gate_v4 as phase_gate
import formal_data_extract_v5 as extract
import formal_training_run_v5 as worker
from a4_action_wire_v3 import canonical, digest, GPU_STATUS, gpu_artifact_name, now
from test_formal_scaleup_v5 import World, manifest_artifacts, v4_worker


def pinned(path, raw=None):
    if raw is not None:
        with path.open("xb") as stream:
            stream.write(raw)
    return {"path": str(path), "sha256": c.sha(path)}


def save(path, value):
    return pinned(path, canonical(value))


def draft(name):
    return json.loads((DRAFTS / name).read_bytes())


def work_dir(root, name):
    return root / ("a4_shared_test_" + name)


def synthetic_roles(root):
    source = root / "synthetic_db"
    source.mkdir()
    world = World(source)
    artifacts, role_stores = {}, {}
    for role in ("D0", "V0"):
        role_output = work_dir(root, role.lower())
        with patch.object(extract, "_parent_worker", v4_worker):
            extract.run(world.extraction(role, role, 4), role_output)
        artifacts[role] = manifest_artifacts(role_output, role)
        role_stores[role] = {
            "entry": role_output.name, "root": str(role_output / role),
            "manifests": {kind: pin["sha256"] for kind, pin in artifacts[role].items()},
        }
    return world.raw, artifacts, role_stores


def render(root, controls, artifacts, stores, scenario):
    """Generate the real wire shape against entirely synthetic role stores."""
    render_dir = root / ("render_" + scenario)
    render_dir.mkdir()
    bundle = work_dir(root, "bundle_" + scenario)
    task_root = work_dir(root, "task_" + scenario)
    production_phase = draft("G1_CODEC1_PHASE_PLAN_V4_2048_DRAFT_V1.json")
    phase = copy.deepcopy(production_phase)
    phase["data_scope"].update({f"{r}_{k}_manifest_sha256": item["sha256"]
                                for r, group in artifacts.items() for k, item in group.items()})
    phase["stages"][0]["limits"]["seconds"] = 60
    files = {}
    for name, sha in c.bundle_pins().items():
        path = HERE / name if (HERE / name).is_file() else TOOLS / name
        files[name] = pinned(path)
        assert files[name]["sha256"] == sha
    for name, raw in (("role_freeze.json", controls["freeze"]),
                      ("parents.csv", controls["parents"]),
                      ("research_contract.md", controls["contract"])):
        files[name] = pinned(render_dir / name, raw)
    files["preregistration.json"] = pinned(c.LIVE_POLICY.parent / "preregistration.json")
    files["old_assets.json"] = save(render_dir / "old_assets.json", {"assets": [{"sha256": "a" * 64}]})
    files["phase_plan.json"] = save(render_dir / "phase_plan.json", phase)
    for key, name in c.BUNDLE_MODELS.items():
        model = FIXTURES / "model_codec.py" if key == "codec" else FIXTURES / "torch/nn/__init__.py"
        files[name] = pinned(model)
    request = draft("CODEC1_TRAINING_REQUEST_V3_2_DRAFT_V1.json")
    request.update(attempt_id="SYNTHETIC-" + scenario, output_dir=str(task_root / "training"),
                   data_artifacts=artifacts, a4_plan_sha256=files["phase_plan.json"]["sha256"],
                   limits=phase["stages"][0]["limits"],
                   model_sources={key: dict(files[name], path=str(bundle / name))
                                  for key, name in c.BUNDLE_MODELS.items()})
    request_pin = save(render_dir / "training_request.json", request)
    scope = {key: dict(files[name], path=str(bundle / name)) for key, name in c.BUNDLE_CONTROLS.items()}
    scope["request"] = dict(request_pin, path=str(task_root / "training_request.json"))
    projection = {
        "role_freeze": {"sha256": scope["freeze"]["sha256"]},
        "calibration_pilot": {
            "authorized": True, "purpose": "A4_calibration_only", "roles": ["D0", "V0"],
            "request_sha256": scope["request"]["sha256"],
            "control_sha256": {k: scope[k]["sha256"] for k in ("freeze", "parents", "contract")},
            "preregistration_sha256": scope["preregistration"]["sha256"],
            "old_assets_sha256": scope["old_assets"]["sha256"],
            "expires_at": (now() + timedelta(hours=1)).isoformat(),
            "tool_sha256": request["code_sha256"], "training_tool_sha256": request["training_code_sha256"],
            "calibration_tool_sha256": request["calibration_code_sha256"], "limits": request["limits"],
            "device": "cuda:0", "gpu_startup_queries_and_run_authorized": True,
        },
    }
    policy_pin = save(render_dir / "task_policy.json", projection)
    scope["policy"] = dict(policy_pin, path=str(task_root / "task_policy.json"))
    spec = draft("CODEC1_SPEC_V6_DRAFT_V1.json")
    spec.update(status="READY_FOR_SEPARATE_USER_APPROVAL", per_task_user_execution_authorized=True,
                output_dir=request["output_dir"], module_root=str(bundle), controls=scope,
                plan=dict(files["phase_plan.json"], path=str(bundle / "phase_plan.json")))
    for condition in spec["reuse_conditions"]:
        condition["evidence_locations"] = ["SYNTHETIC ONLY"]
    spec_pin = save(render_dir / "task_spec.json", spec)
    up = draft("UPLOAD_PLAN_V4_BUNDLE_V6_DRAFT_V1.json")
    up.update(status="READY_FOR_SEPARATE_USER_APPROVAL", entry=bundle.name, remote_root=str(bundle))
    up["payload"]["files"] = files
    task = draft("TASK_PLAN_V4_CODEC1_TASK_V4_DRAFT_V1.json")
    task.update(status="READY_FOR_SEPARATE_USER_APPROVAL", entry=task_root.name, remote_root=str(task_root))
    task["limits"]["action_seconds"] = 60
    task["payload"].update(bundle={"entry": bundle.name, "root": str(bundle), "files": files},
                           role_stores=stores, files={"task_policy.json": policy_pin, "task_spec.json": spec_pin,
                                                     "training_request.json": request_pin})
    c.validate_plan(up)
    c.validate_plan(task)
    return up, task, spec, phase, request, projection


def invoke_remote(plan, *, env=None):
    raw_plan = canonical(plan)
    plan_sha = digest(raw_plan)
    config = runner.make_config(plan, plan_sha, now() + timedelta(minutes=10))
    stdout = io.BytesIO()
    with patch.dict(os.environ, dict(env or {}, SF_A4_MONOTONIC_ORIGIN=str(time.monotonic()))):
        with patch.object(remote.sys, "stdout", SimpleNamespace(buffer=stdout)):
            code = remote.run(config)
    wire = stdout.getvalue()
    return code, wire, runner.validate_result(wire, plan, plan_sha, code)


def cap_refusals(root, task, phase, request, projection, spec):
    results = {}
    for label, cap in (("missing", None), ("boolean", False), ("float", 2048.0),
                       ("too_low", 255), ("too_high", 32769)):
        invalid = copy.deepcopy(phase)
        limits = invalid["stages"][0]["limits"]
        if cap is None:
            limits.pop("gpu_memory_cap_mib")
        else:
            limits["gpu_memory_cap_mib"] = cap
        try:
            phase_gate.validate_plan(invalid)
        except ValueError as exc:
            results["plan_" + label] = str(exc)
        else:
            raise AssertionError("bad phase cap accepted")
    for label in ("missing", "boolean", "float", "mismatch"):
        bad_request = copy.deepcopy(request)
        if label == "missing":
            bad_request["limits"].pop("gpu_memory_cap_mib")
        elif label == "boolean":
            bad_request["limits"]["gpu_memory_cap_mib"] = False
        elif label == "float":
            bad_request["limits"]["gpu_memory_cap_mib"] = 2048.0
        else:
            bad_request["limits"]["gpu_memory_cap_mib"] = 6144
        try:
            phase_gate.check_request(phase, digest(canonical(phase)), bad_request, "codec-1")
        except ValueError as exc:
            results["request_" + label] = str(exc)
        else:
            raise AssertionError("plan/request cap mismatch accepted")
    for label, cap in (("missing", None), ("float", 2048.0), ("mismatch", 6144)):
        invalid = copy.deepcopy(projection)
        limits = invalid["calibration_pilot"]["limits"]
        if cap is None:
            limits.pop("gpu_memory_cap_mib")
        else:
            limits["gpu_memory_cap_mib"] = cap
        policy_pin = save(root / ("bad_auth_" + label + ".json"), invalid)
        candidate_spec = copy.deepcopy(spec)
        candidate_spec["controls"]["policy"]["sha256"] = policy_pin["sha256"]
        candidate = copy.deepcopy(task)
        candidate["payload"]["files"].update({
            "task_policy.json": policy_pin,
            "task_spec.json": save(root / ("bad_spec_" + label + ".json"), candidate_spec),
        })
        try:
            c.task_config(candidate)
        except ValueError as exc:
            assert "projected authorization" in str(exc), str(exc)
            results["authorization_" + label] = str(exc)
        else:
            raise AssertionError("request/authorization cap mismatch accepted")
    return results


def worker_startup_cap_refusal(root, controls, artifacts, stores, fakebin):
    """Inject a mismatched startup observation at the real stage/worker handoff."""
    upload, task, _, _, _, _ = render(root, controls, artifacts, stores, "worker_cap_mismatch")
    code, _, (_, status, _) = invoke_remote(upload)
    assert (code, status) == (0, "PASS")
    bundle = Path(upload["remote_root"])
    shutil.copytree(FIXTURES / "torch", bundle / "torch")
    task_root = Path(task["remote_root"])
    cfg = runner.make_config(task, digest(canonical(task)), now() + timedelta(minutes=10))
    remote.write_files(task_root, remote.package(cfg), cfg["files"])
    trace = root / "worker_cap_mismatch_trace.jsonl"
    env = {"PATH": str(fakebin), "SF_TEST_GPU_TRACE": str(trace), "SF_TEST_GPU_SCENARIO": "worker_cap_mismatch"}
    # Start a clean interpreter so the stage and every dependency come from
    # the bundle, just as in the production child.
    launch = task_root / "synthetic_worker_fault.py"
    launch.write_text(
        "import sys\n"
        f"sys.path.insert(0, {str(bundle)!r})\n"
        "import a4_remote_stage_v6 as stage\n"
        "import formal_training_run_v5 as worker\n"
        "if __name__ == '__main__':\n"
        "    observe = worker.observe_gpu\n"
        "    def wrong(cap, phase, directory):\n"
        "        observation = observe(cap, phase, directory)\n"
        "        assert cap == 2048 and phase == 'startup' and observation['decision'] == 'PASS'\n"
        "        return dict(observation, cap_mib=2049)\n"
        "    worker.observe_gpu = wrong\n"
        "    raise SystemExit(stage.main())\n", encoding="utf-8")
    result = subprocess.run([sys.executable, "-I", "-B", str(launch), "codec-1",
                             "--spec", str(task_root / "task_spec.json"),
                             "--spec-sha256", cfg["files"]["task_spec.json"],
                             "--supervised-deadline", str(time.monotonic() + 60)],
                            cwd=task_root, env={**os.environ, **env}, capture_output=True, text=True, timeout=65)
    (task_root / "synthetic_worker_fault.stderr").write_text(result.stderr, encoding="utf-8")
    assert result.returncode == 2 and result.stderr.strip() == "worker startup GPU observation differs", result.stderr
    events = [json.loads(line) for line in trace.read_text().splitlines()]
    assert not any(e["event"] in {"cuda_init", "set_cap", "first_cuda_allocation"} for e in events)
    assert len([e for e in events if e.get("phase") == "startup"]) == 2
    assert not (task_root / "gpu_checks/post_load.json").exists() and not (task_root / "training").exists()
    return {"status": "REFUSED", "reason": "worker startup GPU observation differs",
            "startup_cap_mib": 2049, "authorized_cap_mib": 2048}


def main():
    assert os.name == "posix"
    # No real GPU program can be resolved from the deliberately isolated PATH.
    root = HERE / "test-evidence" / ("V3_2_POSIX_FULL_CHAIN_" + str(time.time_ns()))
    root.mkdir(parents=True)
    fakebin = root / "fakebin"
    fakebin.mkdir()
    fake_smi = fakebin / "nvidia-smi"
    smi_text = (FIXTURES / "nvidia-smi").read_text(encoding="utf-8")
    fake_smi.write_text(smi_text.replace("26624", "28672").replace("26625", "28673"), encoding="utf-8")
    fake_smi.chmod(0o755)
    assert shutil.which("nvidia-smi", path=str(fakebin)) == str(fake_smi)
    policy_before = c.LIVE_POLICY.read_bytes()
    controls, artifacts, stores = synthetic_roles(root)
    results = {}
    with patch.object(c, "WORK", str(root)), patch.object(remote, "WORK", str(root)), \
            patch.object(remote, "REMOTE_PYTHON", sys.executable):
        for scenario in ("equal", "startup_short", "startup_unknown", "startup_query_failure",
                         "multi", "post_short", "oom"):
            upload, task, spec, phase, req, projection = render(root, controls, artifacts, stores, scenario)
            code, _, (_, status, _) = invoke_remote(upload)
            assert (code, status) == (0, "PASS")
            bundle = Path(upload["remote_root"])
            shutil.copytree(FIXTURES / "torch", bundle / "torch")
            fake_torch = bundle / "torch/__init__.py"
            fake_torch.write_text(fake_torch.read_text(encoding="utf-8").replace("4096 / 32768", "2048 / 32768"),
                                  encoding="utf-8")
            trace = root / (scenario + "_trace.jsonl")
            env = {"PATH": str(fakebin), "SF_TEST_GPU_TRACE": str(trace), "SF_TEST_GPU_SCENARIO": scenario}
            code, wire, (envelope, status, returned) = invoke_remote(task, env=env)
            (root / (scenario + "_envelope.json")).write_bytes(wire)
            task_root = Path(task["remote_root"])
            events = [json.loads(line) for line in trace.read_text().splitlines()]
            obs = {p.stem: json.loads(p.read_bytes()) for p in (task_root / "gpu_checks").glob("*.json")}
            queries = [e for e in events if e["event"] == "gpu_query"]
            assert len(queries) == 2 * len(obs)
            assert [e["phase"] for e in queries] == [p for p in ("startup", "post_load") if p in obs for _ in range(2)]
            for phase_name in obs:
                assert [e["argv"] for e in queries if e["phase"] == phase_name] == [
                    "--query-gpu=memory.used,memory.total,utilization.gpu", "--query-compute-apps=pid"]
            events_only = [e["event"] for e in events]
            if scenario == "equal":
                assert (code, status) == (0, "PASS"), (code, status, envelope, events)
                assert [obs[p]["free_mib"] for p in ("startup", "post_load")] == [4096, 4096]
                assert [obs[p]["cap_mib"] for p in ("startup", "post_load")] == [2048, 2048]
                assert all(o["compute_process_count"] == 2 and o["decision"] == "PASS" for o in obs.values())
                assert events_only.index("set_cap") < events_only.index("first_cuda_allocation")
                assert next(e for e in events if e["event"] == "set_cap")["fraction"] == 2048 / 32768
                assert [e["event"] for e in events if e.get("pid")] == [
                    "worker_imported_fake_torch", "cpu_data_tensor", "cpu_data_tensor",
                    "cuda_init", "set_cap", "first_cuda_allocation"]
                worker_pids = {e["pid"] for e in events if e.get("pid")}
                assert len(worker_pids) == 1 and os.getpid() not in worker_pids
                assert next(e for e in events if e["event"] == "worker_imported_fake_torch")["caller"] == "formal_training_run_v5"
                assert [e["event"] for e in events][0:6] == [
                    "gpu_query", "gpu_query", "worker_imported_fake_torch", "cpu_data_tensor",
                    "cpu_data_tensor", "gpu_query"]
                prov = json.loads(returned["provenance.json"])
                assert prov["gpu_checks"] == obs and prov["gpu_memory_cap_mib"] == 2048
                assert not (bundle / "training_request.json").exists()
                assert digest((task_root / "training_request.json").read_bytes()) == task["payload"]["files"]["training_request.json"]["sha256"]
                assert (prov["peak_allocated_bytes"], prov["peak_reserved_bytes"]) == (1048576, 2097152)
                assert prov["result"]["epochs"] == 400 and len(prov["result"]["history"]) == 400
                assert set(prov["code_sha256"]) == set(c.json_pin(task["payload"]["files"]["training_request.json"])["training_code_sha256"])
                results["cap_negative_cases"] = cap_refusals(root, task, phase, req, projection, spec)
            elif scenario == "oom":
                assert (code, status) == (2, "FAILED_NO_RETRY")
                assert events_only.count("first_cuda_allocation") == 1
                assert (task_root / "stderr.bin").read_text().count("synthetic CUDA out of memory") == 1
                assert set(returned) == {gpu_artifact_name(p) for p in obs}
                assert len(obs) == 2 and all(o["decision"] == "PASS" for o in obs.values())
            else:
                assert (code, status) == (3, GPU_STATUS), (code, status, envelope)
                phase_name = "post_load" if scenario == "post_short" else "startup"
                assert envelope["details"]["phase"] == phase_name and "set_cap" not in events_only
                assert set(returned) == {gpu_artifact_name(p) for p in obs}
                observation = obs[phase_name]
                assert json.loads(returned[gpu_artifact_name(phase_name)]) == observation
                if scenario == "startup_unknown":
                    assert observation["memory_used_mib"] is None and observation["free_mib"] is None
                    assert observation["memory_total_mib"] == 32768 and observation["decision"] == "UNKNOWN"
                    assert observation["reason"] == "gpu_output_format"
                elif scenario == "startup_query_failure":
                    assert observation["gpu_count"] is None and observation["compute_process_count"] == 2
                    assert observation["decision"] == "UNKNOWN" and observation["reason"] == "gpu_query_failed"
                elif scenario == "multi":
                    assert observation["gpu_count"] == 2 and observation["decision"] == "UNKNOWN"
                else:
                    assert observation["free_mib"] == 4095 and observation["decision"] == "INSUFFICIENT"
                tampered = json.loads(wire)
                tampered["artifacts"][gpu_artifact_name(phase_name)]["sha256"] = "0" * 64
                try:
                    runner.validate_result(canonical(tampered), task, digest(canonical(task)), code)
                except ValueError as exc:
                    assert "SHA/size" in str(exc), str(exc)
                else:
                    raise AssertionError("tampered returned GPU observation accepted")
                # A correctly rehashed observation still cannot disagree with the task's cap.
                tampered = json.loads(wire)
                key = gpu_artifact_name(phase_name)
                wrong = {**observation, "cap_mib": 2049, "required_free_mib": 4097}
                wrong_raw = canonical(wrong)
                tampered["details"]["observation"] = wrong
                tampered["artifacts"][key] = {"size_bytes": len(wrong_raw), "sha256": digest(wrong_raw),
                                               "b64": base64.b64encode(wrong_raw).decode("ascii")}
                try:
                    runner.validate_result(canonical(tampered), task, digest(canonical(task)), code)
                except ValueError as exc:
                    assert "observation identity or capacity rule" in str(exc), str(exc)
                else:
                    raise AssertionError("rehashed observation with a different cap accepted")
            if scenario != "equal":
                assert not (task_root / "training").exists()
            reread = root / ("record_" + scenario)
            reread.mkdir()
            (reread / "stdout.bin").write_bytes(wire)
            (reread / "stderr.bin").write_bytes(b"")
            (reread / "RETURNED").mkdir()
            for name, raw in returned.items():
                destination = reread / "RETURNED" / name
                destination.parent.mkdir(exist_ok=True)
                destination.write_bytes(raw)
            plan_pin = save(reread / "plan.json", task)
            summary = {"schema": c.SUMMARY_SCHEMA, "entry": task["entry"], "plan_sha256": plan_pin["sha256"],
                       "runner_sha256": c.sha(HERE / "a4_action_runner_v4.py"), "status": status,
                       "ssh_exit": code, "stdout_sha256": digest(wire), "server_started_at": envelope["server_started_at"]}
            evidence = runner.record_result(reread, task, plan_pin, summary)
            if status == "PASS":
                assert evidence["training_evidence_sha256"] == {name: digest(raw) for name, raw in returned.items()}
            else:
                assert evidence["gpu_observation_sha256"] == {name: digest(raw) for name, raw in returned.items()}
            results[scenario] = {"exit": code, "status": status, "observations": obs,
                                 "wire_sha256": digest(wire), "query_count": len(queries)}
        results["worker_startup_cap_mismatch"] = worker_startup_cap_refusal(root, controls, artifacts, stores, fakebin)
    timeout = subprocess.TimeoutExpired(cmd=["synthetic-nvidia-smi"], timeout=10)
    with patch.object(worker.subprocess, "run", side_effect=[timeout, SimpleNamespace(stdout="141\n")]) as query:
        try:
            worker.gpu_capacity_check(2048, "startup")
        except worker.GpuCapacityError as exc:
            assert exc.observation["decision"] == "UNKNOWN" and exc.observation["gpu_count"] is None
            assert exc.observation["compute_process_count"] == 1 and exc.observation["reason"] == "gpu_query_timeout"
            assert query.call_count == 2 and query.call_args_list[0].kwargs["timeout"] == 10
            results["query_timeout"] = exc.observation
        else:
            raise AssertionError("synthetic timeout accepted")
    assert c.LIVE_POLICY.read_bytes() == policy_before
    save(root / "RESULTS.json", {"status": "PASS_LOCAL_SYNTHETIC", "results": results,
                                 "real_policy_before_after": digest(policy_before)})
    print(json.dumps({"status": "PASS_LOCAL_SYNTHETIC", "evidence": str(root), "cases": list(results)}))


if __name__ == "__main__":
    main()
