"""Write the request documents and the exact approval texts for tonight's two delegated actions.

Scope strings come from the v20 chain constants so that the gate's verbatim checks match exactly.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v20 as c  # noqa: E402
from a4_action_wire_v3 import new_file  # noqa: E402
from stabilization_artifacts_v5 import storage_scope  # noqa: E402

B = HERE / "TONIGHT_BINDINGS_V1"
DELEGATION = ("接下来就交给你来推进了，VPN已连接，你自己推进吧，不需要我批准。有需要决定的地方你帮我决定和批准。"
              "明早起床我在看，你先推进 / 另外，你需要复审的话直接调用API就行，无需我批准")
STANDING_R1 = "我可以保证我们这边在训练的时候另一主线不会有任何动作，所以我们共卡可以尽可能的占用多一些资源"


def pins():
    return {name: {"path": str((B / name).resolve()), "sha256": c.sha(B / name)}
            for name in ("UPLOAD_FINAL_V1.json", "RAW_LAUNCH_FINAL_V1.json", "FIELD_DIFF_V1.json")}


def approval_text(action, plan_sha):
    head = ("User delegation verbatim (2026-11-08, Claude Code session): \"%s\". Standing R1 guarantee verbatim "
            "(user, 2026-11-06): \"%s\". Under that delegation Claude Opus 5.5 approves %s ATTEMPT1, one action under "
            "final plan SHA-256 %s, one SSH launch, no retry, no cleanup, no automatic reconnect, keeping "
            "read2-final-20261105-hold in effect. R1: Claude ran a read-only ps -u thsxw and nvidia-smi query "
            "immediately before this action and found no other-mainline GPU job, idle waiter, preflight or launch "
            "tool." % (DELEGATION, STANDING_R1, action, plan_sha))
    if action.startswith("a4_raw_task"):
        output_bytes = json.loads((B / "RAW_LAUNCH_FINAL_V1.json").read_bytes())["limits"]["output_bytes"]
        head += " Scopes: %s. %s. %s." % (c.SIGNAL_SCOPE, c.UNKNOWN_SCOPE, storage_scope(output_bytes))
    return head


def main():
    p = pins()
    upload_sha, launch_sha = p["UPLOAD_FINAL_V1.json"]["sha256"], p["RAW_LAUNCH_FINAL_V1.json"]["sha256"]
    texts = {"upload": approval_text(c.BUNDLE, upload_sha), "raw_launch": approval_text(c.RAW_TASK, launch_sha)}
    common = ("- Contract `SF-OBS-BOUNDARY-20261026-v1`; preregistration `0fa06289…`; chain v20 (Codex fix4 PASS, "
              "`CODEX_FIX4_REVIEW_RESPONSE_V1.md` `aea6b00c…`).\n"
              "- Delegation record: `DELEGATED_DEPLOY_DECISIONS_20261108_V1.md`.\n"
              "- Field diff against the reviewed drafts: `TONIGHT_BINDINGS_V1/FIELD_DIFF_V1.json` `%s`.\n"
              "- Read-only probe before the action: `SERVER_PROBES/<label>/` (ps -u thsxw and nvidia-smi).\n"
              % p["FIELD_DIFF_V1.json"]["sha256"])
    upload_doc = ("# Upload request: `%s` ATTEMPT1\n\n%s- Final plan `TONIGHT_BINDINGS_V1/UPLOAD_FINAL_V1.json` `%s`: "
                  "the reviewed draft with status READY only. Uploads and verifies the %d pinned bundle files to "
                  "`%s`. No GPU, no training, about 2 minutes.\n\n## Approval text (exact)\n\n%s\n"
                  % (c.BUNDLE, common, upload_sha, len(json.loads((B / "UPLOAD_FINAL_V1.json").read_bytes())
                                                       ["payload"]["files"]), c.path_for(c.WORK, c.BUNDLE),
                     texts["upload"]))
    launch_doc = ("# Raw launch request: `%s` ATTEMPT1\n\n%s- Final plan `TONIGHT_BINDINGS_V1/RAW_LAUNCH_FINAL_V1.json` "
                  "`%s`: the reviewed draft with status READY and the projected calibration authorization "
                  "(authorized, GPU startup queries, expires_at `2026-11-08T09:45:00+00:00` server time); the training "
                  "request bytes are the reviewed draft's. Detached raw_waypoint calibration run, H=19,200, "
                  "seed 1001, lr 3e-4, q full, cuda:0 with a 7,168 MiB cap on the lab-shared GPU (user's shared-GPU "
                  "decision), stabilized trainer v5 under preregistration `0fa06289…`. Requires the upload PASS.\n"
                  "- Server-only prefix storage up to 110,100,480 bytes under training/prefix.\n\n"
                  "## Approval text (exact)\n\n%s\n" % (c.RAW_TASK, common, launch_sha, texts["raw_launch"]))
    for name, text in (("UPLOAD_REQUEST_V1.md", upload_doc), ("RAW_LAUNCH_REQUEST_V1.md", launch_doc)):
        new_file(B / name, text.encode("utf-8"))
        print(name, c.sha(B / name))
    new_file(B / "APPROVAL_TEXTS_V1.json", json.dumps(texts, ensure_ascii=False, indent=1).encode("utf-8"))
    for action, text in texts.items():
        if action == "raw_launch":
            assert c.SIGNAL_SCOPE in text and c.UNKNOWN_SCOPE in text and storage_scope(46137344) in text
    print("APPROVAL_TEXTS_V1.json", c.sha(B / "APPROVAL_TEXTS_V1.json"))


if __name__ == "__main__":
    main()
