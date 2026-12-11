# -*- coding: utf-8 -*-
"""Write CAL_B2/APPROVAL_REQUEST_LAUNCH.md (the launch request body, the review pins and a Chinese summary; token from
the exact body, common v25t approval_token) and its .meta.json. Local only."""
import hashlib, json, sys
from datetime import datetime, timezone
from pathlib import Path
STEP2 = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(STEP2 / "CHAIN_S2T"))
import a4_action_common_v25t as c
R = STEP2.parent / "POST_20261110_FORMAL_CHAIN_V1" / "CODEX_REVIEW_ATTEMPT35"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
b = STEP2 / "CAL_B2" / "bindings"
plan_sha = sha(b / "LAUNCH_FINAL.json")
doc = (b / "LAUNCH_REQUEST.md").read_bytes().decode("utf-8")
body = (doc + "\n逐动作复审：Codex（CODEX_REVIEW_ATTEMPT35，第 2 轮 PASS；第 1 轮 ATTEMPT34 BLOCK 已修复）\n"
        "REVIEW_RESPONSE_SHA256: %s\nREVIEW_REQUEST_SHA256: %s\nPLAN_SHA256: %s\n\n"
        "- 动作：在 241 上发射校准批次 2（a4_s2u_ce286e9e_b2），修订 v6.2。\n"
        "- 三条 output_only 串行（一次只跑一条），每条从头训练 38,400 步，上限正好 36,000 秒（10 小时），GPU 显存上限 8,192 MiB：\n"
        "  - ucal_out_1001：用原始尝试的时限例外，不算登记重试；\n"
        "  - ucal_out_1002、ucal_out_1003：批次 1 中未开始，按原规则重排，没有例外。\n"
        "- 动作窗口 124,380 秒（34 小时 33 分）。\n"
        "- 运行授权到期 2026-11-19T04:00:00Z（台北时间 11-19 12:00）。\n"
        "- 发射必须在约 2026-11-17T17:27Z（台北时间 11-18 01:27）之前开始（按服务器时钟严格检查）。\n"
        "- 服务器存储总上限 1,541,832,704 字节；不删除任何东西。\n"
        "- GPU 与他人共用：只在显存够时开始一条；从不向别人的进程发信号。\n"
        "- 之后：任何不到 36,000 秒的时限失败都是最终停止；算 U 之前还要先完成经复审的 u_extension_view_v2，并由你确认；这次发射不授权批次 E。\n"
        % (sha(R / "RESPONSE_TEXT.md"), sha(R / "REQUEST_RECORD.json"), plan_sha))
token = c.approval_token(body)
text = body + c.APPROVAL_MARKER + "只回复下面这行口令本身（不加其他文字），即表示批准这一个动作：\n" + token + "\n"
assert c.approval_body(text) == body
for scope in c.required_scopes(json.loads((b / "LAUNCH_FINAL.json").read_bytes())):
    assert scope in body, scope
out = STEP2 / "CAL_B2" / "APPROVAL_REQUEST_LAUNCH.md"
with out.open("xb") as h:
    h.write(text.encode("utf-8"))
meta = {"requested_at_utc": datetime.now(timezone.utc).replace(microsecond=0).isoformat(), "token": token,
        "request_sha256": sha(out), "review_response_sha256": sha(R / "RESPONSE_TEXT.md"),
        "review_request_sha256": sha(R / "REQUEST_RECORD.json"), "plan_sha256": plan_sha}
with (STEP2 / "CAL_B2" / "APPROVAL_REQUEST_LAUNCH.meta.json").open("xb") as h:
    h.write((json.dumps(meta, indent=1, ensure_ascii=False) + "\n").encode("utf-8"))
print(meta)
