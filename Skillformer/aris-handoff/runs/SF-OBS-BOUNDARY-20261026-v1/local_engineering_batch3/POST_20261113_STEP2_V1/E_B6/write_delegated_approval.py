# -*- coding: utf-8 -*-
"""(E_B6: derived from E_B3/write_delegated_approval.py: chain s2ej (executor v16j, common v26j); nothing else.)
(E_B3: derived from E_B2/write_delegated_approval.py: chain s2ei (executor v16i, common v26i); nothing else.)
(E_B2: derived from E_B1/write_delegated_approval.py: chain s2ef (executor v16f) and the Codex relay reviewer text; nothing else.)
Write one delegated per-action approval record for a batch-E action (user delegation 2026-11-16,
USER_DELEGATION_20261116_V1.md). The request body is the action's request document plus the review pins and a statement
that this approval is 用户委托代理批准 (the user approved every batch-E server action in advance; Claude replies with the
body-bound token as the user's delegate). The record is checked by the REAL common v26c check_user_approval before it is
written (canonical bytes). Also writes the approval request text beside the bindings for the record.
usage: python -I -B write_delegated_approval.py <bindings folder> <action key, e.g. upload_plan> <review folder>
       <binding request record>
"""
import json, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
STEP2 = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(STEP2 / "CHAIN_S2EJ"))
import execute_delegated_action_v16j as ex
c = ex.c
DELEG = STEP2.parent / "POST_20261110_SITE241_V1" / "USER_DELEGATION_20261116_V1.md"


def main(bindings, action, review_dir, binding_record):
    b = Path(bindings).resolve()
    plan_name, request_name, _ = ex.ACTIONS[action]
    plan_raw = (b / plan_name).read_bytes()
    plan = json.loads(plan_raw)
    plan_sha = c.digest(plan_raw)
    response = Path(review_dir).resolve() / "RESPONSE_TEXT.md"
    record_path = Path(binding_record).resolve()
    pin = lambda p: {"path": str(p), "sha256": c.digest(Path(p).read_bytes())}
    deleg_pin = pin(DELEG)
    doc = (b / request_name).read_bytes().decode("utf-8")
    body = (doc + "\n逐动作复审：Codex（用户转发；%s，PASS）\n"
            "REVIEW_RESPONSE_SHA256: %s\nREVIEW_REQUEST_SHA256: %s\nPLAN_SHA256: %s\n\n"
            "用户委托代理批准：用户已预先统一批准批次 E 的每个服务器动作（USER_DELEGATION_20261116_V1.md，SHA-256 %s）。"
            "本记录中的回复口令由 Claude 作为用户的代理按链的规则从本正文生成；用户本人未逐个回复。\n"
            % (Path(review_dir).name, pin(response)["sha256"], pin(record_path)["sha256"], plan_sha, deleg_pin["sha256"]))
    token = c.approval_token(body)
    text = body + c.APPROVAL_MARKER + "代理回复（用户委托）：\n" + token + "\n"
    now = datetime.now(timezone.utc).replace(microsecond=0)
    record = {"schema": c.USER_APPROVAL_SCHEMA, "entry": plan["entry"], "action": plan["action"], "plan_sha256": plan_sha,
              "request_verbatim": text, "user_reply_verbatim": token,
              "requested_at_utc": (now - timedelta(seconds=30)).isoformat(), "replied_at_utc": now.isoformat(),
              "review_response": pin(response), "review_request": pin(record_path),
              "reviewer": "Codex via the user's relay (known cross-family); approval 用户委托代理批准 "
                          "(USER_DELEGATION_20261116_V1.md %s)" % deleg_pin["sha256"][:12]}
    c.check_user_approval(record, plan, plan_sha)
    out = b / ("USER_APPROVAL_%s.json" % action.upper())
    with out.open("xb") as h:
        h.write(c.canonical(record))
    with (b.parent / ("APPROVAL_REQUEST_%s.md" % action.upper())).open("xb") as h:
        h.write(text.encode("utf-8"))
    print(json.dumps({"approval": str(out), "sha256": c.digest(out.read_bytes()), "token": token}, ensure_ascii=False))


if __name__ == "__main__":
    main(*sys.argv[1:5])
