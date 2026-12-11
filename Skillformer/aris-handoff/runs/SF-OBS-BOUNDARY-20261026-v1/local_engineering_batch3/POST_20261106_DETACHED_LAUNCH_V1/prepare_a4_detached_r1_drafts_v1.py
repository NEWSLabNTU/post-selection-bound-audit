"""Prepare inactive plans from the original raw attempt and reviewed static files."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v9 as c
from a4_action_wire_v3 import canonical, digest
from formal_training_boundary_v6 import training_files

LEGACY_PLAN_SHA = "083274ee60af3280e0490419b93d843fe53e4c4b943593b521520eac52c7258a"
LEGACY_ENTRY = "a4_raw_legacy_readback_20261106_v1"
DIAG_ENTRY = "a4_raw_diag_task_20261106_v1"
BUNDLE_ENTRY = "a4_raw_diag_bundle_20261106_v1"
DIAG = HERE.parent / "POST_20261106_RAW_DIVERGENCE_V1"
LIMITS = {"action_seconds": 36000, "gate_overhead_seconds": 60,
          "output_bytes": 44 << 20, "return_bytes": 60 << 20}
READY = "READY_FOR_SEPARATE_USER_APPROVAL"


def save(path, value):
    raw = canonical(value)
    with path.open("xb") as stream:
        stream.write(raw)
    return {"path": str(path.resolve()), "sha256": digest(raw)}


def render(root, policy):
    root.mkdir()
    c.require(all(entry not in policy for entry in (LEGACY_ENTRY, DIAG_ENTRY, BUNDLE_ENTRY)),
              "draft entry name already exists in the real policy")
    original_pin = policy[c.LEGACY_RAW]["plan"]
    c.require(original_pin["sha256"] == LEGACY_PLAN_SHA, "historical raw plan pin differs")
    original = c.json_pin(original_pin)
    c.require(original["limits"] == LIMITS, "historical raw limits differ")
    read = {"schema": c.PLAN_SCHEMA, "contract_id": c.CONTRACT, "status": "DRAFT",
            "entry": LEGACY_ENTRY, "action": "task-readback", "remote_root": original["remote_root"],
            "chain_sha256": c.chain_pins(), "limits": {"action_seconds": 120, "gate_overhead_seconds": 60,
                                                       "return_bytes": 64 << 20, "output_bytes": None},
            "payload": {"target_plan": original_pin, "target_entry": c.LEGACY_RAW,
                        "target_plan_sha256": LEGACY_PLAN_SHA, "legacy": True, "proc_scope": c.PROC_SCOPE}}
    c.validate_plan(read, ready=False)
    c.readback_target(policy, read)
    read_pin = save(root / "LEGACY_READBACK_PLAN_DRAFT_V1.json", read)

    original_task = original["payload"]
    original_bundle = original_task["bundle"]["files"]
    bundle_files = {name: pin for name, pin in original_bundle.items()
                    if name not in {"a4_remote_stage_v6.py", "formal_calibration_run_v4.py"}}
    for name, sha in c.bundle_pins().items():
        if name not in bundle_files:
            path = next(directory / name for directory in (HERE, c.SHARED, DIAG) if (directory / name).is_file())
            bundle_files[name] = {"path": str(path.resolve()), "sha256": sha}
        c.require(bundle_files[name]["sha256"] == sha, "reviewed bundle module differs")
    c.bundle(bundle_files)
    br, task_root = (c.path_for(c.WORK, entry) for entry in (BUNDLE_ENTRY, DIAG_ENTRY))
    bundle = {"entry": BUNDLE_ENTRY, "root": br, "files": bundle_files}
    save(root / "DIAGNOSTIC_BUNDLE_PREREQUISITE_V1.json", {
        "status": "PENDING_SEPARATE_UPLOAD_APPROVAL", "bundle": bundle,
        "required_policy_result": {"status": "PASS", "completed_action": "upload",
                                   "remote_root": br, "file_sha256": c.file_shas(bundle_files)}})

    old_files = original_task["files"]
    request = c.json_pin(old_files["training_request.json"])
    spec = c.json_pin(old_files["task_spec.json"])
    projection = c.json_pin(old_files["task_policy.json"])
    c.require(request["limits"] == {"seconds": 36000, "output_bytes": 44 << 20, "gpu_memory_cap_mib": 7168},
              "diagnostic draft must retain the historical raw resource limits")
    request.update(attempt_id=DIAG_ENTRY + "_attempt1", output_dir=c.path_for(task_root, "training"),
                   diagnostic_observation=True)
    request["model_sources"] = {key: dict(path=c.path_for(br, name), sha256=bundle_files[name]["sha256"])
                                for key, name in c.BUNDLE_MODELS.items()}
    request["training_code_sha256"] = {name: c.REVIEWED[name] for name in training_files(request, "calibration_pilot")}
    request["calibration_code_sha256"] = {"formal_calibration_run_v5.py": c.REVIEWED["formal_calibration_run_v5.py"]}
    request_pin = save(root / "DIAG_TRAINING_REQUEST_V1.json", request)
    projection["calibration_pilot"].update(
        authorized=False, gpu_startup_queries_and_run_authorized=False, expires_at=None,
        request_sha256=request_pin["sha256"], training_tool_sha256=request["training_code_sha256"],
        calibration_tool_sha256=request["calibration_code_sha256"])
    projection_pin = save(root / "DIAG_TASK_POLICY_DRAFT_V1.json", projection)
    controls = {key: dict(path=c.path_for(br, name), sha256=bundle_files[name]["sha256"])
                for key, name in c.BUNDLE_CONTROLS.items()}
    controls.update(request=dict(path=c.path_for(task_root, "training_request.json"), sha256=request_pin["sha256"]),
                    policy=dict(path=c.path_for(task_root, "task_policy.json"), sha256=projection_pin["sha256"]))
    spec.update(status="DRAFT", per_task_user_execution_authorized=False, output_dir=request["output_dir"],
                module_root=br, module_sha256=c.REVIEWED, controls=controls,
                plan=dict(path=c.path_for(br, "phase_plan.json"), sha256=bundle_files["phase_plan.json"]["sha256"]))
    spec_pin = save(root / "DIAG_TASK_SPEC_DRAFT_V1.json", spec)
    launch = dict(original, schema=c.PLAN_SCHEMA, status="DRAFT", entry=DIAG_ENTRY, action="task-launch",
                  remote_root=task_root, chain_sha256=c.chain_pins())
    launch["payload"] = dict(original_task, bundle=bundle, files={
        "training_request.json": request_pin, "task_policy.json": projection_pin, "task_spec.json": spec_pin})
    launch_pin = save(root / "DIAGNOSTIC_RAW_LAUNCH_PLAN_DRAFT_V1.json", launch)
    return {"legacy": read_pin, "diagnostic": launch_pin, "bundle_file_count": len(bundle_files)}


if __name__ == "__main__":
    print(json.dumps(render(HERE / "R1_DRAFTS_V1", c.read_policy(c.LIVE_POLICY)[0]), indent=2))
