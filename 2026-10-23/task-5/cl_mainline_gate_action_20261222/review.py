"""Gate/action audit, authorized aggregate data and synthetic algebra only.
From T5: python -IB -X utf8 cl_mainline_gate_action_20261222/review.py
Writes only stdout. Python standard library. No sampling, row input or network.
"""
from pathlib import Path
import io, contextlib, runpy, math, json, hashlib, datetime
pins={10: ('cl965_heldout7b_apply_entry/exec/actions.py', '32d8f4496c56ef0728e26a8839943ac29ef324251d21a8d4a49e88f7fcd9fbd4'), 24: ('cl259_direction_prior_selection_controls/code/cl259_core.py', '1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68'), 96: ('cl_mainline_overlap_20261221/audit.py', 'e88b7b2a3129d99dea756ba34347c2318e660a92c5f411757dd0f6f1841bdaa5'), 97: ('cl_mainline_overlap_20261221/CHECKS.txt', 'b2502b2c7e6f740230b986d56ac0b884367d1178da5981c38d81ef7381a491d7'), 199: ('cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt', '75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964'), 209: ('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/o18_marginal.json', '7ce3a116426bd97e747711869ec6089baa0eec711a5ecca9ed3ef6428afd676c'), 219: ('cl1324_keyan10/AUTOBOT_MAIN.tsv', '748e54c6f6055651ea37b327bb23aab696728bb72f7d14184796404aabe4e090'), 220: ('cl1323_keyan10/AUTOBOT_WOMD.tsv', '4e160f8749c6b2256e95cef9e564c40af141e7ce924a844f55e01669d3372701'), 221: ('cl1329_keyan11/arm_toff/TOFF_READ_02.txt', 'f56c9f8e1f70df34fae34f3483e76f9d9c91302c95933c9142d16efe20ad13c6'), 222: ('cl1303_keyan10_mainlines/paper/BANDS.tsv', 'e522b4c344582e938464cf8411bb5749c98971b2d1e58f7e71d9d3c122c4551f'), 223: ('cl829_mtr_formal_training_entry/exec/mtr_apply_20261212/r1/code/actions.py', '32d8f4496c56ef0728e26a8839943ac29ef324251d21a8d4a49e88f7fcd9fbd4'), 224: ('cl829_mtr_formal_training_entry/exec/mtr_apply_20261212/r2/code/actions.py', '32d8f4496c56ef0728e26a8839943ac29ef324251d21a8d4a49e88f7fcd9fbd4'), 225: ('cl829_mtr_formal_training_entry/exec/mtr_apply_20261212/r3/code/actions.py', '6508c241e17ee653b075fc59e12d2042260ffe1d332ae12757aae3a280657e68'), 229: ('cl829_mtr_formal_training_entry/exec/cl1324_mt/fitted/cl259_core.py', 'cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae'), 230: ('cl829_mtr_formal_training_entry/exec/mtr_apply_20261212/r1/code/cl259_core.py', '1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68'), 231: ('cl829_mtr_formal_training_entry/exec/mtr_apply_20261212/r2/code/cl259_core.py', '1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68'), 232: ('cl829_mtr_formal_training_entry/exec/mtr_apply_20261212/r3/code/cl259_core.py', '1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68'), 233: ('cl829_mtr_formal_training_entry/exec/mtr_blindfit_20261212/r2/code/frozen/cl259/cl259_core.py', '1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68'), 234: ('cl829_mtr_formal_training_entry/exec/mtr_blindfit_20261212/r3/code/frozen/cl259/cl259_core.py', '1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68'), 235: ('cl131_post_seed2_tools/phase_b/ssh_log/10389_10.4.42.241/stdout.txt', 'd856602025d522222f6cb64758d27ac6e5729cc5bca7717a5aef43e2484a2da2'), 236: ('cl131_post_seed2_tools/phase_b/ssh_log/10397_10.4.42.241/stdout.txt', 'ae6b20de31a1251552100778a1b420ebf1347e718bb6d3f287c5a394a7f53ea4'), 237: ('cl131_post_seed2_tools/phase_b/ssh_log/10398_10.4.42.241/stdout.txt', 'da17039d7791d9902d5b254716a81681c25909adfc9769f1b5c8a282e3ba4c15'), 238: ('cl131_post_seed2_tools/phase_b/ssh_log/10400_10.4.42.241/stdout.txt', '3f43c0fa3d88f8a94451917e2013024df825f25bc39e48cea747c34359326eb0'), 239: ('cl131_post_seed2_tools/phase_b/ssh_log/10401_10.4.42.241/stdout.txt', '153d18f1f0969eded4cb12348295855b0842037dfcfd72313f2719f57618cfad'), 240: ('cl131_post_seed2_tools/phase_b/ssh_log/10402_10.4.42.241/stdout.txt', '1b255a28d562f92963922ac01f2742f31d4c961058e139e1a9c8c92d8692db20')}
base=Path(__file__).resolve().parents[1]
def path(i):
    p,d=pins[i]
    assert hashlib.sha256((base/p).read_bytes()).hexdigest()==d
    return base/p
def text(i):return path(i).read_text('utf-8-sig')
def emit(*xs):print(' '.join(f'{x:.10f}' if isinstance(x,float) else str(x) for x in xs))
def close(a,b,tol=2e-10):
    assert abs(a-b)<tol,(a,b,tol)
def pos(x):return max(x,0.)
def mean(xs):
    xs=list(xs);return math.fsum(xs)/len(xs)
with contextlib.redirect_stdout(io.StringIO()) as b:
    d=runpy.run_path(str(path(96)))
assert b.getvalue().splitlines()==text(97).splitlines()
keys=d['keys']
assert keys==['20261006','20261007','20261008']
def tsv(n):return [s.split('\t') for s in text(n).splitlines()]
ab={(x[1],x[2]):float(x[3]) for x in tsv(219) if x[0]=='WOMD' and x[2] in ('W4','W2','W1') and x[3]}
sb={x[1]:float(x[3]) for x in tsv(222) if x[0]=='WOMD' and x[2]=='C_A S-C'}
wf=json.loads(text(199).splitlines()[2].split(' ',3)[3])
assert wf==d['wf']
rows=[]
def add(source,k,s,w,D,hs,hn,p,q,ca,cb,da=None,u=None,v=None):
    close(s-w,D)
    close(hn-hs,q-cb);close(p-ca+q-cb,D)
    cp=s+hs-p;cm=hs-cb
    close(cp,w+hn-ca);close(cm,hn-q)
    assert min(cp,cm)>0
    P=p+q;N=ca+cb;gross=P+N
    close(P-N,D);close(gross,s+w+2*(hs+hn)-2*(cp+cm))
    if da is not None:
        tol=1.6e-6 if source=='AB-W' else 1e-10
        O=v-u;close(da+O,D,tol)
        pa=w+hn-u;ha=hn-v
        Lp=q-v;Ln=ca-u
        lo=cm/ha;hi=cp/pa
        L=Lp+Ln;J=Lp-Ln
        close(J,da-p+cb,tol)
        close(gross,L+p+cb+u+v)
        assert min(Lp,Ln,u,v)>0 and 0<lo<hi<1
    rows.append(locals().copy())
for k,V in zip(keys,d['values']):
    s,w,D,T,da,off,to,u,v,aa,ba,hs,hn,p,q,ca,cb=V
    add('AB-N',k,s,w,D,hs,hn,p,q,ca,cb,da,u,v)
for j,k in enumerate(keys):
    line=tsv(220)[j+1];assert line[2]==k
    off=tsv(221)[j+4];assert off[0]==k
    da,O,to,u,v=map(float,off[2:7])
    w,D,s=(ab[k,n] for n in ['W4','W2','W1'])
    close(s,sb[k]);close(D,float(line[3]))
    close(O,v-u,1.1e-6);close(to,u+v,1.1e-6)
    add('AB-W',k,s,w,D,*map(float,line[6:12]),da,u,v)
for j,k in enumerate(keys):
    subset={a[4]:a for a in wf['core'] if a[3]==[int(k)]}
    w,D,s=(subset[n][5] for n in ['W4','W2','W1'])
    line=wf['gain_appendix_mm'][j];assert line[1]==[int(k)]
    add('WF-W',k,s,w,D,*line[3:9])
def tag(r):return r['source']+' '+r['k'][-2:]
emit('Sources AB-N AutoBot nuPlan, AB-W AutoBot WOMD (off amounts rounded to 6 places), WF-W Wayformer WOMD. All amounts mm per full evaluation support.')
emit('source fit W1 W4 W2 rho cb cb/s Dplus Dminus absD D/absD hS hN net_positive net_loss_saved')
for r in rows:
    emit(tag(r),r['s'],r['w'],r['D'],r['w']/r['s'],r['cb'],r['cb']/r['s'],r['P'],r['N'],r['gross'],r['D']/r['gross'],r['hs'],r['hn'],r['p']-r['ca'],r['q']-r['cb'])
emit('WF-W per-fit W4 lower upper (recorded interval, no nuPlan day assumption)')
for a in wf['core']:
    if a[4]=='W4' and len(a[3])==1: emit(a[3][0],a[6],a[7])
emit('Pooled W1 W4 W2 absD share D/absD, cb/s, net_positive, net_loss_saved')
for n,block in enumerate((rows[:3],rows[3:6],rows[6:])):
    av={x:mean(r[x] for r in block) for x in ('w','s','D','gross','p','ca','q','cb')}
    for key,nm in zip(('s','w','D'),('W1','W4','W2')):
        z=[d['values'][3][['s','w','D'].index(key)],d['ab'][nm]['point'],next(a[5] for a in wf['core'] if a[4]==nm and len(a[3])==3)][n]
        close(av[key],z)
    emit(block[0]['source'],*[av[x] for x in ('s','w','D','gross')],av['D']/av['gross'],av['cb']/av['s'],av['p']-av['ca'],av['q']-av['cb'])
def ilower(row,a):
    return pos(a*row['pa']-row['cp'])+pos(row['cm']-a*row['ha'])
def B(row,a):
    return a*row['u']+ilower(row,a)+row['cb']
emit('Observed full-step I contributions: O O/D DA E_U X bounds D_I bounds L+ L- L share J=Lp-Ln')
for r in rows[:6]:
    emit(tag(r),r['O'],r['O']/r['D'],r['da'],-r['cb'],r['p'],r['da']-r['p'],r['da']+r['cb'],r['Lp'],r['Ln'],r['L'],r['L']/r['gross'],r['J'])
for block in (rows[:3],rows[3:6]):
    emit(block[0]['source'],'means O DA L+ L- L L/gross J',*(mean(r[x] for r in block) for x in ('O','da','Lp','Ln','L')),mean(r['L'] for r in block)/mean(r['gross'] for r in block),mean(r['J'] for r in block))
emit('Fixed common ratio: lo hi I lower at .50 .55 .60 and 1 ; pooled min r bound .50 .55 .60')
for block in (rows[:3],rows[3:6]):
    for r in block:
        emit(tag(r),r['lo'],r['hi'],*(ilower(r,z) for z in (.5,.55,.6,1)))
        close(ilower(r,1),r['Ln'])
    def curve(a):return mean(ilower(r,a) for r in block)
    val,a=min((curve(t),t) for r in block for t in [0.,r['lo'],r['hi'],1.])
    emit(block[0]['source'],'pooled',a,val,curve(.5),curve(.55),curve(.6))
    assert val<=min(curve(t/10000) for t in range(10001))+1e-12
emit('nuPlan specific: linear-Z target b, uncorrected b, missing positive I, ru, 2cb, 2B, I floor under sharp and zero, ceiling, share with linear Z')
def geometry(row):
    gg=d['geometry']['systems'][row['k']]['groups']
    return tuple(gg[n]['acted_U']/gg[n]['acted_per_mm'] for n in ('V_prime','V_double'))
for r in rows[:3]:
    a=r['lo']
    assert r['ha']>r['u']>0 and a<r['hi']
    emit(tag(r),-a*r['O'],r['p']-r['cb'],r['p']-r['cb']+a*r['O'],a*r['u'],2*r['cb'],2*B(r,a),r['da']-a*r['u'],r['da']+a*r['O'],(r['da']+a*r['O'])/r['D'])
emit('Joint positions: L1 L2 U upper; elementary and improved lower at .5 .6; unconditional floor for solo amount and fraction IF g=s')
for r in rows[:3]:
    L1,L2=geometry(r);H=L1+L2
    U=min(L1-r['cp']-r['cm'],L2-r['L'],(H-r['pa']-r['ha'])/2)
    def lower(a,ma):
        b=(1-a)*L1-a*L2;c=b+(2*a-1)*ma
        return max(0,min(b,c),min(-b,-c))
    t=r['s']/(H+r['u'])
    emit(tag(r),L1,L2,U,*(lower(a,m) for a in (.5,.6) for m in (min(L1,L2),U)),t*r['u'],t*r['u']/(2*(r['s']+r['hs']+t*r['hn'])))

# Synthetic trajectories are constant over 30 frames or repeat an opposing pair 15 times.
# Numbers below are weighted lengths. For a block with mass z>0 scale all its coordinates by 1/z.
# C is the origin. G target, N full step, S alternative. Unit mm.
from collections import Counter
def example(r,mode):
    k=r['k']
    a=r['lo'] if mode=='sharp' else .44
    lo=r['lo']
    y1=(r['cp']-lo*r['pa'])/(1-lo)
    y2=r['pa']-y1
    assert y1>0 and y2>0
    blocks=[]
    def pair(t):return (t,-t)
    def block(gate,label,G,N,S):
        def tw(t):return t if isinstance(t,tuple) else (t,t)
        blocks.append((gate,label,tw(G),tw(N),tw(S)))
    def metric(v,w):return mean(abs(i-j) for i,j in zip(v,w))
    def measure(b):
        z,label,G,N,S=b
        C=(0.,0.)
        X=metric(C,G)-metric(S,G)
        Y=metric(C,G)-metric(N,G)
        f=metric(C,G)-metric(tuple(a*t for t in N),G)
        l1=metric(S,C);l2=metric(S,N)
        return X,Y,f,l1,l2,metric(N,C),metric(C,G)
    u,v,cb,p,ha,cm=[r[n] for n in ['u','v','cb','p','ha','cm']]
    block('Z','Zpos',u,u,0.)
    if mode=='sharp':
        bu=-a*r['O']
        e=p-cb-bu
        x1=y1+e;dn=max(x1/a,(x1-y1)/(1-a))
        assert e>0 and cb+bu>0
        block('I','overshoot',(dn+y1)/2,dn,a*dn)
        block('I','gain',y2,y2,a*y2)
        block('I','loss',0.,ha,a*ha)
        block('U','Upos',cb+bu,0.,cb+bu)
        block('U','Uneg',0.,0.,cb)
        block('Z','Zneg',0.,v,0.)
    else:
        assert k=='20261007'
        lift=r['s']-a*(r['w']+v)
        extra=lift/a
        block('I','gain1',y1+p,y1,y1+p)
        block('I','gain2',y2,y2,lo*y2)
        block('I','loss',0.,ha,cm)
        block('I','neutral_N',extra/2,extra,-cb)
        step=v/(1-a)
        block('Z','Zneg',(step-v)/2,step,0.)
        block('U','Uflat',(.2,.2),0.,pair(.10))
    L1,L2=geometry(r)
    l1,l2=[L-math.fsum(measure(b)[i] for b in blocks if b[0]!='Z') for L,i in [(L1,3),(L2,4)]]
    assert min(l1,l2)>0
    block('I','flat',(l1+l2,l1+l2),pair(l1+l2),pair(l1))
    c=json.loads(text(209))['all']['values'][k]
    target=c['J_native']['value']-c['C-med - S0 (background)']['value']
    rest=target-sum(measure(b)[6] for b in blocks)
    assert rest>0
    block('0','none',rest,0.,0.)
    # Match the all-day rate scalars using abstract positive masses. No assertion about day/strata membership.
    I=dict(zip(keys,[.21,.32,.46]))[k]
    A,F=d['get'](k,'S'),d['get'](k,'N6')
    mass={'I':I,'U':A-I,'Z':F-I,'0':1+I-A-F}
    assert min(mass.values())>0
    counts=Counter(b[0] for b in blocks)
    sums=Counter()
    for b in blocks:
        gate,label,G,N,S=b
        z=mass[gate]/counts[gate]
        unit=(gate,label,*[tuple(v/z for v in T) for T in (G,N,S)])
        X,Y,f,d1,d2,dn,Jc=[u*z for u in measure(unit)]
        assert (dn>0)==(gate in 'IZ') and (d1>0)==(gate in 'IU')
        assert f>=a*Y-1e-10
        def rec(**kw):sums.update(kw)
        rec(s=X,w=Y,D=X-Y,hs=pos(-X),hn=pos(-Y),p=pos(pos(X)-pos(Y)),q=pos(pos(-Y)-pos(-X)),
            ca=pos(pos(Y)-pos(X)),cb=pos(pos(-X)-pos(-Y)),cp=min(pos(X),pos(Y)),cm=min(pos(-X),pos(-Y)),
            g=f,gross=abs(X-Y),gap=abs(f-X),m=dn,JC=Jc,unit=z)
        if gate in 'IU':rec(da=X-Y,L1=d1,L2=d2,A=z)
        if gate in 'IZ':rec(F=z)
        if gate=='I':rec(netI=X-Y,Iabs=abs(f-X),Iextra=pos(pos(-X)-pos(-Y)))
        if gate=='U':rec(bu=X,Uabs=abs(X))
        if gate=='Z':rec(u=pos(Y),v=pos(-Y),Zabs=abs(f))
    checked={n:r[n] for n in ('s','w','D','hs','hn','p','q','ca','cb','cp','cm','gross','da','u','v')}
    checked.update(g=r['s'],L1=L1,L2=L2,A=A,F=F,JC=target,unit=1.)
    res=max(abs(sums[n]-v) for n,v in checked.items())
    assert res<1e-10
    if mode=='sharp':
        close(sums['Iabs'],0.);close(sums['gap'],2*B(r,a));close(sums['bu'],bu)
    else:assert sums['Zabs']<r['lo']*u and sums['Zabs']/sums['gap']<.07
    emit(tag(r),mode,a,y1,y2,sums['bu'],sums['netI'],sums['Iabs'],sums['Uabs'],sums['Zabs'],sums['gap'],(sums['Uabs']+sums['Zabs'])/sums['gap'],sums['m'],l1,l2,'maxerr',format(res,'.4g'))
    if k=='20261007':
        for b in blocks:
            emit('  synthetic',b[0],b[1],*measure(b)[:6])
emit('Relaxations. r y1 y2 BU DI gapI gapU gapZ gapTotal soloShare m residualL1 residualL2 maxerr ; component X Y f d1 d2 dN (d2 on Z excluded from L2)')
for r in rows[:3]:example(r,'sharp')
example(rows[1],'counter')
def width(a,rho):return max(1-a,a*(1-rho))
emit('Probe geometry only, fit rho and relative widths at .50 .55 .593017 .60 optimal, point and width, excluding endpoint-already-reached')
for r in rows:
    rho=r['w']/r['s']
    if rho>=1:
        emit(tag(r),rho,'already reached by full N6')
        continue
    a=1/(2-rho)
    emit(tag(r),rho,*(width(t,rho) for t in [.50,.55,.593017280,.60]),a,width(a,rho))
minrho=min(r['w']/r['s'] for r in rows)
a=1/(2-minrho)
emit('across eligible fits',minrho,a,*(width(t,minrho) for t in [.50,.55,.593017280,.60,a]))
emit('Old controls T S-record N-record S-system N-system per fit then mean')
for k in d['seeds']:
    emit(k,*[d['point'](k,n) for n in ['S-A-S','S-W-S-recording','N6-W-N6-recording','S-W-S-system','N6-W-N6-system']])
for i in range(230,235):assert path(i).read_bytes()==path(24).read_bytes()
assert text(229).replace('from . import cl','import cl')==text(24)
assert text(223)==text(224)==text(10)
assert text(225).replace('[19, 44]','[26, 52]')==text(10)
emit('MTR five core copies matched. cl1324_mt differs by 5 imports. actions r1,r2 original, r3 changes L cuts only.')
def admin(i):
    t=text(i)
    return json.loads(t[t.index('{'):])
def taiwan(ns):
    z=datetime.timezone(datetime.timedelta(hours=8))
    return datetime.datetime.fromtimestamp(ns//1000000000,tz=z).strftime('%Y-%m-%d %H:%M:%S')+'.%03d'%((ns//1000000)%1000)
z=admin(239);tt=admin(240)
assert admin(236)['handoff']['pid']==admin(237)['pid']==tt['pid']
emit('K6 released mark, T1 accept PID and live',taiwan(admin(235)['placed_ns']),taiwan(admin(237)['at']),tt['pid'],taiwan(admin(238)['placed_ns']))
emit('NDP snapshot and lane usage entries, latest keys',taiwan(z['at_ns']),[(i,v['pid'],taiwan(v['at_ns'])) for i,v in z['used'].items()],list(z['latest']))
emit('T1 status time state elapsed s peak GiB',taiwan(tt['at_ns']),tt['state'],tt['elapsed_ns']/1e9,tt['peak_kib']/2**20)
