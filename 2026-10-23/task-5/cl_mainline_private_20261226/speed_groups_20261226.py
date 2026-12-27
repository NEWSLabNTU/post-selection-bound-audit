"""Re-express B3-3's rounded cells. No data-level operations or new confidence intervals."""
import sys, hashlib
from pathlib import Path
from decimal import Decimal as D
base=Path(__file__).resolve().parents[1]
if base != Path(r"D:\Codex\2026-10-23\task-5"): raise ValueError("wrong base")
p=base/"cl1329_keyan11/b2_1226/deliv3/B3_ITEM4B_SPEED_LAYERS_R2_20261226.md"
h=hashlib.sha256(p.read_bytes()).hexdigest()
expected='bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470'
print("source: observed",h,"expected",expected)
assert h==expected
print("python",sys.version.split()[0],"formula: sum(n_k * printed within-layer mean_k) / n_all. No inference.")
ls=p.read_text("utf-8-sig").splitlines()
def row(n):return [x.strip() for x in ls[n-1].strip("|").split("|")]
for name,index,offset in [('AutoBot',104,140),('NDPNet',103,125)]:
    ident=row(index)
    weights=[int(x) for x in ident[1].split(",")]
    active=[int(x) for x in ident[2].split(",")]
    cells=[row(i) for i in range(offset,offset+10)]
    print(name,"observed",ident[0],len(weights),sum(weights),"expected",name,10,5858)
    assert ident[0]==name and len(weights)==10 and sum(weights)==5858
    nums=lambda x:[D(t.strip("[],")) for t in x.split()]
    for k,c in enumerate(cells):
        print('layer',k,'observed',c[0],c[1],'expected','v'+str(k),weights[k])
        assert c[0]=='v'+str(k) and int(c[1])==weights[k]
        delta=abs(nums(c[8])[0]-nums(c[5])[0]-nums(c[9])[0])
        assert delta<=D('0.0015'),delta
    def total(g,j):
        return sum(nums(cells[k][j])[0]*weights[k] for k in g)
    def compute(l,r):
        g=range(l,r+1)
        den=sum(weights[k] for k in g)
        alln=sum(weights)
        raw=total(g,9)
        amount=lambda j:total(g,j)/alln
        print(f"{name} v{l}-v{r} n={den} eligible={sum(active[k] for k in g)} CG-C={amount(5):+.6f} S-C={amount(8):+.6f} S-CG={raw/alln:+.6f} S-N6={amount(8)-amount(6):+.6f} conditional_S-CG={raw/den:+.6f}")
        return raw,den
    low=compute(0,2)
    hi=compute(3,9)
    focus=compute(3,6)
    rest=compute(7,9)
    print("high signed closure",focus[0]+rest[0],"expected",hi[0])
    assert focus[0]+rest[0]==hi[0]
    print("per-group paired difference of point estimates, no band",f"{low[0]/low[1]-hi[0]/hi[1]:+.6f}")
    print("lower endpoints above 0, v0-v2",sum(nums(c[9])[1]>0 for c in cells[:3]),"of",len(cells[:3]))
    print("low S-C marginal signs",["+" if nums(c[8])[1]>0 else "-" if nums(c[8])[2]<0 else "?" for c in cells[:3]])
    print("higher S-CG marginal signs",["+" if nums(c[9])[1]>0 else "-" if nums(c[9])[2]<0 else "?" for c in cells[3:]])
print("No held-out files, no labels, no individual records. One supplied aggregate report, its lines 103-104, 125-134, 140-149.")