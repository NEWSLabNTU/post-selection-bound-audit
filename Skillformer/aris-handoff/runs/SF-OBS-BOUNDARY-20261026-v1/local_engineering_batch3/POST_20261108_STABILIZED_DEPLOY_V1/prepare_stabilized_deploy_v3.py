"""(v3: deployment re-review fixes, chain v18 and closure run v12 / prefix v3.)
Prepare the inactive stabilized A4 bundle, raw and output_only task controls, and five DRAFT plans.

Inputs are the registered raw rerun launch (policy-pinned) and Codex's output_only draft. Training
parameters, role stores, codec predecessor and limits are copied unchanged and asserted equal; only
the code closure, preregistration pin, entries/roots and the stabilization chain change.
Nothing here authorizes or performs a server action.
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v18 as c
from a4_action_wire_v3 import canonical, digest, new_file, require
from formal_a4_calibration_plan_gate_v6 import PREREG_SHA, validate_plan
from formal_training_boundary_v12 import TRAINING_FILES
from stabilization_artifacts_v3 import prefix_storage_bytes, storage_scope

DIAG = HERE.parent / "POST_20261107_RAW_REPLAY_DIAG_V1"
STAB = HERE.parent / "POST_20261107_STABILIZATION_V1"
OUT = HERE / "DEPLOY_DRAFTS_V3"
OLD_RAW_TASK = "a4_raw_task_20261107_v1"
RAW_PRIOR = (DIAG / "RAW_RERUN_LAUNCH_BINDING_V1/LAUNCH_FINAL_V1.json",
             "3fd885f220b99b8a4e08dcf0814721c1e66ffe40a43aee62c9b61df883aa4c6b")
OUTPUT_PRIOR = (DIAG / "OUTPUT_ONLY_DEPLOYMENT_V1/LAUNCH_DRAFT.json",
                "ee160cf83c03aea8b41601103fca6e165d7c42528e3cada0d8c1b74a0bacc919")
PRIOR_PHASE_PREREG = "b321a1e4452d4c37160fe56ab17607cc62368e0ab1a423e277081961bf1171b6"
NEW_SOURCES = {name: STAB for name in ("formal_native_model_v3.py", "formal_s6_train_v5.py")}
UPLOAD_LIMITS = {"action_seconds": 120, "gate_overhead_seconds": 60, "output_bytes": None, "return_bytes": 2 << 20}
READBACK_LIMITS = {"action_seconds": 300, "gate_overhead_seconds": 60, "output_bytes": None,
                   "return_bytes": 64 << 20}
DRAFT = "DRAFT"


def pin(path, expected=None):
    path = Path(path).resolve(strict=True)
    sha = c.sha(path)
    require(expected is None or sha == expected, "input SHA differs: " + path.name)
    return {"path": str(path), "sha256": sha}


def save(path, data):
    raw = data if isinstance(data, bytes) else canonical(data)
    new_file(path, raw)
    return pin(path, digest(raw))


def accepted_codec(policy, prior):
    """Same evidence as prepare_raw_rerun_v1.accepted_codec (copied to avoid importing the v14 chain)."""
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


def task_controls(out, stage, prior, files, upload_root):
    """Re-bind one prior task's request, projected policy and spec to the new closure and roots."""
    task_root = c.path_for(c.WORK, c.TASKS[stage])
    request, spec, projection = (c.json_pin(prior["payload"]["files"][name]) for name in
                                 ("training_request.json", "task_spec.json", "task_policy.json"))
    training = dict(request["training"])
    require(training["head"] == c.HEADS[stage] and request["not_confirmatory"] is True
            and spec["not_confirmatory"] is True and spec["stage"] == stage
            and projection["calibration_pilot"]["purpose"] == "A4_calibration_only",
            stage + " prior calibration scope differs")
    request.update(attempt_id=c.TASKS[stage] + "_attempt1", output_dir=c.path_for(task_root, "training"),
                   a4_plan_sha256=files["phase_plan.json"]["sha256"], preregistration_sha256=PREREG_SHA,
                   training_code_sha256={name: c.REVIEWED[name] for name in TRAINING_FILES},
                   calibration_code_sha256={"formal_calibration_run_v11.py": c.REVIEWED["formal_calibration_run_v11.py"]},
                   diagnostic_observation=False)
    request["model_sources"] = {key: {"path": c.path_for(upload_root, name), "sha256": files[name]["sha256"]}
                                for key, name in c.BUNDLE_MODELS.items()}
    require(request["training"] == training, stage + " training parameters changed")
    folder = out / stage
    folder.mkdir()
    task_files = {"training_request.json": save(folder / "training_request.json", request)}
    projection["calibration_pilot"].update(
        authorized=False, gpu_startup_queries_and_run_authorized=False, expires_at=None,
        request_sha256=task_files["training_request.json"]["sha256"], preregistration_sha256=PREREG_SHA,
        training_tool_sha256=request["training_code_sha256"], calibration_tool_sha256=request["calibration_code_sha256"])
    task_files["task_policy.json"] = save(folder / "task_policy.json", projection)
    spec.update(status=DRAFT, per_task_user_execution_authorized=False, output_dir=request["output_dir"],
                module_root=upload_root, module_sha256=c.REVIEWED,
                plan={"path": c.path_for(upload_root, "phase_plan.json"), "sha256": files["phase_plan.json"]["sha256"]})
    spec["controls"] = {key: {"path": c.path_for(upload_root, name), "sha256": files[name]["sha256"]}
                        for key, name in c.BUNDLE_CONTROLS.items()}
    spec["controls"].update({key: {"path": c.path_for(task_root, name), "sha256": task_files[name]["sha256"]}
                             for key, name in (("policy", "task_policy.json"), ("request", "training_request.json"))})
    task_files["task_spec.json"] = save(folder / "task_spec.json", spec)
    return task_root, request, task_files


def render(out):
    policy, policy_sha = c.read_policy(c.LIVE_POLICY)
    entries = {c.BUNDLE, *c.TASKS.values(), *c.READBACKS.values()}
    require(not entries & policy.keys(), "a stabilized rerun entry is already registered")
    raw_pin, output_pin = pin(*RAW_PRIOR), pin(*OUTPUT_PRIOR)
    require(policy[OLD_RAW_TASK]["plan"] == raw_pin, "raw prior is not the registered raw rerun launch")
    raw_prior, output_prior = c.json_pin(raw_pin), c.json_pin(output_pin)
    payload = raw_prior["payload"]
    require(output_prior["payload"]["role_stores"] == payload["role_stores"]
            and output_prior["payload"]["codec_task"] == payload["codec_task"]
            and output_prior["limits"] == raw_prior["limits"], "raw/output_only prior pairing differs")
    for row in payload["role_stores"].values():
        accepted = policy[row["entry"]]
        require(accepted["status"] == "PASS" and accepted["completed_action"] == "aggregate"
                and accepted["role_store"] == {"root": row["root"], "manifests": row["manifests"]},
                "accepted role store differs")
    codec_evidence = accepted_codec(policy, raw_prior)
    old_files = payload["bundle"]["files"]
    old_phase = c.json_pin(old_files["phase_plan.json"])
    require(old_phase["preregistration_sha256"] == PRIOR_PHASE_PREREG, "prior phase pin differs")
    phase = dict(old_phase, preregistration_sha256=PREREG_SHA)
    validate_plan(phase, codec_evidence)
    prereg_bytes = c.read_pin(pin(c.LIVE_POLICY.parent / "preregistration.json", PREREG_SHA))

    upload_root = c.path_for(c.WORK, c.BUNDLE)
    out.mkdir()
    static = out / "bundle"
    static.mkdir()
    files = {"phase_plan.json": save(static / "phase_plan.json", phase),
             "preregistration.json": save(static / "preregistration.json", prereg_bytes)}
    expected = c.bundle_pins()
    sources = {}
    for name in sorted({*expected, *c.BUNDLE_CONTROLS.values(), *c.BUNDLE_MODELS.values()} - files.keys()):
        if name in old_files and (name not in expected or old_files[name]["sha256"] == expected[name]):
            source, sources[name] = old_files[name], "prior_bundle"
        else:
            location = NEW_SOURCES.get(name) or (c.SHARED if name.startswith("a4_action_") else
                                                 c.DETACHED if name == "a4_detached_process_v3.py" else HERE)
            source, sources[name] = pin(location / name, expected[name]), "new_closure"
        files[name] = save(static / name, c.read_pin(source))
    c.bundle(files)
    bundle = {"entry": c.BUNDLE, "root": upload_root, "files": files}
    chain = c.chain_pins()

    raw_root, raw_request, raw_files = task_controls(out, "raw", raw_prior, files, upload_root)
    out_root, out_request, out_files = task_controls(out, "output_only", output_prior, files, upload_root)
    require(out_request["training"] == dict(raw_request["training"], head=c.HEADS["output_only"])
            and out_request["codec"] == raw_request["codec"]
            and out_request["data_artifacts"] == raw_request["data_artifacts"]
            and out_request["limits"] == raw_request["limits"], "paired output_only task differs from raw")

    def action(mode, entry, root, limits, contents):
        return {"schema": c.PLAN_SCHEMA, "contract_id": c.CONTRACT, "status": DRAFT, "entry": entry,
                "action": mode, "remote_root": root, "chain_sha256": chain, "limits": limits, "payload": contents}

    plans = {}
    upload = action("upload", c.BUNDLE, upload_root, UPLOAD_LIMITS, {"kind": "a4_bundle", "files": files})
    c.validate_plan(upload, ready=False)
    plans["upload"] = save(out / "UPLOAD_DRAFT.json", upload)
    for stage, root, task_files, raw_entry in (("raw", raw_root, raw_files, None),
                                               ("output_only", out_root, out_files, c.RAW_TASK)):
        launch = action("task-launch", c.TASKS[stage], root, raw_prior["limits"],
                        dict(payload, stage=stage, bundle=bundle, files=task_files, raw_task_entry=raw_entry))
        c.validate_plan(launch, ready=False)
        launch_pin = save(out / (stage.upper() + "_LAUNCH_DRAFT.json"), launch)
        readback = action("task-readback", c.READBACKS[stage], root, READBACK_LIMITS,
                          {"target_plan": launch_pin, "target_entry": c.TASKS[stage],
                           "target_plan_sha256": launch_pin["sha256"], "legacy": False, "proc_scope": c.PROC_SCOPE})
        c.validate_plan(readback, ready=False)
        plans[stage + "_launch"] = launch_pin
        plans[stage + "_readback"] = save(out / (stage.upper() + "_READBACK_DRAFT.json"), readback)
    require(c.read_policy(c.LIVE_POLICY)[1] == policy_sha, "live policy changed while preparing drafts")
    return save(out / "MANIFEST_V1.json", {
        "status": DRAFT, "bundle": bundle, "bundle_sources": sources, "plans": plans, "chain_sha256": chain,
        "task_files": {"raw": raw_files, "output_only": out_files}, "training_limits": raw_prior["limits"],
        "prefix_server_storage_cap_bytes": prefix_storage_bytes(raw_prior["limits"]["output_bytes"]),
        "launch_storage_scope_text": storage_scope(raw_prior["limits"]["output_bytes"]),
        "preregistration_sha256": PREREG_SHA, "raw_prior": raw_pin, "output_only_prior": output_pin,
        "codec_predecessor_sha256": {name: digest(raw) for name, raw in codec_evidence.items()},
        "live_policy_observed_sha256": policy_sha, "preparer": pin(Path(__file__)),
        "removed_from_prior_bundle": sorted(old_files.keys() - files.keys()),
        "added_to_bundle": sorted(files.keys() - old_files.keys()),
    })


if __name__ == "__main__":
    print(render(OUT))
