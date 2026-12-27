"""Run at T5: python -I -B cl_mainline_geometry_audit_20261220/verify.py
Standard library, no draws. Reads aggregate tables only. Dimensions: mm except rates.
Outputs a reproducible record to stdout. Aggregation first, division second.
"""
import json, csv, hashlib, platform, sys, math
from statistics import mean, NormalDist
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
R=Path(__file__).resolve().parent.parent
def out(*args): print(' '.join(f'{x:.10f}' if isinstance(x,float) else str(x) for x in args))
def check(x,y,tol=1e-8):assert abs(x-y)<tol,(x,y)
def rd(p):
    x=(R/p).read_bytes()
    print('input',hashlib.sha256(x).hexdigest(),p)
    return x.decode('utf-8-sig')
def j(p):return json.loads(rd(p))
print('CPython',platform.python_version(),'stdlib only','no stochastic estimation','mm')
print('self',hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
seeds=['20261006','20261007','20261008']
P=Path('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered')
theta=j(P/'contrasts_theta.json.indexed')['tables']
disp=j(P/'displacement_v11.json.indexed')
q=j('cl131_post_seed2_tools/phase_b/ssh_log/10200_10.4.42.241/stdout.txt')['supplement']
arm=q['gain21_tables']['gain_appendix_mm']
def row(key):
    i=seeds.index(key)
    assert arm[i][1]==[int(key)] and arm[i][2]=='mm'
    hs,hn,p,q0,cp,cq,r=arm[i][3:]
    x,y,w=(theta[name][key]['point'] for name in ('S-C-med','N6-C-med','S-N6'))
    check(w,x-y);check(w-hn,r);check(w,p+q0-cp-cq);check(hn-hs,q0-cq)
    s=disp['systems'][key]
    assert s['geometry_check']['passed'] and s['violations']=={'first':0,'second':0}
    assert all(g['passed'] for g in s['anchors'].values())
    a=q['contribution_mm'][key]; da=a['D_A']; to=a['T_off']
    check(w,da+a['off_signed'])
    high,paired,extra=(s['groups'][k] for k in ('V_prime','V_double','V'))
    check(x,high['acted_U']);check(da,paired['acted_U']);check(da,extra['acted_U'])
    ds=x/high['acted_per_mm']
    check(ds,da/extra['acted_per_mm'])
    dc=da/paired['acted_per_mm']
    dh=ds*high['sigma']
    check(dh,high['group_U']/high['group_per_mm']);check(dh,extra['group_U']/extra['group_per_mm'])
    check(dc*paired['sigma'],paired['group_U']/paired['group_per_mm'])
    check(extra['sigma'],high['sigma']);check(dh* x/ds+high['V'],high['group_U'])
    dabs=p+q0+cp+cq
    assert abs(a['off_signed'])<=to and dabs-to<=dc+1e-8
    return (x,y,hs,hn,ds,dc,da,to,dh,high['group_U'],extra['group_U'],dabs)
rows=[row(k) for k in seeds]
pool=tuple(map(mean,zip(*rows)))
for idx in (0,1):check(pool[idx],theta[('S-C-med','N6-C-med')[idx]]['average']['point'])
check(pool[2],arm[-1][3]);check(pool[3],arm[-1][4])
out('I. Holdout. Gaps per unit displacement, same C. etaN UB from gross, eta ratio LB, no new CI.')
out('seed S N W2 hS hN EabsX EabsY DS DSn_onA etaS etaN_UB etaS/etaN_LB DS-DN_UB amount_UB efficiency_LB')
def decomp(label,z):
    x,y,hs,hn,ds,dc,da,to,dh,xh,wh,aw=z
    sx,sy=x+2*hs,y+2*hn
    assert x>0 and y>0 and ds>=sx
    es,en=x/ds,y/sy
    m=(ds-sy)*(es+en)/2
    out(label,x,y,x-y,hs,hn,sx,sy,ds,dc,es,en,es/en,ds-sy,m,x-y-m)
for name,z in zip(seeds+['pooled'],rows+[pool]):decomp(name,z)
for k in range(3):decomp('omit_'+seeds[k],tuple(map(mean,zip(*(z for i,z in enumerate(rows) if i!=k)))))
x,y,hs,hn,ds,dc,da,to,dh,xh,wh,aw=pool
sx,sy=x+2*hs,y+2*hn
out('etaS, min DN for eta ratio>=2, DN lower bound, slack, largest DS consistent with LB at 2')
out(x/ds,2*y*ds/x,sy,sy-2*y*ds/x,sy*x/(2*y))
out('eta split S balance V/L and L/D, N balance V/L. gross avoided magnitude X vs Y')
out(x/sx,sx/ds,y/sy,sx-sy)
out('other substitution orders: max amount terms @etaS, @etaN and min efficiency terms in opposite order')
out((ds-sy)*x/ds,(ds-sy)*y/sy,x-y-(ds-sy)*x/ds,x-y-(ds-sy)*y/sy)
out('pooled average seed ratios (NOT the targets) etaS and etaN upper')
out(mean(r[0]/r[4] for r in rows),mean(r[1]/(r[1]+2*r[3]) for r in rows))
out('triangle over S-active: EabsY on A, Eabs contrast on A, mean output distance on A, upper DN on A')
out(sy-to,aw-to,dc,ds+dc)
out('II. Fixed high S movement group, each seed defined separately, zero elsewhere.')
out('seed high DS,S-C,N-C,S-N,etaS,(S-N)/dS; remaining active DS,S-C,N-C,S-N,etaS,(S-N)/dS; inactive N-C, S-N')
for name,z in zip(seeds+['pooled'],rows+[pool]):
    x0,y0,_,_,d0,_,a0,_,dh0,h0,w0,_=z
    lo=d0-dh0; u=x0-h0;w=a0-w0; off=x0-y0-a0
    out(name,dh0,h0,h0-w0,w0,h0/dh0,w0/dh0,lo,u,u-w,w,u/lo,w/lo,-off,off)
out('high fractions DS, S-C, W2, D_A',dh/ds,xh/x,wh/(x-y),wh/da)
for name,z in (('S-C-med',theta['S-C-med']['average']), *((k,disp['bands'][k]['average']) for k in ['C_x','V_prime','V_double'])):
    out(name,z['point'],*[z[t][a] for t in ['day','cluster'] for a in ['low','high']])
out('pooled sigma mismatch: plug-in Vprime vs mean of per-seed contrasts',xh-dh/ds*x,disp['bands']['V_prime']['average']['point'])
out('III. Other architectures. V,loss magnitude,L=mean absolute gain,upper for eta (separately).')
w=j('cl989_keyan3_dispatch_womd_open_readings/exec/READINGS.json')
ab=list(csv.DictReader(rd('cl1323_keyan10/AUTOBOT_WOMD.tsv').splitlines(),delimiter='\t'))[-1]
assert ab['member']=='mean'
wf=json.loads(rd('cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt').splitlines()[2].split(' ',3)[3])
wfcore={r[4]:r[5] for r in wf['core'] if len(r[3])==3}
for name,X,Y,HX,HY in [('AB-W',w['arms_pooled']['S(F0)-C-eval']['point'],w['arms_pooled']['N6-C-eval']['point'],float(ab['h_S_mm']),float(ab['h_N_mm'])),('WF-W',wfcore['W1'],wfcore['W4'],*wf['gain_appendix_mm'][-1][3:5]),('AB-Dhold',x,y,hs,hn)]:
    out(name,X,HX,X+2*HX,X/(X+2*HX),Y,HY,Y+2*HY,Y/(Y+2*HY),X-Y)
out('IV. Mirror. H+, H-, fair coin, total lower bound on menu diameter. Gaps vs NATIVE.')
sw=j('cl240_placebo_truth_and_round2/results/real/out/SUMMARY.json')['summary']
na=j('cl253_swap_information_final_and_cg_f1/results/real/out/SUMMARY.json')['results']
pr=j('cl247_bias_audit_native_rerank/results/real/out/SUMMARY.json')['results']['section2']
def fmt(key,h,b):out(key,h,b,(h+b)/2,h+b)
for key in seeds+['mean']:
    val=sw['per_seed'][key] if key!='mean' else sw['three_seed']
    v=pr[key if key!='mean' else 'average']
    h=val['H']['value'];b=val['Hp_sign']['value']
    check(v['H_swap']['value'],h)
    fmt('dev_swap_'+key,h,b)
for pop in ['all','replaceable']:
    z=na['average']['D'][pop]
    val='H_nat' if pop=='all' else 'H_nat_on_replaceable_windows'
    check(pr['average'][val]['value'],z['H_nat']['value'])
    fmt('dev_native_'+pop,z['H_nat']['value'],z['Hp_nat_sign']['value'])
a0=pr['average']['H_nat_replaceable_only_zero_extended']['value']
b0=na['average']['D']['all']['Hp_nat_sign']['value']
out('zero-extended native six, H+, fair-coin interval purely by support',a0,a0/2,(a0+b0)/2)
def womd_h(sid):
    a=w['n2'][sid+'|0.1']['R'];v=w['12a']['swap|sign']['per_seed'][sid]
    assert a['support']==v['denominator_support']==v['numerator_support']==5858
    return (a['H_bar'],a['H_bar']*v['point'])
fmt('W_swap',*map(mean,zip(*(womd_h(k) for k in seeds))))
out('V. Concentration and dev forecasts.')
c=j('cl290_own_swap_override/part0/PART0_SUMMARY.json')
a,b=(c['objects'][k] for k in ('A','B'))
for tag,z in [('N-C',a),('W2',b)]:
    out(tag,z['total_mean'],z['n_positive_days'],z['drop_top2_days_mean'],z['discount'])
n=a['n_nonzero_windows']; nt=c['n_windows']; k=a['n_dropped']
base=a['total_mean']; rem=a['trim3_total_mean']
check(base-rem,a['dropped_contribution_sum'])
out('top n, nonzero, orig n, removed, remain, net share',k,n,nt,base-rem,rem,(base-rem)/base)
out('Dev X/Y ratio, DS/DN threshold at twice efficiency', (base+b['total_mean'])/base,(base+b['total_mean'])/base/2)
out('Equal weight normal quantile illustration, NOT study data.')
mu=base*nt/n
z=[NormalDist().inv_cdf((i+.5)/n) for i in range(n)]
out('sigma, mu, ratio in continuous population, finite top share, finite remainder (zeroed), share of gross positives, sign-symmetric zeroed')
for s in [60.,90.,120.]:
    qcut=NormalDist().inv_cdf(1-k/n)
    share=k/n+s*NormalDist().pdf(qcut)/mu
    vals=[mu+s*v for v in z]; sample_mean=math.fsum(vals)/nt
    check(sample_mean,base)
    top=math.fsum(vals[-k:])/nt
    out(s,mu,share,top/sample_mean,sample_mean-top,top*nt/math.fsum(max(v,0) for v in vals),math.fsum(vals[k:-k])/nt)
out('VI. No-signal vs varying information: same oracle summaries, exact finite example.')
# States are 0,+100,-100 along one axis, identical over frames. Center prob .4, tails .3.
states=[0.,100.,-100.]; pm=[.4,.3,.3]
def gain(y,a):return abs(y)-abs(y-a)
for r in [0,.25,.5,.75,1]:
    H=Hneg=V=zero=0.
    for tag,pt in [(1,r),(0,1-r)]:
        for i,sig in enumerate(states):
            weight=pt*pm[i]
            py=[float(j==i) for j in range(3)] if tag else pm
            H+=weight*sum(p*max(gain(y,a) for a in states) for p,y in zip(py,states))
            Hneg+=weight*sum(p*max(gain(-y,a) for a in states) for p,y in zip(py,states))
            V+=weight*max(sum(p*gain(y,a) for p,y in zip(py,states)) for a in states)
    check(H,60.);check(Hneg,H);check(V,r*H);out('tag_probability H Hneg best',r,H,Hneg,V)
print('PASS')
out('VII. More fields from separate authorized summaries. No per-window reads.')
act=j(P/'action_rates.json')
out('Seed S and N rates, S conditional step, N conditional step LB; S-active N benefit, N L1, etaN upper, ratio LB; S-D cross checks')
def inside(tag,r,ra,rb):
    x,y,h,hn,m,k,da,t,*_=r
    nA=x-da; lA=y+2*hn-t
    assert lA>0 and nA>0
    out(tag,ra,rb,m/ra,(y+2*hn)/rb,nA,lA,nA/lA,x*lA/m/nA)
rates=[(act[s]['S']['day_equal_rate'],act[s]['N6']['day_equal_rate']) for s in seeds]
for s,r,(ra,rb) in zip(seeds,rows,rates):
    inside(s,r,ra,rb)
inside('pool',pool,*map(mean,zip(*rates)))
out('Pool on/off. Positive&negative gross components E[G+],E[G-] S and N; N only S-active, N only S-off')
check(y,pool[1]);check(x,pool[0])
na=x-da;la=sy-to;offN=y-na
check(offN,-q['contribution_mm']['average']['off_signed']);check((sy-y)/2,hn)
assert abs(offN)<=to
out(x+hs,hs,y+hn,hn,(la+na)/2,(la-na)/2,(to+offN)/2,(to-offN)/2)
# Recover X first moment in W from its own alternative post-read file, check N from linked contrast.
wpost=[json.loads(z) for z in rd('cl989_keyan3_dispatch_womd_open_readings/exec/POST_READ_STDOUT.txt').splitlines()]
assert all(r['direction'] and r['constraint_violations']==0 for r in wpost[:3])
assert wpost[3]['anchor_max_abs_mm']<1e-8
agg=wpost[-1]
abrows=list(csv.DictReader((R/'cl1323_keyan10/AUTOBOT_WOMD.tsv').read_text(encoding='utf8').splitlines(),delimiter='\t'))
out('VIII. WOMD. x v n | S movement, etaS; L for N, etaN_UB, eta ratio LB, DN threshold etaS>etaN; high and remaining active columns mass, x, y, W2, x/mass, W2/mass; inactive W2')
def read_w(row,comp):
    s=comp['member']; assert not row['A']['suppressed'] and not row['G']['suppressed']
    assert row['violations']==0
    x,da=(r['point'] for r in row['A']['contribution'])
    y=x-float(comp['W2_mm'])
    ds=x/row['A']['per_mm'][0];check(ds,da/row['A']['per_mm'][1])
    xh,wh=row['G']['contribution']
    dh=xh/row['G']['per_mm'][0];check(dh,wh/row['G']['per_mm'][1])
    if s!='mean':check(dh/ds,row['sigma'])
    ls,ln=x+2*float(comp['h_S_mm']),y+2*float(comp['h_N_mm'])
    assert ds>=ls and y>0
    out(s,x,y,ds,x/ds,ln,y/ln,x*ln/y/ds,ds*y/x,dh,xh,xh-wh,wh,xh/dh,wh/dh,ds-dh,x-xh,x-xh-da+wh,da-wh,(x-xh)/(ds-dh),(da-wh)/(ds-dh),x-y-da)
    return (x,y,ds,dh,xh,wh,da)
ww=[read_w(agg['seeds'][s],z) for s,z in zip(seeds,abrows) if s==z['member']]
assert len(ww)==3
wp=read_w(agg['pool'],abrows[-1])
for a1,b1 in zip(wp,map(mean,zip(*ww))):check(a1,b1)
check(wp[0],w['arms_pooled']['S(F0)-C-eval']['point']);check(wp[1],w['arms_pooled']['N6-C-eval']['point'])
out('W-pool DS shares and S-C shares',wp[3]/wp[2],wp[4]/wp[0])
for key in ('A','V'):
    for i in (0,1):
        cell=agg['pool']['A']['contribution'][i] if key=='A' else agg['pool'][key][i]
        out('W-pool: '+key,i,cell['point'],*cell['A95'])
# A scalar efficiency ratio cannot identify true first-order projections or rankings of feasible menus.
out('IX. Same 1-D baseline residual e=+1 both frames, equal ADE displacement and gain; different alignment/cost.')
for ds0 in ((-1.,.5),(-1.5,0.)):
    v=mean([1-abs(1+a) for a in ds0]);mass=mean(map(abs,ds0));p=-mean(ds0)
    out(ds0,mass,v,v/mass,p,p-v)
out('Linearized near-oracle loss example: e=+1, only movement -1.9 apart from abstention')
out('real, aim, cost',1-abs(1.-1.9),1.9,1.9-(1-abs(1.-1.9)))
print('EXTRA PASS')
out('X. Constant contraction of scored output, NOT a new empirical arm. C + t*(S-C).')
out('target: tag, lower bound on t, upper bound, movement at t=2/3, floor on N movement, movement slack, gain floor for t, N gain, contrast floor')
scale=2/3
regions=[]
def witness(name,desk,vx,vy,dm,fl,required):
    r=(vy/vx,min(1.,fl/dm))
    out(desk,name,*r,scale*dm,fl,fl-scale*dm,scale*vx,vy,scale*vx-vy)
    if required:
        assert r[0]<scale<r[1]
        regions.append(r)
for nm,z in zip(seeds+['pool'],rows+[pool]):
    vx,vy,hx,hy,m0,_,av,t0,*_=z
    fl=vy+2*hy
    witness(nm,'all',vx,vy,m0,fl,True)
    witness(nm,'on_A',vx,vx-av,m0,fl-t0,True)
out('open common interval for both',max(r[0] for r in regions),min(r[1] for r in regions))
out('pooled, scale upper and guaranteed gain there and extra',sy/ds,sy*x/ds,sy*x/ds-y)
out('pooled sufficient interval for 2*VN, not necessarily per seed',2*y/x,sy/ds)
out('W holds? (no assumed ordering when bounds fail)')
witness('pooled','AB_W',wp[0],wp[1],wp[2],wp[1]+2*float(ab['h_N_mm']),False)
out('S displacement below which this type of pooled sufficient region could exist: W AB and W WF')
out((wp[1]+2*float(ab['h_N_mm']))*wp[0]/wp[1],(wfcore['W4']+2*wf['gain_appendix_mm'][-1][4])*wfcore['W1']/wfcore['W4'])
# A different, algebraically independent check using q6 rather than the original table to obtain X and Y bounds.
for k,r0 in zip(seeds,rows):
    h0=disp['systems'][k]['groups']['V_prime']
    m=h0['group_U']/h0['group_per_mm']/h0['sigma']
    check(m,r0[4])
    vv=theta['S-N6'][k]['point'];nn=theta['N6-C-med'][k]['point']
    loss_s=arm[seeds.index(k)][3];netavoided=q['gain21_tables']['W2_side_mm'][seeds.index(k)][5]
    dy=nn+2*(loss_s+netavoided)
    check(dy,nn+2*r0[3]);aa=q['contribution_mm'][k]
    check(aa['off_signed']+nn,r0[0]-r0[6]);check(nn+vv,r0[0])
    assert 3*min(dy,dy-aa['T_off'])>2*m
    assert 2*(vv+nn)>3*max(nn,nn+aa['off_signed'])
out('XI. Displacement vs true ADE sign for both C-based strategies: same aggregate decomposition with EXACT GROSS change L, not movement')
def gross(tag,ss,nn,sh,nh):
    a=ss+2*sh;b=nn+2*nh
    v=(a-b)*(ss/a+nn/b)/2
    w=(ss/a-nn/b)*(a+b)/2
    check(v+w,ss-nn);out(tag,'gross-amount, gross-balance, sum',v,w,v+w)
gross('AB_Dhold',x,y,hs,hn)
gross('AB_W',wp[0],wp[1],float(ab['h_S_mm']),float(ab['h_N_mm']))
gross('WF_W',wfcore['W1'],wfcore['W4'],*wf['gain_appendix_mm'][-1][3:5])
out('END PASS')
out('XII. Independent Bernoulli use of S with probability 2/3, else C. Expectations only.')
out('seed, t, new expected rate, N6 rate, feasible upper t incl rate constraint, lower t incl on-A gain constraint, t(adjusted), slack in rate, min expected payoff slack ALL & A, min step slack')
for label,r,(pa,pb) in zip(seeds+['pool'],rows+[pool],rates+[tuple(map(mean,zip(*rates)))]):
    xx,yy,_,hy,dl,_,d0,ot,*_=r
    cap=min(1.,pb/pa,(yy+2*hy-ot)/dl)
    floor=max(yy,xx-d0)/xx
    assert cap>floor
    beta=1/3 if label==seeds[0] else 2/3
    assert floor<beta<cap
    out(label,scale,scale*pa,pb,cap,floor,beta,pb-beta*pa,(beta-floor)*xx,yy+2*hy-ot-beta*dl)
out('XIII. Choice of origin, constant-scale algebra and direction counterexamples.')
for states_,ps,move in [([1.,-9.],[.9,.1],-1.),([1.,-9.],[.5,.5],-1.)]:
    out('residual mean, gain at -1',sum(z*p for z,p in zip(states_,ps)),sum((abs(z)-abs(z+move))*p for z,p in zip(states_,ps)))
# A small trial set for exact primitive justifications. No calls to study code.
for ee in range(-9,10):
    for d1 in range(-11,12):
        g0=abs(ee)-abs(ee+d1)
        assert abs(g0)<=abs(d1)
        assert 3*abs(ee)-abs(3*ee+2*d1)>=2*g0
        assert g0+abs(-ee)-abs(-ee+d1)<=0
out('XIV. Matched expected act rates, independent dilution of more frequent policy with C. M1 uses N6 mask and magnitude.')
out('key S_given_A N_given_B M1_given_B rate tS tN S-minus-N S-minus-M1 (2/3)S-minus-M1 etaS/etaM1 LB (2/3)S-capped-at-rate excess N excess M1 movement slack vs original')
numbers=[];extrema=[]
for key,r,(pa,pb) in zip(seeds,rows,rates):
    xx,yy,_,hy,dl,*_=r
    mm=yy-theta['N6-M1'][key]['point']
    common=min(pa,pb);cs=common/pa;cn=common/pb
    val=min(2/3,pb/pa)
    zz=(xx/pa,yy/pb,mm/pb,common,cs,cn,cs*xx-cn*yy,cs*xx-cn*mm,(2/3)*xx-mm,xx*(yy+2*hy)/dl/mm,val*xx-yy,val*xx-mm,(yy+2*hy)-val*dl)
    assert min(zz[6:])>0
    numbers.append(zz);extrema.append(mm)
    out(key,*zz)
out('mean of seed-specific numbers',*map(mean,zip(*numbers)))
check(mean(extrema),y-theta['N6-M1']['average']['point'])
out('pooled M1, S/M1 efficiency lower bound',mean(extrema),x*sy/ds/mean(extrema))
out('COMPLETE')
