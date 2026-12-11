from pathlib import Path
import hashlib
import re

here = Path(__file__).resolve().parents[1]
root = here.parent.parent
records = here/"records"
records.mkdir(exist_ok=True)
dispatch = root/"cl960_gate_cl958_v6/SUPPLEMENT_04_CL958_PER_NUMBER.md"
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
with (records/"step0.txt").open("x",encoding="utf-8") as log:
    def check(key,got,want):
        print(key,"observed",got,"expected",want,file=log,flush=True)
        if got!=want:
            raise ValueError(key)
    receipt = dispatch.with_name("CLAIMS_"+dispatch.stem+".txt").read_text(encoding="utf-8").splitlines()
    check("dispatch",sha(dispatch),"45c8e4838367f742948cf6774da848be65cbde473aea47f1ea3fe46f82be47f2")
    check("receipt",receipt[-1],"RESULT: PASS")
    check("receipt digest",receipt[1].split()[-1],sha(dispatch))
    for row in dispatch.read_text(encoding="utf-8").splitlines():
        if not re.match(r"^C\d+ \| ",row):
            continue
        cid,kind,name,*fields=row.split(" | ")
        path=root/name[3:]
        if kind in ("sha","exec"):
            check(cid,sha(path),fields[0])
        elif kind in ("line","ruling"):
            want=re.fullmatch('contains "(.*)"',fields[1])[1]
            check(cid,want in path.read_text(encoding="utf-8").splitlines()[int(fields[0])-1],True)
        else:
            pattern=re.compile(fields[0][6:])
            check(cid,sum(bool(pattern.search(s)) for s in path.read_text(encoding="utf-8").splitlines()),int(fields[1].split()[1]))
    for gen,report in [(here.parent/'r2','REPORT_CL958_R2.md'),(here.parent,'REPORT_CL958.md')]:
        for cid,name,want in re.findall(r"(?m)^(C\d+) \| sha \| T5\\([^|\n]+?) \| ([0-9a-f]{64})$",(gen/report).read_text(encoding="utf-8")):
            check(report+" "+cid,sha(root/name),want)
print("Step 0 passed")

