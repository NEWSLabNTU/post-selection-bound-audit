"""Read only previously released summaries. Run this in T5 with Python -IB -X utf8.
No row-level input or statistical resampling. Last section uses invented trajectories.
"""
import hashlib,json,math,re,sys
from statistics import mean
from pathlib import Path
pins={12: ('cl999_heldout_protected_build_prep\\exec_glue\\cl999h\\summaries\\registered\\contrasts_theta.json.indexed', 'bfbb88ccc73c875710ef6eec1da6f3c554b1417180c54793c687f67f1f77b6ce'), 14: ('cl999_heldout_protected_build_prep\\exec_glue\\cl999h\\summaries\\registered\\coverage.json', '567f97c7d5684a67641f10dd1e33fef2710260a2bd44f4cd1f9debf60c651b3e'), 43: ('cl989_keyan3_dispatch_womd_open_readings\\exec\\READINGS.json', '1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6'), 199: ('cl_mainline_next_after1328_20261218\\WF_SUMMARY_ONLY.txt', '75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964'), 407: ('cl131_post_seed2_tools\\phase_b\\ssh_log\\10417_10.4.42.241\\stdout.txt', '9802d2d8fe583ad752cebc304d15bf998375a071a3c75ff0d18a3b719360883b'), 734: ('cl_mainline_five_models_20261222\\COMPARE.txt', '53cfaa19494edb67897d4a04b54845b6a3676dbe24a718d750f6ae66ec6d61fc'), 754: ('cl_mainline_difficulty_20261222\\COMPARISONS.txt', '9227ea786e783b0a98e618120ecd7cdfe375b39c17c0da194ce7ef054db5c28c'), 778: ('cl240_placebo_truth_and_round2\\REPORT_CL240.md', 'c32a34142216b54eabfc867d2d8763d4ab426e390a3720aa2f39b3acf5c4a4bf'), 1318: ('cl999_heldout_protected_build_prep\\exec_glue\\cl999h\\summaries\\supplementary\\a.json', '6e254bba1038fe102a0dced7413b5201bba6494e4835784433d96240ebb1df24'), 1405: ('cl999_heldout_protected_build_prep\\exec_glue\\cl999h\\summaries\\registered\\o11_totals.json', '966fce49e5e4f708e49a5c6441ff85062c1d24d4253a3973084b5117cca77e91')}
src={}
for i,(p,h) in pins.items():
    raw=(Path(__file__).resolve().parent.parent/p).read_bytes()
    if hashlib.sha256(raw).hexdigest()!=h:raise ValueError(i)
    src[i]=raw.decode('utf-8-sig')
def line(n,j):return src[n].splitlines()[j-1]
def cell(n,j):return [v.strip() for v in line(n,j).strip('|').split('|')]
def j(n):return json.loads(src[n])
def emit(*a):print(*[('%.9f'%v if isinstance(v,float) else v)for v in a])
def check(a,b,eps=3e-8):assert abs(a-b)<=eps,(a,b)
print('CPython',sys.version.split()[0],'stdlib. Published aggregate data, mm unless ratio. CL240 cells as printed, rounded.')
# PT4. Six ratios first. Group conditional weighting does not generally recompose an aggregate.
ranks=[[] for i in range(3)]
ranges=[[] for i in range(3)]
counts=(819,818,818)
print('AB nuPlan development CL240, conditional group ratios; count-weighted reconstructed G less reported G on replaceable support')
for p in (258,268,278):
    for i in range(3):
        a=cell(778,p+2*i)
        ranges[i].append(list(map(float,re.findall(r'-?\d+\.\d+',a[3])[:2])))
    for k in range(2):
        rows=[cell(778,p+k+2*i) for i in range(3)]
        ratios=[float(r[-1]) for r in rows]
        for i,r in enumerate(rows):
            assert int(r[2].split('/')[0])==counts[i]
            check(float(r[-3])/float(r[-2]),ratios[i],.00011)
            ranks[i].append(ratios[i])
        diff=sum(w*float(r[-3]) for w,r in zip(counts,rows))/sum(counts)-float(cell(778,p+k-2)[-3])
        emit(rows[0][4],*ratios,diff)
emit('mean of six conditional ratios',*map(mean,ranks))
for group in ranges:emit('cosine range means lower/upper',*map(mean,zip(*group)))
# Three reported cells. Use the same all-support means as W1, no development Delta substituted for native ADE.
AB=j(43);WF=json.loads(line(199,3).split(' ',3)[3]);TR=json.loads(src[407].split(' ',1)[1])['T3']
keys=['20261006','20261007','20261008']
assert AB['population']['read_census']['n']==5858 and all(AB['thresholds']['gates'].values())
assert len(TR)==6 and len(set((x['src'],x['dst']) for x in TR))==6
assert WF['threshold'][0]==list(map(int,keys))
assert all(v[3]==5858 for v in WF['native'] if v[1]=='S0')
assert j(14)['eligible']==4817 and j(14)['effective_days']==243
hc=[];nat=[]
for k in keys:
    rec=j(1318)[k];tr=j(1405)['systems'][k]['C-med - S0'];row=j(12)['tables']['S-C-med'][k]
    assert tr['days']==243 and tr['windows']==rec['windows_with_pool']==4817 and rec['windows_without_pool']==0
    assert row['day']['n_days']==243 and row['integrity_error'] is None
    for g,arr in [('H',hc),('H_nat',nat)]:
        obj=rec[g]
        arr.append(obj['mean_type_difference']['point']/(1-obj['ratio']['theta']))
emit('AB-N implied H Hnat, common no-empty-pool support',mean(hc),mean(nat))
print('cell H B W1 H_minus_B W1_over_HminusB E_Xpos cap_upper rho_for_strict_tightening EJ_C EJ_C_based_lower')
for label,over,n,hl in [('AB-W',6,28,27),('WF-W',10,31,34),('AB-N',14,34,None)]:
    line1=line(734,n).split();assert line1[0]==label
    B,W4,W2,W1,Delta=map(float,[line1[i] for i in (1,3,4,5,6)])
    H=float(line(754,hl).split()[2]) if hl else mean(hc)
    if label=='AB-W':
        check(B,AB['arms_pooled']['C-eval-S0']['point']);check(W1,AB['endpoints']['W1']['point'])
        check(Delta,AB['thresholds']['delta_W_mm'])
        check(100*Delta,mean(AB['thresholds']['E_mean_mm'].values()),1.e-7)
    if label=='WF-W':
        u={a[4]:a[5] for a in WF['core'] if a[3]==list(map(int,keys))}
        check(B,u['B']);check(W1,u['W1']);check(H,mean(x['destination_H']for x in TR));check(Delta,WF['threshold'][1])
    if label=='AB-N':
        check(B,j(1405)['average']['C-med - S0'])
        check(W1,j(12)['tables']['S-C-med']['average']['point'])
    gy,gx,gd,common=map(float,line(734,over).split()[2:6])
    xp=(gx+W1)/2;yp=(gy+W4)/2
    p=xp-common;q=yp-common
    check(W1-W4,W2);check(p-q,xp-yp)
    ejc=100*Delta-B if hl else None
    emit(label,H,B,W1,H-B,W1/(H-B),xp,W1/xp,H-B-xp,ejc, W1/ejc if hl else None)
    emit('posthoc +S +N6 difference',label,p,q,p-q)
    for k in range(over-3,over):
        r=line(734,k).split();signed=float(r[12])
        assert line(734,2).split()[13]=='EX_gain_delta'
        # The published EX_gain_delta is the two positive-increment totals' difference.
        if r[1]==keys[1]:emit('fit07 positive-mass diff',label,signed)
print('Toy response checks: constant scalar repeated for 30 frames, first index residual, second response')
def mix(e,delta):
    def L(i,k,a):return abs(e[i]+delta[k][a])
    a,b=[min(range(len(delta[i])),key=lambda w:L(i,i,w))for i in range(2)]
    def m(i,k):return L(i,k,a)-L(i,k,b)
    ss,st,ts,tt=m(0,0),m(0,1),m(1,0),m(1,1)
    gains=[abs(e[0])-L(0,0,a),abs(e[1])-L(1,1,b)]
    transfers=[abs(e[1])-L(1,1,a),abs(e[0])-L(0,0,b)]
    d_e=(ts-ss+tt-st)/2;d_r=(st-ss+tt-ts)/2
    check(tt-ss,sum(gains)-sum(transfers));check(d_e+d_r,tt-ss)
    return transfers[0]/gains[1],transfers[1]/gains[0],ss,st,ts,tt,d_e,d_r
for name,errors,resps in [('same_response',(1,4),((0,-1,-4),(0,-1,-4))),('same_facts_other_response',(1,4),((0,-1,2),(0,-7,-4)))]:
    losses=tuple(tuple(abs(e+x) for x in r) for e,r in zip(errors,resps))
    assert losses==((1,0,3),(4,3,0))
    emit(name,'same losses',losses,'cos=1 ratios ss st ts tt D_error D_response',*mix(errors,resps))
print('Toy S menu: 31 options, act and choose first, H_C, X, mean, T, forced best, forced loss, ranking loss')
for r in ([-2,-3,-4]+[-3]*28,[-2,0,-7]+[-3]*28):
    x=r[0];m=max(r);H=max(0,m)
    emit(H,x,mean(r),x-mean(r),m,max(0,-m),m-x)
    check(max(0,-m)+m-x,H-x)
print('Toy raw vs calibrated pseudo-target, deltas=-1,+3, target 0 P=2 C=1 u=-1')
for y in (0,4,2):
    gain=lambda z:abs(z-y)-min(abs(z-1-y),abs(z+3-y))
    emit('target C_loss HC',y,abs(1-y),max(0,gain(1)))
print('Toy equal raw gains, shifted calibration, H-B is not a point estimate')
for v in (1.5,-1.5):
    P=3;C=2
    V=[P,1.8,v];B=P-C;H=P-min(map(abs,V));HC=C-min(abs(C+(v0-P)) for v0 in V)
    x=C-abs(C+(V[1]-P))
    emit('v H B rho HC X center_ratio actual_ratio',v,H,B,abs(P-C),HC,x,x/(H-B),x/HC)
    assert abs(HC-(H-B))<=abs(P-C)
print('Toy useless option: C and N6 gain 0. Equal probability S gains 30 or -74. Net S and hindsight added gain',mean([30,-74]),mean([30,0]))
# Deterministic comparisons on the reported support. No uncertainty statements.
ab,fw=[(list(map(float,line(734,n).split()[1:6:4])),float(line(754,k).split()[2])) for n,k in [(28,27),(31,34)]]
B_A,S_A=ab[0];B_W,S_W=fw[0]
a,w=ab[1]-B_A,fw[1]-B_W
rr=S_W/S_A
cut=w-rr*a
emit('WF/AB W1 ratio, affine cut, equal displacement cut',rr,cut,cut/(1+rr))
for radius in (25,30):
    lo=S_A/(a+radius);hi=S_W/(w-radius)
    assert radius*(1+rr)<cut and lo>hi and min(radius-B_A,radius-B_W)>0
    emit('Hypothetical common upper bound on mean displacement, AB lower, WF upper',radius,lo,hi)
for i,n in enumerate((15,18,21)):
    B,S=float(line(734,28+i*3).split()[1]),float(line(734,28+i*3).split()[5])
    gy,gx,gd,common=map(float,line(734,6+i*4).split()[2:6])
    H=[ab[1],fw[1],mean(hc)][i]
    threshold=H-B-(gx+S)/2
    assert threshold>abs(B)
    emit('H-B minus E(X+), needed to improve ratio upper limit, cell',i+1,threshold)
