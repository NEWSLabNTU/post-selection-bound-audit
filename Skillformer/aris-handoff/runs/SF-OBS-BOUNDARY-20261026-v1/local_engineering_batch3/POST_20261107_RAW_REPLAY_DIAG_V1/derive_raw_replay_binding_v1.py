"""Bind draft controls to an authenticated upload receipt without opening gates."""
import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v13 as c
import a4_action_runner_v13 as runner
from prepare_raw_replay_drafts_v2 import make_readback, save


def changes(before, after, path=""):
    if isinstance(before, dict) and isinstance(after, dict):
        result = []
        for key in sorted(set(before) | set(after)):
            result.extend(changes(before.get(key), after.get(key), path + "." + key if path else key))
        return result
    if before == after:
        return []
    return [{"field": path, "before": before, "after": after}]


def classify(name, rows):
    permitted = {
        "request": {"diag_replay.snapshot.sha256": "a_snapshot",
                    "diag_replay.snapshot_upload": "a_snapshot_receipt"},
        "policy": {"calibration_pilot.request_sha256": "d_derived_pin"},
        "spec": {"controls.request.sha256": "d_derived_pin", "controls.policy.sha256": "d_derived_pin"},
        "launch": {"payload.files.training_request.json.path": "d_derived_path",
                   "payload.files.training_request.json.sha256": "d_derived_pin",
                   "payload.files.task_policy.json.path": "d_derived_path",
                   "payload.files.task_policy.json.sha256": "d_derived_pin",
                   "payload.files.task_spec.json.path": "d_derived_path",
                   "payload.files.task_spec.json.sha256": "d_derived_pin"},
        "readback": {"payload.target_plan.path": "d_derived_path", "payload.target_plan.sha256": "d_derived_pin",
                     "payload.target_plan_sha256": "d_derived_pin"},
    }
    result = []
    for row in rows:
        category = permitted[name].get(row["field"])
        c.require(category is not None, "unclassified binding change: " + name + "." + row["field"])
        if row["field"] == "diag_replay.snapshot_upload":
            c.require(row["before"] is None, "snapshot receipt was already bound")
            # Expand the newly populated source object to individual leaves.
            for item in changes({}, row["after"], row["field"]):
                if isinstance(item["after"], dict):
                    for leaf in changes({}, item["after"], item["field"]):
                        result.append(dict(leaf, category=category))
                else:
                    result.append(dict(item, category=category))
        else:
            result.append(dict(row, category=category))
    return result


def derive(policy, upload_pin, receipt_pin, draft_pin, out):
    upload = c.load_plan(upload_pin)
    raw = c.read_pin(receipt_pin, upload["limits"]["return_bytes"])
    _, outcome, _, _ = runner.validate(raw, upload, upload_pin["sha256"], upload, None, 0)
    prior = policy.get(upload["entry"], {})
    c.require(prior.get("status") == "PASS" and prior.get("completed_action") == "upload"
              and prior.get("plan") == upload_pin and prior.get("snapshot_source") == outcome["snapshot_source"]
              and prior.get("file_sha256") == outcome["file_sha256"], "upload is not an authenticated recorded PASS")
    draft = c.json_pin(draft_pin)
    c.validate_plan(draft, ready=False)
    c.require(draft["payload"]["bundle"]["entry"] == upload["entry"]
              and draft["payload"]["bundle"]["files"] == upload["payload"]["files"], "draft bundle differs")
    before = {}
    before["launch"] = copy.deepcopy(draft)
    for name, filename in (("request", "training_request.json"), ("policy", "task_policy.json"), ("spec", "task_spec.json")):
        before[name] = c.json_pin(draft["payload"]["files"][filename])
    before["readback"] = make_readback(draft_pin, draft, "DRAFT")
    after = copy.deepcopy(before)
    request = after["request"]
    c.require(request["diag_replay"]["snapshot"]["sha256"] is None
              and request["diag_replay"]["snapshot_upload"] is None, "draft is already snapshot-bound")
    request["diag_replay"]["snapshot"]["sha256"] = outcome["snapshot_source"]["evidence"]["sha256"]
    request["diag_replay"]["snapshot_upload"] = outcome["snapshot_source"]
    out.mkdir()
    req = save(out / "TRAINING_REQUEST_BOUND_DRAFT_V2.json", request)
    after["policy"]["calibration_pilot"]["request_sha256"] = req["sha256"]
    projection = save(out / "TASK_POLICY_BOUND_DRAFT_V2.json", after["policy"])
    after["spec"]["controls"]["request"]["sha256"] = req["sha256"]
    after["spec"]["controls"]["policy"]["sha256"] = projection["sha256"]
    spec = save(out / "TASK_SPEC_BOUND_DRAFT_V2.json", after["spec"])
    after["launch"]["payload"]["files"] = {"training_request.json": req, "task_policy.json": projection,
                                         "task_spec.json": spec}
    launch = save(out / "REPLAY_LAUNCH_BOUND_DRAFT_V2.json", after["launch"])
    after["readback"] = make_readback(launch, after["launch"], "DRAFT")
    readback = save(out / "REPLAY_READBACK_BOUND_DRAFT_V2.json", after["readback"])
    rows = {name: classify(name, changes(before[name], after[name])) for name in before}
    c.validate_plan(after["launch"], ready=False)
    c.validate_plan(after["readback"], ready=False)
    proof = save(out / "BINDING_DERIVATION_V1.json",
                 {"status": "BOUND_DRAFT_ONLY", "source_upload": upload_pin, "source_receipt": receipt_pin,
                  "source_draft": draft_pin, "snapshot_source": outcome["snapshot_source"], "changes": rows,
                  "launch": launch, "readback": readback})
    return launch, readback, proof


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    for key in ("policy", "upload-plan", "upload-sha256", "receipt", "receipt-sha256",
                "draft", "draft-sha256", "out"):
        parser.add_argument("--" + key, required=True)
    args = parser.parse_args()
    policy = c.read_policy(Path(args.policy))[0]
    result = derive(policy, {"path": args.upload_plan, "sha256": args.upload_sha256},
                    {"path": args.receipt, "sha256": args.receipt_sha256},
                    {"path": args.draft, "sha256": args.draft_sha256}, Path(args.out))
    print(json.dumps(result))
