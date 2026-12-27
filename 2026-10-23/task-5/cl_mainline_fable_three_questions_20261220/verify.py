"""Arithmetic audit. No per-window data. Reproduce stdout with python -I -B verify.py."""
import itertools as it, json, sys, math
from statistics import mean as avg
from pathlib import Path
P=Path(__file__).resolve().parents[1]
def read(f):return (P/f).read_text(encoding='utf-8-sig')
def js(f):return json.loads(read(f))
def say(*v):print(' '.join(f'{x:.9f}' if isinstance(x,float) else str(x) for x in v))
def match(x,y,tol=1e-8): assert abs(x-y)<tol,(x,y)
say('python -I -B verify.py',sys.version.split()[0],'deterministic aggregates; solver versions below')
q=js('cl989_keyan3_dispatch_womd_open_readings/exec/READINGS.json')
w=json.loads(read('cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt').splitlines()[2].split(' ',3)[-1])
base='cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/'
n=js(base+'contrasts_theta.json.indexed')['tables']
act=js(base+'action_rates.json')
seeds=['20261006','20261007','20261008']
Q=q['three_seed_means']
def m(key):return Q[key]['mean']
say('WOMD AB, type d P worst signed rho spearman worst/P-1 alignedP')
for typ,d in it.product(['N1','N1b'],['0.1','0.3','1','3']):
    p,l,b,r,c,a=[m('search|'+typ+'|'+d+'|'+k) for k in ['P_bar','worst_loss','signed_gain','rho','P_vs_H_spearman_replaceable','aligned_max']]
    say(typ,d,p,l,b,r,c,l/p-1,a)
say('WOMD H by seed then mean')
hs=[q['n2'][s+'|0.1']['R']['H_bar'] for s in seeds]
say(*hs,avg(hs))
for k in Q:
    if k.startswith(('step1a|0.1|','step1a|ordinary|','N2|0.1|')):say(k,m(k))
for k,v in q['12a'].items():
    a=[v['per_seed'][s]['point'] for s in seeds]
    match(avg(a),v['pooled_mean_of_ratios'])
    say('12a',k,*a,avg(a))
say('WOMD calibrated, paired 95 bounds for original rows')
for k in ['W4','W2','W1']:
    e=q['endpoints'][k];say('AB',k,e['point'],*e['A95'])
say('AB delta, W2 AF',q['thresholds']['delta_W_mm'],*q['endpoints']['W2']['AF'])
for k,v in q['descriptive'].items():say('AB',k,v['point'],*v['A95'])
for k in ['S(F0)','N6','S_donor','M1']:say('AB',k,q['arms_pooled'][k+'-C-eval']['point'])
d=q['descriptive']['C-eval-C-train']['point']
say('AB N6 vs train, S vs train',*(q['endpoints'][k]['point']+d for k in ['W4','W1']))
wf={u[4]:u[5:8] for u in w['core'] if len(u[3])==3}
for k,v in wf.items():say('WF',k,*v)
say('WF delta, N6 vs train, S vs train',w['threshold'][1],*(wf[k][0]+wf['B_minus_W3'][0] for k in ['W4','W1']))

D=json.loads('\n'.join(read('cl286_noise_controls_execution/REPORT_CL286.md').splitlines()[138:4797]))['search']
docs=['cl182_seed1_scoring_store_b6/REPORT_CL182.md','cl152_seed2_oracle_descriptives/REPORT_CL152.md','cl167_seed3_scoring_and_descriptives/REPORT_CL167.md']
target={}
for s,doc,idx in zip(seeds,docs,[(110,122,144),(11,50,58),(81,124,132)]):
    data=read(doc).splitlines()
    target[s]=tuple(float(data[i-1].split('|')[5 if s==seeds[0] else 2].strip().replace('\u2212','-')) for i in idx)
    say('AB nuPlan dev H W M',s,*target[s])
methods=['N1','N1b'];doses=['0.1','0.3','1.0','3.0']
pts={s:[] for s in seeds}
say('AB nuPlan dev method d P loss M rho corr ratio(P32,U32) per-seed then avg')
for typ,d in it.product(methods,doses):
    rows=[]
    for s in seeds:
        u=D[s][typ][d];h=target[s][0]
        match(u['H'],h)
        for k in ('P','worst','mean'):assert (u[k]['n_windows'],u[k]['n_days'])==(2915,40)
        p,l,b,r=[u[k]['point'] for k in ('P','worst','mean','rho')]
        match(p/h,r)
        rows.append([p,l,b,r,u['spearman'],u['P32']['point']/u['U32']])
        pts[s].append((l,b,p,typ+'/'+d))
    say(typ,d,*map(avg,zip(*rows)), 'rho32x3',*(row[-1] for row in rows))
def pairs(A,t,j=0):
    for a,b in it.combinations(A,2):
        if a[j]==b[j]:continue
        z=(t-a[j])/(b[j]-a[j])
        if -1e-10<=z<=1+1e-10:
            v=[x+z*(y-x) for x,y in zip(a[:3],b[:3])]
            match(v[j],t);yield (*v,a[3]+'+'+b[3],z)
def tris(A,l,m):
    for a,b,c in it.combinations(A,3):
        x,y=a[0]-c[0],a[1]-c[1]
        u,v=b[0]-c[0],b[1]-c[1]
        det=x*v-y*u
        if abs(det)<1.e-13:continue
        j,k=((l-c[0])*v-(m-c[1])*u)/det,(x*(m-c[1])-y*(l-c[0]))/det
        if min(j,k,1-j-k)>=-1.e-10:
            out=[j*a[i]+k*b[i]+(1-j-k)*c[i] for i in range(3)]
            match(out[0],l);match(out[1],m)
            yield (*out,a[3]+'+'+b[3]+'+'+c[3],j,k,1-j-k)
say('Post hoc aggregate mixtures. Selection is global per seed, not per window. Report P/H for each solution.')
def segment(i,t,A):
    choices=[r for a,b in zip(A,A[1:]) for r in pairs([a,b],t,i)]
    assert len(choices)==1
    return choices[0]
results=[]
for s in seeds:
    h,L,M=target[s];A=pts[s]
    vals=[]
    for name,a in zip(methods,(A[:4],A[4:])):
        for axis,t in enumerate((L,M)):
            l,mixmean,p,nm,z=segment(axis,t,a)
            vals.append(p/h);say(s,'adjacent',name,'match','WM'[axis],nm,'mix2',z,'W M P ratio',l,mixmean,p,p/h)
    B=list(pairs(A,L))
    C=list(tris(A,L,M))
    b=max(B,key=lambda r:r[2])
    # Primal optimality for single-budget LP by feasible vertices and a dual supporting line
    aa,bb=[next(x for x in A if x[3]==nm) for nm in b[3].split('+')]
    slope=(bb[2]-aa[2])/(bb[0]-aa[0]);intercept=aa[2]-slope*aa[0]
    assert slope>0 and intercept>=0
    for x in A:assert x[2]<=intercept+slope*x[0]+1e-8
    match(intercept+slope*L,b[2])
    say(s,'at W attainable M',min(x[1] for x in B),max(x[1] for x in B),'target M',M)
    say(s,'maximum P if W<=L',*b,'P/H',b[2]/h,'slope intercept',slope,intercept)
    vals.extend([b[2]/h,b[2],h-b[2]])
    if C:
        c=max(C,key=lambda r:r[2])
        say(s,'maximum P simultaneous W M',*c,'P/H',c[2]/h,'min P/H',min(r[2] for r in C)/h)
        vals.append(c[2]/h)
    else:say(s,'simultaneous infeasible')
    results.append(vals)
    if s!=seeds[0]:
        err=[abs(segment(1,M+dm,a)[2]/h-vals[i]) for a,i in [(A[:4],1),(A[4:],3)] for dm in [-.0005,.0005]]
        say('display rounding sensitivity (if nearest) ratio abs upper for W-budget and adjacent-M',.0005*slope/h,max(err))
say('mean N1@W N1@M N1b@W N1b@M pooledMax@W ratio P H-P max@both(if all feasible)',*map(avg,zip(*results)))
say('Heldout AB. Direct contrasts (day/cluster nominal 98.75).')
def get(k,s='average'):return n[k][s]['point']
for k in ['S-C-med','N6-C-med','S-N6','S-A-S','S-W-S-system','S-W-S-recording','N6-W-N6-system','N6-W-N6-recording','N6-M1','M2-C-med','S-allocation','N6-allocation']:
    v=n[k]['average'];match(avg(get(k,s) for s in seeds),v['point'])
    say(k,v['point'],*(v[t][u] for t in ('day','cluster') for u in ['low','high']))
for arm in ['S','N6']:
    rows=[]
    for s in seeds:
        a=act[s][arm]['acted'];g=get(arm+'-C-med',s)
        p=a/4081
        ds,dr=[get(arm+'-W-'+arm+'-'+t,s) for t in ('system','recording')]
        for t in ('system','recording'): assert act[s]['W-'+arm+'-'+t]['acted']==a
        rows.append([g,p,(1-p)*g,ds,dr,g-ds,g-dr,ds-(1-p)*g])
        say(s,arm,'k',a,'G p model system rec Wsys Wrec err',*rows[-1])
    say('mean',arm,*map(avg,zip(*rows)))
for t in ('system','recording'):
    X=get('S-C-med');Y=get('N6-C-med');J=get('S-A-S')
    d=get('S-W-S-'+t);e=get('N6-W-N6-'+t)
    match(X-Y,get('S-N6'))
    say(t,'NminusSownGateEffects, A-S/C, WS/N6, WS/WN6, z for no interaction',e-d,X-J,X-d-Y,X-d-Y+e,X-d-J)
say('Toy menu L=48 b=58, hit incoming and exact ordered pair',1-math.comb(672-14,58)/math.comb(672,58),58/672)
# Independent LP check: use HiGHS on all 8 choices with inequalities,
# verify the dual supporting plane separately and allow a zero option.
import numpy as np,scipy
from scipy.optimize import linprog
say('Cross check scipy HiGHS',scipy.__version__,'numpy',np.__version__)
for s,row in zip(seeds,results):
    h,L,M=target[s]
    # Collect the arrays separately from the dev search summaries
    raw=[D[s][t][d] for t in methods for d in doses]
    y=np.array([u['P']['point'] for u in raw]+[0.])
    A=np.array([[u['worst']['point'] for u in raw]+[0.],[-u['mean']['point'] for u in raw]+[0.]])
    for i in (1,2):
        b=np.array([L,-M])[:i]
        r=linprog(-y,A_ub=A[:i],b_ub=b,A_eq=np.ones((1,9)),b_eq=[1],method='highs')
        assert r.success
        alpha=-r.ineqlin.marginals
        z=float(-r.eqlin.marginals[0])
        assert min(alpha)>0 and (z+alpha@A[:i]-y).min()>=-1e-7
        match(z+alpha@b,-r.fun,1e-7)
        match(-r.fun/h,row[4 if i==1 else 7])
        say('HiGHS',s,i,'outcome ratio dual alpha [beta] intercept',float(-r.fun),float(-r.fun/h),*map(float,alpha),z)
        # if two targets were reported rounded to 0.001 mm solve adverse and favorable corners
        if s!=seeds[0]:
            ratios=[]
            for delta in (-.0005,.0005):
                v=linprog(-y,A_ub=A[:i],b_ub=b+delta,A_eq=np.ones((1,9)),b_eq=[1],method='highs')
                assert v.success
                ratios.append(float(-v.fun/h))
            say('corners',*ratios)
rates=js(base+'matching_rates.json')
support=js(base+'o10.json')
say('Overlap and dilution. k replaced among n selected; D actual gap; ratio raw counts, not day weighted')
for arm in ['S','N6']:
    rows=[]
    for s in seeds:
        info=rates[s][arm]
        N=support[s]['blind_members'];assert N==4081 and support[s]['P_diff_unavailable']==0
        a=act[s][arm]['acted'];g=get(arm+'-C-med',s)
        assert info['matched_count']==a
        k=info['system']['not_selected'];div=k/a
        match(div,info['system']['divergence_rate'])
        ra=info['recording']['not_selected']
        gap=get(arm+'-W-'+arm+'-system',s)
        values=[div,1-a/N,div*g,gap,gap-div*g]
        rows.append(values)
        say('overlap',arm,s,'n k k_rec unseen_both',a,k,ra,N-a-k,'d random_d dG D D-dG',*values)
    say('overlap mean',arm,*map(avg,zip(*rows)))
say('Post hoc two-constraint mean optimum P and H-P',
    avg(row[-1]*target[s][0] for s,row in zip(seeds,results)),
    avg((1-row[-1])*target[s][0] for s,row in zip(seeds,results)))
say('1m all translation minus donor rho difference percentage points',100*(m('search|N1b|1|rho')-q['12a']['swap|donor']['pooled_mean_of_ratios']))
say('WF W2,a,b',*w['W2_side_mm'][-1][3:6])
say('Scale: W2 point and upper 95 as % of delta for each WOMD')
for v,t in [(q['endpoints']['W2'],q['thresholds']['delta_W_mm']),(dict(point=wf['W2'][0],A95=wf['W2'][1:]),w['threshold'][1])]:
    say(100*v['point']/t,100*v['A95'][1]/t)
say('PASS')
