"""Local audit of files under this delivery. No source or prediction inputs."""
import json,re,hashlib,difflib
import numpy as np
from pathlib import Path
base=Path(__file__).resolve().parent
rec=base/"records"
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(name,a,b):
    print(name,"observed",a,"expected",b)
    assert a==b
for name in ("pre_run","pre_r2","pre_docs"):
    for s in (rec/(name+".txt")).read_text("utf-8-sig").splitlines():
        want,p=s.split("  ")
        check(p,sha(base/p),want)
for name in ("S0_RAW","BASIS_RAW","PC_RAW","PC_R2_RAW","DOCS_RAW"):
    check(name,(rec/(name+".txt")).read_text("utf-8-sig").splitlines()[-1],("R2 " if name=="PC_R2_RAW" else "")+"RESULT: PASS")
for f in ("reader","check_docs"):
    a,b=[(base/"candidate"/(f+s+".py")).read_text("utf-8-sig").splitlines(True) for s in ("","_r2")]
    (rec/(f+".diff")).open("x",encoding="utf8").writelines(difflib.unified_diff(a,b,fromfile=f,tofile=f+"_r2"))
doc=json.loads((rec/"try2/missing/main.json").read_bytes())
for name in ("E","H","Hdel","W","R2","holdout_R2"):
    print("bootstrap median support",name,doc["summary"].get(name))
M=np.random.default_rng(20261115).integers(0,21,(2000,21))
print("draws omitting only L>=2 scene",int(np.sum((M!=0).all(axis=1))))
print("warning context: items18 median loop, only first scene permits L>=2; diagnostic only")
rx=re.compile(r"(?i)(?:^|[\s;|&'\"])(ssh|scp|rsync|rm|rmdir|del|move|mv|remove-item|move-item|clear-content|stop-process|kill|git\s+(?:push|reset|clean)|curl|wget)(?:\.exe)?(?:\s|$)")
seen=[]
with (rec/"premises.tsv").open("x",encoding="utf8") as file:
    def row(role,description):
        print(role,description,sep="\t",file=file)
    for log in ("scope0.jsonl","scope87.jsonl"):
        records=(rec/log).read_text("utf-8-sig").splitlines()
        check(log+" complete ids",len(set(json.loads(x)["id"] for x in records)),len(records))
        for i,text in enumerate(records,1):
            data=json.loads(text)
            cmd=data.get("cmd","")
            hits=rx.findall(cmd)
            if hits:seen.append((log,i,hits))
            role="背景"
            if "writes" in data or "Get-FileHash" in cmd or "gate_all.py" in cmd:role="工具"
            if any(sub in cmd for sub in ("CL1084","CL1087","step0","s0pre_fetch133","s0_meta","CL1076")):role="前提 §0"
            if any(sub in cmd for sub in ("check_pc","S0_RAW","PC_RAW","PC_R2_RAW","check_s0","input_basis","check_docs")):role="前提 §1"
            if any(sub in cmd for sub in ("formal_presign","adapt.sh","build_native","BASIS_RAW")):role="前提 §2"
            row(role,log+":"+str(i)+" "+text)
            print(log,i,"hits",hits,"rc",data.get("rc","edit"))
    for docname in ["ACCEPTANCE_CL1084_r2.md","INPUTS_E7_DENSE.md","CANDIDATE_READER_AMENDMENT_K31_r2.md","CONTROL_E9_r2.md"]:
        for s in (base/docname).read_text("utf-8-sig").splitlines():
            if re.match(r"C\d+ \| ",s):row("前提 §1–2",docname+" "+s)
    for line in (rec/"step0.txt").read_text("utf-8-sig").splitlines():
        if re.match(r"C\d+ T5",line):row("前提 §0",line)
    row("前提 §1","candidate/ledger.py, reader_r2.py, check_pc_r2.py invokes check_pc.py. Full inputs under records/try1 and try2 are synthetic.")
    row("前提 §1","check_s0.py: 133 s0_meta and s0_rows in CL1087 for seeds 06-08, fetch133 receipts lines 26–37 recorded in step0.txt, native/windows and cache/WINDOWS in BASIS_RAW.")
    row("前提 §1","dev35 cl298 numeric kernels, frozen statistics_core, womdr.common/draws/items18, local PC only. External cl162 not imported by this reader.")
    row("工具","scope export, package.py, report, SHA and gate receipts after capture. Tool and library internals not traced.")
print("remote or destructive command candidates",seen,"expected []")
files=sorted(p for p in base.rglob("*") if p.is_file() and p.name not in ("package_scan.txt","PACKAGE_SHA256SUMS.txt"))
with (base/"PACKAGE_SHA256SUMS.txt").open("x",encoding="utf8") as f:
    for p in files:f.write(sha(p)+"  "+p.relative_to(base).as_posix()+"\n")
print("inventory",len(files))
print("RESULT: PASS")
