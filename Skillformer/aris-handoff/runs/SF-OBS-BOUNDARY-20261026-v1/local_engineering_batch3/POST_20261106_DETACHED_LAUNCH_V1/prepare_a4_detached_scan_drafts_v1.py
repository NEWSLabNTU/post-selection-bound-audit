"""Rebind inactive detached drafts to the revised process scan and proof chain."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v10 as c
from prepare_a4_detached_r1_drafts_v1 import BUNDLE_ENTRY, DIAG_ENTRY, save

R1 = HERE / "R1_DRAFTS_V1"
DRAFTS = HERE / "SCAN_DRAFTS_V1"
LEGACY_ENTRY = "a4_raw_legacy_readback_20261106_v2"
ORIGINAL = {
    "LEGACY_READBACK_PLAN_DRAFT_V1.json": "6ed49e5ea9cf29e8d3349ecc91b99bb61e1aef074b08cc52ce2a704c8c403fd1",
    "DIAGNOSTIC_RAW_LAUNCH_PLAN_DRAFT_V1.json": "364b5af2152367d2efc3f7c3d4caf794ac1c0d97f7f5a964029d21df4bf9b410",
    "DIAGNOSTIC_BUNDLE_UPLOAD_PLAN_DRAFT_V1.json": "7945d1405c5be49f4761f663dffe05300fca172af8a53309358c491adc895720",
    "DIAGNOSTIC_BUNDLE_PREREQUISITE_V1.json": "ffc8350ae305d1d38dc3889854f3e74fdc5df71548406541ba0b9ff33103b41f",
}


def render(root, policy):
    legacy, launch, upload, prerequisite = (
        c.json_pin({"path": str(R1 / name), "sha256": sha}) for name, sha in ORIGINAL.items())
    c.require(all(plan["status"] == "DRAFT" for plan in (legacy, launch, upload)), "source is not a draft")
    c.require(all(entry not in policy for entry in (LEGACY_ENTRY, DIAG_ENTRY, BUNDLE_ENTRY)),
              "new draft entry already exists in real policy")
    c.require(policy["a4_raw_legacy_readback_20261106_v1"]["readback_result"]["outcome"] == "UNRESOLVED",
              "first readback has a different result")
    legacy.update(entry=LEGACY_ENTRY, chain_sha256=c.chain_pins())
    legacy["payload"]["proc_scope"] = c.PROC_SCOPE
    c.validate_plan(legacy, ready=False)
    c.readback_target(policy, legacy)
    c.require(launch["payload"]["bundle"] == prerequisite["bundle"]
              and upload["payload"]["files"] == prerequisite["bundle"]["files"],
              "original upload, launch and prerequisite differ")
    files = upload["payload"]["files"]
    for stem in ("a4_detached_process", "a4_detached_supervisor"):
        del files[stem + "_v1.py"]
        name = stem + "_v2.py"
        path = HERE / name
        files[name] = {"path": str(path), "sha256": c.sha(path)}
    c.require(len(files) == 38, "diagnostic static bundle size differs")
    upload["chain_sha256"] = c.chain_pins()
    c.validate_plan(upload, ready=False)
    launch["chain_sha256"] = c.chain_pins()
    launch["payload"]["bundle"]["files"] = files
    prerequisite["bundle"]["files"] = files
    prerequisite["required_policy_result"]["file_sha256"] = c.file_shas(files)
    root.mkdir()
    names = ("LEGACY_READBACK_PLAN_DRAFT_V2.json", "DIAGNOSTIC_RAW_LAUNCH_PLAN_DRAFT_V2.json",
             "DIAGNOSTIC_BUNDLE_UPLOAD_PLAN_DRAFT_V2.json", "DIAGNOSTIC_BUNDLE_PREREQUISITE_V2.json")
    return {name: save(root / name, value) for name, value in zip(names, (legacy, launch, upload, prerequisite))}


if __name__ == "__main__":
    print(json.dumps(render(DRAFTS, c.read_policy(c.LIVE_POLICY)[0]), indent=2))
