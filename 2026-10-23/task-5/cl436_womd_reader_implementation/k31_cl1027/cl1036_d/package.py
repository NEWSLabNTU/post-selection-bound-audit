"""CL1036 local audit. The input is the active Codex turn export through testing."""
import hashlib
import json
from pathlib import Path
import re

base = Path(__file__).resolve().parent
rec = base/"records"
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def check(key, got, want):
    print(key, "observed", got, "expected", want)
    assert got == want, key

for line in (rec/"before_run1.txt").read_text("utf-8-sig").splitlines():
    digest, path = line.split("  ")
    check(path,sha(base/path),digest)
check("step0", (rec/"step0.txt").read_text("utf-8-sig").splitlines()[-1],"STEP0 PASS")
check("acceptance", (rec/"run1_raw.txt").read_text("utf-8-sig").splitlines()[-1],"RESULT: PASS")
check("plan receipt", (base/"CLAIMS_ACCEPTANCE_CL1036.txt").read_text("utf-8-sig").splitlines()[-1],"RESULT: PASS")
for f in ("legacy_pc_r2.py","fixture.py"):
    check("carried "+f,sha(base/"candidate"/f),sha(base.parent/"candidate"/f))

items = [json.loads(s) for s in (rec/"turn_scope.jsonl").read_text("utf-8-sig").splitlines()]
rx = re.compile(r"(?i)(?:^|[\s;|&'\"/\\])(ssh|scp|sftp|rsync|ssh_once|rm|rmdir|del|erase|move|mv|ren|remove-item|move-item|clear-content|stop-process|kill|taskkill|git\s+(?:push|reset|clean)|invoke-webrequest|curl|wget)(?:\.exe)?(?:\s|$)")
matches = []
with (rec/"premises.tsv").open("x",encoding="utf8") as t:
    def row(kind, detail):
        t.write(f"{kind}\t{detail}\n")
    row("角色及报告节","本轮命令与写入底单，编号从 1 开始")
    for j,item in enumerate(items,1):
        cmd = item.get("cmd","")
        role = "背景"
        if "writes" in item or "gate_all" in cmd or "Get-FileHash" in cmd or "research-core" in cmd:
            role = "工具"
        if "step0.py" in cmd or "cl1036_gate" in cmd or "cl1027_k31_womd" in cmd:
            role = "前提 §0"
        if "candidate/accept.py run1" in cmd or "run1_raw" in cmd:
            role = "前提 §1–3"
        hit = rx.findall(cmd)
        if hit:
            matches.append((j,hit))
        print("scope",j,item["id"],role,"hits",hit,"rc",item.get("rc","patch"))
        row(role, str(j)+" "+json.dumps(item,ensure_ascii=False))
    for line in (rec/"step0.txt").read_text("utf-8-sig").splitlines():
        if re.match(r"C\d+ T5",line):
            row("前提 §0",line)
    for path in sorted((base/"candidate").glob("*.py")):
        row("前提 §1–3",str(path)+" "+sha(path))
    row("前提 §1–3","ACCEPTANCE_CL1036.md, records/before_run1.txt, records/run1_raw.txt")
    row("前提 §1–3","dev35/womdr, frozen, cl298 and PC cl162 via reader.py import roots. Harness dependencies, no signed-byte comparison.")
    row("工具","package.py, gate_all.py, turn_scope.jsonl, SHA inventory and receipt generation after capture")
    row("背景","Synthetic cohort and products generated under records/run1. Only the checked outputs support the report.")
print("captured commands",sum("cmd" in i for i in items),"patches",sum("writes" in i for i in items))
print("destructive/remote command candidates",matches,"expected manual review for each match")
print("not covered: commands after capture, implicit library I/O, argument semantics and child internals")
files = sorted(p for p in base.rglob("*") if p.is_file() and p.name not in {"package_scan.txt","PACKAGE_SHA256SUMS.txt"})
with (base/"PACKAGE_SHA256SUMS.txt").open("x",encoding="utf8") as t:
    for p in files:
        t.write(f"{sha(p)}  {p.relative_to(base).as_posix()}\n")
print("inventory files",len(files))
print("RESULT: PASS")
