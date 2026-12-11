"""Prepare the local codec-1 package from the four accepted role manifests."""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BATCH = HERE.parent
GAPS = BATCH / "POST_20261106_A4_GAPS_V1"
PARAMETERS = BATCH / "POST_20261106_A4_PARAM_DECISION_V1"
sys.path.insert(0, str(GAPS))
import a4_action_common_v2 as c
from a4_action_wire_v2 import canonical, new_file, require
from prepare_a4_aggregate_v1 import approval_template
from formal_a4_calibration_plan_gate_v2 import DESIGN_STATUS, validate_plan
from formal_data_store_v5 import read_manifest

POLICY_SHA = "a3108694638766e9ff4e355e664186ca05280978dec95a6908fd609fc6648e66"
PREREG_SHA = "d9d617a75a55c6161451d46f799bd632b14bcb7080d90b3b821051d6fff99809"
DISPATCH_SHA = "6ab8afc1a03964a1a38e4cdbcff2dd3709d26579b0d7295495f6131bfcef58a7"
MANIFESTS = {
    "D0": {"inputs": "0dfa31cadba859aaa985ae2fc08e3a0264e06caac98553088f517d6b5a9ee75c",
           "targets": "7599810f13748947e52d16a31812dda979e7ae1ef3ec1a0086f2a92c32e4292d"},
    "V0": {"inputs": "611ac7f0aa27deb4dca1257fc5a7b09392f75d7baef6b1894601f4fac4d71fdd",
           "targets": "c2ffb3d8d2a5a2961eba3e7ee57cffbd82cc455769252b4fd0dc5ff432dc7439"},
}
COVERAGE = {"D0": (174, 60830), "V0": (133, 78437)}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def pin(path, expected=None):
    result = sha(path.read_bytes())
    require(expected is None or result == expected, "SHA differs: " + path.name)
    return {"path": str(path), "sha256": result}


def save(out, name, value):
    path = out / name
    new_file(path, canonical(value))
    return pin(path)


def load(pin_value):
    return json.loads(c.read_pin(pin_value))


def check_roles(policy, request):
    stores = {}
    for role, hashes in MANIFESTS.items():
        entry = "a4_roles_" + role.lower() + "_20261106_v1"
        row = policy[entry]
        root = c.WORK + "/" + entry + "/" + role
        require(row["status"] == "PASS" and row["execution_forbidden"] is True
                and row["completed_action"] == "aggregate" and row["attempts_started"] == 1
                and row["role_store"] == {"root": root, "manifests": hashes}, "accepted role store differs")
        record = GAPS / "A4_ACTIONS" / entry / "ATTEMPT1"
        summary_pin = pin(record / "SUMMARY.json", row["result_summary_sha256"])
        require(load(summary_pin)["status"] == "PASS", "role summary differs")
        returned = record / "RETURNED"
        summary = json.loads((returned / "summary.json").read_bytes())
        require(summary["role"] == role and (summary["parents"], summary["records"]) == COVERAGE[role],
                "role count differs")
        paths = {}
        for kind, expected in hashes.items():
            filename = kind + "_manifest.json"
            meta = pin(returned / filename, expected)
            art = request["data_artifacts"][role][kind]
            require(art["path"] == root + "/" + filename, "remote role manifest path differs")
            manifest = read_manifest(c.read_pin(meta), kind, role, summary["input_sha256"],
                                     art["parent_logs"], request["code_sha256"])
            require((len(manifest["parents"]), manifest["record_count"]) == COVERAGE[role]
                    and summary[kind + "_manifest_sha256"] == expected, "manifest scope differs")
            art["sha256"] = expected
            paths[kind] = meta
        stores[role] = {"entry": entry, "root": root, "manifests": hashes,
                        "local_manifest_pins": paths, "runner_summary": summary_pin,
                        "parents": COVERAGE[role][0], "records": COVERAGE[role][1]}
    return stores


def main():
    pin(HERE / "CODEX_DISPATCH_A4_CODEC1_LAUNCH_PREP_V1.md", DISPATCH_SHA)
    policy = load(pin(c.LIVE_POLICY, POLICY_SHA))
    prereg = pin(c.LIVE_POLICY.parent / "preregistration.json", PREREG_SHA)
    old = PARAMETERS / "PARAM_BOUND_DRAFTS_V2"
    m = load(pin(PARAMETERS / "MANIFEST_A4_PARAMETER_DECISION_V2.json",
                 "398f93e26a67eb01547cb0f914c6ca31361361b14a61c3026f55c3cd3fe8949d"))

    def prior(name):
        path = old / name
        return load(pin(path, m["files"][path.relative_to(PARAMETERS).as_posix()]["sha256"]))

    phase = prior("G1_CODEC1_PHASE_PLAN_V2_DRAFT.json")
    request = prior("CODEC1_TRAINING_REQUEST_V2_DRAFT.json")
    spec = prior("CODEC1_SPEC_V2_DRAFT.json")
    upload = prior("G3_CODEC1_UPLOAD_PLAN_V2_DRAFT.json")
    task = prior("G3_CODEC1_TASK_PLAN_V2_DRAFT.json")
    require(all(plan["entry"] not in policy for plan in (upload, task)), "launch entry already exists")
    require(phase["preregistration_sha256"] == request["preregistration_sha256"] == PREREG_SHA
            and phase["u_rule"]["updates"] == spec["paired_provisional_updates"] == spec["stage2_update_budget_cap"] == 19200
            and phase["stages"][0]["limits"] == request["limits"] == {"seconds": 28800, "output_bytes": 16777216}
            and task["limits"] == {"action_seconds": 28800, "gate_overhead_seconds": 60,
                                   "output_bytes": 16777216, "return_bytes": 25165824}, "approved parameters differ")
    require(spec["per_task_user_execution_authorized"] is False and spec["controls"]["policy"]["sha256"] is None,
            "task was unexpectedly authorized")
    require(upload["chain_sha256"] == task["chain_sha256"] == c.chain_pins(), "chain differs")
    stores = check_roles(policy, request)
    for role, hashes in MANIFESTS.items():
        for kind, expected in hashes.items():
            phase["data_scope"][f"{role}_{kind}_manifest_sha256"] = expected
        store = stores[role]
        task["payload"]["role_stores"][role] = {key: store[key] for key in ("entry", "root", "manifests")}
    phase["status"] = DESIGN_STATUS
    validate_plan(phase)
    request["attempt_id"] = task["entry"] + "_attempt1"
    request["status"] = DESIGN_STATUS

    out = HERE / "LAUNCH_BOUND_V1"
    out.mkdir()
    evidence = save(out, "CODEC1_REUSE_CONDITION2_PINS_V1.json",
                    {"status": "STARTUP_INPUTS_AND_CODE_PINNED_FORMAL_BINDING_PENDING",
                     "role_stores": stores, "preregistration": prereg,
                     "training_code_sha256": request["training_code_sha256"],
                     "extraction_code_sha256": request["code_sha256"],
                     "calibration_code_sha256": request["calibration_code_sha256"],
                     "model_sources": request["model_sources"]})
    phase_pin = save(out, "G1_CODEC1_PHASE_PLAN_V2_BOUND_V1.json", phase)
    request["a4_plan_sha256"] = phase_pin["sha256"]
    req = save(out, "CODEC1_TRAINING_REQUEST_V2_BOUND_V1.json", request)
    spec["plan"]["sha256"] = phase_pin["sha256"]
    spec["controls"]["request"]["sha256"] = req["sha256"]
    spec["reuse_conditions"][1].update(status="FINAL_ROLE_MANIFESTS_AND_CODE_PINNED_FORMAL_BINDING_PENDING",
                                       evidence_locations=[evidence["path"]], evidence_sha256=evidence["sha256"])
    spec["reuse_conditions"][3]["evidence_locations"] = [phase_pin["path"]]
    spec_pin = save(out, "CODEC1_SPEC_V2_BOUND_DRAFT_V1.json", spec)
    files = upload["payload"]["files"]
    files.update({"phase_plan.json": phase_pin, "training_request.json": req, "preregistration.json": prereg})
    c.bundle(files)
    task["payload"]["bundle"]["files"] = files
    task["payload"]["files"]["task_spec.json"] = spec_pin
    save(out, "G3_CODEC1_UPLOAD_PLAN_V2_BOUND_DRAFT_V1.json", upload)
    save(out, "G3_CODEC1_TASK_PLAN_V2_BOUND_DRAFT_V1.json", task)
    save(out, "CODEC1_UPLOAD_APPROVAL_TEMPLATE_V1.json", approval_template(upload))
    save(out, "CODEC1_TASK_APPROVAL_TEMPLATE_V1.json", approval_template(task))
    print(json.dumps({"status": "LOCAL_DRAFTS", "file_count": len(list(out.iterdir())),
                      "upload_files": len(files), "role_counts": COVERAGE}, sort_keys=True))


if __name__ == "__main__":
    main()
