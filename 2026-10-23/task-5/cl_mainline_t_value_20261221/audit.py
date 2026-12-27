"""Reproduce the post-read comparisons on already released summaries. Python stdlib only."""
from pathlib import Path
from hashlib import sha256
from statistics import mean, median
from datetime import datetime,timedelta
from math import isclose
import re,json,sys

root=Path(__file__).resolve().parents[1]
def read(path,digest):
    data=path.read_bytes()
    if sha256(data).hexdigest()!=digest:
        raise RuntimeError("source identity changed: "+path.name)
    return data.decode("utf-8-sig")

src=read(root/"cl_mainline_selection_note_20261221/SELECTION_NOTE_20261221.md",
         "69db356b40bea267a9f0865c30b8f81982b8eb37579390dfdbedd51420f64c33")
pins={int(i):(root/f,h) for i,f,h in re.findall(r"^C(\d+) \| sha \| T5\\(.*?) \| ([a-f0-9]{64})",src,re.M)}
manifest=read(*pins[17])
def released(i):
    p,d=pins[i]
    if i!=18: assert d+' *registered/'+p.name in manifest
    return json.loads(read(p,d))
def emit(*args):
    print(*[f'{x:.10f}' if isinstance(x,float) else x for x in args])
def same(a,b):
    assert isclose(a,b,rel_tol=0,abs_tol=2e-10),(a,b)
emit("Python",sys.version.split()[0],"standard library, deterministic")
R,T,O,C,Q=[released(i) for i in [11,12,13,14,18]]
T=T["tables"]
seeds=sorted(R)
assert seeds==["20261006","20261007","20261008"]
assert C["eligible"]==4817 and C["effective_days"]==C["recordings"]==243 and C["replaceable"]==4081
D=Q["delta_mm"]
same(D,3.1852250056378315)
on=Q["supplement"]["contribution_mm"]
frozen='e9c0ca119201cbd7aa9bd030b3107022b44fac36f86231b8d8edb2dd9062fb72'
assert frozen+' *registered/o3_selection.json' in manifest
og=json.loads(read(pins[17][0].parent/'summaries'/'registered'/'o3_selection.json',frozen))['average_row']['pairs_in_seed_order']
assert og==[[8,7],[10,7],[10,9]]
S,N,W,A='S-C-med','N6-C-med','S-N6','S-A-S'
family=['S-W-S-system','N6-W-N6-system','S-W-S-recording','N6-W-N6-recording',A]
others=[N,W,S,'S-allocation','N6-allocation','N6-M1','M2-C-med']
assert set(family+others)==set(key for key in T if not key.startswith('theta'))
def v(s,k):
    return T[k][s]['point']
def ends(s,k):
    for m in ('day','cluster'):
        assert T[k][s][m]['usable']
        for j in ('low','high'):
            yield T[k][s][m][j]
def low6(k):
    return [T[k][s][m]['low'] for s in seeds for m in ('day','cluster')]
emit('6.8 then 7 others: npositiveLow/6, minLow, 08 day and cluster lower')
for k in family+others:
    same(v('average',k),mean(v(s,k) for s in seeds))
    lo=low6(k)
    emit(k,sum(z>0 for z in lo),min(lo),*lo[-2:])
assert [k for k in family if min(low6(k))>0]==[A]
assert [k for k in others if min(low6(k))>0]==[S]
for s in seeds+['average']:
    for k in [A,S,W]:
        emit('paired',s,k,v(s,k),*ends(s,k))
rates=[R[s]['S']['day_equal_rate'] for s in seeds]
for j,s in enumerate(seeds+['average']):
    p=mean(rates) if j==3 else rates[j]
    x,y,w,t=[v(s,k) for k in (S,N,W,A)]
    u=x-t
    da,off=[on[s][k] for k in ('D_A','off_signed')]
    na=y+off
    same(x-y,w)
    same(da+off,w)
    same(da,x-na)
    same(t-da,na-u)
    # Fallback to C outside S-active. On active the policy N6 may itself abstain.
    assert u<0<na<x and off>0
    emit(s,'p u C NA VS -O W2 DA T T-DA W2-T',p,u,0.,na,x,-off,w,da,t,t-da,w-t)
    emit(s,'given S fire (pooled is a ratio): U/p NA/p VS/p T/p DA/p',u/p,na/p,x/p,t/p,da/p)
    # Replace the selected action by a menu-uniform draw with probability e, unchanged S gate.
    # e uniform over active cases, true action may also be sampled by the uniform arm.
    emit(s,'constant e crossing W2=Delta W2=0 DA=0 W2(e=.1) penalty/T', (w-D)/t,w/t,da/t,w-.1*t,-u/t)
    for e in (0,.1,1):
        same((1-e)*x+e*u-y,w-e*t)
        same((1-e)*x+e*u-na,da-e*t)
        same((1-e)*x+e*t,x-e*u)
        assert (1-e)*x+e*t>=min(x,t)-1e-12
    if j<3:
        z,r=R[s]['N6-1se']['day_equal_rate'],R[s]['N6']['day_equal_rate']
        vh=O['systems'][s]['N6-1se - C-med']['value']
        same(vh-y,O['systems'][s]['N6-1se - N6']['value'])
        emit(s,'grid base/1se, rate strict/original, U(original)-U(strict) held, marginal',*og[j],z,r,y-vh,(y-vh)/(r-z))
emit('seed equal mean T/p (a different estimand)',mean(v(s,A)/p for s,p in zip(seeds,rates)))
s=seeds[1]
z,x,y=[R[s][arm]['day_equal_rate'] for arm in ('N6-1se','S','N6')]
vh=O['systems'][s]['N6-1se - C-med']['value']
a,b=x-z,y-x
mu1,mu2=vh/z,(v(s,N)-vh)/(a+b)
c=a*b/(a+b)
wr=v(s,S)-vh-a*mu2
g0=(wr-D)/c
gl=(mu1-mu2)*(y-z)/y
fixed=sum(v(k,W) for k in seeds if k!=s)
emit('07 z x y retained_share midMean randomW linearW critical_gap pooled_critical_gap',z,x,y,a/(a+b),mu2,wr,wr-c*gl,g0,(wr+fixed-3*D)/c)
emit('07 retained gain to tie Delta (full mass / conditional)',v(s,S)-vh-D,(v(s,S)-vh-D)/a)
# An algebraic example, not a model reading. Thirty identical frames along one coordinate.
actions=[2.]+[3.]*12+[-44.]
target=10.
score=lambda a:abs(2.)-abs(2.-a)
winner=max(actions,key=score)
gain=lambda a:abs(target)-abs(target-a)
emit('illustration K14 L1: winner, gain, menu mean, T, superior alternatives',winner,gain(winner),mean(map(gain,actions)),gain(winner)-mean(map(gain,actions)),sum(gain(a)>gain(winner) for a in actions))
assert sum(gain(a)>gain(winner) for a in actions)==12
# Two examples of a nonconstant "uniform or C" policy, with identical A-S mean.
u=v('average',S)-v('average',A)
x=v('average',S)
p=mean(rates)
for m in (0.,30.):
    u1,u2=u/p+m,u/p-m
    same((u1+u2)*p/2,u)
    emit('abstract two equal S-on masses: U1 U2 uniform-on-first-only V, S minus this comparator',u1,u2,p*u1/2,x-p*u1/2)
# Only the specified dated progress snapshots. No server access.
def receipt(n,h):
    return read(root/'cl131_post_seed2_tools'/'phase_b'/'ssh_log'/(str(n)+'_10.4.42.241')/'stdout.txt',h)
p=receipt(10352,'df3c96fd521f01de126a70432de13e1ab0dc8f45d149978e28588b97b00626b7')
a=receipt(10353,'695a193f32dabb20611018c7b172c7f8120568355f279a978b8b76336bb763ef')
b=receipt(10356,'b03f790187f5dd1d52a89f88199be25056674d364b37e129139602accd32978e')
steps=re.findall(r'^GROUP (\d+) (..-.. ..:..:..) seconds ([\d.]+)',p,re.M)
assert len(steps)==91 and int(steps[-1][0])==91
anchor=datetime.strptime('2026-'+steps[-1][1],'%Y-%m-%d %H:%M:%S')
for n in (6,12,len(steps)):
    dt=[float(u) for k,t,u in steps[-n:]]
    emit('duration tail',n,mean(dt),median(dt),'anchor 91',anchor,'ETA: mean,median',anchor+timedelta(seconds=16*mean(dt)),anchor+timedelta(seconds=16*median(dt)))
for line in (a,b):
    assert 'GROUP_MARKERS 93' in line and 'R (running)' in line
    emit(line.split()[0],'remaining 14 at 1200, no credit for work on 94',datetime.strptime(line.split()[0],"%Y-%m-%dT%H:%M:%S%z")+timedelta(seconds=14*1200))
emit('Checks passed. All simulations are illustrative or algebraic.')

# Exact comparison with all mappings A -> {original N6 including its own abstentions, C}.
# A itself needs S's menu. Pure label-independent definitions, ex post max of means.
def compare(tag,x,n,w,da,off,tol):
    assert abs((x-n)-w)<=tol and abs(da+off-w)<=tol
    on_n=x-da
    off_n=-off
    assert abs(on_n+off_n-n)<=tol
    v=[0.,on_n,off_n,on_n+off_n]
    gaps=[x-l for l in v]
    robust=x-max(v)
    assert abs(robust-(min(x,da)+min(0.,off)))<=tol
    assert abs(robust-(w-max(0.,off)-max(0.,-on_n)))<=tol
    emit(tag,'N_on N_off and S vs C/N_on/N_off/N_all; min',on_n,off_n,*gaps,robust)
    return robust
rv=[]
for s in seeds+['average']:
    rv.append(compare(s,v(s,S),v(s,N),v(s,W),on[s]['D_A'],on[s]['off_signed'],2e-10))
same(mean(rv[:3]),rv[-1]) # verified special case, not a general commuting identity
ends43=json.loads(read(*pins[43]))['endpoints']
side=read(*pins[45]).splitlines()[7].split('\t')
assert side[0]=='mean'
x,n,w=[ends43[q]['point'] for q in ('W1','W4','W2')]
assert abs(w-float(side[1]))<1e-6
compare('AutoBot WOMD pooled, side rounded',x,n,w,float(side[2]),float(side[3]),2e-6)
# Hypothetical inner grid candidates with the same setting. Same >= U*-SE set first attainable at grid 7.
# These are feasibility examples for the selection inequalities, not actual dev data.
for diag,curve in (('early',[2.,2.8,2.95,3.]),('late',[2.,2.05,2.2,3.])):
    # Strictly increasing rates would select 10 at maximum; assume worse rows elsewhere, all earlier rows <1.8.
    assert curve[-1]-max(curve[:-1])>1e-6
    assert min(curve)>=curve[-1]-1.2
    rs=[.20,.28,.40,.60]
    slopes=[(curve[j+1]-curve[j])/(rs[j+1]-rs[j]) for j in range(3)]
    emit('constructed dev example',diag,'U7,U8,U9,U10',*curve,'slopes',*slopes)
emit('A-gate identities and inequality examples passed')

# The cost of resolving conflicts within S-gate groups for a policy limited to C or the deployed N6.
gain=Q["supplement"]["gain21_tables"]["gain_appendix_mm"]
for s,grow in zip(seeds+["average"],gain):
    assert grow[1]==([int(s)] if s!="average" else list(map(int,seeds)))
    x,y,w,t=[v(s,k) for k in (S,N,W,A)]
    hn=grow[4]
    da,off,toff=[on[s][k] for k in ("D_A","off_signed","T_off")]
    missed=(toff-off)/2
    avoided=(toff+off)/2
    nv=x-da
    h_on=hn-avoided
    r=da-h_on-missed
    same(r,w-hn)
    same(r,grow[-1])
    assert nv>0>max(-off,x-t) and min(missed,avoided,h_on)>0
    same(x-max(nv,0,x-t)-max(0,-off),da)
    emit("C/N6 optimal by group, optimal by window, additional on/off, target / on, target / total, R",s,
         nv,y+hn,h_on,missed,da/h_on,da/(h_on+missed),r)
emit("Comparators and target fractions verified.")

# Off S, allow perfect ex post C/N6 selection. On S, fix C, original or strict for that seed.
lower=[]
for j,s in enumerate(seeds):
    x,y,w,tt=[v(s,k) for k in (S,N,W,A)]
    h=O["systems"][s]["N6-1se - C-med"]["value"]
    da,off,toff=[on[s][k] for k in ("D_A","off_signed","T_off")]
    missed=(toff-off)/2; avoided=(toff+off)/2
    gap=da-missed
    same(gap,w-avoided)
    same(gap,x-(y+avoided))
    # Strict H = F*Y by nesting; E[(1-A)H] >= -avoided.
    hbound=x-h-toff
    cgap=x-missed
    bound=min(gap,hbound,cgap)
    same(bound,x-max(0.,x-da,h+avoided)-missed)
    assert x-tt<0 and gap>0
    grow=Q["supplement"]["gain21_tables"]["W2_side_mm"][j]
    aa=grow[4]+missed;ba=grow[5]-avoided
    same(aa+ba,da)
    gs=[v(s,k) for k in (family[0],family[2])]
    assert min(da,w)>max(gs)
    row=(missed,avoided,gap,hbound,cgap,bound,aa,ba,da-gs[0],da-gs[1],w-gs[0],w-gs[1])
    lower.append(row)
    emit(s,'missed avoided onN-gap onH-bound onC-gap min aA bA DA-Gs(sys,rec) W2-Gs(sys,rec)',*row)
plan_avg=list(map(mean,zip(*lower)))
emit("averaged; same columns",*plan_avg)
assert plan_avg[5]>0 and plan_avg[2]<D
emit("WOMD AB: onN-gap with off oracle",float(side[2])-float(side[5]))
# 07 sharp bounds in the relaxed continuous nonincreasing two-stratum model.
z7,x7,y7=[R[seeds[1]][arm]['day_equal_rate'] for arm in ('N6-1se','S','N6')]
ka,la=x7-z7,y7-x7
gmax=(mu1-mu2)*(y7-z7)/la
decline=mu2-(ka/la)*(mu1-mu2)
same((ka*mu1+la*decline)/(ka+la),mu2)
same(wr-(ka*la/(ka+la))*gmax,v(seeds[1],S)-vh-ka*mu1)
emit("07 stylized monotone g-upper, W-low, W-high, rejected group mean, terminal",gmax,wr-ka*la*gmax/(ka+la),wr,decline,2*decline-mu1)
# Same native and selected performance, different calibrated unselected loss.
k=5.
assert abs(k)==abs(-k) and abs(1+k)-abs(1-k)==2.
emit("All extended point comparisons passed")
