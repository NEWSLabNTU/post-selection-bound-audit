"""Create inactive v11 upload/launch plans from the reviewed v10 drafts."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v11 as c
from prepare_a4_detached_r1_drafts_v1 import save

DRAFTS = HERE / "PIDFD_DRAFTS_V1"
SOURCE = HERE / "SCAN_DRAFTS_V1"
BUNDLE = "a4_raw_diag_bundle_20261106_v2"
TASK = "a4_raw_diag_task_20261106_v2"
OLD_TASK = "a4_raw_diag_task_20261106_v1"
SOURCE_SHAS = {
    "DIAGNOSTIC_BUNDLE_UPLOAD_PLAN_DRAFT_V2.json": "540c52994b73820538e3f92115e9fdd269033fa4191b08f7d700c989f2f99830",
    "DIAGNOSTIC_RAW_LAUNCH_PLAN_DRAFT_V2.json": "7be6c9825ac0deb9341bfdfa19bee923b7921fe2681349b0376d5010203d3a61",
}


def render(root, policy):
    upload, launch = (c.json_pin({"path": str(SOURCE / name), "sha256": sha})
                      for name, sha in SOURCE_SHAS.items())
    c.require(upload["status"] == launch["status"] == "DRAFT" and BUNDLE not in policy and TASK not in policy,
              "source drafts or new entry names differ")
    c.require(policy[OLD_TASK]["remote_occupancy"] == "LAUNCH_UNKNOWN"
              and policy[OLD_TASK]["launch_result"] == {"outcome": "LAUNCH_REFUSED"}, "historical occupancy differs")
    payload = launch["payload"]
    old_bundle = payload["bundle"]
    files = upload["payload"]["files"]
    c.require(files == old_bundle["files"], "source upload/launch files differ")
    for stem in ("a4_detached_process", "a4_detached_supervisor"):
        del files[stem + "_v2.py"]
        name = stem + "_v3.py"
        files[name] = {"path": str(HERE / name), "sha256": c.sha(HERE / name)}
    c.require(len(files) == 38, "bundle count differs")
    bundle_root, task_root = (c.path_for(c.WORK, name) for name in (BUNDLE, TASK))
    upload.update(entry=BUNDLE, remote_root=bundle_root, chain_sha256=c.chain_pins())
    c.validate_plan(upload, ready=False)
    root.mkdir()
    bundle = {"entry": BUNDLE, "root": bundle_root, "files": files}
    bundle_pin = save(root / "DIAGNOSTIC_BUNDLE_PREREQUISITE_V3.json", {
        "status": "PENDING_SEPARATE_UPLOAD_APPROVAL", "bundle": bundle,
        "required_policy_result": {"status": "PASS", "completed_action": "upload",
                                   "remote_root": bundle_root, "file_sha256": c.file_shas(files)}})

    controls = payload["files"]
    request, projection, spec = (c.json_pin(controls[name]) for name in (
        "training_request.json", "task_policy.json", "task_spec.json"))
    c.require(request["diagnostic_observation"] is True and spec["status"] == "DRAFT"
              and spec["per_task_user_execution_authorized"] is False
              and projection["calibration_pilot"]["authorized"] is False, "launch must remain unauthorized")
    request.update(attempt_id=TASK + "_attempt1", output_dir=c.path_for(task_root, "training"))
    for key, name in c.BUNDLE_MODELS.items():
        request["model_sources"][key]["path"] = c.path_for(bundle_root, name)
    controls["training_request.json"] = save(root / "DIAG_TRAINING_REQUEST_V2.json", request)
    projection["calibration_pilot"]["request_sha256"] = controls["training_request.json"]["sha256"]
    controls["task_policy.json"] = save(root / "DIAG_TASK_POLICY_DRAFT_V2.json", projection)
    spec.update(output_dir=request["output_dir"], module_root=bundle_root)
    spec["plan"]["path"] = c.path_for(bundle_root, "phase_plan.json")
    for key, name in c.BUNDLE_CONTROLS.items():
        spec["controls"][key]["path"] = c.path_for(bundle_root, name)
    for key, name in (("request", "training_request.json"), ("policy", "task_policy.json")):
        spec["controls"][key] = {"path": c.path_for(task_root, name), "sha256": controls[name]["sha256"]}
    controls["task_spec.json"] = save(root / "DIAG_TASK_SPEC_DRAFT_V2.json", spec)
    payload["bundle"] = bundle
    launch.update(entry=TASK, remote_root=task_root, chain_sha256=c.chain_pins())
    upload_pin = save(root / "DIAGNOSTIC_BUNDLE_UPLOAD_PLAN_DRAFT_V3.json", upload)
    launch_pin = save(root / "DIAGNOSTIC_RAW_LAUNCH_PLAN_DRAFT_V3.json", launch)
    return {"bundle": bundle_pin, "upload": upload_pin, "launch": launch_pin}


if __name__ == "__main__":
    print(json.dumps(render(DRAFTS, c.read_policy(c.LIVE_POLICY)[0]), indent=2))
