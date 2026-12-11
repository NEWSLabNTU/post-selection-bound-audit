"""Capture actual role receipts and stop files before each disposable fixture is removed."""
import argparse
import json
import os
from pathlib import Path
import tempfile
from unittest.mock import patch

import acceptance
from fixture import A, T
from cl286_constructed import Checks

def verify(case, run, base, C, rows):
    pre=case in ("manifest","config","import","shadow import","cross unknown")
    first=case=="h5 identity"
    desc=case in ("four","three","boundary four")
    wanted=[] if pre else ["A1"] if first else ["A1","A2","A3","B1","C1"]
    text=(run/"STOP_REPORT_CL286.md").read_text(encoding="utf-8")
    receipts=json.loads(text.split("\n\n")[-1])
    C.eq(case+" ordered role receipts",[r["role"] for r in receipts],wanted)
    draft=sorted(p.name.split(".")[0] for p in run.glob("*.draft.json"))
    actual=sorted(p.name.split(".")[0] for p in run.glob("*.actual.json"))
    C.eq(case+" durable drafts and actuals",[draft,actual],[sorted(wanted)]*2)
    for row in receipts:
        rr=json.loads((run/(row["role"]+".actual.json")).read_text())
        C.eq(case+" stop values agree with durable "+row["role"],row,{k:rr.get(k) for k in row})
    observed=[(r["opens"],r["gets"],r["closes"],r["status"]) for r in receipts]
    expected=[(1,6,1,"completed")]*3+[(1,7,1,"completed"),(0,0,0,"stopped") if desc else (1,7,1,"completed")]
    if pre:
        expected=[]
    if first:
        expected=[(1,0,1,"stopped")]
    C.eq(case+" actual open/get/close/status per role",observed,expected)
    events=(base/"events.txt").read_text().splitlines() if (base/"events.txt").is_file() else []
    C.eq(case+" factory event totals",[events.count("open"),sum(e.startswith("get ") for e in events),events.count("close")],
         [sum(row[i] for row in expected) for i in range(3)])
    nopen=0
    for event in events:
        if event=="open":
            assert nopen==0
            nopen+=1
        if event.startswith("get "):
            assert nopen==1
        if event=="close":
            assert nopen==1
            nopen-=1
    C.eq(case+" ordered opens/gets/closes, no handle left",nopen,0)
    C.eq(case+" fully stopped before renderer",(run/"REPORT_CL286.md").exists(),False)
    folder=base/"data/N2"/A.SEEDS[0]/"0"
    if pre or first or desc or case.startswith("cross"):
        C.eq(case+" no forbidden quantile staging",any((folder/n).exists() for n in ("staging","out","authorized-out")),False)
    else:
        C.eq(case+" permitted staging only",[(folder/n).is_dir() for n in ("staging","out")],[True,False])
    rows.append(dict(case=case,stage=text.split("\n\n")[1],reason=text.split("\n\n")[2],ordered_access=receipts,
                     official_output=(folder/"out").exists(),staging=(folder/"staging").exists()))

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("dest",type=Path)
    parser.add_argument("cases",nargs="+")
    opt=parser.parse_args()
    opt.dest.mkdir(parents=True,exist_ok=True)
    checks=Checks()
    records=[]
    real=T.run_truth_stage
    for case in opt.cases:
        start=len(checks.items)
        with tempfile.TemporaryDirectory(dir=opt.dest) as tmp:
            base=Path(tmp)/"case"
            def wrapped(auth,run,*args,**kwargs):
                try:
                    return real(auth,run,*args,**kwargs)
                except Exception:
                    verify(case,run,base,checks,records)
                    raise
            with patch.object(T,"run_truth_stage",wrapped):
                acceptance.whole(checks,base,case)
        for item in checks.items[start:]:
            item["case"]=case
        assert all(item["ok"] for item in checks.items)
    (opt.dest/"results.json").write_text(json.dumps(dict(passed=True,checks=checks.items,records=records,exceptions=[]),indent=2),encoding="utf-8")

if __name__=="__main__":
    main()
