"""Offline arithmetic on authorized, published summary fields only. Run from T5."""
from datetime import datetime, timedelta
from pathlib import Path
from statistics import fmean
from math import isclose
import csv, hashlib, io, json, platform, sys

ROOT = Path(__file__).resolve().parents[1]
report = []
def put(*a):
    report.append(" ".join(map(str, a)))
def data(f):
    b = (ROOT / f).read_bytes()
    put(hashlib.sha256(b).hexdigest(), f)
    return b.decode("utf-8-sig")
def same(a, b, tol=1e-9):
    if not isclose(a, b, rel_tol=0, abs_tol=tol):
        raise ValueError((a, b))
def line(k,*x):
    put(k,*[f"{a:.9f}" for a in x])
def rows(fname):
    return list(csv.reader(io.StringIO(data(fname)), delimiter="\t"))[1:]

put("T5> python -I -B cl_mainline_review_board2_20261220/recheck.py")
put(platform.python_implementation(), platform.python_version(), "stdlib only; no random draws; units mm except ratios/counts")
put("script",hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
board=data("cl_mainline_board_20261220/MAINLINE_BOARD_20261220.md").splitlines()
q=json.loads(data("cl989_keyan3_dispatch_womd_open_readings/exec/READINGS.json"))
w=json.loads(data("cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt").splitlines()[2].split(" ",3)[3])
nu=json.loads(data("cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/contrasts_theta.json.indexed"))
ma=rows("cl1324_keyan10/AUTOBOT_MAIN.tsv")
sw=rows("cl1323_keyan10/AUTOBOT_WOMD.tsv")
tof=data("cl1329_keyan11/arm_toff/TOFF_READ_02.txt").splitlines()
seeds=[20261006,20261007,20261008]
def wfcore(seeds):
    return {r[4]:r[5:8] for r in w["core"] if r[3]==seeds}
wa=wfcore(seeds)
def nup(i):
    return {k:v[i]["point"] for k,v in nu['tables'].items() if k.startswith(('S-','N6-'))}
e=q['endpoints']
arms={k:v['point'] for k,v in q['arms_pooled'].items()}
x=nup("average")
b=arms["C-eval-S0"]
bn=float(next(r for r in ma if r[:3]==["nuPlan held-out","average","B"])[3])
ab_delta=q['thresholds']['delta_W_mm']
wf_delta=w['threshold'][1]
nu_delta=nu['theta_references']['theta1'][1]
put("Pooled: B W3 B-W3 W4 N6-S0 W2 W1 S-S0 delta. AB nuPlan W3 and B-W3 not defined.")
ab=[b,e['W3']['point'],b-e['W3']['point'],e['W4']['point'],b+e['W4']['point'],e['W2']['point'],e['W1']['point'],b+e['W1']['point']]
wf=[wa[k][0] for k in ['B','W3','B_minus_W3','W4','N6_S0','W2','W1','S_S0']]
nn=[bn,None,None,x["N6-C-med"],bn+x["N6-C-med"],x["S-N6"],x["S-C-med"],bn+x["S-C-med"]]
for i,(name,v,d) in enumerate([('AB/W',ab,ab_delta),('WF/W',wf,wf_delta),('AB/N',nn,nu_delta)]):
    same(v[3]+v[5],v[6])
    same(v[4]+v[5],v[7])
    if v[1] is not None: same(v[0]-v[1],v[2])
    printed=board[20+i].split('|')[2:10]
    assert len(printed)==len(v)
    for a,st in zip(v,printed):
        if a is not None: same(a,float(st.split()[0].replace('−','-')),0.00050001)
    put(name,*["NA" if a is None else f"{a:.9f}" for a in v+[d]])
put("Original intervals per endpoint W4 W2 W1: AB/W A95+AF, WF/W A95, AB/N nominal day+cluster.")
import re
for i,name in enumerate(("AB/W","WF/W","AB/N")):
    for j,k in enumerate(("W4","W2","W1")):
        r=nu["tables"][("N6-C-med","S-N6","S-C-med")[j]]["average"]
        bands=[e[k]["A95"]+e[k]["AF"],wa[k][1:], [r[t][s] for t in ["day","cluster"] for s in ["low","high"]]][i]
        printed=[float(a) for a in re.findall(r"-?\d+\.\d+",board[28+i].split('|')[j+2].replace('−','-'))]
        assert len(bands)==len(printed)
        check=all(-1e-10 <= (a-f)*(-1)**u < 0.00100001 for u,(a,f) in enumerate(zip(bands,printed)))
        line(name+' '+k+(' outward_OK' if check else ' check_rounding'),*bands)
put("Secondary calibration comparisons, N6-C_train, S-C_train. No new intervals.")
for name,v in [('AB/W',ab),('WF/W',wf)]:
    line(name,v[4]-v[1],v[7]-v[1])
for s in seeds:
    r=wfcore([s])
    line('WF/'+str(s),r["N6_S0"][0]-r["W3"][0],r["S_S0"][0]-r["W3"][0])
assert w['threshold'][0]==seeds
nat=[r for r in w['native'] if r[1]=='S0']
assert [r[0] for r in nat]==seeds+['eligible_mean'] and all(r[2]=='ok' and r[3]==5858 for r in nat)
same(fmean(r[4] for r in nat[:3]),nat[-1][4])
line("WF/W native Top1, minADE6, implied native-only gap",100*wf_delta,nat[-1][4],100*wf_delta-nat[-1][4])
line("WF/W acted, fraction_all, fraction_nonempty",sum(r[1][2] for r in w['support']),sum(r[1][2] for r in w['support'])/(3*5858),sum(r[1][2] for r in w['support'])/sum(sum(r[1][1:]) for r in w['support']))
put("Positive and negative components: W2, a, b, gross+, gross-, R_fallback.")
for i,r in enumerate(sw):
    z=list(map(float,r[3:]))
    y=w['gain_appendix_mm'][i]
    w2,a,b0=w["W2_side_mm"][i][3:]
    zs=[w2,a,b0]+y[3:]
    for tag,u in [('AB',z),('WF',zs)]:
        g,a,b0,hS,hN,p,q0,c1,c2,R=u
        same(a+b0,g);same(p-c1,a);same(q0-c2,b0);same(g-hN,R);same(hN-hS,b0)
        if i==3: line(tag,g,a,b0,p+q0,c1+c2,R)
    if i==3:
        same(z[0],ab[5]);same(w2,wf[5])
for l in tof[4:8]:
    u=l.split('\t')
    g,da,do,t,miss,avoid,a,b0,aa,ba=map(float,u[1:11])
    for x1,x2 in [(g,da+do),(t,miss+avoid),(do,avoid-miss),(da,aa+ba),(aa,a+miss),(ba,b0-avoid)]:
        same(x1,x2,0.0000021)
    if u[0]=='mean': line('AB/W D_A D_off T_off a_A b_A from rounded table',da,do,t,aa,ba)
put("AutoBot WOMD: target, H, donor_ratio, implied donor_H, Hprime(.1m), R_self, cross_T, cross_Tprime, R_self-Tprime, gap_mm.")
trows=[]
for s0 in seeds:
    s=str(s0)
    r=q['n2'][s+'|0.1']['R']
    d=q["12a"]["swap|donor"]["per_seed"][s]
    assert r["support"]==d["numerator_support"]==d["denominator_support"]==5858 and d["empty_pool"]==0
    h,hp=r["H_bar"],r["H_bar_prime"]
    same(h,q["n2"][s+"|0.01"]["R"]["H_bar"])
    target=q["step1a"]["targets"][s]
    assert not target['archive_only']
    ep=target["eps"]["0.1"]
    rr=ep["R"]["point"];t=target["ordinary"]["T"]["point"];tp=ep["Tprime"]["point"]
    same(rr,r["point"]);same(hp/h,ep["Hprime_over_H"])
    same(tp,fmean(v['point'] for k,v in ep.items() if k.startswith("Q'_")))
    v=[h,d["point"],h*d["point"],hp,rr,t,tp,rr-tp,(rr-tp)*hp]
    line(s,*v);trows.append(v)
Av=list(map(fmean,zip(*trows)));line('mean',*Av)
for idx,field in [(4,"0.1|R"),(5,"ordinary|T"),(6,"0.1|Tprime")]:
    same(Av[idx],q["three_seed_means"]["step1a|"+field]["mean"])
line("N1(.1m), N1b(.1m), mean Hprime/H, same_winner, Spearman",*[q['three_seed_means'][k]['mean'] for k in ("search|N1|0.1|rho","search|N1b|0.1|rho","N2|0.1|Hprime_over_H","N2|0.1|same_winner_fraction","N2|0.1|H_vs_Hprime_spearman")])
ss,sd,n6,m1=[arms[k+"-C-eval"] for k in ("S(F0)","S_donor","N6","M1")]
same(ss-n6,ab[5]);same(n6-m1,q["descriptive"]["N6-M1"]["point"])
line("AB/W vs C_eval: S S_donor N6 M1",ss,sd,n6,m1)
line("AB/W S-S_donor, S_donor-N6, N6-M1, S-M1",ss-sd,sd-n6,n6-m1,ss-m1)
line("AB/W N6-M1 reported A95, nominal A98",*q["descriptive"]["N6-M1"]["A95"],*q["descriptive"]["N6-M1"]["companion"]["A98"])
put("AB nuPlan: S-N6, S-A-S, S-W-S(system), S-W-S(recording), A-S vs C, A-S vs N6, W-S(system) vs N6, W-S(recording) vs N6, S-M1.")
nurows=[]
for i in list(map(str,seeds))+["average"]:
    a=nup(i)
    sc,w2,un,ws,wr=[a[k] for k in ["S-C-med","S-N6","S-A-S","S-W-S-system","S-W-S-recording"]]
    same(sc-a["N6-C-med"],w2)
    v=[w2,un,ws,wr,sc-un,w2-un,w2-ws,w2-wr,w2+a["N6-M1"]]
    line(i,*v);nurows.append(v)
for a,b0 in zip(nurows[3],map(fmean,zip(*nurows[:3]))):same(a,b0)
for k in ["S-A-S","S-W-S-system","S-W-S-recording","N6-M1"]:
    r=nu['tables'][k]['average']
    line("registered nominal day/cluster "+k,*[r[t][u] for t in ['day','cluster'] for u in ['low','high']])
start=datetime(2026,12,20,13,38,50)
put("Board #142, 139 host clock only, conditional on 82h17m:", (start+timedelta(hours=82,minutes=17)).isoformat())
put("PASS: point/identity checks completed. No paired intervals inferred from marginal intervals.")
out='\n'.join(report)+'\n'
print(out,end='')
if not sys.flags.isolated:raise RuntimeError("Please run with -I -B")
dest=Path(__file__).with_name("RECHECK.txt")
if dest.exists():
    if dest.read_bytes()!=out.encode('utf8'): raise RuntimeError("Different earlier output: preserve it.")
else:
    with dest.open("xb") as f:f.write(out.encode('utf8'))
