"""Independent arithmetic, decision examples, and source concordance. No fit imports."""
from pathlib import Path
from itertools import permutations, product
from collections import Counter
import re

r = Path(__file__).resolve().parent
root = r.parent.parent
def registry(path):
    text = path.read_text(encoding="utf-8-sig")
    return {k: root / p for k,p in re.findall(r"^(C\d+) \| sha \| T5\\([^|]+?) \|",text,re.M)}
new = registry(r.parent/"DISPATCH_CL731_CODEX_REREVIEW_PLANTED_SIGNAL_DESIGN.md")
old = registry(new["C05"])

def ranges(log, path, spans):
    lines=path.read_text(encoding="utf-8-sig").splitlines()
    for low,high in spans:
        for i in range(low,min(len(lines),high)+1):
            print(f"{path.name}:{i} {lines[i-1]}",file=log)

with (r/"decisions.txt").open("x",encoding="utf-8") as log:
    for k,spans in {"C08":[(15,20)],"C19":[(34,38),(47,55)],"C25":[(175,176),(181,185),(188,192)],"C35":[(758,780)],"C36":[(188,207),(295,304)],"C38":[(123,127),(157,168),(260,265)],"C27":[(17,20)],"C34":[(192,204)]}.items():
        ranges(log,old[k],spans)
    for k,spans in {"C15":[(9,17)],"C16":[(7,25)],"C13":[(5,37)],"C14":[(1,15)]}.items():
        ranges(log,new[k],spans)
    source=old["C33"].read_text(encoding="utf-8-sig")
    g,p,syn,real=map(int,re.search(r"G_DIRECT_SET_SECONDS=(\d+) P_DEL_SET_SECONDS=(\d+) SYN_RUN_SECONDS=(\d+) REAL_RUN_SECONDS=(\d+)",source).groups())
    for G,P in [(40,30),(30,20),(19,19),(9,9)]:
        h=(G*g+P*p)/3600
        print("hours",G,P,round(h,1),round(h*real/syn,1),file=log)
    # Enumerate paired orderings for three objects, indexed by recipient.
    orders=list(permutations(range(3)))
    counts=Counter(tuple(right[left.index(i)] for i in range(3)) for left,right in product(orders,repeat=2))
    print("uniform maps",sorted(counts.values()),"expected six counts of six",file=log)
    # All utilities below in units of Delta. Paired plant margin positive.
    u={2:1.2,4:1.6,8:1.8,16:2.0}
    print("raw first-draw levels", [k for k,v in u.items() if v>1],"zero maximum 1.5; eligible levels", [k for k,v in u.items() if v>1.5],file=log)
