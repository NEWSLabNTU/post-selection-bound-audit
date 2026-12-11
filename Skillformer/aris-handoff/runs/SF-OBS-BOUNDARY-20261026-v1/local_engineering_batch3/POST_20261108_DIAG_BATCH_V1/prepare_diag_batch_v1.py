# -*- coding: utf-8 -*-
"""Prepare the diagnostic batch's inactive bundle, its 18 runs' controls and three DRAFT plans (v1).

The base is the registered raw launch of 2026-11-08 (policy entry a4_raw_task_20261108_v1, pinned by the live policy):
- Role stores, codec-1 link, data artifacts, contract, allocation, R03 tool pins, phase plan and controls are carried
  unchanged and checked against the live policy (accepted role stores, accepted codec-1).
- Per run, only the amendment's fields change: attempt ID, output path, training block (variant, head, seed, rate),
  diagnostic block, A4 designation, calibration stage, limits, training and diagnostic-gate closure, and model sources
  from the new bundle. The projected policy changes only its purpose, request pin, limits and tool pins.
- The bundle is the frozen stage v17 closure: files unchanged since the prior bundle are copied from it; new files come
  from their reviewed folders and must equal stage v17's REVIEWED pins (run freeze_stage17_closure_v1.py first).
Everything stays DRAFT: no authorization, no expiry, nothing registered, no server action.
usage: python -I -B prepare_diag_batch_v1.py <output folder name>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v23 as c  # noqa: E402  (sets the import path for the chain)
from a4_action_wire_v3 import canonical, digest, new_file, require  # noqa: E402
from formal_a4_calibration_plan_gate_v6 import PREREG_SHA, validate_plan as validate_phase  # noqa: E402
from formal_training_boundary_v15 import TRAINING_FILES  # noqa: E402

STAB = HERE.parent / "POST_20261108_RAW_STAB_DIAG_V1"
PRIOR_ENTRY = "a4_raw_task_20261108_v1"
PRIOR = (c.DEPLOY / "BINDINGS_V6/RAW_LAUNCH_FINAL.json",
         "8d6c25c3205ef4b495a8e0962f91e637c88e291da455fb75ae8b918b04ce2ce4")
NEW_SOURCES = {name: STAB for name in ("formal_native_model_v4.py", "formal_s6_train_v6.py",
                                       "formal_s6_diag_record_v1.py")}
DRAFT = "DRAFT"
BATCH_OUTPUT_BYTES = c.batch_output_bytes()  # the sum of every writer's own allowance (common v23)
UPLOAD_LIMITS = {"action_seconds": 120, "gate_overhead_seconds": 60, "output_bytes": None, "return_bytes": 2 << 20}
READBACK_LIMITS = {"action_seconds": 1800, "gate_overhead_seconds": 60, "output_bytes": None,
                   "return_bytes": c.BATCH_WIRE_CAP}


def pin(path, expected=None):
    path = Path(path).resolve(strict=True)
    value = c.sha(path)
    require(expected is None or value == expected, "input SHA differs: " + path.name)
    return {"path": str(path), "sha256": value}


def save(path, data):
    raw = data if isinstance(data, bytes) else canonical(data)
    new_file(path, raw)
    return pin(path, digest(raw))


def accepted_codec(policy, prior):
    """The accepted codec-1 evidence (same checks as prepare_stabilized_deploy_v5.accepted_codec)."""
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


def source_folder(name):
    if name in NEW_SOURCES:
        return NEW_SOURCES[name]
    if name.startswith("a4_action_"):
        return c.SHARED
    if name == "a4_detached_process_v3.py":
        return c.DETACHED
    return c.DEPLOY if name == "a4_detached_supervisor_scan_v1.py" else HERE


def run_controls(out, base_request, base_policy, files, upload_root, task_root):
    """The 18 runs' requests and projected policies, and the batch spec rows."""
    shas = c.file_shas(files)
    runs, heads, task_files = [], {}, {}
    folder = out / "task"
    folder.mkdir()
    for run_id in c.RUN_IDS:
        variant, head, seed = c.RUN_GRID[run_id]
        output_dir = c.path_for(task_root, "runs/%s/training" % run_id)
        request = json.loads(json.dumps(base_request))
        request.update(
            attempt_id=c.TASKS[c.STAGE] + "_" + run_id, output_dir=output_dir, calibration_stage="diagnostic",
            training={"kind": "s6", "head": head, "q": "full", "seed": seed,
                      "learning_rate": c.VARIANT_RATES[variant], "updates": c.UPDATES, "device": "cuda:0",
                      "shared_resource_timing": True, "resume": False, "codec_id": "codec-1",
                      "diagnostic_variant": variant, "diagnostic_observation": True},
            diagnostic=dict(c.DIAGNOSTIC_BLOCK), diagnostic_observation=True, a4_designated=seed == 1001,
            limits=dict(c.RUN_LIMITS), a4_plan_sha256=shas["phase_plan.json"], preregistration_sha256=PREREG_SHA,
            training_code_sha256={name: c.REVIEWED[name] for name in TRAINING_FILES},
            calibration_code_sha256={c.DIAG_ENTRY: c.REVIEWED[c.DIAG_ENTRY]},
            model_sources={key: {"path": c.path_for(upload_root, name), "sha256": shas[name]}
                           for key, name in c.BUNDLE_MODELS.items()})
        request_pin = save(folder / ("request_%s.json" % run_id), request)
        policy = json.loads(json.dumps(base_policy))
        policy["calibration_pilot"].update(
            purpose=c.DIAG_PURPOSE, authorized=False, gpu_startup_queries_and_run_authorized=False, expires_at=None,
            request_sha256=request_pin["sha256"], preregistration_sha256=PREREG_SHA, limits=dict(c.RUN_LIMITS),
            training_tool_sha256=request["training_code_sha256"],
            calibration_tool_sha256=request["calibration_code_sha256"])
        policy_pin = save(folder / ("policy_%s.json" % run_id), policy)
        task_files["request_%s.json" % run_id], task_files["policy_%s.json" % run_id] = request_pin, policy_pin
        runs.append({"run_id": run_id,
                     "policy": {"path": c.path_for(task_root, "policy_%s.json" % run_id), "sha256": policy_pin["sha256"]},
                     "request": {"path": c.path_for(task_root, "request_%s.json" % run_id),
                                 "sha256": request_pin["sha256"]},
                     "output_dir": output_dir})
        heads[run_id] = head
    return folder, runs, heads, task_files


def render(name):
    out = HERE / name
    policy, policy_sha = c.read_policy(c.LIVE_POLICY)
    entries = {c.BUNDLE, *c.TASKS.values(), *c.READBACKS.values()}
    require(not entries & policy.keys(), "a diagnostic batch entry is already registered")
    prior_pin = pin(*PRIOR)
    require(policy[PRIOR_ENTRY]["plan"] == prior_pin, "prior is not the registered raw launch of 2026-11-08")
    prior = c.json_pin(prior_pin)
    payload = prior["payload"]
    for row in payload["role_stores"].values():
        accepted = policy[row["entry"]]
        require(accepted["status"] == "PASS" and accepted["completed_action"] == "aggregate"
                and accepted["role_store"] == {"root": row["root"], "manifests": row["manifests"]},
                "accepted role store differs")
    codec_evidence = accepted_codec(policy, prior)
    base_request, base_spec, base_policy = (c.json_pin(payload["files"][n]) for n in
                                            ("training_request.json", "task_spec.json", "task_policy.json"))
    require(base_request["training"]["head"] == "raw_waypoint" and base_request["allocation_id"] == "run03"
            and base_request["not_confirmatory"] is True and base_request["updates_are_provisional"] is True
            and base_policy["calibration_pilot"]["purpose"] == "A4_calibration_only", "prior raw scope differs")
    old_files = payload["bundle"]["files"]
    phase = c.json_pin(old_files["phase_plan.json"])
    require(phase["preregistration_sha256"] == PREREG_SHA, "prior phase plan preregistration pin differs")
    validate_phase(phase, codec_evidence)

    upload_root = c.path_for(c.WORK, c.BUNDLE)
    task_root = c.path_for(c.WORK, c.TASKS[c.STAGE])
    out.mkdir()
    static = out / "bundle"
    static.mkdir()
    expected = c.bundle_pins()
    require(not any(value.startswith("@") for value in expected.values()),
            "stage v17 closure is not frozen (run freeze_stage17_closure_v1.py)")
    required = {*expected, *c.BUNDLE_CONTROLS.values(), *c.BUNDLE_MODELS.values(), "phase_plan.json"}
    files, sources = {}, {}
    for item in sorted(required):
        if item in old_files and (item not in expected or old_files[item]["sha256"] == expected[item]):
            source, sources[item] = old_files[item], "prior_bundle"
        else:
            source, sources[item] = pin(source_folder(item) / item, expected[item]), "new_closure"
        files[item] = save(static / item, c.read_pin(source))
    c.bundle(files)
    bundle = {"entry": c.BUNDLE, "root": upload_root, "files": files}
    chain = c.chain_pins()

    folder, runs, heads, task_files = run_controls(out, base_request, base_policy, files, upload_root, task_root)
    shas = c.file_shas(files)
    spec = {"schema": c.SPEC_SCHEMA, "status": DRAFT, "stage": c.STAGE, "not_confirmatory": True,
            "per_task_user_execution_authorized": False, "module_root": upload_root, "module_sha256": c.REVIEWED,
            "plan": {"path": c.path_for(upload_root, "phase_plan.json"), "sha256": shas["phase_plan.json"]},
            "predecessor": base_spec["predecessor"], "reuse_conditions": c.REUSE_CONDITIONS,
            "shared": {key: {"path": c.path_for(upload_root, item), "sha256": shas[item]}
                       for key, item in c.BUNDLE_CONTROLS.items()},
            "runs": runs, "run_heads": heads, "batch_output_dir": c.path_for(task_root, "batch"),
            "max_parallel": c.MAX_PARALLEL, "poll_seconds": c.POLL_SECONDS, "max_admissions": c.MAX_ADMISSIONS,
            "a4_reuse_registration": c.A4_REUSE_TEXT}
    task_files["task_spec.json"] = save(folder / "task_spec.json", spec)

    def action(mode, entry, limits, contents):
        return {"schema": c.PLAN_SCHEMA, "contract_id": c.CONTRACT, "status": DRAFT, "entry": entry, "action": mode,
                "remote_root": c.path_for(c.WORK, entry if mode == "upload" else c.TASKS[c.STAGE]),
                "chain_sha256": chain, "limits": limits, "payload": contents}

    plans = {}
    upload = action("upload", c.BUNDLE, UPLOAD_LIMITS, {"kind": "a4_bundle", "files": files})
    c.validate_plan(upload, ready=False)
    plans["upload"] = save(out / "UPLOAD_DRAFT.json", upload)
    launch_limits = {"action_seconds": LAUNCH_SECONDS, "gate_overhead_seconds": 60,
                     "output_bytes": BATCH_OUTPUT_BYTES, "return_bytes": prior["limits"]["return_bytes"]}
    launch = action("task-launch", c.TASKS[c.STAGE], launch_limits,
                    {"stage": c.STAGE, "bundle": bundle, "role_stores": payload["role_stores"],
                     "codec_task": payload["codec_task"], "files": task_files})
    c.validate_plan(launch, ready=False)
    plans["launch"] = save(out / "LAUNCH_DRAFT.json", launch)
    readback = action("task-readback", c.READBACKS[c.STAGE], READBACK_LIMITS,
                      {"target_plan": plans["launch"], "target_entry": c.TASKS[c.STAGE],
                       "target_plan_sha256": plans["launch"]["sha256"], "legacy": False, "proc_scope": c.PROC_SCOPE})
    c.validate_plan(readback, ready=False)
    plans["readback"] = save(out / "READBACK_DRAFT.json", readback)
    require(c.read_policy(c.LIVE_POLICY)[1] == policy_sha, "live policy changed while preparing drafts")
    return save(out / "MANIFEST_V1.json", {
        "status": DRAFT, "bundle": bundle, "bundle_sources": sources, "plans": plans, "chain_sha256": chain,
        "task_files": task_files, "run_limits": c.RUN_LIMITS, "diagnostic_block": c.DIAGNOSTIC_BLOCK,
        "batch_output_bytes": BATCH_OUTPUT_BYTES, "launch_storage_scope_text": c.batch_storage_scope(BATCH_OUTPUT_BYTES),
        "readback_scope_text": c.BATCH_EVIDENCE_SCOPE, "preregistration_sha256": PREREG_SHA, "prior": prior_pin,
        "codec_predecessor_sha256": {key: digest(raw) for key, raw in codec_evidence.items()},
        "live_policy_observed_sha256": policy_sha, "preparer": pin(Path(__file__)),
        "removed_from_prior_bundle": sorted(old_files.keys() - files.keys()),
        "added_to_bundle": sorted(files.keys() - old_files.keys()),
    })


LAUNCH_SECONDS = 72 * 3600  # the user's ceiling (2026-11-09); sanity round 3: a run takes about 2.5-4 h under the
# shared load, and at most 2 of ours fit beside CL107, so 18 runs need about 25-40 h (longer while others hold memory)


if __name__ == "__main__":
    require(len(sys.argv) == 2 and sys.argv[1].startswith("DRAFTS_"), "usage: prepare_diag_batch_v1.py DRAFTS_<n>")
    require(type(LAUNCH_SECONDS) is int, "launch time not set")
    print(render(sys.argv[1]))
