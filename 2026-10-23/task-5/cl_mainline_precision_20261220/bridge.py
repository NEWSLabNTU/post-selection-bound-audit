"""Paired selector calculations on registered aggregates; no per-scene or counterfactual scoring.
Run python -IB cl_mainline_precision_20261220/bridge.py. mm throughout.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import *
def decomp():
    (tag,m,ab,interval),(_,mw,wf,iw)=read()
    root='cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/'
    D=json.loads(raw(root+'displacement_v11.json.indexed'))
    H=json.loads(raw(root+'contrasts_theta.json.indexed'))['tables']['S-N6']
    R=json.loads(raw(root+'action_rates.json'))
    W=json.loads(raw('cl989_keyan3_dispatch_womd_open_readings/exec/POST_READ_STDOUT.txt').splitlines()[-1])
    assert all(z['display'] for z in D['three_system_descriptions'].values())
    def band(d):
        return [d['point']]+[d[v][k] for v in ('day','cluster') for k in ('low','high')]
    f('held-out S-N6',*band(H['average']))
    for k in ('C_x','V_double','V_prime'):f(k,'point, day and cluster',*band(D['bands'][k]['average']))
    print('Columns: d; d_A; group d; rest d; off d; pi; sigma; weighted mass; group vs random(pi); group vs random(sigma); best w/group signs vs S; vs S among remaining active only; M_active; M_group')
    by={}
    for heading in ('AB-W/S-C','AB-H/S-C','AB-H/S-N'):
        rows=[]
        for j,k in enumerate(map(str,seeds)):
            if heading=='AB-W/S-C':
                p=W['seeds'][k];da=p['A']['contribution'][1]['point'];d=ab[j][0]-ab[j][1]
                g=p['G']['contribution'][1];pi=p['pi'];sigma=p['sigma'];old=p['V'][1]['point']
                ra=p['A']['support']/n
                M=p['A']['contribution'][0]['point']/p['A']['per_mm'][0]
                Mg=p['G']['contribution'][0]/p['G']['per_mm'][0]
                check(pi,p['G']['support']/p['A']['support'])
            else:
                t=D['systems'][k]
                assert not any(t['violations'].values()) and t['geometry_check']['passed']
                assert t['groups']['V']['counts']['windows']==t['groups']['V_double']['counts']['windows']
                p=t['groups']['V_double' if heading.endswith('-N') else 'V']
                d=H[k]['point'];da=p['acted_U'];g=p['group_U'];pi=p['pi'];sigma=p['sigma'];old=p['V']
                ra=R[k]['S']['day_equal_rate']
                M=da/p['acted_per_mm'];Mg=g/p['group_per_mm']
                check(da,D['bands']['C_x'][k]['point'])
            check(Mg,sigma*M);check(old,g-sigma*da);assert 0<pi<=sigma<1
            row=[d,da,g,da-g,d-da,pi,sigma,ra*pi,g-pi*da,g-sigma*da,sum(max(-h,0) for h in (g,da-g,d-da)),g-da,M,Mg]
            rows.append(row);f(heading,k,*row)
        by[heading]=np.array(rows)
        a=np.mean(rows,axis=0)
        f(heading,'mean',*a)
        f('common nonempty group re-selection: best over S on THIS SAMPLE after sign choice',sum(max(-v,0) for v in a[2:5]),'best if identity revealed',a[10])
        f('distance efficiency among acted',a[1]/a[12],'group',a[2]/a[13],'rest',a[3]/(a[12]-a[13]))
    a,b=by['AB-H/S-C'],by['AB-H/S-N']
    check(a[:,1],b[:,1])
    adj=np.minimum(a[:,5],b[:,5])
    ag=a[:,2]*adj/a[:,5];bg=b[:,2]*adj/b[:,5]
    print('Hold. Pair-distance group minus S-C group. No simulated thinning; expectations, original weights.')
    values=[]
    for j in range(3):
        r=[b[j,2]-a[j,2],adj[j],ag[j],bg[j],bg[j]-ag[j]]
        values.append(r);f(seeds[j],*r)
    f('pool',*np.mean(values,axis=0))
    f('mean without 06',*np.mean(values[1:],axis=0))
    f('share raw difference from 06',values[0][0]/sum(t[0] for t in values))
    # A skewed but direct test of grouping value: gating with a pre-specified S group vs best fixed S.
    # If choice upon being inactive is S, the change is d_G-d_A. Otherwise d_G-W.
    check(a[:,2].mean(),D['three_system_descriptions']['V']['group_U'])
    check(b[:,2].mean(),D['three_system_descriptions']['V_double']['group_U'])
    check(b[:,9].mean(),D['bands']['V_double']['average']['point'])
    check(by['AB-W/S-C'][:,9].mean(),W['pool']['V'][1]['point'])
    z=by['AB-W/S-C']
    assert (z[:,3]<0).all() and (a[:,3]>0).all() and (b[:,3]>0).all()
    print('For a binary selector, with optimal measurable switch within group labels, excess over better fixed is (sum of absolute group totals - |W|)/2.')
    for key,rs in by.items():
        p=rs.mean(axis=0)
        check((sum(abs(p[2:5]))-abs(p[0]))/2,sum(max(-v,0) for v in p[2:5]))
        f(key,'best group over fixed',.5*(sum(abs(p[2:5]))-abs(p[0])),'all three use S on G and inactive',p[11],'use S on G only',p[2]-p[0],'equal rate lift / vs full S on active group',p[8],p[11])
    print('AB-W V D_A official',W['pool']['A']['contribution'][1],W['pool']['V'][1])
    # Registered oracle under 2 or 3 fixed choices.
    f('AB-W fraction of oracle improvement, pooled',-z[:,3].mean()/np.mean(ab[:,6]+ab[:,7]))
    # A fixed effect reference is used merely to set a hypothetical target, never to grade a new rule.
    abreg=json.loads(raw('cl989_keyan3_dispatch_womd_open_readings/exec/READINGS.json'))
    wfreg=json.loads(raw('cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt').splitlines()[2].split(' ',3)[3])
    for tag,src,delta in [('AB',ab,abreg['thresholds']['delta_W_mm']),('WF',wf,wfreg['threshold'][1])]:
        x,y,hs,hn,p,q,ci,ca=src[:,:8].mean(axis=0)
        P=p+q;N=ci+ca;L=P+N;D=P-N
        print('Target hypothetical advantage over N6. No statistical test.')
        f(tag,'Delta',delta,'accuracy using S, needed, diff, oracle fraction needed',P/L,(N+delta)/L,(delta-D)/L,(delta-D)/N)
        if tag=='AB':
            h=z.mean(0); emp=h[0]+sum(max(-v,0) for v in h[2:5])
            byseed=h[0]+h[10]
            f(tag,'common/seed known three group maxima',emp,byseed,'weighted accuracy',(emp+N)/L,(byseed+N)/L)
            check(emp,h[2]+h[4]);assert byseed<delta
    # sign-weighted measure, precise if using original active group only
    for j,r in enumerate(ab):
        x,y,hs,hn,p,q,ci,ca,a,t,xg,dg,da,toff,*rest=r
        l=p+q+ci+ca; d=x-y
        f('AB-W',seeds[j],'Poff Noff LA QA',.5*(toff+d-da),.5*(toff-d+da),l-toff,.5*(1+da/(l-toff)))
    # Same oracle marginals and conditional mean family: exact endpoints via randomized reveal.
    for tag,src in [('AB',ab),('WF',wf)]:
        x,y,hs,hn,p,q,ci,ca=src[:,:8].mean(axis=0)
        P=p+q;N=ci+ca;d=x-y
        for r in (0.,.25,.50,.75,1.):
            # X0=(uniform,R) and E0 are independent; R and E0 both Bernoulli(P/L).
            # target side R if uniform<r else E0; fixed outputs at +-L/2; C=0.
            L=P+N
            cond=np.array([d,L,-L]);mass=np.array([1-r,r*P/L,r*N/L])
            check(mass@cond,d)
            extra=mass@np.maximum(cond,0)-max(d,0)
            check(extra,r*min(P,N))
            check(extra,.5*(mass@np.abs(cond)-abs(d)))
            # Accept if signal declares S or the fixed S plays by default.
            acc=1.-(1-r)*min(P,N)/L
            check(L*acc-N,max(d,0)+extra)
            f('abstract cases',tag,'reveal',r,'optimal advantage',extra)
def theory():
    # Three seeds and two synthetic scenarios, identical marginal empirical multisets.
    for a in [[[1,1,1],[-1,-1,-1]],[[1,-1,1],[-1,1,-1]]]:
        A=np.array(a,float);g=A.mean(1)
        f('aligned/rearranged',g.std(),np.abs(A).mean())
    # Minimal empirical variance for fixed percentile pairs (20,000 linear quantiles).
    # Each tail contains at least floor((B-1)*alpha)+1 entries <=lower or >=upper.
    for tag,intervals in [('AB',[(.025,-.5734251959133233,3.0702974815678545),(.05/6,-.9858570625917984,3.4664660766476056)]),('WF',[(.025,.8288016987250114,2.08576663196448)])]:
        B=20000;num=0;k=0
        for alpha,lo,hi in reversed(intervals):
            r=math.floor((B-1)*alpha)+1
            num+=(r-k)*(hi-lo)**2/2;k=r
        f(tag,'lower bound for SD of empirical MC means ONLY, not population SE',math.sqrt(num/B))
    # Direction bound and exact gap of recoverable values.
    M=45.9;C=1.25;t=C/M
    small=2*math.asin(.5*t);large=math.pi*t/2
    f('hypothetical M,C',M,C,'mean degrees equality min/max',math.degrees(small),math.degrees(large),'U equality min/max',C*C/(2*M),C)
    for angle,prob in ((small,1.),(math.pi,C/(2*M))):
        check(2*M*prob*math.sin(angle/2),C)
        f('mass on angle / rest at zero',prob,'mean angle',math.degrees(angle*prob),'B U',M*prob*math.sin(angle),M*prob*(1-math.cos(angle)))
    for x in [10,20]:
        f('degrees',x,'U / Cf, single frame',math.sin(math.radians(x)/2))
    print('B/Cf, U/Cf are chord-length-weighted means of cosine and sine of the HALF-angle; no count averaging.')
    # synthetic construction: no-information lottery vs informative indicator. All mm.
    # Ex post H+,H- identical for d=e sign; no estimator of adaptive value from marginal distribution alone.
    for a in (1,-1):
        d=1.0 if a==1 else -1.
        check(np.linalg.norm([a])-np.linalg.norm([a-1]),d)
if __name__=='__main__':
    print('Bridge. CPython',platform.python_version(),'numpy',np.__version__,'self',sh(Path(__file__).read_bytes()))
    decomp();theory()
