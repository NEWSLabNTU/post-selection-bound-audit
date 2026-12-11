# -*- coding: utf-8 -*-
"""Write CAL_B2/APPROVAL_REQUEST_EVIDENCE_E1.md (request body, review pins, Chinese summary; token from the exact
body via common v25t approval_token) and its .meta.json. Local only."""
import hashlib, json, sys
from datetime import datetime, timezone
from pathlib import Path
STEP2 = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(STEP2 / "CHAIN_S2T"))
import a4_action_common_v25t as c
R = STEP2.parent / "POST_20261110_FORMAL_CHAIN_V1" / "CODEX_REVIEW_ATTEMPT36"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
b = STEP2 / "CAL_B2" / "bindings"
plan_sha = sha(b / "EVIDENCE_E1_FINAL.json")
doc = (b / "EVIDENCE_E1_REQUEST.md").read_bytes().decode("utf-8")
body = (doc + "\n逐动作复审：Codex（CODEX_REVIEW_ATTEMPT36，PASS）\n"
        "REVIEW_RESPONSE_SHA256: %s\nREVIEW_REQUEST_SHA256: %s\nPLAN_SHA256: %s\n\n"
        "- 动作：C7 证据读回 e1（只读）：校准批次 2 的 ucal_out_1001、1002、1003（s2_k2_*，第一段均为 COMPLETE），各读第一段钉住的 4 个文件：diagnostics.jsonl、steps.jsonl、prefix_curve.json、provenance.json，共 12 个文件，178,942,611 字节，逐个按大小与 SHA 核对\n"
        "- 不读 checkpoint、快照、completion.json；不写服务器、不发信号、不训练\n"
        "- 读回之后由 accept_evidence 与账本判定每条的证据；第一段 COMPLETE 不等于通过闸门，也不等于选出 U\n"
        "- 算 U 之前还要先完成经复审的 u_extension_view_v2，并由你确认；不授权批次 E\n"
        % (sha(R / "RESPONSE_TEXT.md"), sha(R / "REQUEST_RECORD.json"), plan_sha))
token = c.approval_token(body)
text = body + c.APPROVAL_MARKER + "只回复下面这行口令本身（不加其他文字），即表示批准这一个动作：\n" + token + "\n"
assert c.approval_body(text) == body
for scope in c.required_scopes(json.loads((b / "EVIDENCE_E1_FINAL.json").read_bytes())):
    assert scope in body, scope
out = STEP2 / "CAL_B2" / "APPROVAL_REQUEST_EVIDENCE_E1.md"
with out.open("xb") as h:
    h.write(text.encode("utf-8"))
meta = {"requested_at_utc": datetime.now(timezone.utc).replace(microsecond=0).isoformat(), "token": token,
        "request_sha256": sha(out), "review_response_sha256": sha(R / "RESPONSE_TEXT.md"),
        "review_request_sha256": sha(R / "REQUEST_RECORD.json"), "plan_sha256": plan_sha}
with (STEP2 / "CAL_B2" / "APPROVAL_REQUEST_EVIDENCE_E1.meta.json").open("xb") as h:
    h.write((json.dumps(meta, indent=1, ensure_ascii=False) + "\n").encode("utf-8"))
print(meta)
