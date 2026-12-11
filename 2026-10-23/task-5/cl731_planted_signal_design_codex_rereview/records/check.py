from pathlib import Path
from hashlib import sha256
import re
import difflib

records = Path(__file__).resolve().parent
task = records.parent
root = task.parent
dispatch = task / "DISPATCH_CL731_CODEX_REREVIEW_PLANTED_SIGNAL_DESIGN.md"
def read(path):
    return path.read_text(encoding="utf-8-sig")
def manifest(path):
    return {k:(root/p,h) for k,p,h in re.findall(r"^(C\d+) \| sha \| T5\\([^|]+?) \| ([0-9a-f]{64})$",read(path),re.M)}
def digest(path):
    return sha256(path.read_bytes()).hexdigest()
def body(path):
    return read(path).partition("```claims")[0].splitlines()

with (records/"bindings.txt").open("x",encoding="utf-8") as log:
    new = manifest(dispatch)
    for key,(p,h) in new.items():
        got = digest(p)
        print(key,p.relative_to(root),h,got,file=log,flush=True)
        assert got == h
    old = manifest(new["C05"][0])
    assert len(new)==18 and len(old)==39
    for key,(p,h) in old.items():
        got = digest(p)
        print("previous",key,p.relative_to(root),h,got,file=log,flush=True)
        assert got == h
    for doc,rec in [(dispatch,task/("CLAIMS_"+dispatch.stem+".txt"))]+[(new[k][0],new[r][0]) for k,r in [("C06","C09"),("C07","C10"),("C08","C11"),("C01","C12")]]:
        lines=read(rec).splitlines()
        print(doc.name,rec.name,lines[1],lines[-1],file=log,flush=True)
        assert lines[1]=="draft sha256 after fill: "+digest(doc) and lines[-1]=="RESULT: PASS"

allowed={p for p,_ in [*old.values(),*new.values()]}
with (records/"revision_evidence.txt").open("x",encoding="utf-8") as log:
    for k in ["C06","C07","C08","C01"]:
        p=new[k][0]
        if k in ["C06","C07"]:
            prior=old["C01" if k=="C06" else "C02"][0]
            print(*difflib.unified_diff(body(prior),body(p),prior.name,p.name,lineterm=""),sep="\n",file=log)
        for i,s in enumerate(body(p),1):
            print(f"{p.name}:{i} {s}",file=log)
        for line in read(p).splitlines():
            fields=line.split(" | ",3)
            if len(fields)!=4 or not re.fullmatch(r"[A-Z]+\d+",fields[0]):
                continue
            tag,kind,target,expected=fields
            path=root/target.removeprefix("T5\\")
            if path not in allowed:
                print(tag,"OUTSIDE direct-read scope",target,file=log)
                continue
            if kind=="sha":
                observed=digest(path)
                ok=observed==expected
            elif kind in ("line","ruling"):
                n,needle=expected.split(" | contains ",1)
                observed=read(path).splitlines()[int(n)-1]
                ok=needle.strip('"').replace(r"\|","|") in observed
            elif kind=="output":
                pat,count=expected.removeprefix("regex ").rsplit(" | exactly ",1)
                hits=[s for s in read(path).splitlines() if re.search(pat,s)]
                observed=repr(hits)
                ok=len(hits)==int(count)
            elif kind=="count":
                observed=str(int(path.is_file()))
                ok=observed==expected
            else:
                print(tag,"UNASSESSED",line,file=log)
                continue
            print(tag,"MATCH" if ok else "CHECK",target,expected,observed,file=log)
