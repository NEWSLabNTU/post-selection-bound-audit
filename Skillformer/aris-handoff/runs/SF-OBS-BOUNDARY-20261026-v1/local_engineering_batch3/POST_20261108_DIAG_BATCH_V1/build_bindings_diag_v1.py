# -*- coding: utf-8 -*-
"""Bindings for executor v13: the diagnostic batch's three final plans, approval texts and request documents (v1).

- UPLOAD_FINAL.json: the reviewed draft with status READY only.
- LAUNCH_FINAL.json: the draft with status READY. Each of the 18 projected run policies becomes authorized (GPU
  startup queries and run) with one shared server-time expiry. The batch spec becomes READY with
  per_task_user_execution_authorized, and its run rows carry the new policy pins. Requests are the draft bytes.
- READBACK_FINAL.json: the draft re-pointed at the final launch plan, status READY.
- QUIET_CONFIRMATION.json: a byte copy of the user's quiet confirmation ("至少4天", 5,760 minutes from
  2026-11-08T10:15:00Z).
- APPROVAL_TEXTS.json: one fixed text per action, plus the templates the executor fills: probe (with and without
  other-mainline processes), VPN, quiet window.
- FIELD_DIFF.json: every field that differs from the drafts. Request documents for the three actions.
Nothing here opens a gate or connects.
usage: python -I -B build_bindings_diag_v1.py <DRAFTS_n> <BINDINGS_n> <auth expiry, server time ISO-8601 with offset>
"""
from __future__ import annotations

import copy
import json
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v23 as c  # noqa: E402
from a4_action_wire_v3 import canonical, digest, new_file, require  # noqa: E402

READY = "READY_FOR_SEPARATE_USER_APPROVAL"
QUIET_SOURCE = c.DEPLOY / "QUIET_CONFIRMATION_20261108_V1.json"
DELEGATION = ("行，我现在要睡觉了，我授权你继续推进下去，vpn保持连接着，如果你要复审调用API即可（复审次数不限，一直修补到pass为止，"
              "不过现在openAI API额度只剩10美元了，你要尽量省着点用，但是不要复审不通过就停下来，不要停，因为我们现在赶时间和进度，"
              "所以我授权你复审次数不限） / 如果API额度耗尽，你也可以调用Claude API，选用其他模型来复审，Claude API我已经设置好在本机。"
              " / 继续推进吧，授权你决策权，除非是非常重大的事情，不然不要停下")
BOTTOM_LINE = ("我再重新重申一遍，后续所有的任务只要不kill另一主线的进程就行，这几天另一主线上只有一个进程。我们这边可以挤占资源，"
               "不kill就行。")
BATCH_DECISIONS = ("合成一批（推荐） / 最多 3 条（推荐） / 事先登记复用（推荐） / 继续经你转 Codex")
R1_TEMPLATE = ("R1 probe {label}: read-only ps -u thsxw and nvidia-smi, finished {finished}, stdout SHA-256 {stdout}; "
               "the executor's same-account/GPU check passed and Claude's recorded inspection (SHA-256 {inspection}) "
               "found no other-mainline process.")
R1_COEXIST_TEMPLATE = ("R1 probe {label}: read-only ps -u thsxw and nvidia-smi, finished {finished}, stdout SHA-256 "
                       "{stdout}; the executor's same-account/GPU check passed with {coexist_rows} other-mainline "
                       "processes present (their GPU use {coexist_gpu_mib} MiB), which the user allows to run alongside "
                       "and to keep their resources; they are never signalled (coexistence decision SHA-256 {decision}); "
                       "Claude's recorded inspection SHA-256 {inspection}.")
VPN_TEMPLATE = ("VPN {label}: the user's method done literally, one escalated call whose whole command is the bare rasdial "
                "({escalated_call}), begun {observed}, output transcribed into the method record, NEWSLAB442 present, "
                "evidence SHA-256 {evidence}; no reconnect, no credentials.")
QUIET_TEMPLATE = ("Other-mainline quiet window: the user's confirmation (SHA-256 {quiet}), answer verbatim \"{answer}\", "
                  "covers {minutes} minutes from {start} (question verbatim in that record; CL107 continuing to run is "
                  "excluded); {remaining} minutes remain at approval, at least the {needed} this action needs.")


def save(path, value):
    raw = value if isinstance(value, bytes) else canonical(value)
    new_file(path, raw)
    return {"path": str(path.resolve()), "sha256": digest(raw)}


def diff(before, after, prefix=""):
    rows = []
    if isinstance(before, dict) and isinstance(after, dict):
        for key in sorted(before.keys() | after.keys()):
            rows += diff(before.get(key, "<absent>"), after.get(key, "<absent>"), prefix + "/" + key)
    elif isinstance(before, list) and isinstance(after, list) and len(before) == len(after):
        for index, (b, a) in enumerate(zip(before, after)):
            rows += diff(b, a, "%s/%d" % (prefix, index))
    elif before != after:
        rows.append({"pointer": prefix, "before": before, "after": after})
    return rows


def fixed_text(entry, plan_sha, scopes):
    return ("User delegation verbatim (2026-11-09 ~00:40 local, Claude Code session): \"%s\". User's standing bottom "
            "line verbatim (2026-11-09 ~00:40 local): \"%s\". User's diagnostic batch decisions (2026-11-08 ~22:45 "
            "local, recorded in AMENDMENT_REQUEST.md): \"%s\". Under that delegation and after the API review of "
            "execute_delegated_action_v13.py, the chain v23 and these bindings passed, Claude Opus 5.5 approves %s "
            "ATTEMPT1, one action under final plan SHA-256 %s, no retry, no cleanup, no automatic reconnect, keeping "
            "read2-final-20261105-hold in effect; nothing of the other mainline is ever signalled.%s"
            % (DELEGATION, BOTTOM_LINE, BATCH_DECISIONS, entry, plan_sha, (" Scopes: " + scopes) if scopes else ""))


def main(drafts_name, out_name, auth_expires):
    when = datetime.fromisoformat(auth_expires)
    require(when.tzinfo is not None and when.utcoffset().total_seconds() == 0, "expiry must be UTC with offset")
    drafts_dir, out = HERE / drafts_name, HERE / out_name
    manifest_path = (drafts_dir / "MANIFEST_V1.json").resolve()
    manifest = c.json_pin({"path": str(manifest_path), "sha256": c.sha(manifest_path)})
    drafts = {name: c.json_pin(pin) for name, pin in manifest["plans"].items()}
    out.mkdir()
    controls = out / "task"
    controls.mkdir()

    upload = dict(drafts["upload"], status=READY)
    c.validate_plan(upload)
    upload_pin = save(out / "UPLOAD_FINAL.json", upload)

    launch = copy.deepcopy(drafts["launch"])
    launch["status"] = READY
    files = launch["payload"]["files"]
    spec = c.json_pin(files["task_spec.json"])
    before_spec = copy.deepcopy(spec)
    policy_diffs = {}
    for row in spec["runs"]:
        run_id = row["run_id"]
        name = "policy_%s.json" % run_id
        policy = c.json_pin(files[name])
        before = copy.deepcopy(policy)
        policy["calibration_pilot"].update(authorized=True, gpu_startup_queries_and_run_authorized=True,
                                           expires_at=auth_expires)
        files[name] = save(controls / name, policy)
        row["policy"]["sha256"] = files[name]["sha256"]
        policy_diffs[run_id] = [d["pointer"] for d in diff(before, policy)]
        require(policy_diffs[run_id] == ["/calibration_pilot/authorized", "/calibration_pilot/expires_at",
                                         "/calibration_pilot/gpu_startup_queries_and_run_authorized"],
                "run policy may change only its authorization fields: " + run_id)
    spec.update(status=READY, per_task_user_execution_authorized=True)
    files["task_spec.json"] = save(controls / "task_spec.json", spec)
    for name in files:
        if name.startswith("request_"):
            require(files[name] == drafts["launch"]["payload"]["files"][name], "requests must be the draft bytes")
    c.validate_plan(launch)
    launch_pin = save(out / "LAUNCH_FINAL.json", launch)

    readback = copy.deepcopy(drafts["readback"])
    readback["status"] = READY
    readback["payload"].update(target_plan=launch_pin, target_plan_sha256=launch_pin["sha256"])
    c.validate_plan(readback)
    readback_pin = save(out / "READBACK_FINAL.json", readback)

    quiet_raw = QUIET_SOURCE.read_bytes()
    quiet = json.loads(quiet_raw)
    require(quiet["schema"] == "skillformer_a4_other_mainline_quiet_confirmation_v1" and quiet["minutes"] == 5760
            and quiet["user_answer_verbatim"] == "至少4天", "quiet confirmation differs")
    quiet_pin = save(out / "QUIET_CONFIRMATION.json", quiet_raw)

    output_bytes = launch["limits"]["output_bytes"]
    texts = {
        "upload": fixed_text(c.BUNDLE, upload_pin["sha256"], None),
        "launch": fixed_text(c.TASKS[c.STAGE], launch_pin["sha256"], "%s. %s. %s." % (
            c.SIGNAL_SCOPE, c.UNKNOWN_SCOPE, c.batch_storage_scope(output_bytes))),
        "readback": fixed_text(c.READBACKS[c.STAGE], readback_pin["sha256"], "%s. %s. %s." % (
            c.PROC_SCOPE, c.UNKNOWN_SCOPE, c.BATCH_EVIDENCE_SCOPE)),
        "r1_template": R1_TEMPLATE, "r1_coexist_template": R1_COEXIST_TEMPLATE, "vpn_template": VPN_TEMPLATE,
        "quiet_template": QUIET_TEMPLATE}
    require(c.SIGNAL_SCOPE in texts["launch"] and c.UNKNOWN_SCOPE in texts["launch"]
            and c.batch_storage_scope(output_bytes) in texts["launch"], "launch scopes missing")
    require(c.PROC_SCOPE in texts["readback"] and c.UNKNOWN_SCOPE in texts["readback"]
            and c.BATCH_EVIDENCE_SCOPE in texts["readback"], "readback scopes missing")
    texts_pin = save(out / "APPROVAL_TEXTS.json", json.dumps(texts, ensure_ascii=False, indent=1).encode("utf-8"))
    field_diff = {"upload_vs_draft": diff(drafts["upload"], upload),
                  "launch_plan_vs_draft": diff(drafts["launch"], launch),
                  "task_spec_vs_draft": diff(before_spec, spec), "run_policy_pointers_vs_draft": policy_diffs,
                  "readback_plan_vs_draft": diff(drafts["readback"], readback),
                  "drafts_manifest": {"path": str(manifest_path), "sha256": c.sha(manifest_path)}}
    diff_pin = save(out / "FIELD_DIFF.json", field_diff)

    common = ("- Contract `SF-OBS-BOUNDARY-20261026-v1`; preregistration `%s`; chain v23; executor "
              "`execute_delegated_action_v13.py` (derived from the reviewed v12 by `derive_executor_v13.py`).\n"
              "- User decisions: `USER_DIAG_BATCH_DECISIONS_VERBATIM_V1.md`; overnight delegation: "
              "`USER_OVERNIGHT_DELEGATION_VERBATIM_20261109_V1.md`.\n"
              "- Field diff against the drafts (`%s/MANIFEST_V1.json`): `%s/FIELD_DIFF.json` `%s`.\n"
              "- Approval text = the fixed text below, then the probe sentence (with or without other-mainline "
              "processes), the VPN sentence and the quiet-window sentence, each filled by the executor from this "
              "action's own records (templates in `%s/APPROVAL_TEXTS.json` `%s`).\n"
              % (c.PREREG_SHA, drafts_name, out_name, diff_pin["sha256"], out_name, texts_pin["sha256"]))
    docs = {
        "UPLOAD_REQUEST.md": "# Upload request: `%s` ATTEMPT1\n\n%s- Final plan `UPLOAD_FINAL.json` `%s`: the draft with "
                             "status READY only. Uploads and verifies the %d pinned bundle files to `%s`. No GPU, no "
                             "training.\n\n## Fixed approval text (exact)\n\n%s\n" % (
                                 c.BUNDLE, common, upload_pin["sha256"], len(upload["payload"]["files"]),
                                 c.path_for(c.WORK, c.BUNDLE), texts["upload"]),
        "LAUNCH_REQUEST.md": "# Launch request: `%s` ATTEMPT1\n\n%s- Final plan `LAUNCH_FINAL.json` `%s`: the draft with "
                             "status READY, the batch spec READY with per-task execution authorized, and the 18 run "
                             "policies authorized with expiry `%s` (server time). Requests are the draft bytes.\n"
                             "- Detached batch: 18 diagnostic runs (B/L/Q x raw_waypoint/output_only_frozen_D x seeds "
                             "1001-1003, H=19,200, q full), at most 3 at a time, each admitted only when free GPU "
                             "memory covers its 8,192 MiB cap plus 2,048 MiB; per-run limit %d s; batch window %d s; "
                             "server storage at most %d bytes. Requires the upload PASS.\n\n"
                             "## Fixed approval text (exact)\n\n%s\n" % (
                                 c.TASKS[c.STAGE], common, launch_pin["sha256"], auth_expires,
                                 c.RUN_LIMITS["seconds"], launch["limits"]["action_seconds"], output_bytes,
                                 texts["launch"]),
        "READBACK_REQUEST.md": "# Readback request: `%s` ATTEMPT1\n\n%s- Final plan `READBACK_FINAL.json` `%s`: the draft "
                               "re-pointed at the final launch plan, status READY. Reads the batch's terminal result "
                               "and per-run evidence (compressed, within %d bytes); checkpoints and snapshots stay on "
                               "the server.\n\n## Fixed approval text (exact)\n\n%s\n" % (
                                   c.READBACKS[c.STAGE], common, readback_pin["sha256"],
                                   readback["limits"]["return_bytes"], texts["readback"]),
    }
    doc_pins = {name: save(out / name, text.encode("utf-8")) for name, text in docs.items()}
    print(json.dumps({"upload": upload_pin, "launch": launch_pin, "readback": readback_pin, "quiet": quiet_pin,
                      "texts": texts_pin, "field_diff": diff_pin, "docs": doc_pins, "auth_expires_server": auth_expires,
                      "launch_action_seconds": c.action_seconds(launch)}, indent=1))


if __name__ == "__main__":
    require(len(sys.argv) == 4, "usage: build_bindings_diag_v1.py <DRAFTS_n> <BINDINGS_n> <auth expiry>")
    main(*sys.argv[1:])
