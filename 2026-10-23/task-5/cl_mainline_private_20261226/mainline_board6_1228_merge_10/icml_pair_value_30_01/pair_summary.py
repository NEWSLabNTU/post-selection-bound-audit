"""Only published summaries. Invoke from T5. Positive means first policy wins."""
from pathlib import Path
from decimal import Decimal as D
from hashlib import sha256
import re, sys
print("python",sys.version, "stdlib only; no randomness; root", Path.cwd())
print("invocation: python -IB -X utf8",sys.argv[0])
def check(label,actual,expected,tol=None):
    ok=(actual==expected) if tol is None else (abs(actual-expected)<=tol)
    print(label, "observed",actual,"expected",expected,"tolerance",tol,"OK" if ok else "FAIL")
    if not ok: raise ValueError(label)
def source(p,h):
    b=Path(p).read_bytes()
    check(p,sha256(b).hexdigest(),h)
    return b.decode("utf-8-sig").splitlines()
board=source(r"cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md","456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2")
b3=source(r"cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md","bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470")
cl231=source(r"cl231_policy_stage_real_run\REPORT_CL231.md","acd8d4e5eb064f62def7ae2ebcb0c5dbb544f4bb7eb009e3ff684c859934447f")
def cells(z):
    return [c.strip().replace("−","-") for c in z.strip("|").split("|")]
def pt(x): return D(x.split()[0])
q={}
for i,name in [(208,'1_U'),(275,'9_pred_mean_acted'),(278,'9_pred_minus_real_acted'),(281,'9_real_mean_acted'),(285,'selected_not_nested.U_optimistic'),(336,'1_U'),(404,'selected_not_nested.U_optimistic')]:
    p=cells(cl231[i-1])
    check("CL231/"+str(i),p[0],name)
    q[i]=sum(map(D,p[1:4]))/3
    check("seed mean",q[i],D(p[4]),D("1e-10"))
check("CL231 equal-seed conditional gap",q[275]-q[281],q[278],D("1e-10"))
rows=[cells(z) for z in b3[118:149] if re.match(r"^\| v\d \|",z)]
check("B3-3 printed mean rows",len(rows),20)
k=5858
sets=[[0,10],[0,3,10],[0,3,7,10],list(range(11))]
def out(x):return f"{x:.6f}"
for j,m in enumerate(("NDPNet","AutoBot")):
    block=rows[10*j:10*(j+1)]
    check("model heading",b3[(121 if j==0 else 136)-1],"**"+m+"**")
    check("speed layers",[p[0] for p in block],["v"+str(i) for i in range(10)])
    check("n",sum(int(p[1]) for p in block),k)
    check("max per row S-G consistency, rounding",max(abs(pt(p[8])-pt(p[5])-pt(p[9])) for p in block),D(0),D("0.0015"))
    arms=[tuple(int(p[1])*pt(p[c])/k for c in (8,5,6)) for p in block]
    def agg(a,b):return tuple(sum(c) for c in zip(*arms[a:b]))
    s,g,n=agg(0,10)
    bg=next(cells(z) for z in board if z.startswith("| S 减 CG(F0)（全部窗）"))
    bn=next(cells(z) for z in board if z.startswith("| "+m+" WOMD |"))
    check("whole S-CG",s-g,pt(bg[1 if not j else 3]),D("0.0015"))
    check("whole S-N6",s-n,pt(bn[3]),D("0.0015"))
    print(m, "mm/ALL windows. S=selection, G=CG(F0), N=N6. Each already has its own gate.")
    for cuts in sets:
        groups=[agg(a,b) for a,b in zip(cuts,cuts[1:])]
        win=''.join("G" if v>=w else "N" for _,v,w in groups)
        r=sum(min(u-v,u-w) for u,v,w in groups)
        absd=sum(abs(v-w) for _,v,w in groups)
        check("switch identity "+m+" "+win,r,(2*s-g-n-absd)/2,D("1e-22"))
        check("direct reconstruction",r,s-sum(max(v,w) for _,v,w in groups),D("1e-22"))
        # Equal number of choices, N6 fallback on both sides. Both choose by hindsight in each bin.
        sym=sum(max(u,w)-max(v,w) for u,v,w in groups)
        print("bins",cuts,"best direct",win,"S minus best",out(r),"T",out(2*s-g-n),"sum |D|",out(absd),"best(S,N) minus best(G,N)",out(sym))
        if len(groups)==3:
            for idx,(u,v,w) in enumerate(groups):
                print("block",idx,"S-G",out(u-v),"S-N",out(u-w),"cost wrong branch",out(abs(v-w)),"S minus one error",out(r+abs(v-w)))
            print("fixed N/G/N schedule (chosen from AutoBot)",out(s-groups[0][2]-groups[1][1]-groups[2][2]))
    print("No fit, no intervals, hindsight upper performance on these rows only.")
print("RESULT: PASS")
