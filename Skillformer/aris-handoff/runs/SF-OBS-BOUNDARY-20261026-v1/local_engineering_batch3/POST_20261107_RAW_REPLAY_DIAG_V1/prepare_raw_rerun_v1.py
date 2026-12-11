"""Prepare the inactive trainer-v4 ordinary A4 raw bundle and action drafts."""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v14 as c
from a4_action_wire_v3 import canonical, digest, new_file, require
from formal_a4_calibration_plan_gate_v5 import OLD_PREREG_SHA, PREREG_SHA, validate_plan
from formal_training_boundary_v9 import TRAINING_FILES

OUT = HERE / "RAW_RERUN_V1"
BASELINE = HERE.parent / ("POST_20261106_A4_NATIVE_PREP_V1/"
                          "NATIVE_BUNDLE_V2_RAW_EXECUTION_V1/RAW_TASK_PLAN_FINAL_V1.json")
BASELINE_SHA = "083274ee60af3280e0490419b93d843fe53e4c4b943593b521520eac52c7258a"
PREREG = c.TOOLS.parent / "config/preregistration.json"
DRAFT = "DRAFT"


def pin(path, expected=None):
    return {"path": str(path.resolve()), "sha256": expected or c.sha(path)}


def save(path, data):
    raw = data if isinstance(data, bytes) else canonical(data)
    new_file(path, raw)
    return pin(path, digest(raw))


def accepted_codec(policy, prior):
    link = prior["payload"]["codec_task"]
    row = policy[link["entry"]]
    _, request, spec = (c.json_pin(prior["payload"]["files"][name])
                        for name in ("task_policy.json", "training_request.json", "task_spec.json"))
    codec = request["codec"]
    require(row["status"] == "PASS" and row["remote_root"] == link["root"]
            and row["bundle_root"] == link["bundle_root"] and row["request_sha256"] == codec["producer_request_sha256"]
            and row["training_evidence_sha256"] == {"completion.json": codec["completion_sha256"],
                "provenance.json": codec["provenance_sha256"], "checkpoint.pt": codec["sha256"]},
            "accepted codec row differs")
    producer = c.json_pin(row["plan"])
    plan_pin = producer["payload"]["bundle"]["files"]["phase_plan.json"]
    request_pin = producer["payload"]["files"]["training_request.json"]
    completion = c.SHARED / "A4_ACTIONS" / link["entry"] / "ATTEMPT1/RETURNED/completion.json"
    evidence = {"codec_plan": c.read_pin(plan_pin), "codec_producer_request": c.read_pin(request_pin),
                "codec_completion": c.read_pin(pin(completion, codec["completion_sha256"]))}
    require(plan_pin["sha256"] == spec["predecessor"]["codec_plan"]["sha256"]
            and request_pin["sha256"] == codec["producer_request_sha256"], "historical codec pins differ")
    return evidence


def render(out, policy):
    require(not any(entry in policy for entry in c.RAW_ENTRIES.values()), "raw rerun entry already reserved")
    prior = c.json_pin(pin(BASELINE, BASELINE_SHA))
    require(policy[prior["entry"]]["remote_occupancy"] == "RELEASED"
            and policy[c.LEGACY_RAW]["status"] == "FAILED_NO_RETRY"
            and policy["a4_raw_replay_task_20261107_v2"]["remote_occupancy"] == "RELEASED",
            "historical raw or replay occupancy/attempt differs")
    payload = prior["payload"]
    for row in payload["role_stores"].values():
        accepted = policy[row["entry"]]
        require(accepted["status"] == "PASS" and accepted["completed_action"] == "aggregate"
                and accepted["role_store"] == {"root": row["root"], "manifests": row["manifests"]},
                "accepted role store differs")
    codec_evidence = accepted_codec(policy, prior)
    old_files = payload["bundle"]["files"]
    old_phase = c.json_pin(old_files["phase_plan.json"])
    require(old_phase["preregistration_sha256"] == OLD_PREREG_SHA, "historical phase pin differs")
    phase = dict(old_phase, preregistration_sha256=PREREG_SHA)
    validate_plan(phase, codec_evidence)
    prereg_bytes = c.read_pin(pin(PREREG, PREREG_SHA))

    upload_root, task_root = (c.path_for(c.WORK, name) for name in (c.RAW_BUNDLE, c.RAW_TASK))
    out.mkdir()
    static = out / "bundle"
    static.mkdir()
    files = {"phase_plan.json": save(static / "phase_plan.json", phase),
             "preregistration.json": save(static / "preregistration.json", prereg_bytes)}
    wanted = {*c.bundle_pins(), *c.BUNDLE_CONTROLS.values(), *c.BUNDLE_MODELS.values()} - files.keys()
    for name in sorted(wanted):
        if name in old_files:
            source = old_files[name]
        else:
            expected = c.bundle_pins()[name]
            location = c.SHARED if name.startswith("a4_action_") else (
                c.DETACHED if name == "a4_detached_process_v3.py" else HERE)
            source = pin(location / name, expected)
        files[name] = save(static / name, c.read_pin(source))
    c.bundle(files)
    bundle = {"entry": c.RAW_BUNDLE, "root": upload_root, "files": files}
    chain = c.chain_pins()

    request, spec, projection = (c.json_pin(payload["files"][name]) for name in
                                  ("training_request.json", "task_spec.json", "task_policy.json"))
    request.update(attempt_id=c.RAW_TASK + "_attempt1", output_dir=c.path_for(task_root, "training"),
                   a4_plan_sha256=files["phase_plan.json"]["sha256"], preregistration_sha256=PREREG_SHA,
                   training_code_sha256={name: c.REVIEWED[name] for name in TRAINING_FILES},
                   calibration_code_sha256={"formal_calibration_run_v8.py": c.REVIEWED["formal_calibration_run_v8.py"]},
                   diagnostic_observation=False)
    request["model_sources"] = {key: {"path": c.path_for(upload_root, name), "sha256": files[name]["sha256"]}
                                for key, name in c.BUNDLE_MODELS.items()}
    task_files = {"training_request.json": save(out / "training_request.json", request)}
    projection["calibration_pilot"].update(
        authorized=False, gpu_startup_queries_and_run_authorized=False, expires_at=None,
        request_sha256=task_files["training_request.json"]["sha256"], preregistration_sha256=PREREG_SHA,
        training_tool_sha256=request["training_code_sha256"], calibration_tool_sha256=request["calibration_code_sha256"])
    task_files["task_policy.json"] = save(out / "task_policy.json", projection)
    spec.update(status=DRAFT, per_task_user_execution_authorized=False, output_dir=request["output_dir"],
                module_root=upload_root, module_sha256=c.REVIEWED,
                plan={"path": c.path_for(upload_root, "phase_plan.json"), "sha256": files["phase_plan.json"]["sha256"]})
    spec["controls"] = {key: {"path": c.path_for(upload_root, name), "sha256": files[name]["sha256"]}
                        for key, name in c.BUNDLE_CONTROLS.items()}
    spec["controls"].update({key: {"path": c.path_for(task_root, name), "sha256": task_files[name]["sha256"]}
                             for key, name in (("policy", "task_policy.json"), ("request", "training_request.json"))})
    task_files["task_spec.json"] = save(out / "task_spec.json", spec)

    def action(mode, root, limits, contents):
        return {"schema": c.PLAN_SCHEMA, "contract_id": c.CONTRACT, "status": DRAFT, "entry": c.RAW_ENTRIES[mode],
                "action": mode, "remote_root": root, "chain_sha256": chain, "limits": limits, "payload": contents}

    upload = action("upload", upload_root, {"action_seconds": 120, "gate_overhead_seconds": 60,
                    "output_bytes": None, "return_bytes": 2 << 20}, {"kind": "a4_bundle", "files": files})
    launch = action("task-launch", task_root, prior["limits"], dict(payload, bundle=bundle, files=task_files))
    c.validate_plan(upload, ready=False)
    c.validate_plan(launch, ready=False)
    launch_pin = save(out / "LAUNCH_DRAFT.json", launch)
    readback = action("task-readback", task_root, {"action_seconds": 120, "gate_overhead_seconds": 60,
                      "output_bytes": None, "return_bytes": 64 << 20},
                      {"target_plan": launch_pin, "target_entry": c.RAW_TASK,
                       "target_plan_sha256": launch_pin["sha256"], "legacy": False, "proc_scope": c.PROC_SCOPE})
    c.validate_plan(readback, ready=False)
    plans = {"upload": save(out / "UPLOAD_DRAFT.json", upload), "launch": launch_pin,
             "readback": save(out / "READBACK_DRAFT.json", readback)}
    return save(out / "STATIC_BUNDLE_MANIFEST.json", {"status": DRAFT, "bundle": bundle, "plans": plans,
                "training_limits": prior["limits"], "preregistration_sha256": PREREG_SHA,
                "codec_predecessor_sha256": {name: digest(raw) for name, raw in codec_evidence.items()},
                "training_request": task_files["training_request.json"], "role_stores": payload["role_stores"]})


if __name__ == "__main__":
    print(render(OUT, c.read_policy(c.LIVE_POLICY)[0]))
