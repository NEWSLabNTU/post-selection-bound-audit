"""P5 for supplement 02. Read the inventory and five emitted CSVs."""
import csv
from pathlib import Path
import re
import sys

OUT=Path(__file__).resolve().parents[2]
GUARD=re.compile(r"sealed|封存|truth|真值|confirmation|^[^\\]+_s\\", re.I)
csv.field_size_limit(256*1024*1024)

def p5():
    first = None
    count = 0
    judgement_files = 0
    errors = 0
    def judgement(path):
        top, sep, rest = path.partition(chr(92))
        return bool(sep and "judgement" in top.casefold())
    with (OUT/"INVENTORY.csv").open(encoding="utf-8-sig",newline="") as f:
        for r in csv.DictReader(f):
            p=r["相对路径"]
            in_judgement=judgement(p)
            judgement_files+=int(in_judgement)
            prot=bool(GUARD.search(p)) or in_judgement
            if prot:
                count+=1
                if first is None or (in_judgement and not judgement(first)): first=p
            if (r["层"]=="protected")!=prot or (r["是否受保护"]=="YES")!=prot or (r["SHA-256"]=="PROTECTED_NOT_OPENED")!=prot:
                print("inventory_fail",p,r["是否受保护"],r["SHA-256"])
                errors+=1
    print("protected metadata-only rows=",count)
    print("top-level judgement metadata-only files=",judgement_files)
    def check_row(source):
        return not (GUARD.search(source) or judgement(source))
    for table,cols in (("CATALOG",("相对路径",)),("HEX_INDEX",("出处文件",)),("MENTIONS",("出处文件","被提到的文件")),("SUPERSEDES",("出处文件",)),("EDGES",("出处文件",))):
        n=0
        hits=0
        with (OUT/(table+".csv")).open(encoding="utf-8-sig",newline="") as f:
            rd=csv.reader(f)
            header=next(rd)
            indices=[header.index(c) for c in cols]
            for r in rd:
                n+=1
                hits+=int(judgement(r[indices[0]]))
                for i in indices:
                    if not check_row(r[i]):
                        print("protected_hit",table,n,r[i])
                        errors+=1
        print(table,"rows checked=",n,"judgement sources=",hits)
    if first is None: return False
    bad=not check_row(first)
    print("single protected catalogue source in memory=",first,"expected rejection=True observed=",bad)
    print("expected actual violations=0 observed=",errors)
    return errors==0 and bad


if __name__=="__main__":
    if hasattr(sys.stdout,"reconfigure"): sys.stdout.reconfigure(encoding="utf-8",errors="backslashreplace")
    prop = sys.argv[1]
    assert prop=="P5"
    ok=p5()
    print("RESULT: "+("PASS" if ok else "FAIL"))
    sys.exit(0 if ok else 1)
