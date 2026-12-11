"""Bindings V9 for executor v10: the V7/V8 plans byte for byte (upload, raw launch, raw readback), with request
documents and fixed approval texts naming executor v10 and the user's latest instruction verbatim.

As in V7:

- Upload and raw launch plans: the V3–V6 bytes, unchanged (both actions are done; kept so one executor serves all three).
- Raw readback `a4_raw_readback_20261108_v1`: the reviewed DRAFT in DEPLOY_DRAFTS_V5 with exactly two changes, status READY
  and the target plan pin set to the pin the live policy recorded for the launched raw task (asserted equal to
  BINDINGS_V6/RAW_LAUNCH_FINAL.json `8d6c25c3…`).
- Request documents and fixed approval texts naming executor v10; the readback text carries PROC_SCOPE, UNKNOWN_SCOPE and
  LOG_SCOPE verbatim (the gate requires them). R1 and VPN sentence templates as in V6.
Nothing here opens a gate or connects.
"""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v20 as c  # noqa: E402
import build_bindings_v3 as v3  # noqa: E402
import build_bindings_v6 as v6  # noqa: E402
from a4_action_wire_v3 import canonical, digest, new_file, require  # noqa: E402
from stabilization_artifacts_v5 import LOG_SCOPE, storage_scope  # noqa: E402

OUT = HERE / "BINDINGS_V9"
V7 = HERE / "BINDINGS_V7"
V6 = HERE / "BINDINGS_V6"
READY = "READY_FOR_SEPARATE_USER_APPROVAL"
TODAY = v6.TODAY + " / 先准备 readback / 修补后交 Codex / 修补后交 Codex"


def fixed_text(entry, plan_sha, *, launch_output=None, readback=False):
    text = ("User delegation verbatim (2026-11-08 ~02:15 local, Claude Code session): \"%s\". User instructions "
            "verbatim (2026-11-08 ~09:25, ~10:00, ~10:15, ~10:35, ~10:58, ~11:20, ~11:45 and ~11:55 local): \"%s\". Standing R1 "
            "guarantee verbatim (user, 2026-11-06): \"%s\". Under that delegation and after the cross-family binding "
            "review of execute_delegated_action_v10.py and these bindings passed, Claude Opus 5.5 approves %s ATTEMPT1, "
            "one action under final plan SHA-256 %s, one SSH connection, no retry, no cleanup, no automatic reconnect, "
            "keeping read2-final-20261105-hold in effect." % (v3.DELEGATION, TODAY, v3.STANDING_R1, entry, plan_sha))
    if launch_output is not None:
        text += " Scopes: %s. %s. %s." % (c.SIGNAL_SCOPE, c.UNKNOWN_SCOPE, storage_scope(launch_output))
    if readback:
        text += " Scopes: %s. %s. %s." % (c.PROC_SCOPE, c.UNKNOWN_SCOPE, LOG_SCOPE)
    return text


def save(path, raw):
    new_file(path, raw)
    return {"path": str(path.resolve()), "sha256": digest(raw)}


def main():
    OUT.mkdir()
    pins = {name: save(OUT / name, (V6 / name).read_bytes()) for name in ("UPLOAD_FINAL.json", "RAW_LAUNCH_FINAL.json")}
    require(pins["UPLOAD_FINAL.json"]["sha256"] == "808e9b90aea47b79d4b761a903bfea5c64fd64b145bd05947f0dd05c0df479d7"
            and pins["RAW_LAUNCH_FINAL.json"]["sha256"]
            == "8d6c25c3205ef4b495a8e0962f91e637c88e291da455fb75ae8b918b04ce2ce4", "plans must equal the V3–V6 bytes")
    launch = c.load_plan(pins["RAW_LAUNCH_FINAL.json"])

    manifest_path = (HERE / "DEPLOY_DRAFTS_V5/MANIFEST_V1.json").resolve()
    manifest = c.json_pin({"path": str(manifest_path), "sha256": c.sha(manifest_path)})
    draft = c.json_pin(manifest["plans"]["raw_readback"])
    live = c.read_policy(c.LIVE_POLICY)[0][c.RAW_TASK]
    target_pin = live["plan"]
    require(target_pin == {"path": str((V6 / "RAW_LAUNCH_FINAL.json").resolve()),
                           "sha256": "8d6c25c3205ef4b495a8e0962f91e637c88e291da455fb75ae8b918b04ce2ce4"},
            "the live policy's raw task plan pin is not the launched V6 plan")
    readback = copy.deepcopy(draft)
    readback["status"] = READY
    readback["payload"].update(target_plan=target_pin, target_plan_sha256=target_pin["sha256"])
    c.validate_plan(readback)
    diff = v3.diff(draft, readback)
    require(sorted(row["pointer"] for row in diff) == ["/payload/target_plan/path", "/payload/target_plan/sha256",
                                                        "/payload/target_plan_sha256", "/status"],
            "readback may differ from its draft only in status and the target pin")
    pins["RAW_READBACK_FINAL.json"] = save(OUT / "RAW_READBACK_FINAL.json", canonical(readback))
    require(all(pins[name]["sha256"] == c.sha(V7 / name)
                for name in ("UPLOAD_FINAL.json", "RAW_LAUNCH_FINAL.json", "RAW_READBACK_FINAL.json")),
            "V9 plans must equal the V7 bytes")

    texts = {"upload": fixed_text(c.BUNDLE, pins["UPLOAD_FINAL.json"]["sha256"]),
             "raw_launch": fixed_text(c.RAW_TASK, pins["RAW_LAUNCH_FINAL.json"]["sha256"],
                                      launch_output=launch["limits"]["output_bytes"]),
             "raw_readback": fixed_text(c.RAW_READBACK, pins["RAW_READBACK_FINAL.json"]["sha256"], readback=True),
             "r1_template": v3.R1_TEMPLATE, "vpn_template": v6.VPN_TEMPLATE}
    texts_pin = save(OUT / "APPROVAL_TEXTS.json", json.dumps(texts, ensure_ascii=False, indent=1).encode("utf-8"))
    diff_pin = save(OUT / "FIELD_DIFF.json", canonical({
        "raw_readback_vs_draft": diff, "draft": manifest["plans"]["raw_readback"],
        "target_pin_from_live_policy": target_pin,
        "unchanged_plans": {name: pins[name]["sha256"] for name in ("UPLOAD_FINAL.json", "RAW_LAUNCH_FINAL.json")}}))
    common = ("- Contract `SF-OBS-BOUNDARY-20261026-v1`; preregistration `0fa06289…`; chain v20 (Codex fix4 PASS, "
              "`CODEX_FIX4_REVIEW_RESPONSE_V1.md` `aea6b00c…`).\n"
              "- Delegation record: `DELEGATED_DEPLOY_DECISIONS_20261108_V1.md`; executor `execute_delegated_action_v10.py`; "
              "VPN check done literally by the user's method (one escalated call whose whole command is the bare "
              "`rasdial`, recorded by `vpn_record_v2.py`); clock from a passing entry of the existing clock tool.\n"
              "- Field diff: `BINDINGS_V9/FIELD_DIFF.json` `%s`.\n"
              "- Approval text = the fixed text below, one space, the R1 probe sentence, one space, the VPN sentence "
              "(templates in `BINDINGS_V9/APPROVAL_TEXTS.json` `%s`).\n" % (diff_pin["sha256"], texts_pin["sha256"]))
    docs = {
        "UPLOAD_REQUEST.md": "# Upload request: `%s` ATTEMPT1 (done 2026-11-08, PASS; kept for the executor's uniform "
                             "table)\n\n%s- Final plan `BINDINGS_V9/UPLOAD_FINAL.json` `%s`.\n\n## Fixed approval text "
                             "(exact)\n\n%s\n" % (c.BUNDLE, common, pins["UPLOAD_FINAL.json"]["sha256"], texts["upload"]),
        "RAW_LAUNCH_REQUEST.md": "# Raw launch request: `%s` ATTEMPT1 (done 2026-11-08, LAUNCHED; kept for the executor's "
                                 "uniform table)\n\n%s- Final plan `BINDINGS_V9/RAW_LAUNCH_FINAL.json` `%s`.\n\n## Fixed "
                                 "approval text (exact)\n\n%s\n"
                                 % (c.RAW_TASK, common, pins["RAW_LAUNCH_FINAL.json"]["sha256"], texts["raw_launch"]),
        "RAW_READBACK_REQUEST.md": (
            "# Raw readback request: `%s` ATTEMPT1\n\n%s- Final plan `BINDINGS_V9/RAW_READBACK_FINAL.json` `%s`: the "
            "reviewed draft with status READY and the target pin of the launched raw task as recorded in the live "
            "policy (`BINDINGS_V6/RAW_LAUNCH_FINAL.json` `8d6c25c3…`). One SSH connection reads the detached task's "
            "state, terminal result, products and approved failure evidence, scans same-account processes by environ "
            "for the task marker (never signalling `unitraj_av2_v1`), and returns them within 64 MiB; limits "
            "action_seconds 300, local hard 907 s.\n"
            "- On READBACK_PASS the executor runs the gate's reconcile once: a terminal outcome (COMPLETE, FAILED, "
            "GPU_INSUFFICIENT, CHILD_HARD_KILLED, ...) releases the raw occupancy with terminal_by_readback; "
            "RUNNING_BY_READBACK keeps it active.\n"
            "- Run only after training has ended: the read-only probe refuses while any task process is visible.\n\n"
            "## Fixed approval text (exact)\n\n%s\n"
            % (c.RAW_READBACK, common, pins["RAW_READBACK_FINAL.json"]["sha256"], texts["raw_readback"])),
    }
    docs = {name: save(OUT / name, text.encode("utf-8")) for name, text in docs.items()}
    require(all(scope in texts["raw_readback"] for scope in (c.PROC_SCOPE, c.UNKNOWN_SCOPE, LOG_SCOPE)),
            "readback scopes missing")
    print(json.dumps({"plans": pins, "texts": texts_pin, "field_diff": diff_pin, "docs": docs}, indent=1))


if __name__ == "__main__":
    main()
