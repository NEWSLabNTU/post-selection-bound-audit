"""Render the reviewed native drafts with user-selected limits and v5 chain pins."""
import copy
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import prepare_a4_native_v1 as prior
import a4_action_common_v5 as c
from formal_a4_calibration_plan_gate_v4 import validate_plan

SOURCE = HERE / "DRAFTS_V1"
ENTRY = "a4_native_bundle_20261106_v2"
LIMITS = {"seconds": 36000, "output_bytes": 44 << 20, "gpu_memory_cap_mib": 7168}
RETURN_BYTES = 60 << 20
PRIOR_MANIFEST_SHA = "0b05c365de18c777b2d2acaeeeb76018f63e1937e38b26d0dc66d1b91fa51b4f"


def render(base, *, project_test_policy=None):
    manifest = prior.read(HERE / "A4_NATIVE_PREP_MANIFEST_V1.json", PRIOR_MANIFEST_SHA)
    for item in manifest["files"]:
        if Path(item["path"]).is_relative_to(SOURCE):
            prior.pin(Path(item["path"]), item["sha256"])
    _, _, previous, producer, results, _ = prior.accepted_inputs()
    evidence = {"codec_plan": c.read_pin(previous), "codec_producer_request": c.read_pin(producer),
                "codec_completion": c.read_pin(results["completion.json"])}
    phase = c.json_pin(prior.pin(SOURCE / "phase_plan.json"))
    for stage in phase["stages"]:
        assert stage["limits"] == prior.NULL_LIMITS
        stage["limits"] = dict(LIMITS)
    validate_plan(phase, evidence)

    base.mkdir()
    phase_pin = prior.save(base / "phase_plan.json", phase)
    upload = c.json_pin(prior.pin(SOURCE / "upload_plan.json"))
    old_files = copy.deepcopy(upload["payload"]["files"])
    old_root, root = upload["remote_root"], c.WORK + "/" + ENTRY
    ready = project_test_policy is not None
    status = prior.READY if ready else "DRAFT"
    upload.update(entry=ENTRY, remote_root=root, chain_sha256=c.chain_pins(), status=status)
    bundle = upload["payload"]["files"]
    bundle["phase_plan.json"] = phase_pin
    assert len(bundle) == len(old_files) == 31
    assert [name for name in bundle if bundle[name] != old_files[name]] == ["phase_plan.json"]
    c.validate_plan(upload, ready=ready)
    upload_pin = prior.save(base / "upload_plan.json", upload)

    tasks = {}
    task_ids = {*prior.ENTRIES.values(), prior.CODEC_ENTRY}
    for binding in [*bundle.values(), upload_pin]:
        raw = c.read_pin(binding)
        assert all(name.encode("ascii") not in raw for name in task_ids), binding["path"]
        assert re.search(rb"\ba4_[a-z0-9_]+_task_[a-z0-9_]+\b", raw) is None, binding["path"]
    if not ready:
        prior.save(base / "bundle_diff.json", {
            "baseline": "a4_native_bundle_20261106_v1", "bundle": ENTRY,
            "files": {name: {"old_sha256": old_files[name]["sha256"], "new_sha256": item["sha256"]}
                      for name, item in bundle.items()},
            "old_chain_sha256": c.json_pin(prior.pin(SOURCE / "upload_plan.json"))["chain_sha256"],
            "new_chain_sha256": upload["chain_sha256"],
        })

    for stage in prior.STAGES:
        out = base / stage
        out.mkdir()
        task = c.json_pin(prior.pin(SOURCE / stage / "task_plan.json"))
        payload = task["payload"]
        old_spec, old_request, old_policy = (
            c.json_pin(payload["files"][name])
            for name in ("task_spec.json", "training_request.json", "task_policy.json")
        )
        request = copy.deepcopy(old_request)
        spec = copy.deepcopy(old_spec)
        request.update(a4_plan_sha256=phase_pin["sha256"], limits=dict(LIMITS))
        request["model_sources"] = {
            key: prior.remote_pin(root, name, bundle[name]) for key, name in c.BUNDLE_MODELS.items()
        }
        req_pin = prior.save(out / "training_request.json", request)
        spec.update(status=status, module_root=root, plan=prior.remote_pin(root, "phase_plan.json", phase_pin),
                    per_task_user_execution_authorized=ready)
        controls = spec["controls"]
        for key, name in c.BUNDLE_CONTROLS.items():
            controls[key] = prior.remote_pin(root, name, bundle[name])
        task_root = task["remote_root"]
        controls["request"] = prior.remote_pin(task_root, "training_request.json", req_pin)
        if ready:
            policy = project_test_policy(request, controls, req_pin["sha256"])
        else:
            policy = old_policy
            policy["calibration_pilot"].update(request_sha256=req_pin["sha256"], limits=dict(LIMITS))
        policy_pin = prior.save(out / "task_policy.json", policy)
        controls["policy"] = prior.remote_pin(task_root, "task_policy.json", policy_pin)
        spec_pin = prior.save(out / "task_spec.json", spec)
        task.update(status=status, chain_sha256=upload["chain_sha256"])
        task["limits"].update(action_seconds=LIMITS["seconds"], output_bytes=LIMITS["output_bytes"],
                              return_bytes=RETURN_BYTES)
        payload.update(bundle={"entry": ENTRY, "root": root, "files": bundle},
                       files={"task_spec.json": spec_pin, "task_policy.json": policy_pin,
                              "training_request.json": req_pin})
        assert request["training"] == old_request["training"]
        assert request["codec"] == old_request["codec"] and request["data_artifacts"] == old_request["data_artifacts"]
        assert spec["predecessor"] == old_spec["predecessor"] and spec["module_sha256"] == old_spec["module_sha256"]
        assert policy["calibration_pilot"]["request_sha256"] == req_pin["sha256"]
        prior.check_paths(task, spec, request, payload["codec_task"], phase_pin)
        assert old_root.encode("ascii") not in c.read_pin(spec_pin) + c.read_pin(req_pin)
        if ready:
            c.validate_plan(task)
        else:
            assert policy["calibration_pilot"]["authorized"] is False
        prior.save(out / "task_plan.json", task)
        tasks[stage] = task
    return upload, tasks, previous, producer, results


if __name__ == "__main__":
    render(HERE / "DRAFTS_V2")
