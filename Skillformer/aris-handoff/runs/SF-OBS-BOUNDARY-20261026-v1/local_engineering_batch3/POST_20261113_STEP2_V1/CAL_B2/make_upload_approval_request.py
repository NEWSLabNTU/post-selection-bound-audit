import hashlib, json, sys
from datetime import datetime, timezone
from pathlib import Path
STEP2 = Path(r"D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261113_STEP2_V1")
sys.path.insert(0, str(STEP2 / "CHAIN_S2T"))
import a4_action_common_v25t as c
R = STEP2.parent / "POST_20261110_FORMAL_CHAIN_V1" / "CODEX_REVIEW_ATTEMPT35"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
b = STEP2 / "CAL_B2" / "bindings"
plan_sha = sha(b / "UPLOAD_BUNDLE_FINAL.json")
plan = json.loads((b / "UPLOAD_BUNDLE_FINAL.json").read_bytes())
files = plan["payload"]["files"]
total = sum(Path(v["path"]).stat().st_size for v in files.values())
assert all(sha(v["path"]) == v["sha256"] for v in files.values())
doc = (b / "UPLOAD_BUNDLE_REQUEST.md").read_bytes().decode("utf-8")
body = (doc + "\n逐动作复审：Codex（CODEX_REVIEW_ATTEMPT35，第 2 轮 PASS；第 1 轮 ATTEMPT34 BLOCK 已修复）\n"
        "REVIEW_RESPONSE_SHA256: %s\nREVIEW_REQUEST_SHA256: %s\nPLAN_SHA256: %s\n\n"
        "- 动作：上传代码包（%d 个文件，共 %s 字节），校准批次 2（修订 v6.2）\n"
        "- 目的地：241 服务器 %s（只写入这些文件；不训练、不占用 GPU、不删除任何东西）\n"
        "- 计划文件夹 a4_s2u_plan 不重传（批次 1 已上传，SHA 相同）\n"
        % (sha(R / "RESPONSE_TEXT.md"), sha(R / "REQUEST_RECORD.json"), plan_sha, len(files), format(total, ","),
           plan["remote_root"]))
token = c.approval_token(body)
text = body + c.APPROVAL_MARKER + "只回复下面这行口令本身（不加其他文字），即表示批准这一个动作：\n" + token + "\n"
assert c.approval_body(text) == body
out = STEP2 / "CAL_B2" / "APPROVAL_REQUEST_UPLOAD_BUNDLE.md"
with out.open("xb") as h:
    h.write(text.encode("utf-8"))
meta = {"requested_at_utc": datetime.now(timezone.utc).replace(microsecond=0).isoformat(), "token": token,
        "request_sha256": sha(out), "review_response_sha256": sha(R / "RESPONSE_TEXT.md"),
        "review_request_sha256": sha(R / "REQUEST_RECORD.json"), "plan_sha256": plan_sha}
with (STEP2 / "CAL_B2" / "APPROVAL_REQUEST_UPLOAD_BUNDLE.meta.json").open("xb") as h:
    h.write((json.dumps(meta, indent=1, ensure_ascii=False) + "\n").encode("utf-8"))
print(text)
print(meta)
