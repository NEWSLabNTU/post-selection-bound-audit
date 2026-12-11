"""Index saved CL958 evidence. No acceptance test or real-root allocation is rerun."""
from pathlib import Path
from collections import Counter, defaultdict
import hashlib
import json
import re

here = Path(__file__).resolve().parents[1]
root, records = here.parent, here/"records"
transcript = Path(r"C:\Users\12254\.codex\sessions\2026\12\05\rollout-2026-12-05T11-41-37-01a2444b-0660-7dc0-9509-f69c04f38bf0.jsonl")
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def store(path,body):
    with path.open("x",encoding="utf-8") as f:
        f.write(body)
def get(name):
    return (records/name).read_text(encoding="utf-8")
results = get("accept_supp02.txt").splitlines()
calls = []
with transcript.open(encoding="utf-8") as source:
    for line in source:
        event = json.loads(line)
        p = event.get("payload",{})
        if event.get("type")=="response_item" and p.get("type") in ("function_call","custom_tool_call"):
            calls.append({"ordinal":event.get("ordinal"),"time":event.get("timestamp"),
                          **{k:p[k] for k in ("call_id","name","arguments","input") if k in p}})
store(records/"codex_call_scan.jsonl","".join(json.dumps(c,ensure_ascii=False)+"\n" for c in calls))
print("chat source",transcript,"calls by tool",dict(Counter(c["name"] for c in calls)),"last ordinal",calls[-1]["ordinal"])
print("subagent calls",[c["ordinal"] for c in calls if "spawn_agent" in c["name"]])
indicator = re.compile(r"\b(?:rm|rmdir|del|Remove-Item|Move-Item|Start-Process|ssh|scp|unlink|rmtree)\b|git\s+(?:push|reset)",re.I)
hits = []
for c in calls:
    for line in str(c.get("input",c.get("arguments",""))).splitlines():
        if indicator.search(line):
            hits.append(f'{c["ordinal"]}\t{c["name"]}\t{line}')
store(records/"codex_command_mentions.txt","\n".join(hits)+"\n")
print("destructive/remote text mentions",len(hits),"(includes code creation and quoted text; see raw calls)")
print("post-run input sha readback, original pre-run identities")
listed = []
for line in get("step0.txt").splitlines():
    m = re.match(r"^(C\d+) (.*?) \| observed \w+ \| expected ([0-9a-f]{64})$",line)
    if m:
        path = root/m[2]
        actual = digest(path)
        print(m[1],m[2],"observed",actual,"expected",m[3])
        if actual != m[3]:
            raise ValueError("bound input changed")
        listed.append(("前提","1,2",m[2]))
print("bound files checked",len(listed),"expected 19")
assert len(listed)==19
# Source paths actually echoed by the bound commit gates. Stored reports are the
# evidence; observed path strings do not authorize the scanner to open these files.
bindings = defaultdict(set)
for prefix in ("a2_","a3_C","a4_","a6_"):
    for log in records.glob(prefix+"*.txt"):
        if log.name in ("a3_cost.txt",):
            continue
        for line in log.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^C\d+ (?:sha|exec|line|ruling|time|output|count) (.+?) (?:expected |regex )",line)
            if m:
                bindings[m[1]].add(log.name)
for path, logs in sorted(bindings.items()):
    listed.append(("前提","2,3,4（相应语料原有声明）",path+" <- "+", ".join(sorted(logs))))
for r in results:
    if r.startswith("A4 input "):
        listed.append(("前提","4",r))
for name in ("accept_supp02.txt","a3_dispositions.tsv","a3_cost.txt","a1_v5.txt","a1_v6.txt","a5_frozen_ok.txt","a5_real_number.txt"):
    listed.append(("前提","2,3,4","records/"+name))
for p in sorted((here/"selftest_v6").glob("*.py")):
    listed.append(("工具","2,3,4","selftest_v6/"+p.name))
for p in sorted(here.glob("*.py")):
    listed.append(("前提","2,3,4","交付实现 "+p.name))
listed.extend([("前提","1","补充 01、02 与各自绑定本次字节的 PASS 回执"),
               ("前提","1,2","ACCEPTANCE_PLAN.md；records/supp02_pre_run.txt"),
               ("背景","1","STOP_CL958_A1_BASH.md；records/step0.txt；records/a1_scope.txt；两份 bash 原始响应"),
               ("工具","1,2","本会话 Codex 工具记录；Git Bash；Windows Python；自测工作副本的 Bash、T5_ROOT 转换与原版脚本"),
               ("背景","1","research-core/SKILL.md；CL955 提案和 CL910 冻结件已知缺陷说明")])
store(records/"premises.tsv","role\tstatement\tfile or record\n"+"\n".join("\t".join(x) for x in listed)+"\n")
chosen = [s for s in results if (s.startswith(("v5 script","v6 script","A1 legacy","A2 ","A6 ","P7 ","P8 ","A3 ","A4 input","A4 population","identity_check","reference_check","A1 through"))
          or "extra flags [" in s and "extra flags []" not in s)]
store(here/"selftest_v6/RESULTS.txt","A1–A7: full transcript ../records/accept_supp02.txt\n"+"\n".join(chosen)+
      "\nA3 editorial classification (no threshold)\n"+get("a3_cost.txt"))
print("acceptance last line observed",results[-1],"expected A1 through A7 complete")
print("post-run plan and check script identities:")
for name in ("ACCEPTANCE_PLAN.md","selftest_v6/accept.py","selftest_v6/common.py","selftest_v6/corpus.py",
             "selftest_v6/legacy.py","selftest_v6/properties.py","selftest_v6/accept_supp02.py"):
    print(digest(here/name),name)

