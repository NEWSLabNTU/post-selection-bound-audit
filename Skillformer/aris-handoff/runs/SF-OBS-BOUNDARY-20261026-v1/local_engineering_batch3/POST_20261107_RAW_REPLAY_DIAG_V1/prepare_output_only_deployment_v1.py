"""Prepare the inactive A4 output_only package from pinned native and raw records."""
from __future__ import annotations

import copy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v15 as c
from a4_action_wire_v3 import require
from formal_training_boundary_v9 import TRAINING_FILES
from prepare_raw_rerun_v1 import accepted_codec, save

OUT = HERE / "OUTPUT_ONLY_DEPLOYMENT_V1"
RAW = HERE / "RAW_RERUN_V1"
NATIVE = HERE.parent / "POST_20261106_A4_NATIVE_PREP_V1/DRAFTS_V3/output_only/task_plan.json"
NATIVE_SHA = "b60feb6ea4e9171358174cc616e1be2ce9880388a6003e7d4eb1d2302acc2603"
RAW_MANIFEST_SHA = "2dbf9af07548163182431ca13dff7e388ca8bccc9dc4c6d4b240781696f115d0"
RAW_LAUNCH_SHA = "3fd885f220b99b8a4e08dcf0814721c1e66ffe40a43aee62c9b61df883aa4c6b"
RAW_ACCEPTANCE_SHA = "1e6b7d3d454821f5172609ee042c3f7c20f3951a38e5839c2ffffb1707a57490"
SERIAL_SHA = "543fb6f7c70833884b8e010b8950a412e1bd24f6268817b92aab2f4b584665d6"
REUSE_DIR = HERE.parent / "POST_20261103_CODEC1_REUSE_DECISION_V1"
REUSE_REVIEW = HERE.parent / "POST_20261106_CODEC1_ACCEPTANCE_V1/CLAUDE_CODEC1_ACCEPTANCE_AND_REUSE_CHECK_V1.md"


def pin(path, expected=None):
    path = path.resolve(strict=True)
    sha = c.sha(path)
    require(expected is None or sha == expected, "input SHA differs: " + path.name)
    return {"path": str(path), "sha256": sha}


def compare_files(before, after):
    return [{
        "file": name,
        "classification": ("unchanged" if name in before and name in after
                           and before[name]["sha256"] == after[name]["sha256"]
                           else "changed" if name in before and name in after
                           else "added" if name in after else "removed"),
        "raw": before.get(name),
        "output_only": after.get(name),
    } for name in sorted(before.keys() | after.keys())]


def render(out):
    policy, policy_sha = c.read_policy(c.LIVE_POLICY)
    require(not any(name in policy for name in c.OUTPUT_ENTRIES.values()),
            "output_only action already registered")
    native_pin = pin(NATIVE, NATIVE_SHA)
    native = c.json_pin(native_pin)
    manifest_pin = pin(RAW / "STATIC_BUNDLE_MANIFEST.json", RAW_MANIFEST_SHA)
    raw_manifest = c.json_pin(manifest_pin)
    raw_launch_pin = pin(HERE / "RAW_RERUN_LAUNCH_BINDING_V1/LAUNCH_FINAL_V1.json", RAW_LAUNCH_SHA)
    raw_acceptance = pin(HERE / "RAW_RERUN_LAUNCH_EXECUTION_V1/ACCEPTANCE_V1.json", RAW_ACCEPTANCE_SHA)
    raw = c.raw_action.load_plan(raw_launch_pin)
    require(c.json_pin(raw_acceptance)["plan_sha256"] == RAW_LAUNCH_SHA
            and policy[c.raw_action.RAW_TASK]["plan"] == raw_launch_pin
            and policy[c.raw_action.RAW_TASK]["completed_action"] == "task-launch",
            "ordinary raw predecessor launch differs")
    raw_files = raw["payload"]["bundle"]["files"]
    require(raw_files == raw_manifest["bundle"]["files"]
            and raw["payload"]["role_stores"] == native["payload"]["role_stores"]
            and raw["payload"]["codec_task"] == native["payload"]["codec_task"]
            and raw["limits"] == native["limits"], "raw/native role, codec or limit pairing differs")
    evidence = accepted_codec(policy, native)
    raw_spec, raw_request, _ = c.raw_action.task_config(raw)
    native_inputs = native["payload"]["files"]
    request = c.json_pin(native_inputs["training_request.json"])
    spec = c.json_pin(native_inputs["task_spec.json"])
    raw_draft = c.json_pin(raw_manifest["plans"]["launch"])
    projection = c.json_pin(raw_draft["payload"]["files"]["task_policy.json"])
    require(request["codec"] == raw_request["codec"]
            and request["data_artifacts"] == raw_request["data_artifacts"]
            and spec["predecessor"] == raw_spec["predecessor"]
            and request["training"]["head"] == "output_only_frozen_D"
            and request["training"] == dict(raw_request["training"], head="output_only_frozen_D")
            and request["limits"] == raw_request["limits"], "paired native task differs")
    native_training = copy.deepcopy(request["training"])
    reuse_decision = pin(REUSE_DIR / "CODEC1_A4_REUSE_DECISION_V1.md",
                         "b7915ce244a7872754465c768404baee73cf8f22eefe0cbbf1fce7bf6249f546")
    reuse_review = pin(REUSE_REVIEW, "ce3ba71ce52f5f27ea542a2da470d3844434c3390470d7fee9585d2b5de924ae")
    fresh_review = pin(REUSE_DIR / "FRESH_CODEX_REVIEW_RESPONSE_V1.md",
                       "221ca80626f25d952ab504c19c5c4298a68ff628ede4981a9e4eb04ca1e3e6b0")
    serial = pin(HERE / "CLAUDE_A4_PARALLEL_DELEGATED_DECISION_V1.md", SERIAL_SHA)
    require(request["not_confirmatory"] is True and raw_request["not_confirmatory"] is True
            and projection["calibration_pilot"]["purpose"] == "A4_calibration_only",
            "A4 calibration-only provenance differs")

    out.mkdir()
    static = out / "bundle"
    static.mkdir()
    files = {}
    required = c.bundle_pins()
    for name in sorted(set(required) | set(c.BUNDLE_CONTROLS.values()) | set(c.BUNDLE_MODELS.values()) | {"phase_plan.json"}):
        if name in raw_files:
            source = raw_files[name]
        else:
            source = pin(HERE / name, required[name])
        files[name] = save(static / name, c.read_pin(source))
    c.bundle(files)
    require(files["phase_plan.json"]["sha256"] == raw_files["phase_plan.json"]["sha256"]
            and files["preregistration.json"]["sha256"] == c.PREREG_SHA
            and files["formal_s6_train_v4.py"]["sha256"] == raw_files["formal_s6_train_v4.py"]["sha256"],
            "native phase or trainer v4 bytes differ")
    c.read_pin(pin(c.LIVE_POLICY.parent / "preregistration.json",c.PREREG_SHA))

    condition4 = save(out / "CODEC1_REUSE_CONDITION4_V1.json", {
        "condition": 4,
        "status": "PASS_FOR_A4_SCOPE_FORMAL_GRID_AND_COST_AUDIT_PENDING",
        "raw_launch": raw_launch_pin, "raw_launch_acceptance": raw_acceptance,
        "native_output_only_baseline": native_pin,
        "reuse_decision": reuse_decision, "codec1_acceptance_review": reuse_review,
        "reuse_decision_fresh_review": fresh_review, "parallel_decision": serial,
        "raw_not_confirmatory": raw_request["not_confirmatory"],
        "output_only_not_confirmatory": request["not_confirmatory"],
        "authorization_key": "calibration_pilot",
        "codec1": request["codec"],
        "frozen_codec_boundary": files["formal_training_boundary_v9.py"],
        "frozen_codec_model": files["formal_native_model_v2.py"],
        "trainer": files["formal_s6_train_v4.py"],
        "formal_grid_audit": "Before formal grid execution verify exclusion of both A4 run IDs and book their actual costs.",
    })
    upload_root = c.path_for(c.WORK, c.OUTPUT_BUNDLE)
    task_root = c.path_for(c.WORK, c.OUTPUT_TASK)
    request.update(attempt_id=c.OUTPUT_TASK + "_attempt1", output_dir=c.path_for(task_root, "training"),
                   a4_plan_sha256=files["phase_plan.json"]["sha256"], preregistration_sha256=c.PREREG_SHA,
                   training_code_sha256={name:c.REVIEWED[name] for name in TRAINING_FILES},
                   calibration_code_sha256={"formal_calibration_run_v8.py":c.REVIEWED["formal_calibration_run_v8.py"]},
                   diagnostic_observation=False)
    request["model_sources"] = {k:{"path":c.path_for(upload_root,name),"sha256":files[name]["sha256"]}
                                for k,name in c.BUNDLE_MODELS.items()}
    require(request["training"] == native_training, "native output_only training parameters differ")
    request_pin = save(out / "training_request.json", request)
    projection["calibration_pilot"].update(
        authorized=False, gpu_startup_queries_and_run_authorized=False, expires_at=None,
        device=request["training"]["device"],
        request_sha256=request_pin["sha256"], preregistration_sha256=c.PREREG_SHA,
        training_tool_sha256=request["training_code_sha256"], calibration_tool_sha256=request["calibration_code_sha256"])
    policy_pin = save(out / "task_policy.json", projection)
    spec.update(status="DRAFT", per_task_user_execution_authorized=False, output_dir=request["output_dir"],
                module_root=upload_root, module_sha256=c.REVIEWED,
                plan={"path":c.path_for(upload_root,"phase_plan.json"),"sha256":files["phase_plan.json"]["sha256"]})
    spec["controls"] = {key:{"path":c.path_for(upload_root,name),"sha256":files[name]["sha256"]}
                        for key,name in c.BUNDLE_CONTROLS.items()}
    spec["controls"].update({key:{"path":c.path_for(task_root,name),"sha256":item["sha256"]}
                             for key,name,item in (("policy","task_policy.json",policy_pin),
                                                   ("request","training_request.json",request_pin))})
    spec["reuse_conditions"][3] = {"condition":4, "evidence_locations":[condition4["path"]],
                                   "evidence_sha256":condition4["sha256"],
                                   "status":"PASS_FOR_A4_SCOPE_FORMAL_GRID_AND_COST_AUDIT_PENDING"}
    spec_pin = save(out / "task_spec.json", spec)
    task_files = {"task_spec.json":spec_pin,"task_policy.json":policy_pin,"training_request.json":request_pin}
    bundle = {"entry":c.OUTPUT_BUNDLE,"root":upload_root,"files":files}
    chain = c.chain_pins()

    def action(mode, root, limits, payload):
        return dict(schema=c.PLAN_SCHEMA,contract_id=c.CONTRACT,status="DRAFT",entry=c.OUTPUT_ENTRIES[mode],
                    action=mode,remote_root=root,chain_sha256=chain,limits=limits,payload=payload)

    upload = action("upload",upload_root,c.json_pin(raw_manifest["plans"]["upload"])["limits"],
                    dict(kind="a4_bundle",files=files))
    launch = action("task-launch",task_root,native["limits"],
                    dict(stage="output_only",bundle=bundle,role_stores=native["payload"]["role_stores"],
                         codec_task=native["payload"]["codec_task"],raw_task_entry=c.raw_action.RAW_TASK,
                         files=task_files))
    c.validate_plan(upload,ready=False)
    c.validate_plan(launch,ready=False)
    launch_pin = save(out / "LAUNCH_DRAFT.json",launch)
    # N18 is authorized for the raw final readback. This output_only draft keeps
    # the native action envelope as a separate review and authorization object.
    rb_limits = c.json_pin(raw_manifest["plans"]["readback"])["limits"]
    readback = action("task-readback",task_root,rb_limits,
                      dict(target_plan=launch_pin,target_plan_sha256=launch_pin["sha256"],
                           target_entry=c.OUTPUT_TASK,legacy=False,proc_scope=c.PROC_SCOPE))
    c.validate_plan(readback,ready=False)
    plans = {"upload":save(out / "UPLOAD_DRAFT.json",upload),"launch":launch_pin,
             "readback":save(out / "READBACK_DRAFT.json",readback)}
    file_diff = save(out / "RAW_TO_OUTPUT_ONLY_FILE_DIFF_V1.json", {
        "static_bundle":compare_files(raw_files,files),
        "task_controls":compare_files(c.json_pin(raw_manifest["plans"]["launch"])["payload"]["files"],task_files),
        "plans":compare_files({name+".json":item for name,item in raw_manifest["plans"].items()},
                              {name+".json":item for name,item in plans.items()}),
        "local_chain":compare_files(
            {name:{"sha256":sha} for name,sha in raw["chain_sha256"].items()},
            {name:{"sha256":sha} for name,sha in chain.items()}),
    })
    require(c.read_policy(c.LIVE_POLICY)[1] == policy_sha, "live policy changed while preparing drafts")
    return save(out / "MANIFEST_V1.json", {
        "status":"DRAFT","bundle":bundle,"task_files":task_files,"plans":plans,"chain_sha256":chain,
        "native_baseline":native_pin,"raw_manifest":manifest_pin,"raw_launch":raw_launch_pin,
        "raw_launch_acceptance":raw_acceptance,"parallel_decision":serial,"reuse_condition4":condition4,
        "codec_predecessor_sha256":{name:c.digest(raw_bytes) for name,raw_bytes in evidence.items()},
        "preregistration_sha256":c.PREREG_SHA,"file_diff":file_diff,"live_policy_observed_sha256":policy_sha,
        "preparer":pin(Path(__file__)),
    })


if __name__ == "__main__":
    print(render(OUT))

