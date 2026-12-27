"""Run from T5, python -IB -X utf8 cl_mainline_retention_20261222/check.py.
Only local reports and authorized aggregate tables. No access to model rows.
"""
from pathlib import Path
from statistics import mean
import hashlib, json, math, sys
root=Path(__file__).resolve().parent.parent
pins={734: ('cl_mainline_five_models_20261222\\COMPARE.txt', '53cfaa19494edb67897d4a04b54845b6a3676dbe24a718d750f6ae66ec6d61fc'), 751: ('cl183_seed1_cross_seed_and_slices\\REPORT_CL183.md', '12a41cc6ce14e4068220ab16ac2a7b6e7970533ff3b9ef05178c2e6b42c0f085'), 754: ('cl_mainline_difficulty_20261222\\COMPARISONS.txt', '9227ea786e783b0a98e618120ecd7cdfe375b39c17c0da194ce7ef054db5c28c'), 778: ('cl240_placebo_truth_and_round2\\REPORT_CL240.md', 'c32a34142216b54eabfc867d2d8763d4ab426e390a3720aa2f39b3acf5c4a4bf'), 804: ('cl1330_keyan10\\wf\\approval22\\issue13_r3\\SCOPE13.md', '88e509952bba3e27503b99f4d3c5f9fc42e341959842b1d62c3df86d42dac031'), 1301: ('cl999_heldout_protected_build_prep\\PLAN_HO7B_SUPPLEMENTARY_ANALYSES_v1.md', '02e6fcfd8e03dd8ecbe0285b2148709e692a2650806547966150adf0db39886d'), 1303: ('cl1001_wayformer_s07_s08_f3_scoring_prep\\DELIVERY_CL1001_SUPP02_FDE_r2.md', 'fe82a27c10e96d7ad8557035188b50ed551514e48a93cb3023ae37d02e069735'), 1318: ('cl999_heldout_protected_build_prep\\exec_glue\\cl999h\\summaries\\supplementary\\a.json', '6e254bba1038fe102a0dced7413b5201bba6494e4835784433d96240ebb1df24')}
data={}
for n,(p,h) in pins.items():
    raw=(root/p).read_bytes()
    if hashlib.sha256(raw).hexdigest()!=h: raise ValueError('source changed: '+str(n))
    data[n]=raw.decode('utf-8-sig')
def line(n,i):
    return data[n].splitlines()[i-1]
def cell(n,i):
    return [x.strip() for x in line(n,i).strip('|').split('|')]
def out(*args):
    print(*[f'{a:.10f}' if isinstance(a,float) else a for a in args])
def close(a,b,e=1e-8):
    if abs(a-b)>e or not math.isfinite(a+b):raise AssertionError((a,b))
out('CPython',sys.version.split()[0],'stdlib only. Observed report aggregates in mm. No resampling.')
out('AutoBot nuPlan dev, CL240: ratio of means and mean of ratios from rounded H columns; use printed row 19 for publication')
x,y=([float(q) for q in cell(778,i)[1:4]] for i in (15,16))
out(mean(y)/mean(x),mean([b/a for a,b in zip(x,y)]),cell(778,19)[4])
out('Wayformer nuPlan dev, CL1001 swap: same order; contrasts with deletion, not H_nat')
row=cell(1303,55)
x,y=([float(q) for q in row[i].split('/')] for i in (2,3))
out(mean(y)/mean(x),mean([b/a for a,b in zip(x,y)]),row[6],row[5])
out('AutoBot nuPlan heldout per-fit menu, system, ratio, difference, implied H, implied donor H. Ratios far from one, common support checked.')
a=json.loads(data[1318]); ids=['20261006','20261007','20261008']
for menu in ['H','H_nat']:
    r=[];u=[];v=[]
    for k in ids:
        obj=a[k];assert obj['windows_without_pool']==0 and obj['nonfinite_v0_excluded']==0
        z=obj[menu];b=z['ratio']['theta'];d=z['mean_type_difference']['point']
        assert 0<b<.95 and z['mean_type_difference']['day']['n_days']==243 and obj['windows_with_pool']==4817
        h=d/(1-b);r.append(b);u.append(h);v.append(h-d)
        out(menu,k,b,d,h,h-d)
    close(mean(r),a['average_points'][menu]['ratio']['theta'])
    out(menu,'avgH avgHprime mean_ratio pooled_ratio',mean(u),mean(v),mean(r),sum(v)/sum(u))
total=0
for menu in ['H','H_nat']:
    for name in ['mean_type_difference','ratio']:
        for method in ['day','cluster']:
            for tail in ['low','high']:
                stored=a['average_points'][menu][name][method][tail]
                avg=mean([a[k][menu][name][method][tail] for k in ids])
                close(stored,avg,1e-12);total+=1
out('Number of pooled endpoints in part (a) matching mean endpoints; NEVER USE AS POOLED INTERVAL',total)
out('WOMD model, avg donor ratio, H, T, G, H-G, native ADE, loss/native ADE')
gaps=[]
for n,q,l in [(22,23,28),(29,30,31)]:
    donor=line(754,n).split()
    rows=[list(map(float,line(754,k).split()[3:6])) for k in range(q,q+3)]
    H,T,G=map(mean,zip(*rows));E=100*float(line(734,l).split()[6])
    for h,t,g in rows:close(t*h,g,1e-7)
    out(donor[1],float(donor[-1]),H,T,G,H-G,E,(H-G)/E)
    gaps.append(H-G)
out('Wayformer G above which its absolute gap is smaller than AutoBot',H-gaps[0])
out('AutoBot nuPlan dev, pair, expected absolute native ADE difference, half bidirectional transfer regret, slack (lower bound on distance minus threshold)')
pairs=[];dest=[];copied=[]
for j in range(3):
    ix=3+2*j
    num=lambda i:float(cell(751,i)[ix])
    lb=float(cell(751,95)[ix+2])  # escaped pipe in absolute value
    r=(num(59)-num(58)+num(62)-num(61))/2
    out(cell(751,58)[ix-1],lb,r,lb-r);assert lb>r;pairs.append((lb,r))
    for i0,j0,n in [(439,466,58),(448,457,61)]:
        vec=lambda i:[float(cell(751,l)[ix+2]) for l in range(i,i+5)]
        src,dst=vec(i0),vec(j0)
        assert cell(751,i0)[ix+1].split(' -> ')[1]==cell(751,j0)[ix+1].split(' -> ')[1]
        close(sum(src),num(n));close(sum(dst),num(n+1));close(sum(src)/sum(dst),num(n+2))
        copied.append(src);dest.append(dst)
out('mean pair',*map(mean,zip(*pairs)))
f=list(map(mean,zip(*dest)));g=list(map(mean,zip(*copied)))
out('component, target self, carried, carried/self, share of signed self, share of loss')
for k,u,v in list(zip(('mean','out','in','interaction','one'),f,g))+[('out+in',sum(f[1:3]),sum(g[1:3]))]:
    out(k,u,v,v/u,u/sum(f),(u-v)/(sum(f)-sum(g)))
out('Synthetic, not observations')
for v in (1.5,-1.5):
    raw=abs(3)-abs(v); calibrated=max(0.,abs(2)-abs(2+v-3))
    out('v raw_gain calibrated_H',v,raw,calibrated)
toy=[(False,[3,-1],0),(True,[7,2,-6],2),(True,[4,-1,-2],-2),(False,[],0)]
parts=[]
for act,gains,x in toy:
    h=max([0]+gains)
    assert (x in gains) if act else x==0
    row=[h,x,(1-act)*h,act*(h-max(x,0)),act*max(-x,0)]
    close(h-x,sum(row[2:]));parts.append(row)
out('HC X closed missed_positive loss',*map(mean,zip(*parts)))
out('Constructed 30-frame nonnegative distances: native 4 all frames; A ends 3, B ends 1')
a1=[27/29]*29+[3];b1=[59/29]*29+[1]
out('ADE gains A,B; FDE gains A,B',4-mean(a1),4-mean(b1),4-a1[-1],4-b1[-1])
out('Accounting proxy, NOT a count from WF heldout')
assert '18602781552' in line(804,76) and '4817' in line(1301,42)
m,rem=divmod(18602781552,4*(6*30*2+6));assert not rem
n=4817*3
out('M,N, scalar bytes if 32 or 1 non-R per window, including original Q and 6x4 policy fields',m,n,*[8*(3*m+(m-k*n)+25*n) for k in [32,1]])
out('All identities checked. Only the summary of part (a) was checked for the pooling bug.')
