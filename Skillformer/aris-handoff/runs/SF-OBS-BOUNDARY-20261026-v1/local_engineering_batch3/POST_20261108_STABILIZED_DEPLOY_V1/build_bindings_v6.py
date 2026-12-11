"""Bindings V6 for executor v7: the V3/V4/V5 final plans byte for byte (upload `808e9b90…`, raw launch `8d6c25c3…` with
expires_at 2026-11-08T17:00:00Z); new request documents and fixed approval texts that name executor v7, the
VPN check done literally (one escalated bare `rasdial`, recorded by vpn_record_v2.py) and the cross-family binding
review, with the user's latest instruction verbatim; a VPN
sentence template filled from the action's own VPN check record. Nothing here opens a gate or connects.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v20 as c  # noqa: E402
import build_bindings_v3 as v3  # noqa: E402  (same delegation, R1 and probe template)
import build_bindings_v4 as v4  # noqa: E402
from a4_action_wire_v3 import canonical, digest, new_file, require  # noqa: E402
from stabilization_artifacts_v5 import storage_scope  # noqa: E402

OUT = HERE / "BINDINGS_V6"
V4 = HERE / "BINDINGS_V5"
TODAY = v4.TODAY + " / Fix, Codex reviews / 裸 rasdial，按原文字面"
VPN_TEMPLATE = ("VPN {label}: the user's method done literally, one escalated call whose whole command is the bare "
                "rasdial ({escalated_call}), begun {observed}, output transcribed into the method record, NEWSLAB442 "
                "present, evidence SHA-256 {evidence}; no reconnect, no credentials.")


def fixed_text(entry, plan_sha, output_bytes=None):
    text = ("User delegation verbatim (2026-11-08 ~02:15 local, Claude Code session): \"%s\". User instructions "
            "verbatim (2026-11-08 ~09:25, ~10:00, ~10:15, ~10:35 and ~10:58 local): \"%s\". Standing R1 guarantee verbatim "
            "(user, 2026-11-06): \"%s\". Under that delegation and after the cross-family binding review of "
            "execute_delegated_action_v7.py and these bindings passed, Claude Opus 5.5 approves %s ATTEMPT1, one action "
            "under final plan SHA-256 %s, one SSH launch, no retry, no cleanup, no automatic reconnect, keeping "
            "read2-final-20261105-hold in effect." % (v3.DELEGATION, TODAY, v3.STANDING_R1, entry, plan_sha))
    if output_bytes is not None:
        text += " Scopes: %s. %s. %s." % (c.SIGNAL_SCOPE, c.UNKNOWN_SCOPE, storage_scope(output_bytes))
    return text


def save(path, raw):
    new_file(path, raw)
    return {"path": str(path.resolve()), "sha256": digest(raw)}


def main():
    OUT.mkdir()
    pins = {name: save(OUT / name, (V4 / name).read_bytes()) for name in ("UPLOAD_FINAL.json", "RAW_LAUNCH_FINAL.json")}
    require(pins["UPLOAD_FINAL.json"]["sha256"] == "808e9b90aea47b79d4b761a903bfea5c64fd64b145bd05947f0dd05c0df479d7"
            and pins["RAW_LAUNCH_FINAL.json"]["sha256"]
            == "8d6c25c3205ef4b495a8e0962f91e637c88e291da455fb75ae8b918b04ce2ce4", "plans must equal the V3/V4/V5 bytes")
    upload = c.load_plan(pins["UPLOAD_FINAL.json"])
    launch = c.load_plan(pins["RAW_LAUNCH_FINAL.json"])
    require(c.task_config(launch)[2]["expires_at"] == v3.AUTH_EXPIRES_SERVER, "launch authorization expiry differs")
    texts = {"upload": fixed_text(c.BUNDLE, pins["UPLOAD_FINAL.json"]["sha256"]),
             "raw_launch": fixed_text(c.RAW_TASK, pins["RAW_LAUNCH_FINAL.json"]["sha256"],
                                      launch["limits"]["output_bytes"]),
             "r1_template": v3.R1_TEMPLATE, "vpn_template": VPN_TEMPLATE}
    texts_pin = save(OUT / "APPROVAL_TEXTS.json", json.dumps(texts, ensure_ascii=False, indent=1).encode("utf-8"))
    diff_pin = save(OUT / "FIELD_DIFF.json", canonical({
        "plans": {name: {"v5_sha256": c.sha(V4 / name), "v6_sha256": pin["sha256"]} for name, pin in pins.items()},
        "v3_field_diff": {"path": str((HERE / "BINDINGS_V3/FIELD_DIFF.json").resolve()),
                          "sha256": c.sha(HERE / "BINDINGS_V3/FIELD_DIFF.json")}}))
    common = ("- Contract `SF-OBS-BOUNDARY-20261026-v1`; preregistration `0fa06289…`; chain v20 (Codex fix4 PASS, "
              "`CODEX_FIX4_REVIEW_RESPONSE_V1.md` `aea6b00c…`).\n"
              "- Delegation record: `DELEGATED_DEPLOY_DECISIONS_20261108_V1.md`; executor "
              "`execute_delegated_action_v7.py`; VPN check done literally by the user's method "
              "`D0B08_VPN_CHECK_METHOD_USER_VERBATIM_V2.md`: one escalated call whose whole command is the bare `rasdial`, "
              "recorded before and after by `vpn_record_v2.py` (never escalated).\n"
              "- Plans equal to `BINDINGS_V3`/`V4`/`V5` byte for byte (`BINDINGS_V6/FIELD_DIFF.json` `%s`; field diff "
              "against the drafts, V1 and V2 in `BINDINGS_V3/FIELD_DIFF.json`).\n"
              "- Approval text = the fixed text below, one space, the R1 sentence filled from this action's own read-only "
              "probe record, one space, the VPN sentence filled from this action's own VPN check record (templates in "
              "`BINDINGS_V6/APPROVAL_TEXTS.json` `%s`):\n  `%s`\n  `%s`\n"
              % (diff_pin["sha256"], texts_pin["sha256"], v3.R1_TEMPLATE, VPN_TEMPLATE))
    upload_doc = ("# Upload request: `%s` ATTEMPT1\n\n%s- Final plan `BINDINGS_V6/UPLOAD_FINAL.json` `%s`: the V1 final "
                  "bytes (reviewed draft with status READY only). Uploads and verifies the %d pinned bundle files to "
                  "`%s`. No GPU, no training, about 2 minutes.\n\n## Fixed approval text (exact)\n\n%s\n"
                  % (c.BUNDLE, common, pins["UPLOAD_FINAL.json"]["sha256"], len(upload["payload"]["files"]),
                     c.path_for(c.WORK, c.BUNDLE), texts["upload"]))
    launch_doc = ("# Raw launch request: `%s` ATTEMPT1\n\n%s- Final plan `BINDINGS_V6/RAW_LAUNCH_FINAL.json` `%s`: the "
                  "reviewed draft with status READY and the projected calibration authorization (authorized, GPU "
                  "startup queries, expires_at `%s` server time); the training request bytes are the reviewed "
                  "draft's. Detached raw_waypoint calibration run, H=19,200, seed 1001, lr 3e-4, q full, cuda:0 with "
                  "a 7,168 MiB cap on the lab-shared GPU (user's shared-GPU decision), stabilized trainer v5 under "
                  "preregistration `0fa06289…`. Requires the upload PASS.\n"
                  "- Server-only prefix storage up to 110,100,480 bytes under training/prefix.\n\n"
                  "## Fixed approval text (exact)\n\n%s\n"
                  % (c.RAW_TASK, common, pins["RAW_LAUNCH_FINAL.json"]["sha256"], v3.AUTH_EXPIRES_SERVER,
                     texts["raw_launch"]))
    docs = {name: save(OUT / name, text.encode("utf-8"))
            for name, text in (("UPLOAD_REQUEST.md", upload_doc), ("RAW_LAUNCH_REQUEST.md", launch_doc))}
    require(c.SIGNAL_SCOPE in texts["raw_launch"] and c.UNKNOWN_SCOPE in texts["raw_launch"]
            and storage_scope(launch["limits"]["output_bytes"]) in texts["raw_launch"], "launch scopes missing")
    print(json.dumps({"plans": pins, "texts": texts_pin, "field_diff": diff_pin, "docs": docs}, indent=1))


if __name__ == "__main__":
    main()
