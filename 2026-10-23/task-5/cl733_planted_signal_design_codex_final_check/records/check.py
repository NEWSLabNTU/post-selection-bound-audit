"""Audit named documents only. No pipeline imports or directory discovery."""
from pathlib import Path
from hashlib import sha256
from difflib import unified_diff
import re

records = Path(__file__).resolve().parent
task, root = records.parent, records.parent.parent
dispatch = task / "DISPATCH_CL733_CODEX_FINAL_CHECK_PLANTED_SIGNAL_DESIGN.md"
def read(p):
    return p.read_text(encoding="utf-8-sig")
def digest(p):
    return sha256(p.read_bytes()).hexdigest()
def manifest(p):
    return {k:(root / name,h) for k,name,h in re.findall(r"^(C\d+) \| sha \| T5\\([^|]+?) \| ([0-9a-f]{64})$",read(p),re.M)}
def body(p):
    return read(p).partition("```claims")[0].splitlines()

new = manifest(dispatch)
with (records/"identity.txt").open("x",encoding="utf-8") as out:
    assert len(new)==10
    for k,(p,h) in new.items():
        got=digest(p)
        print(k,p.relative_to(root),h,got,file=out,flush=True)
        assert h==got
    for p,r in [(dispatch,task/("CLAIMS_"+dispatch.stem+".txt"))]+[(new[k][0],new[v][0]) for k,v in [("C01","C08"),("C06","C09"),("C07","C10")]]:
        rows=read(r).splitlines()
        print(p.name,r.name,rows[1],rows[-1],file=out,flush=True)
        assert rows[1]=="draft sha256 after fill: "+digest(p) and rows[-1]=="RESULT: PASS"
prior=manifest(new["C05"][0])
first=manifest(prior["C05"][0])
allowed=dict((p,h) for group in [first,prior,new] for p,h in group.values())
with (records/"revision.txt").open("x",encoding="utf-8") as out:
    for k in ["C06","C07","C01"]:
        p=new[k][0]
        print(f"\nDOCUMENT {p.name}",file=out)
        if k!="C01":
            prev=prior[k][0]
            assert digest(prev)==allowed[prev]
            print(*unified_diff(body(prev),body(p),prev.name,p.name,lineterm=""),sep="\n",file=out)
        for i,s in enumerate(body(p),1):
            print(f"{p.name}:{i} {s}",file=out)
        for row in read(p).splitlines():
            fields=row.split(" | ",3)
            if len(fields)!=4 or not re.fullmatch("[A-Z]+[0-9]+",fields[0]):
                continue
            tag,kind,name,expected=fields
            src=root / name.removeprefix("T5\\")
            if src not in allowed:
                print(tag,"OUTSIDE",name,file=out)
                continue
            assert digest(src)==allowed[src]
            if kind=="sha":
                observed=digest(src)
                ok=observed==expected
            elif kind in ("line","ruling"):
                n,target=expected.split(" | contains ",1)
                observed=read(src).splitlines()[int(n)-1]
                ok=target.strip('"').replace(r"\|","|") in observed
            else:
                print(tag,"UNVERIFIED",row,file=out)
                continue
            print(tag,"MATCH" if ok else "DIFFERENCE",name,expected,observed,file=out)
    print("CL731 REVIEW",new["C03"][0].name,read(new["C03"][0]),file=out)
