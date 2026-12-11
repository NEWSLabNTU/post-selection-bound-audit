"""Bindings V3 for the two delegated actions (upload, raw launch), for executor v4 after binding review 3.

Upload: the V1 final plan bytes, unchanged (it has no expiry). Raw launch: rebuilt from the reviewed DRAFT in
DEPLOY_DRAFTS_V5 exactly as in V1/V2, except the projected calibration authorization expires_at, which moves to
AUTH_EXPIRES_SERVER (a start window that ends before the clock record does). Request documents and the fixed approval texts are rewritten: the R1 sentence is no longer
pre-written but composed by execute_delegated_action_v4 from the action's own probe record. Writes a field diff
against the drafts, V1 and V2. Nothing here opens a gate or connects to the server.
"""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v20 as c  # noqa: E402
from a4_action_wire_v3 import canonical, digest, new_file, require  # noqa: E402
from stabilization_artifacts_v5 import storage_scope  # noqa: E402

OUT = HERE / "BINDINGS_V3"
V2 = HERE / "BINDINGS_V2"
V1 = HERE / "TONIGHT_BINDINGS_V1"
READY = "READY_FOR_SEPARATE_USER_APPROVAL"
AUTH_EXPIRES_SERVER = "2026-11-08T17:00:00+00:00"  # with 36,575 s: start by ~06:50Z server; clock valid to 07:29Z
DELEGATION = ("接下来就交给你来推进了，VPN已连接，你自己推进吧，不需要我批准。有需要决定的地方你帮我决定和批准。"
              "明早起床我在看，你先推进 / 另外，你需要复审的话直接调用API就行，无需我批准")
TODAY = ("进行第三次复审，通过后再执行。不过送审之前请你自己先检查一遍，避免重复修补 / "
         "继续修补，然后送审。请你修补的时候务必细致负责，尽量一次过")
STANDING_R1 = "我可以保证我们这边在训练的时候另一主线不会有任何动作，所以我们共卡可以尽可能的占用多一些资源"
R1_TEMPLATE = ("R1 probe {label}: read-only ps -u thsxw and nvidia-smi, finished {finished}, stdout SHA-256 {stdout}; "
               "the executor's same-account/GPU check passed and Claude's recorded inspection (SHA-256 {inspection}) "
               "found no other-mainline GPU job, idle waiter, preflight or launch tool.")


def save(path, value):
    raw = value if isinstance(value, bytes) else canonical(value)
    new_file(path, raw)
    return {"path": str(path.resolve()), "sha256": digest(raw)}


def diff(before, after, prefix=""):
    rows = []
    if isinstance(before, dict) and isinstance(after, dict):
        for key in sorted(before.keys() | after.keys()):
            rows += diff(before.get(key, "<absent>"), after.get(key, "<absent>"), prefix + "/" + key)
    elif before != after:
        rows.append({"pointer": prefix, "before": before, "after": after})
    return rows


def fixed_text(entry, plan_sha, output_bytes=None):
    text = ("User delegation verbatim (2026-11-08 ~02:15 local, Claude Code session): \"%s\". User instruction "
            "verbatim (2026-11-08 ~09:25 and ~10:00 local): \"%s\". Standing R1 guarantee verbatim (user, 2026-11-06): \"%s\". "
            "Under that delegation and after the API binding review of execute_delegated_action_v4.py and these "
            "bindings passed, Claude Opus 5.5 approves %s "
            "ATTEMPT1, one action under final plan SHA-256 %s, one SSH launch, no retry, no cleanup, no automatic "
            "reconnect, keeping read2-final-20261105-hold in effect." % (DELEGATION, TODAY, STANDING_R1, entry, plan_sha))
    if output_bytes is not None:
        text += " Scopes: %s. %s. %s." % (c.SIGNAL_SCOPE, c.UNKNOWN_SCOPE, storage_scope(output_bytes))
    return text


def main():
    manifest_path = (HERE / "DEPLOY_DRAFTS_V5/MANIFEST_V1.json").resolve()
    manifest = c.json_pin({"path": str(manifest_path), "sha256": c.sha(manifest_path)})
    drafts = {name: c.json_pin(pin) for name, pin in manifest["plans"].items()}
    OUT.mkdir()
    upload_raw = (V1 / "UPLOAD_FINAL_V1.json").read_bytes()
    upload = json.loads(upload_raw)
    require(upload == dict(drafts["upload"], status=READY), "upload must be the draft with status READY only")
    c.validate_plan(upload)
    upload_pin = save(OUT / "UPLOAD_FINAL.json", upload_raw)

    launch = copy.deepcopy(drafts["raw_launch"])
    launch["status"] = READY
    files = launch["payload"]["files"]
    spec, auth = (c.json_pin(files[name]) for name in ("task_spec.json", "task_policy.json"))
    old_controls = {"task_spec": copy.deepcopy(spec), "task_policy": copy.deepcopy(auth)}
    auth["calibration_pilot"].update(authorized=True, gpu_startup_queries_and_run_authorized=True,
                                     expires_at=AUTH_EXPIRES_SERVER)
    files["task_policy.json"] = save(OUT / "raw_task_policy.json", auth)
    spec.update(status=READY, per_task_user_execution_authorized=True)
    spec["controls"]["policy"]["sha256"] = files["task_policy.json"]["sha256"]
    files["task_spec.json"] = save(OUT / "raw_task_spec.json", spec)
    c.validate_plan(launch)
    launch_pin = save(OUT / "RAW_LAUNCH_FINAL.json", launch)
    require(files["training_request.json"] == drafts["raw_launch"]["payload"]["files"]["training_request.json"],
            "training request must be the reviewed draft bytes")
    v1_launch = json.loads((V1 / "RAW_LAUNCH_FINAL_V1.json").read_bytes())
    v1_auth = json.loads((V1 / "raw_task_policy.json").read_bytes())
    v1_spec = json.loads((V1 / "raw_task_spec.json").read_bytes())
    field_diff = {"upload_vs_draft": diff(drafts["upload"], upload),
                  "raw_launch_plan_vs_draft": diff(drafts["raw_launch"], launch),
                  "raw_task_policy_vs_draft": diff(old_controls["task_policy"], auth),
                  "raw_task_spec_vs_draft": diff(old_controls["task_spec"], spec),
                  "raw_launch_plan_vs_v1": diff(v1_launch, launch),
                  "raw_task_policy_vs_v1": diff(v1_auth, auth),
                  "raw_task_spec_vs_v1": diff(v1_spec, spec),
                  "raw_launch_plan_vs_v2": diff(json.loads((V2 / "RAW_LAUNCH_FINAL.json").read_bytes()), launch),
                  "raw_task_policy_vs_v2": diff(json.loads((V2 / "raw_task_policy.json").read_bytes()), auth),
                  "raw_task_spec_vs_v2": diff(json.loads((V2 / "raw_task_spec.json").read_bytes()), spec),
                  "drafts": manifest["plans"], "manifest": {"path": str(manifest_path), "sha256": c.sha(manifest_path)}}
    require([row["pointer"] for row in field_diff["raw_task_policy_vs_v1"]] == ["/calibration_pilot/expires_at"],
            "V3 policy may differ from V1 only in expires_at")
    require([row["pointer"] for row in field_diff["raw_task_policy_vs_v2"]] == ["/calibration_pilot/expires_at"],
            "V3 policy may differ from V2 only in expires_at")
    diff_pin = save(OUT / "FIELD_DIFF.json", field_diff)

    texts = {"upload": fixed_text(c.BUNDLE, upload_pin["sha256"]),
             "raw_launch": fixed_text(c.RAW_TASK, launch_pin["sha256"], launch["limits"]["output_bytes"]),
             "r1_template": R1_TEMPLATE}
    texts_pin = save(OUT / "APPROVAL_TEXTS.json", json.dumps(texts, ensure_ascii=False, indent=1).encode("utf-8"))
    common = ("- Contract `SF-OBS-BOUNDARY-20261026-v1`; preregistration `0fa06289…`; chain v20 (Codex fix4 PASS, "
              "`CODEX_FIX4_REVIEW_RESPONSE_V1.md` `aea6b00c…`).\n"
              "- Delegation record: `DELEGATED_DEPLOY_DECISIONS_20261108_V1.md`; executor "
              "`execute_delegated_action_v4.py`.\n"
              "- Field diff against the reviewed drafts, V1 and V2: `BINDINGS_V3/FIELD_DIFF.json` `%s`.\n"
              "- Approval text = the fixed text below, one space, then the R1 sentence filled from this action's own "
              "read-only probe record (template in `BINDINGS_V3/APPROVAL_TEXTS.json` `%s`):\n  `%s`\n"
              % (diff_pin["sha256"], texts_pin["sha256"], R1_TEMPLATE))
    upload_doc = ("# Upload request: `%s` ATTEMPT1\n\n%s- Final plan `BINDINGS_V3/UPLOAD_FINAL.json` `%s`: the V1 final "
                  "bytes (reviewed draft with status READY only). Uploads and verifies the %d pinned bundle files to "
                  "`%s`. No GPU, no training, about 2 minutes.\n\n## Fixed approval text (exact)\n\n%s\n"
                  % (c.BUNDLE, common, upload_pin["sha256"], len(upload["payload"]["files"]),
                     c.path_for(c.WORK, c.BUNDLE), texts["upload"]))
    launch_doc = ("# Raw launch request: `%s` ATTEMPT1\n\n%s- Final plan `BINDINGS_V3/RAW_LAUNCH_FINAL.json` `%s`: the "
                  "reviewed draft with status READY and the projected calibration authorization (authorized, GPU "
                  "startup queries, expires_at `%s` server time); the training request bytes are the reviewed "
                  "draft's. Detached raw_waypoint calibration run, H=19,200, seed 1001, lr 3e-4, q full, cuda:0 with "
                  "a 7,168 MiB cap on the lab-shared GPU (user's shared-GPU decision), stabilized trainer v5 under "
                  "preregistration `0fa06289…`. Requires the upload PASS.\n"
                  "- Server-only prefix storage up to 110,100,480 bytes under training/prefix.\n\n"
                  "## Fixed approval text (exact)\n\n%s\n"
                  % (c.RAW_TASK, common, launch_pin["sha256"], AUTH_EXPIRES_SERVER, texts["raw_launch"]))
    docs = {}
    for name, text in (("UPLOAD_REQUEST.md", upload_doc), ("RAW_LAUNCH_REQUEST.md", launch_doc)):
        docs[name] = save(OUT / name, text.encode("utf-8"))
    require(c.SIGNAL_SCOPE in texts["raw_launch"] and c.UNKNOWN_SCOPE in texts["raw_launch"]
            and storage_scope(launch["limits"]["output_bytes"]) in texts["raw_launch"], "launch scopes missing")
    print(json.dumps({"upload": upload_pin, "raw_launch": launch_pin, "field_diff": diff_pin, "texts": texts_pin,
                      "docs": docs, "auth_expires_server": AUTH_EXPIRES_SERVER,
                      "launch_action_seconds": c.action_seconds(launch)}, indent=1))


if __name__ == "__main__":
    main()
