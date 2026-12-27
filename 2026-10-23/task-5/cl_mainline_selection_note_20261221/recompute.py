"""Deterministic audit of released aggregates. No project imports, training or window files."""
from pathlib import Path
from hashlib import sha256
from math import isclose
from statistics import mean
import json

ROOT = Path(__file__).resolve().parents[1]
PINS = {
    11: [
        "cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/action_rates.json",
        "6b3c9b3b162f79cc67ffdfb4749ba13f7399b180eb3209ba9b3e5574831e2001"
    ],
    12: [
        "cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/contrasts_theta.json.indexed",
        "bfbb88ccc73c875710ef6eec1da6f3c554b1417180c54793c687f67f1f77b6ce"
    ],
    13: [
        "cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/o3_pairs.json",
        "2080690cd399a58dd6f632c1eb978e126a3c45d7b1e8c62e42ccf22640a3b7bf"
    ],
    14: [
        "cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/coverage.json",
        "567f97c7d5684a67641f10dd1e33fef2710260a2bd44f4cd1f9debf60c651b3e"
    ],
    15: [
        "cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/o16.json",
        "a7bffafeccdc87513ac49803df41f4b9c2d5193cebc66818c701df7e28a0a105"
    ],
    16: [
        "cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/speed.json",
        "2b7af28e662b820e9ad306f79267e8b61072d8b9c60a36084a65a86c5aaba10f"
    ],
    17: [
        "cl999_heldout_protected_build_prep/exec_glue/cl999h/SHA256SUMS_SUMMARIES_CL999H_02.txt",
        "db138cb27b06739d725ff1b6add6b7fe280c13b5351bba9483ee80d75f6d27f5"
    ],
    18: [
        "cl131_post_seed2_tools/phase_b/ssh_log/10200_10.4.42.241/stdout.txt",
        "d1c7204221701ca54e766b1e4648907a2783a023b7ba6103a7bb3f78da09bfdf"
    ],
    19: [
        "cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/matching_rates.json",
        "f5a5e0d69176493afefb77605ca382aa04be7bdada43d9800a302fbaff4f1b90"
    ]
}
def raw(i):
    fname, expected = PINS[i]
    b = (ROOT / fname).read_bytes()
    if sha256(b).hexdigest() != expected:
        raise ValueError("changed source C%d" % i)
    return b.decode("utf-8-sig")

def show(*args):
    print(*(format(x, ".10f") if type(x) is float else x for x in args))

def same(x, y):
    if not isclose(x, y, abs_tol=3e-10, rel_tol=0):
        raise ValueError((x, y))

manifest = raw(17).splitlines()
def aggregate(i):
    name, digest = PINS[i]
    assert digest + " *registered/" + Path(name).name in manifest
    return json.loads(raw(i))

R, T, O, C, E, V, M = map(aggregate, (11,12,13,14,15,16,19))
T, O, V = T["tables"], O["systems"], V["bands"]
q6 = json.loads(raw(18))
Delta = q6["delta_mm"]
same(Delta, 3.1852250056378315)
supp = q6["supplement"]
seeds = sorted(R)
assert seeds == ["20261006","20261007","20261008"]
assert C["effective_days"] == C["recordings"] == 243
assert C["eligible"] == 4817 and C["L0_windows"] == 736
show("all / replaceable / days / Delta", C["eligible"],C["eligible"]-C["L0_windows"],C["effective_days"],Delta)
S,N,W,A = "S-C-med","N6-C-med","S-N6","S-A-S"
def gate(arm,rule):
    return arm+"-W-"+arm+"-"+rule
def v(s,k):
    return T[k][s]["point"]
def pair(s,k,l):
    a,b=T[k][s],T[l][s]
    ends = []
    for tag in ("day","cluster"):
        assert a[tag]["usable"] and b[tag]["usable"]
        ends += [a[tag]["low"]-b[tag]["high"],a[tag]["high"]-b[tag]["low"]]
    return ends
def deployed(s):
    return [v(s,k) for k in (S,N,W,A)]
for s in seeds+["average"]:
    x,n,w,a = deployed(s)
    same(w,x-n)
    show(s,"V_S V_N W2 T u",x,n,w,a,x-a)
    for rule in ("system","recording"):
        k,l = (gate(i,rule) for i in ("S","N6"))
        gs,gn = v(s,k),v(s,l)
        d,dn,u = x-gs,n-gn,x-a
        same(w,d-dn-(gn-gs))
        for z in (-100,0,100):
            same((d-z)-(u-z),a-gs)
            same((a+d-z)/2-(gs+u-z)/2,d-u)
        show(s,rule,"GS DS GN DN gapD gapG W-S_vs_N S_vs_W-N T-GS I-q",gs,d,gn,dn,d-dn,gn-gs,w-gs,w+gn,a-gs,a-d)
        show(s,rule,"rect T-GS day(lo hi) cl(lo hi)", *pair(s,A,k))
        if s == "average":
            for name,i,j in (("DS",S,k),("DN",N,l),("GN-GS",l,k),("W-S_vs_N",W,k)):
                show(s,rule,"rect",name,*pair(s,i,j))
        for k2 in (k,l):
            same(v(s,k2),mean(v(z,k2) for z in seeds)) if s=="average" else None
    same(v(s,"S-allocation"),v(s,gate("S","system"))-v(s,gate("S","recording")))
    same(v(s,"N6-allocation"),v(s,gate("N6","system"))-v(s,gate("N6","recording")))
for k in (N,W,S,A,gate("S","system"),gate("N6","system"),gate("S","recording"),gate("N6","recording"),"S-allocation","N6-allocation"):
    r = T[k]["average"]
    same(r["point"],mean(v(s,k) for s in seeds))
    show("direct", k,r["point"],*(r[z][i] for z in ("day","cluster") for i in ("low","high")))
for s in seeds:
    for k in (W,A,gate("S","recording"),gate("N6","recording")):
        r=T[k][s]
        show("direct",s,k,r["point"],*(r[z][i] for z in ("day","cluster") for i in ("low","high")))
for i,s in enumerate(seeds):
    rows = R[s]
    assert E[s]["counts"]["4_finite_nonzero"]==4081 and E[s]["s_best_score_nonfinite"]==0
    x,n,w,a = deployed(s)
    srow,nrow=rows["S"],rows["N6"]
    counts = [srow["acted"],nrow["acted"]]
    for arm in ("S","N6"):
        for rule in ("system","recording"):
            ref=rows["W-"+arm+"-"+rule]
            assert ref["acted"]==rows[arm]["acted"]==M[s][arm][rule]["acted"]
            if rule=="recording":
                same(rows[arm]["day_equal_rate"],ref["day_equal_rate"])
    data=supp["gain21_tables"]["W2_side_mm"][i]
    assert data[1]==[int(s)]
    wt,ap,bp=data[3:]
    same(wt,w)
    same(ap+bp,w)
    y,h = [z["day_equal_rate"] for z in [srow,nrow]]
    show(s,"#S #N raw4081 day4817 diff_pp a b",*counts,*[j/4081 for j in counts],y,h,100*(y-h),ap,bp)
    cell=[]
    for name in ("v0<0.5","0.5<=v0<5","v0>=5"):
        row=V[name][s]
        xys=[]
        for arm in ("S_rate","N6_rate"):
            cnt=row[arm]["day_equal"]["windows"]*row[arm]["raw"]
            same(cnt,round(cnt))
            xys.append(round(cnt))
        cell.append(xys)
    assert list(map(sum,zip(*cell)))==counts
    diff=[a-b for a,b in cell]
    show(s,"speed diff; min xor,S-only,N-only",*diff,sum(map(abs,diff)),sum(max(a,0) for a in diff),sum(max(-a,0) for a in diff))
    r=supp["contribution_mm"][s]
    on,off,ab=[r[z] for z in ("D_A","off_signed","T_off")]
    same(on+off,w)
    a01,b01=(off-ab)/2,(off+ab)/2
    same(on,(ap-a01)+(bp-b01))
    show(s,"DA off absoff a01 b01 a11_max b11_min",on,off,ab,a01,b01,ap-a01,bp-b01)
def cross(k):
    return sum((v(s,k)-v("average",k))*(v(s,W)-v("average",W)) for s in seeds)
same(cross(S)-cross(N),cross(W))
show("descriptive shares S N",cross(S)/cross(W),-cross(N)/cross(W))
for k in (S,N,W,gate("S","recording"),gate("N6","recording")):
    show("07-08",k,v(seeds[1],k)-v(seeds[2],k))

# Each recording contributes 20 units in the rescaled full population.
budget=20*C["effective_days"]
extra=budget-C["eligible"]
terms=[]
for s in seeds:
    values=[]
    for arm in ("S","N6"):
        h=M[s][arm]["recording"]["not_selected"]
        e=budget*R[s][arm]["day_equal_rate"]-R[s][arm]["acted"]
        assert 0<=e<=extra
        lo,hi=h/budget,(h+min(e,extra-e))/budget
        g=v(s,gate(arm,"recording"))
        assert g>0 and 0<lo<=hi
        show(s,arm,"h e tlo thi mlo mhi",h,e,lo,hi,g/hi,g/lo)
        values.append((g,lo,hi))
    (gs,ls,us),(gn,ln,un)=values
    assert gn/un>gs/ls
    def quantity(r):
        c1,c2=gs*(r-1),gn*(1-1/r)
        return (c1,c2,(c1+c2)/2)
    left,right=quantity(ln/us),quantity(un/ls)
    assert all(l<=h for l,h in zip(left,right))
    terms.append((gn-gs,left,right))
gap=mean(row[0] for row in terms)
for j,name in enumerate(("quantity at mS","quantity at mN","symmetric")):
    low,high=[mean(row[i][j] for row in terms) for i in (1,2)]
    show(name,"gap Cmin Cmax Vmin Vmax shareMin shareMax",gap,low,high,gap-high,gap-low,1-high/gap,1-low/gap)
show("max quantity if order differs by seed",mean(max(row[2][:2]) for row in terms))
best=[]
strict=[]
for s in seeds:
    vs,vn,w,_=deployed(s)
    z,x,y=[R[s][arm]["day_equal_rate"] for arm in ("N6-1se","S","N6")]
    vh=O[s]["N6-1se - C-med"]["value"]
    same(vh-vn,O[s]["N6-1se - N6"]["value"])
    assert 0<z<y
    muH,muM=vh/z,(vn-vh)/(y-z)
    best.append(vs-max(vn,vh))
    strict.append(vs-vh)
    show(s,"z x y VH VM muH muM x-z VS-VH best",z,x,y,vh,vn-vh,muH,muM,x-z,vs-vh,best[-1])
    if s!=seeds[1]:
        assert x>y
        continue
    assert z<x<y
    a,b,m=x-z,y-x,y-z
    loss=vs-vh-a*muM
    upper=vs-vn*x/y
    coef=a*b/m
    spread=muH-muM
    flip=(loss-Delta)/coef
    min_keep=(vs-vh-Delta)/a
    same(muM+b/m*flip,min_keep)
    # Continuum, descending absolute projection, global day-weighted percentile r in [0,y].
    slope=2*spread/y
    atZero=muH+slope*z/2
    def line(l,h):
        return atZero-slope*(l+h)/2
    same(line(0,z),muH)
    same(line(z,y),muM)
    lin=line(z,x)-line(x,y)
    same(lin,spread*m/y)
    wlin=loss-coef*lin
    same(wlin,vs-x*line(0,x))
    same(wlin,vs-vh-a*line(z,x))
    # Another continuous nonincreasing curve drops to muM at z and stays there.
    same((2*muH-muM+muM)/2,muH)
    same(vs-vh-a*muM,loss)
    fixed=v(seeds[0],W)+v(seeds[2],W)
    threshold=3*Delta-fixed
    poolflip=(loss-threshold)/coef
    assert 0<flip<poolflip<lin
    show("07 random a b m a/m Wlo Whi coeff gapHM",a,b,m,a/m,loss,upper,coef,spread)
    show("07 flip necessary at equality: gap normalizedGap minKeep keptMinusMid",flip,flip/spread,min_keep,min_keep-muM)
    show("07 affine slopeMagn intercept tail keep drop gap ratio W",slope,atZero,atZero-slope*y,line(z,x),line(x,y),lin,lin/spread,wlin)
    show("07 plateau zero_end at_z W",2*muH-muM,muM,loss)
    show("07-only change pool: fixed_sum target07 gapcrit ratio poolFlat poolAffine",fixed,threshold,poolflip,poolflip/spread,(fixed+loss)/3,(fixed+wlin)/3)
    show("affine mixing weights needed for 07 and pool at equality",flip/lin,poolflip/lin)
    for f in (0.0,0.6,1.0):
        wtest=loss-coef*f*lin
        show("mixture fraction W07 pooled",f,wtest,(fixed+wtest)/3)
show("all strict / ex post best by seed W2 / cushion",mean(strict),mean(best),mean(best)-Delta)
show("tail union under separate tail control one / two methods; only total miss one method",1-2*0.00625,1-4*0.00625,1-2*0.0125)
show("All arithmetic assertions passed. Projections are hypothetical. No new outcomes.")
