"""Reproduce the note from released aggregates and mathematical examples only.
From T5 run python -IB -X utf8 cl_mainline_step_limits_20261221/limits.py
No arguments, network, data recovery, randomization or writes.
"""
from pathlib import Path
from math import sqrt, isclose
import contextlib, io, runpy, json, hashlib
root=Path(__file__).resolve().parents[1]
pins={17: ('cl999_heldout_protected_build_prep/exec_glue/cl999h/SHA256SUMS_SUMMARIES_CL999H_02.txt', 'db138cb27b06739d725ff1b6add6b7fe280c13b5351bba9483ee80d75f6d27f5'), 24: ('cl259_direction_prior_selection_controls/code/cl259_core.py', '1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68'), 96: ('cl_mainline_overlap_20261221/audit.py', 'e88b7b2a3129d99dea756ba34347c2318e660a92c5f411757dd0f6f1841bdaa5'), 97: ('cl_mainline_overlap_20261221/CHECKS.txt', 'b2502b2c7e6f740230b986d56ac0b884367d1178da5981c38d81ef7381a491d7'), 209: ('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/o18_marginal.json', '7ce3a116426bd97e747711869ec6089baa0eec711a5ecca9ed3ef6428afd676c'), 210: ('cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl259_core.py', '1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68'), 211: ('cl1330_keyan10/ndp/s5_staged/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl259_core.py', '1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68')}
def check(i):
    name,dig=pins[i]
    p=root/name
    assert hashlib.sha256(p.read_bytes()).hexdigest()==dig
    return p
for i in pins:check(i)
def read(i):return check(i).read_text('utf-8-sig')
assert pins[24][1]==pins[210][1]==pins[211][1]
assert pins[209][1]+' *registered/o18_marginal.json' in read(17)
allrow=json.loads(read(209))['all']
assert [allrow['counts'][x] for x in ['days','recordings','windows']]==[243,243,4817]
with contextlib.redirect_stdout(io.StringIO()) as b:
    g=runpy.run_path(str(check(96)))
assert b.getvalue().splitlines()==read(97).splitlines()
keys=g['keys']
same=g['same']
delta=g['delta']
def emit(*args):
    print(' '.join(f'{a:.9f}' if type(a)==float else str(a) for a in args))
def rowvals(r):
 j,c,y,add=(r[x]['value'] for x in ('J_native','C-med - S0','N6 - C-med','S - N6'))
 f,a=[r[x+'_rate']['day_equal']['value'] for x in ['N6','S']]
 return j,j-c,y,y+add,f,a,r['counts']['days'],r['counts']['windows']
def groups(g,k):
 for key in ('actual_J','P_diff'):
  e=g['order'][key][k];yield key+'q',{x[:2]:v for x,v in e['margins'].items() if x[0]=='Q'};yield key+'c',e['cells']
 yield 'speed',{b:v[k] for b,v in g['speed']['bands'].items()}


def split(y,x,f,a):
    assert a>0 and f>0
    rate=(a-f)*(x/a+y/f)/2
    eff=(a+f)*(x/a-y/f)/2
    same(rate+eff,x-y)
    return y/f,x/a,rate,eff
def minimum_m(s,w,ell):
    D=s-w
    h=(ell-w)/2
    if D<=0:return ell
    return (ell+2*D+sqrt((ell+2*D)**2-8*D*h))/2
def fixed(s,w,ell,r):
    return max(s/r,(s-w)/(1-r),ell+(s-r*w)/max(r,1-r))
def conds(k):
    return dict(groups(g,k))
def steps(gg):
    tmp=[]
    for key,r in gg.items():
        j,c,y,x,f,a,h,n=rowvals(r)
        if f>0:tmp.append((abs(y)/f,(2*c-y)/f,key))
    return max((l,key) for l,u,key in tmp),min((u,key) for l,u,key in tmp)
def line(gg):
    # max of lines and zero. A minimizer is a boundary or an intersection.
    ll=[(0.,0.,'zero')]+[(*rowvals(v)[2:4],s) for s,v in gg.items()]
    points=[0.,1.]+[(x-u)/(y-v) for y,x,_ in ll for v,u,_ in ll if y>v]
    def loss(r):return max(r*y-x for y,x,_ in ll)
    e,r=min((loss(r),r) for r in points if 0<=r<=1)
    tight=[key for y,x,key in ll if abs(r*y-x-e)<1.e-7]
    assert e<=min(loss(i/1000) for i in range(1001))+1.e-9
    lo=max([0.]+[x/y for y,x,_ in ll if y<0])
    hi=min([1.]+[x/y for y,x,_ in ll if y>0])
    assert (e<1.e-8)==(lo<=hi and all(x>=0 for y,x,_ in ll if y==0))
    return (e,r if e>0 else '-',lo,hi,' & '.join(tight))
def gain(gm):return gm['acted_U']/gm['acted_per_mm']
def U(r):
    j,c,y,x,f,a,h,n=rowvals(r)
    return h*(2*c-y)/243
print('mm throughout, all means include abstentions unless conditioned. deterministic checks')
for j,k in enumerate(keys):
    s,w,D,T,DA,O,to,u,v,aA,bA,hS,hN,*_=g['values'][j]
    f,a=g['get'](k,'N6'),g['get'](k,'S')
    rows=allrow['values'][k]
    assert all((r['days'],r['recordings'],r['windows'])==(243,243,4817) for r in rows.values())
    J,c0,w0,d0=(rows[n]['value'] for n in ['J_native','C-med - S0 (background)','N6 - C-med','S - N6'])
    same(w,w0);same(D,d0);same(c0,g['native']['systems'][k]['C-med - S0']['value'])
    C=J-c0
    ell=w+2*hN
    m=minimum_m(s,w,ell)
    r=1-D/m
    same(fixed(s,w,ell,r),m)
    same(w+m*(m-ell)/(2*(m-hN)),s)
    assert min(fixed(s,w,ell,i/10000) for i in range(1,10000))>=m-1e-10
    z=conds(k)
    G=g['geometry']['systems'][k]['groups']
    S,V=[gain(G[q]) for q in ['V_prime','V_double']]
    emit(k,'s w D T DA O ell mNeed peak-at-mNeed mNeed0.6 mNeed0.5',s,w,D,T,DA,O,ell,m,r,fixed(s,w,ell,.6),fixed(s,w,ell,.5))
    emit(k,'J calibrationGain C U_global U_speed U_Jq Ls d2_on_A I_cap |X|/Ls ell/mNeed',J,c0,C,2*C-w,sum(map(U,z['speed'].values())),sum(map(U,z['actual_Jq'].values())),S,V,S+V,(s+2*hS)/S,ell/m)
    emit(k,'Nrate Srate Nper Sper rateTerm perTerm full Nmin-per Nneed-per',f,a,*split(w,s,f,a),ell/f,m/f)
    for name,gg in z.items():
        lo,hi=steps(gg)
        emit(k,name,'max lower / min upper(active mean)',*lo,*hi,'chord miss / r / rlo / rhi / binding',*line(gg))
    Q=z['actual_Jq']['Q1']
    n,sa,sf=g['row'](Q)[:3]
    _,c,y,x,fr,ar,days,_=rowvals(Q)
    qhi=U(Q);other=f-sf/4860
    emit(k,'Q1 n S N days Nrate Srate U_local U_Zcond U_full fRestMax restMeanMin restMeanNeed restNeed0.6',n,sa,sf,days,fr,ar,2*c-y,(2*c-y)/(fr-ar),qhi,other,(ell-qhi)/other,(m-qhi)/other,(fixed(s,w,ell,.6)-qhi)/other)
    emit(k,'Q1-F raw mass floor, at most excess F mass, U if all outside Q1 capped at 100',sf/4860,f-g['rates'][k]['N6']['acted']/4860,qhi+other*100)
    for name,r0 in z['actual_Jq'].items():
        J0,c,y,x,fr,ar,days,n=rowvals(r0)
        emit(k,name,'calGain C y x D f a Nper Sper rateTerm perTerm',J0-c,c,y,x,x-y,fr,ar,*split(y,x,fr,ar))
    for name in ('actual_Jc','P_diffc'):
        gg=z[name]
        e,rbest,lo,hi,binding=line(gg)
        for tag in (binding.split(' & ') if e>0 else []):
            if tag=='zero':continue
            J0,c,y,x,fr,ar,days,n=rowvals(gg[tag])
            emit(k,name,tag,'n days y x miss',n,days,y,x,rbest*y-x)
    if j==1:
        ex=z['P_diffc']['Q3|L=27-52']
        _,_,y,x,*rest=rowvals(ex)
        assert y>0>x
        emit('07 P_diff selected example: gap for any / at .6',-x,.6*y-x)
        _,_,lo,hi,_=line(z['actual_Jq'])
        emit('07 Jq exact profile necessary m: at left, right, min',fixed(s,w,ell,lo),fixed(s,w,ell,hi),min(fixed(s,w,ell,t) for t in [lo,hi,.5]))
        emit('07 Q1 and conditional cap Dmax=105 /110 /120 mm',*(qhi+other*l for l in [105,110,120]))
        emit('07 Z off Y abs, pos, neg; min d2(full), max d2(full)',to,u,v,V+to,V+2*C-w-(ell-to))
        emit('07 angle example: c, y, d_out, d_through, gain.6_out, gain.6_through',73.,-44.,44.,190.,73-abs(73+.6*44),73-abs(73-.6*190))
        emit('07 speed raw S/N, within-band Y and rates per arm')
        for name,row in z['speed'].items():
            emit(name,*g['row'](row)[:3],rowvals(row)[2],*rowvals(row)[4:6])

def design(A,B):
    return A,B,A/(A+B),A*B/(A+B),1-delta/A,delta/B,max(.4*A,.6*B)
print('Pre-test sensitivity: A B a* R* lower upper R(.6), same old delta, descriptive stress only')
for metric in ('point','point+SE','upper'):
    def val(name,k):
        b=g['tab']['tables'][name][k]
        if metric=='upper':return b['day']['high']
        return b['point']+(b['day']['se'] if metric=='point+SE' else 0)
    emit(metric,*design(*(max(val(nm,k) for k in keys) for nm in ('S-C-med','S-N6'))))
emit('hard rectangle .60 s D ceilings',delta/.4,delta/.6)
ab=g['ab']
emit('AutoBot WOMD (arithmetic only, do not transfer Delta)',*design(ab['W1']['point'],ab['W2']['point'])[:4],.4*ab['W1']['point'])
for k,(s,w,D,*_) in zip(g['seeds'],g['values']):
    a=s/(s+D)
    emit(k,'a* R* R(.6) R(.5) R(.62)',a,s*D/(s+D),max(.4*s,.6*D),max(.5*s,.5*D),max(.38*s,.62*D))
def left(a):
    return (1-sqrt(1-a))**2 if a<=.75 else a-.5
def plus(a):return max((1-a)/2,left(a))
def both(a):return max(a,1-a)/2
def phi(t,r):return t-abs(r-t)
def miss(f,r,a):
    return f(r)-max(f(0),f(1),f(a))
c=3-2*sqrt(2)
a0=1-2*c
aboth=1/(1+4*c)
def competitive(a):return max(both(a)/.25,plus(a)/c)
print('Worst missed gain, divided by m, units free. a L+ R+ all nonnegative competitive')
for a in (.4,.5,aboth,.60,.62,a0,.7,.75,.8):
    emit('loss',a,left(a),(1-a)/2,both(a),plus(a),competitive(a))
emit('mm D design: .60 m upper sufficient for delta on nonneg subset then all',5*delta,delta/.3)
assert min((plus(i/10),i) for i in range(1,10))[1]==6
assert min((competitive(i/10),i) for i in range(1,10))[1]==6
# Extremizers use constant 1D trajectories and unit length. No evaluation data.
for i in range(1,1000):
    a=i/1000
    r=(1+a)/2
    same(miss(lambda b:phi(r,b),r,a),(1-a)/2)
    r=a/2
    same(miss(lambda b:phi(r,b),r,a),a/2)
    r=min(.5,1-sqrt(1-a))
    wt=1/(2*(1-r))
    fun=lambda b:wt*phi(r,b)+(1-wt)*b
    same(fun(1),0.)
    same(miss(fun,r,a),left(a))
    assert plus(a)>=c-1.e-12 and both(a)>=.25 and competitive(a)>=competitive(aboth)-1.e-12
    # check each possible left peak under the secant bound (numerical check, not the proof)
    for j in range(1,i):
        x=j/1000
        assert (a-x)*min(1,x/(1-x))<=left(a)+1.e-12
# positive end point and fixed start, no single endpoint-adaptive rule guarantees a realized probe optimum
def example(r):return min(4*r,1-(r-.25)*(.8/.75))
a=1/1.8
same(example(1),.2)
assert example(a)<.9 and example(a)>a and example(.25)==1
emit('pure endpoint probe example a g(a) g(.25) w',a,example(a),example(.25),example(1.))
print('Verified signed aggregates, support, active rates, slopes, extrema including 999 probes, and 498501 left-peak pairs')
