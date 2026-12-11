"""Build local A4 draft metadata from the pinned D0/V0 terminal receipts."""

import argparse
import difflib
import hashlib
import json
import os
import re
import sys
from pathlib import Path, PurePosixPath

HERE = Path(__file__).resolve().parent
BATCH = HERE.parent
RUN = BATCH.parent
HANDOFF = RUN.parents[1]
TOOLS = HANDOFF / "tools"
ENTRY = BATCH / "POST_20261103_A4_EXEC_PREP_V1"
sys.path[:0] = [str(TOOLS), str(ENTRY)]

from a4_remote_stage_v2 import REVIEWED
from formal_a4_calibration_plan_gate_v1 import PLAN_SCHEMA, U_SELECTION_RULE
from formal_data_boundary_v5 import CODE_FILES, CONTRACT, canonical, require
from formal_data_load_v5 import FUTURE_VALIDITY
from formal_data_store_v5 import manifest_bytes, read_manifest
from formal_parent_receipt_v2 import INPUT_ARRAYS, TARGET_ARRAYS, load_receipt, valid_sha
from formal_training_boundary_v4 import TRAINING_FILES

PREREG = HANDOFF / "config/preregistration.json"
OLD_SHA = "d54aee7dc86a8efb081fa8f60c57b7f171e7d54461545adc7b3c6070a967af04"
K_ITEM = "K_E_K_M_K_N_n_min_and_input_only_selection"
FREEZE = BATCH / "POST_20261106_K_FREEZE_DECISION_V1"
REUSE = BATCH / "POST_20261103_CODEC1_REUSE_DECISION_V1"
K_REPORT = (BATCH / "POST_20261106_K_BRACKET_REAL_EXEC_PREP_V1/KBS1"
            / "k_bracket_real_v2_read/ATTEMPT1/report.json")
LEDGERS = {
    "D0": (348, 174, "0ee4375a2c558d342661c51d4eed5304ae8c4798f16e90a374cfd184eecddfe2"),
    "V0": (270, 133, "2d33fd551af6c1306ad17cbb42a5e4461807dd3a9e2445783889ced244adb95e"),
}
KINDS = {"inputs": INPUT_ARRAYS, "targets": TARGET_ARRAYS}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def pin(path, expected=None, relative_to=HANDOFF.parent):
    raw = path.read_bytes()
    actual = sha(raw)
    require(expected is None or actual == expected, "SHA differs: " + str(path))
    return {"path": Path(os.path.relpath(path, relative_to)).as_posix(), "sha256": actual}


def write(out, name, raw):
    target = out / name
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("xb") as stream:
        stream.write(raw)
    return {"path": name, "sha256": sha(raw), "size_bytes": len(raw)}


def propose_prereg(out):
    record_pin = pin(FREEZE / "K_FREEZE_RECORD_V1.json",
                     "575a79d4bb2f1851308b231561967dae40c3de61276e40046d5b5db2e93b603e")
    record = json.loads((HANDOFF.parent / record_pin["path"]).read_bytes())
    decision_pin = pin(HANDOFF.parent / record["delegated_decision"]["path"],
                       "5b48b98617edf8380ac299648728443c82f05bf266cb5df8cdae109b11f5f407")
    require(record["actual_K_frozen"] is True and record["values"] ==
            {"K_E": 4, "K_M": 2, "K_N": 2, "n_min": 30}, "K freeze record differs")
    review_pin = pin(FREEZE / "CLAUDE_K_FREEZE_RECORD_REVIEW_RESPONSE_V1.md",
                     "c21a762a03ebef0a93028752bf85465415ae668aff629165c989c058fbbe02ee")
    report_pin = pin(K_REPORT, "2a4b376213d005d11bbf47cbce0dae32c8d1aa5e893b56a8617a5e291c7695ba")
    evidence = [dict(p, path=Path(os.path.relpath(HANDOFF.parent / p["path"], PREREG.parent)).as_posix())
                for p in (record_pin, decision_pin, report_pin, review_pin)]

    original = PREREG.read_bytes()
    require(sha(original) == OLD_SHA, "live preregistration SHA differs")
    parsed = json.loads(original)
    item = dict(parsed["unresolved"][K_ITEM])
    require(item["status"] == "RULE_REGISTERED_VALUES_PENDING_EVIDENCE", "K item status differs")
    item.update(status="FROZEN", value=record["values"], frozen_by=record["user_delegation_verbatim"],
                evidence=evidence)
    match = re.search(rb'^    "' + K_ITEM.encode() + rb'": (\{.*?^    \})',
                      original, re.MULTILINE | re.DOTALL)
    require(match is not None and json.loads(match[1]) == parsed["unresolved"][K_ITEM],
            "K entry byte span differs")
    old_item = match[1]
    line_end = b"\r\n" if b"\r\n" in old_item else b"\n"
    status = b'"status": "RULE_REGISTERED_VALUES_PENDING_EVIDENCE"'
    require(old_item.count(status) == 1, "K status field byte span differs")
    additions = json.dumps({k: item[k] for k in ("value", "frozen_by", "evidence")},
                           indent=2, ensure_ascii=False).splitlines()[1:-1]
    replacement = (old_item[:-len(line_end + b"    }")].replace(status, b'"status": "FROZEN"')
                   + b"," + line_end + line_end.join(("    " + line).encode() for line in additions)
                   + line_end + b"    }")
    prefix, suffix = original[:match.start(1)], original[match.end(1):]
    proposed = prefix + replacement + suffix
    parsed["unresolved"][K_ITEM] = item
    require(json.loads(proposed) == parsed, "proposed JSON differs outside the intended update")
    patch = "".join(difflib.unified_diff(original.decode().splitlines(keepends=True),
                                        proposed.decode().splitlines(keepends=True),
                                        fromfile="config/preregistration.json",
                                        tofile="PREREGISTRATION_K_FREEZE_PROPOSED_V1.json"))
    candidate = write(out, "PREREGISTRATION_K_FREEZE_PROPOSED_V1.json", proposed)
    write(out, "PREREGISTRATION_K_ITEM_PROPOSED_V1.json", canonical(item))
    write(out, "PREREGISTRATION_K_FREEZE_V1.diff", patch.encode())
    write(out, "PREREGISTRATION_BYTE_CHECK_V1.json", canonical({
        "status": "PROPOSED_USER_APPROVAL_REQUIRED", "current_sha256": OLD_SHA,
        "candidate": candidate, "entry_path": "unresolved." + K_ITEM,
        "original_entry_span": [match.start(1), match.end(1)],
        "proposed_entry_span": [len(prefix), len(prefix) + len(replacement)],
        "common_prefix_sha256": sha(prefix), "common_suffix_sha256": sha(suffix),
        "common_prefix_bytes": len(prefix), "common_suffix_bytes": len(suffix),
    }))
    return candidate, {
        "status": "PENDING_PREREGISTRATION_APPROVAL",
        "actual_K_frozen": True,
        "freeze_record_sha256": record_pin["sha256"],
        "selection_receipt_sha256": record["source_report"]["completion"]["completion_sha256"],
        "user_decision_record_sha256": decision_pin["sha256"],
    }


def role_manifests(out, role):
    revision, count, expected = LEDGERS[role]
    ledger_path = BATCH / f"SCALEOUT_BATCHES_20261031/ledgers/{role}/ledger_revision_{revision:06d}.json"
    ledger_pin = pin(ledger_path, expected)
    ledger = json.loads(ledger_path.read_bytes())
    entries = ledger["entries"]
    names = [row["parent_log"] for row in entries]
    require((ledger["contract_id"], ledger["role"], ledger["revision"], len(entries)) ==
            (CONTRACT, role, revision, count) and names == sorted(set(names)), "ledger scope differs")
    controls = {k: ledger[k + "_sha256"] for k in ("freeze", "parents")}
    production = {name: pin(TOOLS / name)["sha256"] for name in CODE_FILES}
    rows = {kind: [] for kind in KINDS}
    sources, roots = [], set()
    provenance = None
    totals = {kind: 0 for kind in KINDS}
    for entry in entries:
        parent = entry["parent_log"]
        require(re.fullmatch(r"[0-9.]+_veh-[0-9]+", parent) is not None and
                entry["state"] == "ENGINEERING_ACCEPTED" and entry["active_attempt"] is None,
                "parent is not terminally accepted: " + parent)
        term = entry["attempt_history"][-1]["terminal_record"]
        path = Path(term["path"])
        require(term["kind"] == "parent_receipt" and path.resolve().is_relative_to(BATCH),
                "terminal receipt path differs")
        receipt, _ = load_receipt(path, term["sha256"])
        require((receipt["contract_id"], receipt["role"], receipt["parent_log"]) ==
                (CONTRACT, role, parent), "receipt identity differs")
        control = receipt["control_sha256"]
        controls.setdefault("contract", control["contract"])
        if provenance is None:
            provenance = receipt["provenance"]
        require(all(control.get(k) == v for k, v in controls.items()) and
                receipt["provenance"] == provenance and receipt["code_sha256"] == production,
                "receipt controls/code/provenance differ")
        root = PurePosixPath(receipt["role_output_dir"])
        require(root.is_relative_to("/mnt/disk1/thsxw/skillformer_obs_boundary_v1") and
                ".." not in root.parts and root.name == role, "receipt role directory differs")
        roots.add(str(root))
        artifacts = {item["path"]: item for item in receipt["numeric_artifacts"]}
        exclusion = receipt["exclusions"]
        require(exclusion["path"] == str(root / "exclusions" / (parent + ".json")) and
                valid_sha(exclusion["sha256"]), "exclusion metadata differs")
        records = receipt["records"]
        require(type(records) is int and records > 0 and
                set(receipt["manifests"]) == set(KINDS), "receipt record count or manifest kinds differ")
        local_rows = {}
        for kind, names_for_kind in KINDS.items():
            files = {}
            source_pin = receipt["manifests"][kind]
            require(source_pin["path"] == str(root / (kind + "_manifest.json")) and
                    valid_sha(source_pin["sha256"]), "per-parent manifest metadata differs")
            for name in sorted(names_for_kind):
                artifact = artifacts.pop(str(root / kind / parent / (name + ".npy")))
                value = artifact["content_sha256_from_manifest"]
                size = artifact["size_bytes"]
                require(valid_sha(value) and type(size) is int and size > 0, "array pin metadata differs")
                files[name] = value
                totals[kind] += size
            row = {"parent_log": parent, "records": records, "files": files}
            if kind == "inputs":
                row["exclusions_sha256"] = exclusion["sha256"]
            rows[kind].append(row)
            local_rows[kind] = row
        require(not artifacts and len(receipt["numeric_artifacts"]) == sum(map(len, KINDS.values())),
                "unexpected or duplicate array metadata")
        common = dict(provenance, freeze_sha256=controls["freeze"], code_sha256=production,
                      future_validity=FUTURE_VALIDITY[role])
        for kind, row in local_rows.items():
            source_bytes = manifest_bytes(kind, role, dict(common, control_sha256=control), [row])
            require(sha(source_bytes) == receipt["manifests"][kind]["sha256"],
                    "reconstructed parent manifest SHA differs: " + parent + "/" + kind)
        sources.append({"parent_log": parent, "records": records,
                        "receipt": pin(path, term["sha256"]), "source_manifests": receipt["manifests"]})

    manifests = {}
    for kind in KINDS:
        raw = manifest_bytes(kind, role, dict(common, control_sha256=controls), rows[kind])
        read_manifest(raw, kind, role, controls, names, production)
        manifests[kind] = write(out, f"ROLE_MANIFESTS_DRAFT_V1/{role}/{kind}_manifest.json", raw)
    return {"ledger": ledger_pin, "parents": count, "records": sum(x["records"] for x in sources),
            "source_role_directory_count": len(roots), "array_bytes_from_receipts": totals,
            "role_control_sha256": controls, "R03_code_sha256": production,
            "manifests": manifests, "sources": sources}


def drafts(out, proposed, freeze, roles, source_index):
    code = {name: pin(TOOLS / name) for name in sorted(set(REVIEWED) | set(CODE_FILES))}
    require(all(code[name]["sha256"] == value for name, value in REVIEWED.items()),
            "reviewed A4 module bytes differ")
    model_paths = {
        "utils": HANDOFF / "audit/source-text/current-wayformer-utils.py",
        "fourier": HANDOFF / "audit/source-text/batch1_approved_source/Wayformer/fourier_embedding.py",
        "state": HANDOFF / "audit/source-text/batch1_approved_source/Wayformer/state_attention_encoder.py",
        "codec": RUN / "history_audit/run02/scan/exports/train_VAE.py",
    }
    model = {name: pin(path) for name, path in model_paths.items()}
    reviewed_entry = pin(ENTRY / "a4_remote_stage_v2.py")
    idle_probe = pin(ENTRY / "a4_gpu_idle_probe_v1.py")
    role_control_paths = {
        "freeze": RUN / "roles/ROLE_FREEZE_RECORD_RUN03_20261028_224554.json",
        "parents": RUN / "roles/role_allocation_run03/parents.csv",
        "contract": HANDOFF / "idea-stage/docs/research_contract.md",
    }
    role_pins = {k: pin(p, roles["D0"]["role_control_sha256"][k])
                 for k, p in role_control_paths.items()}
    decision_pin = pin(REUSE / "CODEC1_A4_REUSE_DECISION_V1.md",
                       "b7915ce244a7872754465c768404baee73cf8f22eefe0cbbf1fce7bf6249f546")
    review_pin = pin(REUSE / "FRESH_CODEX_REVIEW_RESPONSE_V1.md",
                     "221ca80626f25d952ab504c19c5c4298a68ff628ede4981a9e4eb04ca1e3e6b0")
    registration = pin(REUSE / "REGISTRATION_RECORD_V1.json")
    old_assets = pin(RUN / "history_audit/run01/asset_provenance.json")
    denylist = json.loads((HANDOFF.parent / old_assets["path"]).read_bytes())["assets"]
    require(denylist and all(valid_sha(row["sha256"]) for row in denylist),
            "historical asset denylist differs")
    evidence = {"entry": reviewed_entry, "gpu_probe": idle_probe, "modules": code,
                "model_sources": model, "role_controls": role_pins, "reuse_decision": decision_pin,
                "old_assets_denylist": old_assets,
                "reuse_review": review_pin, "reuse_registration": registration,
                "reuse_checklist": pin(REUSE / "A4_CODEC1_REUSE_FIVE_CONDITION_CHECKLIST_V1.md",
                                       "2926def6e8ea62dff7e2f0a68148e78d086968f9e8abe9f7877fb44982d764b3"),
                "A4_v2_review": pin(BATCH / "POST_20261104_CLAUDE_API_B_REVIEWS_V1/CALL09_A4/REVIEW_RESPONSE.md")}
    write(out, "A4_CODEC1_SOURCE_PINS_V1.json", canonical(evidence))

    data_scope = {"roles": ["D0", "V0"], "forbidden_roles": ["A", "B"], "future_or_B_access": False}
    artifacts = {}
    for role, data in roles.items():
        artifacts[role] = {}
        for kind, meta in data["manifests"].items():
            data_scope[f"{role}_{kind}_manifest_sha256"] = meta["sha256"]
            artifacts[role][kind] = {"path": None, "sha256": meta["sha256"],
                                     "parent_logs": [r["parent_log"] for r in data["sources"]]}
    limits = {"seconds": None, "output_bytes": None}
    codec = {"kind": "codec-1", "seed": 1, "epochs": 400}
    stages = [{"stage": "codec-1", "training": codec, "limits": limits,
               "approval_state": "NOT_APPROVED", "retry": False}]
    for stage, head in (("raw", "raw_waypoint"), ("output_only", "output_only_frozen_D")):
        stages.append({"stage": stage, "training": {"kind": "s6", "q": "full", "head": head,
                       "seed": 1001, "learning_rate": 0.0003, "codec_id": "codec-1",
                       "codec_reference_sha256": None, "updates": None},
                       "limits": limits, "approval_state": "NOT_APPROVED", "retry": False})
    plan = {"schema": PLAN_SCHEMA, "contract_id": CONTRACT, "status": "DRAFT",
            "authorization_boundary": {"authorization_key": "calibration_pilot",
                                       "purpose": "A4_calibration_only", "not_confirmatory": True,
                                       "engineering_mode": False, "server_actions_require_separate_approval": True,
                                       "formal_training_unlock_supplied": False},
            "data_scope": data_scope, "k_freeze": freeze, "stages": stages,
            "u_rule": {"updates_are_provisional": True, "updates": None, "validation_intervals": 20,
                       "identical_updates_for_raw_and_output_only": True,
                       "selection_rule": U_SELECTION_RULE, "stage2_budget_cap_required": True,
                       "automatic_U_freeze": False},
            "execution": {"max_parallel_runs": 1, "queue_authorized": False,
                          "automatic_retry": False, "code_review_required": True,
                          "cross_model_review_required": True, "gpu_idle_requires_no_other_compute_process": True,
                          "gpu_memory_used_below_mib": 1024, "per_task_time_limit_required": True,
                          "per_task_user_approval_required": True, "total_gpu_hours_cap": None,
                          "report_full_grid_days_after_pilot": True,
                          "user_confirmation_before_full_grid": True}}
    plan_pin = write(out, "A4_CODEC1_PLAN_V2_DRAFT.json", canonical(plan))
    request = {"status": "DRAFT", "contract_id": CONTRACT, "allocation_id": "run03",
               "attempt_id": None, "output_dir": None, "calibration_stage": "codec-1", "not_confirmatory": True,
               "training": dict(codec, device=None, resume=False, shared_resource_timing=True),
               "code_sha256": {k: code[k]["sha256"] for k in CODE_FILES},
               "training_code_sha256": {k: code[k]["sha256"] for k in TRAINING_FILES},
               "calibration_code_sha256": {"formal_calibration_run_v3.py": REVIEWED["formal_calibration_run_v3.py"]},
               "model_sources": {k: {"path": None, "sha256": v["sha256"]} for k, v in model.items()},
               "limits": limits, "data_artifacts": artifacts}
    request_pin = write(out, "A4_CODEC1_REQUEST_CONTROL_V2_DRAFT.json", canonical(request))
    checks = [
        ("STATIC_CHECKED_RUN_PENDING", ["A4_CODEC1_SOURCE_PINS_V1.json", "A4_CODEC1_EXECUTION_REQUEST_V2_DRAFT.md"]),
        ("DRAFT_MANIFESTS_VALIDATED_DEPLOYMENT_PENDING", [source_index["path"], "A4_CODEC1_SOURCE_PINS_V1.json"]),
        ("PENDING_AFTER_RUN", ["A4_CODEC1_EXECUTION_REQUEST_V2_DRAFT.md#完成后验收"]),
        ("CALIBRATION_ONLY_IN_DRAFT", [plan_pin["path"]]),
        ("REGISTERED_BEFORE_LAUNCH_TIME_PENDING", [decision_pin["path"], review_pin["path"], registration["path"],
                                                   "aris-handoff/refine-logs/EXPERIMENT_TRACKER.md",
                                                   "aris-handoff/AMENDMENT_REQUEST.md"]),
    ]
    spec = {"schema": "skillformer_a4_remote_action_v1", "status": "DRAFT", "stage": "codec-1",
            "not_confirmatory": True, "module_root": None,
            "module_sha256": {name: value["sha256"] for name, value in code.items()},
            "plan": {"path": None, "sha256": plan_pin["sha256"]},
            "controls": {**{k: {"path": None, "sha256": p["sha256"]} for k, p in role_pins.items()},
                         "policy": {"path": None, "sha256": None},
                         "preregistration": {"path": None, "sha256": proposed["sha256"]},
                         "old_assets": {"path": None, "sha256": old_assets["sha256"]},
                         "request": {"path": None, "sha256": request_pin["sha256"]}},
            "output_dir": None, "per_task_user_execution_authorized": False,
            "paired_provisional_updates": None, "stage2_update_budget_cap": None,
            "codec_completion": {"path": None, "sha256": None},
            "reuse_conditions": [{"condition": i, "status": status, "evidence_locations": locations}
                                 for i, (status, locations) in enumerate(checks, 1)]}
    write(out, "A4_CODEC1_SPEC_V2_DRAFT.json", canonical(spec))
    write(out, "A4_GPU_IDLE_PROBE_APPROVAL_V1_DRAFT.json", canonical({
        "status": "DRAFT", "gpu_status_read_authorized": False, "training_authorized": False,
        "user_approval_verbatim": None, "expires_at": None,
        "probe": idle_probe, "expected_gpu_count": 1, "memory_used_mib_strictly_below": 1024,
        "expected_compute_process_count": 0, "retry": False,
    }))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path, help="new local directory")
    out = parser.parse_args().output.resolve()
    require(out.is_relative_to(HERE) and not out.exists(), "output must be a new readiness subdirectory")
    out.mkdir()
    proposed, freeze = propose_prereg(out)
    roles = {role: role_manifests(out, role) for role in LEDGERS}
    require(roles["D0"]["role_control_sha256"] == roles["V0"]["role_control_sha256"],
            "role controls differ between D0/V0")
    index = write(out, "D0_V0_MANIFEST_SOURCE_PINS_V1.json", canonical({
        "status": "DRAFT_METADATA_ONLY_NOT_DEPLOYED", "roles": roles}))
    drafts(out, proposed, freeze, roles, index)
    print(json.dumps({"status": "DRAFT", "source_index": index,
                      "roles": {k: {f: v[f] for f in ("parents", "records", "manifests",
                                                      "array_bytes_from_receipts", "source_role_directory_count")}
                                for k, v in roles.items()}}, sort_keys=True))


if __name__ == "__main__":
    main()
