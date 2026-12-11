"""Compile the revision's saved observations, source differences, and scoped Codex tool index."""
import collections
import difflib
import hashlib
import json
from pathlib import Path
import re

here=Path(__file__).resolve().parents[1]
old=here.parent
root=old.parent
rec=here/"records"
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def new(p,s):
    with p.open("x",encoding="utf-8") as f:
        f.write(s)
names=["new_folder.py","review_rules.py","commit_gate.py","gate_all.py","mutation_probe.py","probe_example.py","README_v6.md"]
reasons=["F1 replaces the removable lock with exclusive target mkdir and number readback; default T5 is adjusted for r2.",
         "F2 limits P3 on headings and the specified owner phrases. F3 parses nonacceptance, prints its reason, and applies it only to the first P11 requirement.",
         "F3 excludes nonacceptance from the legacy code-assertion exemption.",
         "Locate the existing checkers in T5 from one additional nesting level.",
         "Unchanged mutation template.","Unchanged synthetic example.",
         "Documents F1–F3, revised paths, B2 measurements and readback limitations."]
diff=[]
note=["# CL958 v6 r2 修订说明","",
      "补充 03 指定的三处修订在本目录交付。下表列出每个生产文件的前后身份；完整文本差异在 records/production.diff。", "",
      "|文件|原版 SHA-256|修订版 SHA-256|原因|","|---|---|---|---|"]
for name,reason in zip(names,reasons):
    src,dst=old/name,here/name
    note.append(f"|{name}|{sha(src)}|{sha(dst)}|{reason}|")
    diff.extend(difflib.unified_diff(src.read_text(encoding="utf-8").splitlines(keepends=True),
        dst.read_text(encoding="utf-8").splitlines(keepends=True),fromfile="v6/"+name,tofile="r2/"+name))
note+=["","A1–A7 保留首版判据；common.py、legacy.py 适配目录层级，corpus.py 的 A4 输入取首版已交付的十份全文副本。其余原测试入口、properties.py、补充 02 的包装器沿用。B1–B4 在 check_b.py；另见验收计划。"]
new(here/"REVISION_NOTES.md","\n".join(note)+"\n")
new(rec/"production.diff","".join(diff))
original_report=old/"REPORT_CL958.md"
for cid,path,expected in re.findall(r"(?m)^(C\d+) \| sha \| T5\\([^|\n]+?) \| ([a-f0-9]{64})$",original_report.read_text(encoding="utf-8")):
    actual=sha(root/path)
    print("Original delivered",cid,path,"observed",actual,"expected",expected)
    if actual!=expected:
        raise ValueError("original delivered file differs: "+cid)
plan=here/"ACCEPTANCE_PLAN_R2.md"
pre=(rec/"PRE_RUN.txt").read_text(encoding="utf-8")
expected=re.search(r"ACCEPTANCE_PLAN_R2.md ([0-9a-f]{64})",pre)[1]
print("Postrun plan",sha(plan),"expected",expected)
assert sha(plan)==expected
for path in sorted((here/"selftest_v6").glob("*.py")):
    print("Tool",path.name,sha(path))
a=(rec/"accept_supp02.txt").read_text(encoding="utf-8").splitlines()
b=(rec/"b_results.txt").read_text(encoding="utf-8-sig").splitlines()
print("A completion",a[-1],"B completion",b[-1])
summary=[s for s in a if s.startswith(("v5 script","v6 script","A1 legacy","A2 bad","A2 corrected","A3 ",
    "A6 bad","A6 plan","A4 input","A4 population","P7 ","P8 ","identity_check","reference_check","A1 through"))
    or ("extra flags [" in s and "extra flags []" not in s)]
new(here/"selftest_v6/RESULTS.txt","\n".join(summary)+"\n\n"+"\n".join(b)+"\n")
transcript=Path(r"C:\Users\12254\.codex\sessions\2026\12\05\rollout-2026-12-05T11-41-37-01a2444b-0660-7dc0-9509-f69c04f38bf0.jsonl")
active=False
calls=[]
with transcript.open(encoding="utf-8") as session:
    for line in session:
        event=json.loads(line)
        p=event.get("payload",{})
        if event.get("type")!="response_item":
            continue
        if p.get("role")=="user" and "SUPPLEMENT_03_CL958_V6_REVISION.md" in str(p.get("content","")):
            active=True
        if active and p.get("type") in ("custom_tool_call","function_call"):
            calls.append({"ordinal":event["ordinal"],"time":event.get("timestamp"),**{k:p[k] for k in
                ("name","call_id","input","arguments") if k in p}})
new(rec/"codex_calls.jsonl","".join(json.dumps(c,ensure_ascii=False)+"\n" for c in calls))
terms=re.compile(r"\b(?:rm|rmdir|del|Remove-Item|Move-Item|unlink|rmtree|ssh|scp)\b|git\s+(?:push|reset)",re.I)
mentions=[f'{c["ordinal"]}\t{s}' for c in calls for s in str(c.get("input",c.get("arguments",""))).splitlines() if terms.search(s)]
new(rec/"destructive_mentions.txt","\n".join(mentions)+"\n")
print("Codex scan",len(calls),"outer calls; ordinal bounds",calls[0]["ordinal"],calls[-1]["ordinal"],"destructive/remote text mentions",len(mentions))
print("Subagent invocations",[c["name"] for c in calls if c["name"]=="spawn_agent"])
premises=["role\tstatement\tpath","前提\t1\trecords/step0_r2.txt; SUPPLEMENT_03_CL958_V6_REVISION.md; its PASS receipt; original v6 report and CL960 final review",
          "前提\t1\t原目录 REPORT_CL958.md 绑定的文件见本脚本输出的 Original delivered 行",
          "前提\t2\tACCEPTANCE_PLAN_R2.md; records/PRE_RUN.txt; records/accept_supp02.txt; records/a1_v5.txt; records/a1_v6.txt",
          "前提\t3\trecords/b_results.txt; records/b2_counts.tsv; records/b2_changes.json; records/b4_delta.json; records/a3_cost_r2.tsv",
          "背景\t1\t原版逐句处置表、设备端旧取号记录、独立派发检查和本会话此前两次停点",
          "工具\t2,3\t原版 A1 Bash 脚本及本机 Python，补充 02 包装器；r2/selftest_v6 下检查脚本",
          "工具\t1\tr2/selftest_v6/closeout.py 汇总已保存的输出；Codex 调用快照和命令字词扫描不是系统调用跟踪"]
for name in names:
    premises.append("前提\t1,2,3\t"+name)
for line in a:
    if line.startswith("A4 input "):
        premises.append("前提\t2\t"+line)
bindings=collections.defaultdict(set)
for pattern in ("a2_*.txt","a3_C*.txt","a4_*.txt","a6_*.txt","b3_real.txt","b4_*.txt"):
    for log in rec.glob(pattern):
        for ln in log.read_text(encoding="utf-8").splitlines():
            m=re.match(r"^C\d+ (?:sha|exec|line|ruling|time|count|output) (.+?) (?:expected |regex )",ln)
            if m:
                bindings[m[1]].add(log.name)
premises+=["前提\t2,3\t"+k+" <- "+", ".join(sorted(v)) for k,v in sorted(bindings.items())]
new(rec/"premises.tsv","\n".join(premises)+"\n")

