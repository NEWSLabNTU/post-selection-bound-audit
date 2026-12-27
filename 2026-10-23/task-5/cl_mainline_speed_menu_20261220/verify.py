"""Aggregate-only. Run in T5 with python -I -B cl_mainline_speed_menu_20261220/verify.py."""
from pathlib import Path
from statistics import mean
from math import fsum
import json,sys,ast,collections
base=Path(__file__).resolve().parent.parent
def read(p): return (base/p).read_text(encoding='utf-8-sig')
def j(p): return json.loads(read(p))
def show(*a): print(' '.join(f'{x:.8f}' if isinstance(x,float) else str(x) for x in a))
def chk(a,b): assert abs(a-b)<1e-9,(a,b)
ids=['20261006','20261007','20261008']
path=Path('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered')
t=j(path/'contrasts_theta.json.indexed')['tables']
v=j(path/'speed.json')
cov=j(path/'coverage.json')
g=j(path/'o3_selection.json')
a=j(path/'action_rates.json')
assert v['unavailable_speed_windows']==0
bands=['v0<0.5','0.5<=v0<5','v0>=5']
dev=j('cl259_direction_prior_selection_controls/results/real/out/SUMMARY.json')['results']
alt=j('cl290_own_swap_override/part1/results/real/out/SUMMARY.json')['results']['average']['pairs']
w=j('cl989_keyan3_dispatch_womd_open_readings/exec/READINGS.json')
show('Python',sys.version.split()[0],'stdlib deterministic mm except rates; signed improvement = reference error minus method error')
show('I Cell-conditional means. raw frequency x day-weighted mean is a HYBRID proxy only.')
show('seed P3 days windows rS rN S-C N-C W2 mS mN frequencyTerm compositionTerm windowShareTimesCellW2')
proxies=[]
for s in ids:
    rows=[]
    for k,b in enumerate(bands):
        c=v['bands'][b][s]
        cnt=c['counts']
        def get(z):
            r=c[z]['day_equal'] if z.endswith('_rate') else c[z]
            assert all(cnt[f]==r[f] for f in ['windows','recordings','days'])
            return r['value']
        p,q=get('S_rate'),get('N6_rate')
        y=get('N6 - C-med');d=get('S - N6');x=y+d
        m,n=x/p,y/q
        rate,mix=(p-q)*(m+n)/2,(p+q)*(m-n)/2
        chk(rate+mix,d)
        frac=cnt['windows']/cov['eligible']
        rows.append((frac,d*frac,y*frac))
        show(s,k,cnt['days'],cnt['windows'],p,q,x,y,d,m,n,rate,mix,d*frac)
    chk(fsum(r[0] for r in rows),1)
    approx=fsum(r[1] for r in rows);true=t['S-N6'][s]['point']
    proxies.append([true,approx,approx-true,rows[2][1],rows[2][1]/approx,rows[0][2]])
show('seed W2 hybrid hybrid-W2 hybridFast hybridFast/hybrid hybridChangeW2IfN6AbstainsLow')
for s,r in zip(ids,proxies): show(s,*r)
r=list(map(mean,zip(*proxies)));chk(r[0],t['S-N6']['average']['point'])
show('mean (ratio of means in col5)',*r[:4],r[3]/r[1],r[5])
show('P3 speed conditional W2 equally across seeds',*[mean(v['bands'][b][s]['S - N6']['value'] for s in ids) for b in bands])
show('II exact toy example, two equally weighted days with fast counts 3 and 1 out of 4, slow counts 1 and 3. t, meanFast,meanSlow,fastContr,slowContr,overall,fastFraction')
for h in (-4,0,4):
    f1,f2=5+h,5-h
    l1,l2=1+h,1-h
    f=(3*f1+f2)/8;l=(l1+3*l2)/8
    chk(f+l,3)
    show(h,mean([f1,f2]),mean([l1,l2]),f,l,f+l,f/(f+l))
show('III P6 held-out original grid and 1se grid; tau column is 1se only')
for s in ids:show(s,*g[s]['pair'],g[s]['tau'],a[s]['N6']['acted'],a[s]['N6-1se']['acted'])
show('IV dev. seed, fold (zero-based), alpha_N1, step N1=N2, tau_N1=tau_N2, maxPossibleStepDiff, kappa6, grid6, lambda_S, lambda_C, lambda_CG')
params=[]
for s in ids:
    fold=dev['per_fold'][s]
    for k in range(5):
        m,n,b,sel,z,cg=[fold[f+'|F0'][k]['chosen'] for f in ('N1','N2','N6','S','C','CG')]
        assert all(m[u]==n[u] for u in ('alpha','tau','p','grid'))
        t1=float(m['tau']);p=m['p'];gap=max(p-max(0,t1),0)
        show(s,k,m['alpha'],p,t1,gap,b['p'],b['grid'],sel['lam'],z['lam'],cg['lam'])
        params.append((gap,p,sel['lam'],z['lam'],cg['lam']))
show('counts equivalent N1,N2 by construction, N1 step=150, lambda_S>=1.5, lambda_C=.1, .2<=lambda_CG<=.5',sum(d[0]==0 for d in params),sum(d[1]==150 for d in params),sum(d[2]>=1.5 for d in params),sum(d[3]==.1 for d in params),sum(.2<=d[4]<=.5 for d in params))
def gain(s,k):return dev['systems'][s]['arms'][k+'|F0']['1_U_increment_over_Cmed']['value']
show('N1 N2 N2-N1 N1acts N6acts (actual outer totals)')
for s in ids:
    show(s,gain(s,'N1'),gain(s,'N2'),gain(s,'N2')-gain(s,'N1'),*[dev['systems'][s]['arms'][k+'|F0']['2_action_rate_count']['acted'] for k in ('N1','N6')])
show('V M1 and N6 single reference, S-M1 derived by paired point identity; NO new interval for S-M1')
show('domain N6-C M1-C S-C N6-M1 N6-M1_band_lo hi S-M1 S-N6')
def avg(arm):return mean(gain(s,arm) for s in ids)
ap=alt['N6 - M1']['1_U']
z=ap['value']
show('D_dev',avg('N6'),avg('N6')-z,avg('S'),z,ap['band']['low'],ap['band']['high'],avg('S')-avg('N6')+z,avg('S')-avg('N6'))
for s in ids+['average']:
    z=t['N6-M1'][s];x=t['S-C-med'][s]['point'];y=t['N6-C-med'][s]['point'];chk(x-y,t['S-N6'][s]['point'])
    show('D_hold_'+s,y,y-z['point'],x,z['point'],z['day']['low'],z['day']['high'],x-y+z['point'],x-y,'cluster',z['cluster']['low'],z['cluster']['high'])
def arm(k):return w['arms_pooled'][k+'-C-eval']['point']
z=w['descriptive']['N6-M1']
chk(arm('N6')-arm('M1'),z['point']);chk(w['endpoints']['W2']['point'],arm('S(F0)')-arm('N6'))
show('W',arm('N6'),arm('M1'),arm('S(F0)'),z['point'],*z['A95'],arm('S(F0)')-arm('M1'),arm('S(F0)')-arm('N6'),'companion',*z['companion']['A98'])
show('dev_N1-5',*[avg('N'+str(i)) for i in range(1,6)])
show('W_N1-5',*[arm('N'+str(i)) for i in range(1,6)])
show('VI menu and predictor. S Sdonor Sperm N6 donor/S donor-N6 S-donor')
show(avg('S'),avg('Sdonor'),avg('Sperm'),avg('N6'),avg('Sdonor')/avg('S'),avg('Sdonor')-avg('N6'),avg('S')-avg('Sdonor'))
show('VII toy directional counterexample. r=(10,-1,-1) repeated, v=(1,1,1), inner product per triple=8, m=1. lambda, kappa, g+, g-')
for lam in (.7,1,2):
    def y(u):return (abs(10*lam-u)+2*abs(-lam-u))/3
    for k in (.05,.1,.2,.3,.5,.75,1.):
        chk(y(0)-y(k),-k/3);show(lam,k,y(0)-y(k),y(0)-y(-k))
show('VIII speed-scope outer export schema, original order and supplemental header')
src='cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/outer30_r2/summary30.py'
names={}
for f in ast.parse(read(src)).body:
    if isinstance(f,ast.Assign) and isinstance(f.targets[0],ast.Name) and f.targets[0].id in ('ORDER','HEAD'):
        names[f.targets[0].id]=ast.literal_eval(f.value) if f.targets[0].id=='ORDER' else ast.literal_eval(f.value.func.value).split()
for k in ('ORDER','HEAD'):
    show(k,len(names[k]),*names[k])
assert len(names['ORDER'])==8 and len(names['HEAD'])==33
show('done')
