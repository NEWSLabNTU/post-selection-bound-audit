"""Coverage only. The scientific clauses need human signoff."""
from pathlib import Path
import sys
root=Path(__file__).resolve().parents[1]
names=["INPUTS_E7_DENSE.md","CANDIDATE_READER_AMENDMENT_K31_r2.md","CONTROL_E9_r2.md"]
groups=(["L06","L07","L08","MENU","CACHE","HIST","FOLD","SOURCE","GATE","TRAIN","MOVE","AUX","BIND"],
        ["R1-"+str(i) for i in range(1,8)],
        ["PLANT","ORACLE","BREAK","FAULT","CHAIN","MISSING"])
for name,ids in zip(names,groups):
    body=(root/name).read_text("utf-8-sig").split("```claims")[0]
    def validate(b):
        for key in ids:
            rows=[x for x in b.splitlines() if x.startswith("| "+key+" |")]
            assert len(rows)==1,key
            cells=rows[0].split("|")[2:-1]
            assert len(cells)>=(5 if name==names[0] else 1) and all(c.strip() for c in cells),key
    validate(body)
    print(name,"observed",len(ids),"required",ids)
    for key in ids:
        try:validate(body.replace("| "+key+" |","| OMIT |",1))
        except AssertionError as e:assert str(e)==key
        else:raise AssertionError("accepted missing "+key)
    print(name,"single omissions caught",len(ids),"expected",len(ids))
print("RESULT: PASS")
