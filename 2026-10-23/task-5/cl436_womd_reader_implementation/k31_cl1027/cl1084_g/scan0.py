from pathlib import Path
import json,re
here=Path(__file__).resolve().parent/"records"
rows=(here/"scope0.jsonl").read_text(encoding="utf-8-sig").splitlines()
rx=re.compile(r"(?i)(?:^|[\s;|&'\"])(ssh|scp|rm|rmdir|del|move|mv|remove-item|move-item|clear-content|stop-process|kill|git\s+(?:push|reset|clean)|curl|wget)(?:\.exe)?(?:\s|$)")
for n,row in enumerate(rows,1):
    item=json.loads(row)
    cmd=item.get("cmd","")
    role="工具" if "writes" in item or "SKILL.md" in cmd else "背景"
    if any(t in cmd for t in ("step0","CL1084","s0pre_fetch133","s0_meta","CL1076","fetch133_s0_rows","DISCIPLINE")):
        role="前提 §0"
    print(n,role, "observed",rx.findall(cmd),"expected []",row)
for s in (here/"step0.txt").read_text("utf-8-sig").splitlines():
    if re.match(r"C\d+ T5",s):
        print("前提 §0 引用核对",s)
print("Scope: Codex commands and edits up to first turn export, excluding later documentation and scanner, implicit file reads and child internals.")
