# -*- coding: utf-8 -*-
"""Write CAL_B2/APPROVAL_REQUEST_READBACK_R1.md (request body, review pins, Chinese summary; token from the exact
body via common v25t approval_token) and its .meta.json. Local only."""
import hashlib, json, sys
from datetime import datetime, timezone
from pathlib import Path
STEP2 = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(STEP2 / "CHAIN_S2T"))
import a4_action_common_v25t as c
R = STEP2.parent / "POST_20261110_FORMAL_CHAIN_V1" / "CODEX_REVIEW_ATTEMPT35"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
b = STEP2 / "CAL_B2" / "bindings"
plan_sha = sha(b / "READBACK_R1_FINAL.json")
doc = (b / "READBACK_R1_REQUEST.md").read_bytes().decode("utf-8")
body = (doc + "\n逐动作复审：Codex（CODEX_REVIEW_ATTEMPT35，第 2 轮 PASS）\n"
        "REVIEW_RESPONSE_SHA256: %s\nREVIEW_REQUEST_SHA256: %s\nPLAN_SHA256: %s\n\n"
        "- 动作：第一段读回 r1（只读）：读取校准批次 2（a4_s2u_ce286e9e_b2）的监督器结果与三条 run 的完成回执、GPU 观测、子进程日志，并核对进程清点\n"
        "- 不发信号、不写服务器、不训练；checkpoint、快照、provenance 与其他证据文件只记大小与 SHA，留在服务器\n"
        "- 时机：只读探测显示批次进程已在台北时间 2026-11-15 22:37 到 23:37 之间全部结束；若读回仍见批次在运行，结果为 RUNNING_BY_READBACK，r2/r3 依次可用\n"
        "- 读回之后才生成 C7 证据读回计划，C7 另行复审、另行批准；算 U 之前还要先完成经复审的 u_extension_view_v2\n"
        % (sha(R / "RESPONSE_TEXT.md"), sha(R / "REQUEST_RECORD.json"), plan_sha))
token = c.approval_token(body)
text = body + c.APPROVAL_MARKER + "只回复下面这行口令本身（不加其他文字），即表示批准这一个动作：\n" + token + "\n"
assert c.approval_body(text) == body
for scope in c.required_scopes(json.loads((b / "READBACK_R1_FINAL.json").read_bytes())):
    assert scope in body, scope
out = STEP2 / "CAL_B2" / "APPROVAL_REQUEST_READBACK_R1.md"
with out.open("xb") as h:
    h.write(text.encode("utf-8"))
meta = {"requested_at_utc": datetime.now(timezone.utc).replace(microsecond=0).isoformat(), "token": token,
        "request_sha256": sha(out), "review_response_sha256": sha(R / "RESPONSE_TEXT.md"),
        "review_request_sha256": sha(R / "REQUEST_RECORD.json"), "plan_sha256": plan_sha}
with (STEP2 / "CAL_B2" / "APPROVAL_REQUEST_READBACK_R1.meta.json").open("xb") as h:
    h.write((json.dumps(meta, indent=1, ensure_ascii=False) + "\n").encode("utf-8"))
print(meta)
