"""Package the supplement 04 readback. This reads saved receipts; no gates or probes are rerun."""
from pathlib import Path
from collections import Counter, defaultdict
import difflib
import hashlib
import json
import re

here = Path(__file__).resolve().parents[1]
root = here.parent.parent
old = here.parent/"r2"
rec = here/"records"
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,s):
    with p.open("x", encoding="utf-8") as f:
        f.write(s)
def lines(p):
    return p.read_text(encoding="utf-8-sig").splitlines()

parts = {"review_rules.py":"F4 逐数覆盖、点名清单校验和缺项回显；数值在正文中的匹配共用字形归一，方向和舍入仍使用原算法。",
         "commit_gate.py":"沿用 r2 提交入口。","gate_all.py":"沿用统一入口及冻结件身份核对。",
         "new_folder.py":"沿用目录创建与取号。","mutation_probe.py":"沿用故障注入。","probe_example.py":"沿用合成示例。",
         "README_v6.md":"更新 P2、nonvalue 语法、示例和本轮 A3/C2 实测表。"}
notes=["# r2 → r3 修订说明","","|生产文件|r2 SHA-256|r3 SHA-256|差异与原因|","|---|---|---|---|"]
diff=[]
for name,reason in parts.items():
    a,b=old/name,here/name
    notes.append(f"|{name}|{sha(a)}|{sha(b)}|{reason}|")
    diff.extend(difflib.unified_diff(a.read_text(encoding="utf-8").splitlines(keepends=True),
                                     b.read_text(encoding="utf-8").splitlines(keepends=True),
                                     fromfile="r2/"+name,tofile="r3/"+name))
notes+=["","完整生产文件差异在 records/production.diff。验收入口沿用 r2：properties.py 只迁移 C3 的五个声明；check_b.py 中受测版本的报告标记从 r2 更新为 r3；新增 check_c.py。迁移逐例见 records/c3_migrations.tsv。"]
write(here/"REVISION_NOTES.md","\n".join(notes)+"\n")
write(rec/"production.diff","".join(diff))
for base,filename in ((here.parent,"REPORT_CL958.md"),(old,"REPORT_CL958_R2.md")):
    count=0
    for cid,rel,expected in re.findall(r"(?m)^(C\d+) \| sha \| T5\\([^|\n]+?) \| ([0-9a-f]{64})$",(base/filename).read_text(encoding="utf-8")):
        actual=sha(root/rel)
        print(filename,cid,rel,"observed",actual,"expected",expected)
        if actual!=expected:
            raise ValueError("original delivered bytes mismatch")
        count+=1
    print(filename,"bound identities matched",count)
plan=here/"ACCEPTANCE_PLAN_R3.md"
pre=(rec/"PRE_RUN.txt").read_text(encoding="utf-8")
expected=re.search(r"ACCEPTANCE_PLAN_R3.md ([0-9a-f]{64})",pre)[1]
print("plan observed",sha(plan),"expected",expected)
assert sha(plan)==expected
for p in sorted((here/"selftest_v6").glob("*.py")):
    print("script",p.name,sha(p))
a,b,c=[lines(rec/n) for n in ("accept_supp02.txt","b_results.txt","c_results.txt")]
print("completion",a[-1],b[-1],c[-1],sep="\n")
short=[s for s in a if s.startswith(("v5 script","v6 script","A1 legacy","A2 bad","A2 corrected","A3 ","A6 bad","A6 plan","A4 input","A4 population","P7 ","P8 ","identity_check","reference_check","A1 through")) or ("extra flags [" in s and "extra flags []" not in s)]
write(here/"selftest_v6/RESULTS.txt","\n".join(short+b+c)+"\n")
transcript=Path(r"C:\Users\12254\.codex\sessions\2026\12\05\rollout-2026-12-05T11-41-37-01a2444b-0660-7dc0-9509-f69c04f38bf0.jsonl")
calls=[]
active=False
for raw in transcript.open(encoding="utf-8"):
    e=json.loads(raw); p=e.get("payload",{})
    if e.get("type")!="response_item":
        continue
    if p.get("role")=="user" and "SUPPLEMENT_04_CL958_PER_NUMBER.md" in str(p.get("content","")):
        active=True
    if active and p.get("type") in ("function_call","custom_tool_call"):
        calls.append({"ordinal":e["ordinal"],"time":e.get("timestamp"),**{k:p[k] for k in
                       ("name","call_id","input","arguments") if k in p}})
write(rec/"codex_calls.jsonl","".join(json.dumps(c,ensure_ascii=False)+"\n" for c in calls))
pattern=re.compile(r"\b(?:rm|rmdir|del|Remove-Item|Move-Item|unlink|rmtree|ssh|scp)\b|git\s+(?:push|reset)",re.I)
mentions=[f'{call["ordinal"]}\t{line}' for call in calls for line in str(call.get("input",call.get("arguments",""))).splitlines() if pattern.search(line)]
write(rec/"destructive_mentions.txt","\n".join(mentions)+"\n")
print("Codex scan",len(calls),"outer calls",calls[0]["ordinal"],"to",calls[-1]["ordinal"],"text mentions",len(mentions))
print("subagent invocations",[call["ordinal"] for call in calls if call["name"]=="spawn_agent"])
prem=["role\tstatement\tpath","前提\t1\t补充 04、对应 PASS 回执、负责人裁定、u8/u9 本件及其 r2 PASS 回执；records/step0.txt",
      "前提\t1\t先前两份报告绑定的字节及此次复算见 records/closeout.txt",
      "前提\t2\tACCEPTANCE_PLAN_R3.md, records/PRE_RUN.txt, records/accept_supp02.txt, records/b_results.txt",
      "前提\t3\trecords/c_results.txt, records/c2_counts.tsv, records/c3_migrations.tsv, records/a3_rows.json",
      "背景\t2\t首版、r2 的 A3 逐句原始记录及补充 01–03；上轮 A4 整文件副本",
      "工具\t2,3\t原版 Bash 自测、运行于 PC 的 Python、selftest_v6 下检查和包装脚本"]
prem.extend("前提\t1,2,3\t"+n for n in parts)
prem.extend("前提\t2\t"+s for s in a if s.startswith("A4 input "))
bindings=defaultdict(set)
for pattern in ("a2_*.txt","a3_C*.txt","a4_*.txt","a6_*.txt","b3_real.txt","b4_*.txt","c1_*.txt"):
    for log in rec.glob(pattern):
        for ln in lines(log):
            m=re.match(r"^C\d+ (?:sha|exec|line|ruling|time|count|output) (.+?) (?:expected |regex )",ln)
            if m:
                bindings[m[1]].add(log.name)
prem.extend("前提\t2,3\t"+path+" <- "+", ".join(sorted(files)) for path,files in sorted(bindings.items()))
write(rec/"premises.tsv","\n".join(prem)+"\n")

