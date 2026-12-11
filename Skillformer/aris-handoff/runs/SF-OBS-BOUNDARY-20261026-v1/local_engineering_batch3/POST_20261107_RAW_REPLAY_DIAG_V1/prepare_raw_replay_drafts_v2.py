"""Rebind prior raw control bytes to an inactive, replay-only set of drafts."""
import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v13 as c
from a4_detached_remote_v6 import DIAGNOSTIC_RETURN_CAP
from prepare_a4_detached_r1_drafts_v1 import READY, save
from raw_replay_scope_v2 import BATCH_SHA, END, LIMITS, REFERENCE_SHA, SNAPSHOT, SOURCE_TASK, START

READBACK = "a4_raw_replay_readback_20261107_v2"
DRAFTS = HERE / "DRAFTS_V2"


def pin(path, expected=None):
    sha = c.sha(path)
    assert expected is None or sha == expected, path
    return {"path": str(path.resolve()), "sha256": sha}


def make_readback(target_pin, target, status):
    return {"schema": c.PLAN_SCHEMA, "contract_id": c.CONTRACT, "status": status, "entry": READBACK,
            "action": "task-readback", "remote_root": target["remote_root"], "chain_sha256": c.chain_pins(),
            "limits": {"action_seconds": 120, "gate_overhead_seconds": 60,
                       "return_bytes": DIAGNOSTIC_RETURN_CAP, "output_bytes": None},
            "payload": {"target_plan": target_pin, "target_entry": target["entry"],
                        "target_plan_sha256": target_pin["sha256"], "legacy": False, "proc_scope": c.PROC_SCOPE}}


def render(root, policy):
    old = policy[SOURCE_TASK]
    assert old["plan"]["sha256"] == "dc1b9a452ecc807231360fb575d09facc6a0d8512330a10e2d86d9db3c505dc9"
    assert old["terminal_by_readback"]["outcome"] == "FAILED" and old["remote_occupancy"] == "RELEASED"
    assert all(name not in policy for name in (c.REPLAY_TASK, c.REPLAY_BUNDLE, READBACK))
    source = c.json_pin(old["plan"])
    original = source["payload"]
    files = {name: item for name, item in original["bundle"]["files"].items()
             if name in c.bundle_pins() or name in {*c.BUNDLE_CONTROLS.values(), *c.BUNDLE_MODELS.values(), "phase_plan.json"}}
    batch = c.DETACHED / "RAW_DIVERGENCE_REPLAY_V1/D0_BATCH_REPLAY_14401_14676_V1.jsonl"
    reference = c.DETACHED / "A4_ACTIONS/a4_raw_diag_readback_20261107_v1/ATTEMPT1/RETURNED/progress/progress.jsonl"
    files.update({"replay_batches.jsonl": pin(batch, BATCH_SHA), "replay_reference.jsonl": pin(reference, REFERENCE_SHA)})
    for name, sha in c.bundle_pins().items():
        if name not in files:
            path = next(directory / name for directory in (HERE, c.DETACHED, c.SHARED) if (directory / name).is_file())
            files[name] = pin(path, sha)
        assert files[name]["sha256"] == sha
    root.mkdir()
    phase = c.json_pin(files["phase_plan.json"])
    next(item for item in phase["stages"] if item["stage"] == "raw")["limits"] = dict(LIMITS)
    files["phase_plan.json"] = save(root / "PHASE_PLAN_REPLAY_V2.json", phase)
    c.bundle(files)
    chain = c.chain_pins()
    br, tr = (c.path_for(c.WORK, name) for name in (c.REPLAY_BUNDLE, c.REPLAY_TASK))
    bundle = {"entry": c.REPLAY_BUNDLE, "root": br, "files": files}
    upload = {"schema": c.PLAN_SCHEMA, "contract_id": c.CONTRACT, "status": "DRAFT", "entry": c.REPLAY_BUNDLE,
              "action": "upload", "remote_root": br, "chain_sha256": chain,
              "limits": {"action_seconds": 120, "gate_overhead_seconds": 60, "return_bytes": 2 << 20, "output_bytes": None},
              "payload": {"kind": "a4_bundle", "files": files, "snapshot_source": SNAPSHOT}}
    c.validate_plan(upload, ready=False)
    up = save(root / "REPLAY_BUNDLE_UPLOAD_DRAFT_V2.json", upload)
    request, spec, projection = (c.json_pin(original["files"][name])
                                 for name in ("training_request.json", "task_spec.json", "task_policy.json"))
    from formal_training_boundary_v8 import DIAGNOSTIC_ADDITIONS, TRAINING_FILES
    request.update(attempt_id=c.REPLAY_TASK + "_attempt1", output_dir=c.path_for(tr, "replay"),
                   limits=dict(LIMITS), a4_plan_sha256=files["phase_plan.json"]["sha256"],
                   training_code_sha256={name: c.REVIEWED[name] for name in set(TRAINING_FILES) | DIAGNOSTIC_ADDITIONS},
                   calibration_code_sha256={"formal_calibration_run_v7.py": c.REVIEWED["formal_calibration_run_v7.py"]},
                   diag_replay={"snapshot": {"path": SNAPSHOT, "sha256": None}, "snapshot_upload": None,
                                "batches": {"path": c.path_for(br, "replay_batches.jsonl"), "sha256": BATCH_SHA},
                                "reference": {"path": c.path_for(br, "replay_reference.jsonl"), "sha256": REFERENCE_SHA},
                                "start_step": START, "end_step": END})
    for key, name in c.BUNDLE_MODELS.items():
        request["model_sources"][key]["path"] = c.path_for(br, name)
    req = save(root / "TRAINING_REQUEST_DRAFT_V2.json", request)
    auth = projection["calibration_pilot"]
    auth.update(authorized=False, gpu_startup_queries_and_run_authorized=False, expires_at=None,
                request_sha256=req["sha256"], limits=dict(LIMITS),
                training_tool_sha256=request["training_code_sha256"], calibration_tool_sha256=request["calibration_code_sha256"])
    proj = save(root / "TASK_POLICY_DRAFT_V2.json", projection)
    controls = {key: dict(path=c.path_for(br, name), sha256=files[name]["sha256"])
                for key, name in c.BUNDLE_CONTROLS.items()}
    controls.update(request=dict(path=c.path_for(tr, "training_request.json"), sha256=req["sha256"]),
                    policy=dict(path=c.path_for(tr, "task_policy.json"), sha256=proj["sha256"]))
    spec.update(status="DRAFT", per_task_user_execution_authorized=False, output_dir=request["output_dir"],
                module_root=br, module_sha256=c.REVIEWED, controls=controls,
                plan=dict(path=c.path_for(br, "phase_plan.json"), sha256=files["phase_plan.json"]["sha256"]))
    task_spec = save(root / "TASK_SPEC_DRAFT_V2.json", spec)
    launch = dict(source, entry=c.REPLAY_TASK, status="DRAFT", remote_root=tr, chain_sha256=chain,
                  limits={"action_seconds": LIMITS["seconds"], "gate_overhead_seconds": 60,
                          "return_bytes": 2 << 20, "output_bytes": LIMITS["output_bytes"]},
                  payload=dict(original, bundle=bundle, files={"task_spec.json": task_spec,
                               "task_policy.json": proj, "training_request.json": req}))
    c.validate_plan(launch, ready=False)
    la = save(root / "REPLAY_LAUNCH_DRAFT_V2.json", launch)
    readback = make_readback(la, launch, "DRAFT")
    c.validate_plan(readback, ready=False)
    rb = save(root / "REPLAY_READBACK_DRAFT_V2.json", readback)
    return {"upload": up, "launch": la, "readback": rb, "files": len(files)}


if __name__ == "__main__":
    print(json.dumps(render(DRAFTS, c.read_policy(c.LIVE_POLICY)[0]), indent=2))
