"""Render local native A4 drafts from the exact accepted codec-1 evidence."""
import copy
import json
import sys
from pathlib import Path, PurePosixPath

HERE = Path(__file__).resolve().parent
SHARED = HERE.parent / "POST_20261106_SHARED_GPU_V1"
ACCEPTANCE = HERE.parent / "POST_20261106_CODEC1_ACCEPTANCE_V1"
CODEC_EXEC = SHARED / "CODEC1_BUNDLE_V6_TASK_V4_EXECUTION_V1"
CODEC_ENTRY = "a4_codec1_task_20261106_v4"
CODEC_BUNDLE_ENTRY = "a4_codec1_bundle_20261106_v6"
NATIVE_BUNDLE_ENTRY = "a4_native_bundle_20261106_v1"
STAGES = {"raw": "raw_waypoint", "output_only": "output_only_frozen_D"}
ENTRIES = {stage: f"a4_{stage}_task_20261106_v1" for stage in STAGES}
READY = "READY_FOR_SEPARATE_USER_APPROVAL"
NULL_LIMITS = {"seconds": None, "output_bytes": None, "gpu_memory_cap_mib": None}
ACCEPTANCE_SHA = "ce3ba71ce52f5f27ea542a2da470d3844434c3390470d7fee9585d2b5de924ae"
CODEC_PLAN_SHA = "831ff9474d418c16bd1ad9087477dba4cdf2ad2138c608d67c5118fcab3a320d"
PRODUCER_REQUEST_SHA = "5c9fe18c76f8f820bab9cb045de96f2346c379e61f722f5a4cfa30a9b7cb0216"
RESULT_SHAS = {
    "checkpoint.pt": "6a315eaf34dd951f0a3efe08f3eb405ab3ca7edcd821645aba46965656157ae4",
    "provenance.json": "972446cbc17729f6187cbca5e76e32ab53129cbe39b001b70586d758ae9a054d",
    "completion.json": "82bd16a0aba46fbec1d28da1549634274fd7ee91f367f167241b4bcc933909d6",
}
sys.path[:0] = [str(SHARED), str(HERE.parents[3] / "tools")]

import a4_action_common_v4 as c
from a4_action_wire_v3 import canonical
from formal_a4_calibration_plan_gate_v4 import INHERITED, validate_plan


def pin(path, expected=None, *, cap=c.FILE_CAP):
    path = path.resolve(strict=True)
    actual = c.sha(path, cap)
    if expected is not None and expected != actual:
        raise ValueError(f"SHA-256 mismatch: {path.name}")
    return {"path": str(path), "sha256": actual}


def save(path, value):
    with path.open("xb") as stream:
        stream.write(canonical(value))
    return pin(path)


def read(path, expected):
    return json.loads(Path(pin(path, expected)["path"]).read_bytes())


def accepted_inputs():
    review = pin(ACCEPTANCE / "CLAUDE_CODEC1_ACCEPTANCE_AND_REUSE_CHECK_V1.md", ACCEPTANCE_SHA)
    upload = read(CODEC_EXEC / "UPLOAD_PLAN_V4_BUNDLE_V6_FINAL_V1.json",
                  "b1c9c25a4e6ba19a593dd723f1b02394e5eb71ecd6db83247f290342a9b10056")
    task = read(CODEC_EXEC / "TASK_PLAN_V4_CODEC1_TASK_V4_FINAL_V1.json",
                "51a633eefd8ce67f166f4fd1365a6bdeec74efc766094b95915d4517efcbc7c4")
    assert upload["entry"] == CODEC_BUNDLE_ENTRY and task["entry"] == CODEC_ENTRY
    files = upload["payload"]["files"]
    assert len(files) == 31 and task["payload"]["bundle"]["files"] == files
    c.bundle(files)
    previous = files["phase_plan.json"]
    producer = task["payload"]["files"]["training_request.json"]
    assert previous["sha256"] == CODEC_PLAN_SHA and producer["sha256"] == PRODUCER_REQUEST_SHA
    root = SHARED / "A4_ACTIONS" / CODEC_ENTRY / "ATTEMPT1" / "RETURNED"
    results = {name: pin(root / name, expected, cap=16 << 20) for name, expected in RESULT_SHAS.items()}
    return upload, task, previous, producer, results, review


def remote_pin(root, name, local):
    return {"path": c.path_for(root, name), "sha256": local["sha256"]}


def make_phase(previous, limits):
    phase = copy.deepcopy(previous)
    phase.update(phase="native", predecessor={
        "codec_plan_sha256": CODEC_PLAN_SHA,
        "codec_producer_request_sha256": PRODUCER_REQUEST_SHA,
        "codec_completion_sha256": RESULT_SHAS["completion.json"],
        "codec_checkpoint_sha256": RESULT_SHAS["checkpoint.pt"],
    }, stages=[{
        "stage": stage,
        "training": {"kind": "s6", "q": "full", "head": head, "seed": 1001,
                     "learning_rate": 3e-4, "codec_id": "codec-1", "updates": 19200,
                     "codec_reference_sha256": RESULT_SHAS["checkpoint.pt"]},
        "limits": dict(limits), "approval_state": "NOT_APPROVED", "retry": False,
    } for stage, head in STAGES.items()])
    assert phase["u_rule"]["updates"] == 19200 and phase["u_rule"]["validation_intervals"] == 20
    assert all(phase[key] == previous[key] for key in INHERITED)
    return phase


def check_paths(plan, spec, request, codec, phase_pin):
    task = plan["payload"]
    root, bundle = plan["remote_root"], task["bundle"]
    b_root, producer, p_bundle = bundle["root"], codec["root"], codec["bundle_root"]
    assert len({root, b_root, producer, p_bundle}) == 4
    for path in (root, b_root, producer, p_bundle):
        assert c.root_path(path) == path
    for value in (plan["entry"], bundle["entry"], codec["entry"]):
        c.entry_name(value)
    assert all(PurePosixPath(path).name == entry for path, entry in (
        (root, plan["entry"]), (b_root, bundle["entry"]), (producer, codec["entry"])))
    assert spec["module_root"] == b_root and spec["plan"] == remote_pin(b_root, "phase_plan.json", phase_pin)
    assert request["output_dir"] == spec["output_dir"] == c.path_for(root, "training")
    assert all(spec["controls"][key]["path"] == c.path_for(b_root, name)
               for key, name in c.BUNDLE_CONTROLS.items())
    assert all(spec["controls"][key]["path"] == c.path_for(root, name)
               for key, name in (("policy", "task_policy.json"), ("request", "training_request.json")))
    assert all(request["model_sources"][key]["path"] == c.path_for(b_root, name)
               for key, name in c.BUNDLE_MODELS.items())
    assert spec["predecessor"]["codec_plan"]["path"] == c.path_for(p_bundle, "phase_plan.json")
    assert spec["predecessor"]["codec_producer_request"]["path"] == c.path_for(producer, "training_request.json")
    for key, name in (("path", "checkpoint.pt"), ("provenance_path", "provenance.json"),
                      ("completion_path", "completion.json")):
        assert request["codec"][key] == c.path_for(producer, "training/" + name)
    assert spec["predecessor"]["codec_completion"]["path"] == request["codec"]["completion_path"]
    c.role_roots(task["role_stores"])
    assert all(request["data_artifacts"][role][kind]["path"] == c.path_for(store["root"], kind + "_manifest.json")
               and request["data_artifacts"][role][kind]["sha256"] == store["manifests"][kind]
               for role, store in task["role_stores"].items() for kind in ("inputs", "targets"))
    assert task["raw_task_entry"] == (ENTRIES["raw"] if task["stage"] == "output_only" else None)
    c.verify_files(task["files"])


def render(base, *, test_limits=None, test_return_bytes=None, project_test_policy=None):
    prior_up, prior_task, previous, producer, results, review = accepted_inputs()
    codec_plan, producer_req = c.json_pin(previous), c.json_pin(producer)
    status = READY if test_limits is not None else "DRAFT"
    limits = test_limits if test_limits is not None else NULL_LIMITS
    phase = make_phase(codec_plan, limits)
    evidence = {"codec_plan": c.read_pin(previous), "codec_producer_request": c.read_pin(producer),
                "codec_completion": c.read_pin(results["completion.json"])}
    # Validate the unchanged science and authentic predecessor even for a draft.
    # Only the in-memory validation copy receives placeholder-positive limits.
    validation = copy.deepcopy(phase)
    for row in validation["stages"]:
        row["limits"] = {"seconds": 1, "output_bytes": 1, "gpu_memory_cap_mib": 256}
    validate_plan(validation, evidence)
    if test_limits is not None:
        validate_plan(phase, evidence)

    base.mkdir()
    phase_pin = save(base / "phase_plan.json", phase)
    up = copy.deepcopy(prior_up)
    b_root = c.WORK + "/" + NATIVE_BUNDLE_ENTRY
    up.update(entry=NATIVE_BUNDLE_ENTRY, remote_root=b_root, status=status)
    files = up["payload"]["files"]
    files["phase_plan.json"] = phase_pin
    c.validate_plan(up, ready=test_limits is not None)
    save(base / "upload_plan.json", up)
    if test_limits is None:
        differences = {name: {"codec_v6": prior_up["payload"]["files"][name]["sha256"],
                              "native_v1": item["sha256"],
                              "same_bytes": item == prior_up["payload"]["files"][name]}
                       for name, item in files.items()}
        assert [name for name, diff in differences.items() if not diff["same_bytes"]] == ["phase_plan.json"]
        save(base / "bundle_diff.json", {"files": differences, "unchanged_count": 30,
                                        "changed_count": 1, "codec_v6_executed_upload": CODEC_BUNDLE_ENTRY})

    codec = {"entry": CODEC_ENTRY, "root": prior_task["remote_root"],
             "bundle_root": prior_up["remote_root"]}
    pr, pb = codec["root"], codec["bundle_root"]
    completion = c.json_pin(results["completion.json"])
    old_spec = c.json_pin(prior_task["payload"]["files"]["task_spec.json"])
    tasks = {}
    for row in phase["stages"]:
        stage = row["stage"]
        stage_dir = base / stage
        stage_dir.mkdir()
        entry = ENTRIES[stage]
        root = c.WORK + "/" + entry
        output = c.path_for(root, "training")
        req = copy.deepcopy(producer_req)
        req.update(a4_plan_phase="native", a4_plan_sha256=phase_pin["sha256"], calibration_stage=stage,
                   attempt_id=entry + "_attempt1", output_dir=output, limits=dict(limits),
                   updates_are_provisional=True)
        req["training"] = dict(row["training"], device="cuda:0", resume=False, shared_resource_timing=True)
        req["model_sources"] = {key: remote_pin(b_root, name, files[name]) for key, name in c.BUNDLE_MODELS.items()}
        req["codec"] = {
            "path": c.path_for(pr, "training/checkpoint.pt"), "sha256": RESULT_SHAS["checkpoint.pt"],
            "provenance_path": c.path_for(pr, "training/provenance.json"),
            "provenance_sha256": RESULT_SHAS["provenance.json"],
            "completion_path": c.path_for(pr, "training/completion.json"),
            "completion_sha256": RESULT_SHAS["completion.json"],
            "producer_attempt_id": completion["attempt_id"], "producer_request_sha256": PRODUCER_REQUEST_SHA,
        }
        req_pin = save(stage_dir / "training_request.json", req)
        controls = {key: remote_pin(b_root, name, files[name]) for key, name in c.BUNDLE_CONTROLS.items()}
        controls["request"] = remote_pin(root, "training_request.json", req_pin)
        projection = (project_test_policy(req, controls, req_pin["sha256"]) if test_limits is not None else
                      {"calibration_pilot": {"authorized": False, "purpose": "A4_calibration_only",
                                             "gpu_startup_queries_and_run_authorized": False,
                                             "request_sha256": req_pin["sha256"], "limits": dict(limits)}})
        projection_pin = save(stage_dir / "task_policy.json", projection)
        controls["policy"] = remote_pin(root, "task_policy.json", projection_pin)
        spec = copy.deepcopy(old_spec)
        spec.update(status=status, stage=stage, module_root=b_root, output_dir=output, controls=controls,
                    plan=remote_pin(b_root, "phase_plan.json", phase_pin),
                    per_task_user_execution_authorized=test_limits is not None,
                    predecessor={
                        "codec_plan": remote_pin(pb, "phase_plan.json", previous),
                        "codec_completion": remote_pin(pr, "training/completion.json", results["completion.json"]),
                        "codec_producer_request": remote_pin(pr, "training_request.json", producer),
                    })
        for check in spec["reuse_conditions"]:
            check.update(evidence_locations=[review["path"]], evidence_sha256=review["sha256"],
                         status=("DEFERRED_TO_FORMAL_PROTOCOL" if check["condition"] == 4
                                 else "PASS_REVIEWED_CODEC1"))
        spec_pin = save(stage_dir / "task_spec.json", spec)
        task = copy.deepcopy(prior_task)
        task.update(status=status, entry=entry, remote_root=root)
        task["limits"].update(action_seconds=limits["seconds"], output_bytes=limits["output_bytes"],
                              return_bytes=test_return_bytes)
        task["payload"].update(stage=stage, bundle={"entry": NATIVE_BUNDLE_ENTRY, "root": b_root, "files": files},
                               codec_task=codec, raw_task_entry=ENTRIES["raw"] if stage == "output_only" else None,
                               files={"task_spec.json": spec_pin, "task_policy.json": projection_pin,
                                      "training_request.json": req_pin})
        check_paths(task, spec, req, codec, phase_pin)
        if test_limits is not None:
            c.validate_plan(task)
        save(stage_dir / "task_plan.json", task)
        tasks[stage] = task
    return up, tasks, previous, producer, results


if __name__ == "__main__":
    render(HERE / "DRAFTS_V1")
