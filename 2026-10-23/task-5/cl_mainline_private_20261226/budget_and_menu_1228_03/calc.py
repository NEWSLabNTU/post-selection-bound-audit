from pathlib import Path
import sys, math, re, itertools
from hashlib import sha256
from fractions import Fraction
import numpy as np
print('python -B -u, CPython',sys.version,'numpy',np.__version__,'base cwd task-5. Seed for synthetic only: 128299.')
src=[["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_CODEX_BUDGET_AND_MENU_20261228.md","2822bf949c9e496cb870167cf4a82edad764e49b39e52936fb2a22ead8d3b985"],["cl_mainline_private_20261226\\cl_dg_1227\\CLAIMS_JUDGEMENT_CODEX_BUDGET_AND_MENU_20261228_2.txt","7671a8d0e09e838d2451f192f91c1e14270876673101337eb93a05b2dda3dcae"],["cl_mainline_private_20261226\\cl_dg_1227\\menu_bound_check.txt","7af0f5fe1e0b45409793b8e3920e241abb0138ea05882191e2938182fcbae802"],["cl1329_keyan11\\b2_1226\\deliv\\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md","c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9"],["cl1329_keyan11\\b2_1226\\deliv\\CLAIMS_B2_BATCH2_K115_FSTAT_ITEM4A_20261226_2.txt","7ad69fa6ba0804949300869ff297667c958e920cd9dd7b00b0b5884437ae736f"],["cl1329_keyan11\\b2_1226\\b2_item4_03.py","890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30"],["cl1329_keyan11\\b2_1226\\deliv3\\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md","bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470"],["cl1329_keyan11\\b2_1226\\b2_item4b_01.py","b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"],["cl1329_keyan11\\ndp_s5_port\\nl04\\code\\tree\\cl436_womd_reader_implementation\\s12\\records\\cl885_candidate_and_A\\candidate\\dev35\\cl298\\cl240_core.py","beca066fc2fb5d3f193d3e5d080d1c359fffa7c20d23f235f4ab51027a5ad138"],["cl_mainline_range_table_20261224\\NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md","1ba0d3576973573575ca2867fae170ca9f993340ee853397d1b592ab587b00fc"],["cl_mainline_owner_20261224\\OWNER_REPLY_WORDING_H11_20261224.txt","efe20dff5ce5a160a75e0bf0d744f6ab73a29716d42ab33153f7d91267ae85b4"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md","7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md","5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"],["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\PLAN_STUDENT_28C.md","7f532855ce892393ea33690bf8573b48138a4d97a5a01950d92eb56096d7935f"],["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\contract_r3_frozen\\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md","e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md","104ce8a1026d4b2e2bc6ec219f1861d5a8e27580c5439252fb3abc21793e53ec"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\records\\PLAN_DIGEST_r2_231601.txt","77c813352cdcb307d5870a957df05a14dc3bf1715eff31b28a3903416cad15e4"],["cl_mainline_private_20261226\\range_and_preview_1228_02\\records\\owner_relay.txt","9a78020bd49a56d292c89bc0183bf4d49018f4c607fb1b80b67a134e960dcac7"],["cl_mainline_private_20261226\\range_and_preview_1228_02\\records\\coord_status.txt","c0159194d12244f34c6a522aa414840379d2f7accf15f460fa090809927f77d1"],["cl_mainline_private_20261226\\range_and_preview_1228_02\\CAPACITY_AND_SIMULATED_STUDENT_20261228.md","dbbb9bffd95a5451b641cc3f6081d0e5670233dcbb4e047736037756e52d5b5b"],["cl_mainline_private_20261226\\range_and_preview_1228_02\\records\\capacity_review.txt","af0807dd55f487125ea393b324770a02c9fcf2520b5640fa0cca9a3d793d2a87"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\try53.py","881603808cdfaa912b755bd8712c93a2f72d39d2efc44408303618bcd58cd6d9"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\truths53.py","f8a24cbced751d840d6975f2a76c9a3f97d2dfb9fba04fab1de784756c8cbe2b"]]
s={}
def check(label,o,e):
    print(label,'observed',o,'expected',e)
    if o!=e: raise ValueError(label)
for i,(p,h) in enumerate(src,1):
    b=Path(p).read_bytes()
    check(f'input {i}',sha256(b).hexdigest(),h)
    s[i]=b.decode('utf-8-sig').splitlines()
for i in [2,5]:
    check('paired receipt '+str(i),[src[i-2][1] in s[i][1],s[i][-1]],[True,'RESULT: PASS'])
def row(i,n):return [a.strip() for a in s[i][n-1].strip('|').split('|')]
def series(x):return list(map(int,x.split(',')))
def sub(x):return float(x.split()[0].replace(',',''))
def interval(x):
    return tuple(map(float,re.findall(r'-?\d+(?:\.\d+)?',x)[:3]))
def ent(z):return int(z.replace(',',''))
def cols(i):return '\n'.join(s[i])
N,A,W='NDPNet','AutoBot','Wayformer'
M=[N,A,W]
T={m:row(4,k) for m,k in zip(M,[114,116,118])}
E={m:row(4,k) for m,k in zip(M,[144,146,148])}
H={m:[row(4,k+t) for t in range(3)] for m,k in zip(M,[188,191,194])}
J={m:[row(7,k+t) for t in range(3)] for m,k in zip(M,[176,179,182])}
check('B2 primary, random and stratified labels',[(T[m][0],E[m][0],H[m][0][0],J[m][0][0]) for m in M],[(m,)*4 for m in M])
check('AB residual exactly tier 0','other=1725 ter0=1725 both=1725 same_set=yes' in cols(7),True)
check('four-way intersection', 'np.logical_and.reduce' in s[8][881],True)
check('P3 uses physical cuts', 'SPEED_CUTS = (0.5, 5.0)' in cols(9),True)
check('common speed','5,858 窗全相同，最大差 0.0' in cols(7),True)
check('equal weights','每窗三颗取均值、窗等权' in cols(4),True)
check('m policy, positive part incl. no swap',all(z in cols(6) for z in ['uniformly random m-subset','if m >= N:', 'H = max(0.0, float(g[j]))']),True)
check('Wayformer flag is proxy', "a['sact'] = (a['W1'] != 0.0)" in cols(6),True)
common,other=row(4,186),row(4,187)
nc,no,na=ent(common[2]),ent(other[2]),ent(T[A][2])
check('common, remaining AB, all eligible AB, N and W',[nc,no,na,ent(T[N][2]),ent(T[W][2])],[3247,1725,nc+no,nc,nc])
for m in M:
    w=H[m]
    c=[ent(z[2]) for z in w]; nn=sum(c)
    check(m+' tier and denominator',c+[nn],[ent(z[2]) for z in J[m]]+[ent(T[m][2])])
    v=[interval(z[6]) for z in w]
    a,b=v[0],v[-1]
    ctr=b[0]-a[0]; spread=math.hypot(b[2]-b[1],a[2]-a[1])/2
    print(m,'ns,K-specific tiers',c,[x[3] for x in w],'H W4 W2 W1',[[sub(x[k]) for k in range(4,8)] for x in w])
    print(m,'W2 high',b,'high-minus-low estimate and marginal-normal proxy only', ctr,ctr-spread,ctr+spread,
          'high-minus-middle',b[0]-v[1][0], 'N6=delta W4', sub(w[-1][5])-sub(w[0][5]),'S=delta W1',sub(w[-1][7])-sub(w[0][7]))
    print(m,'action rate weighted tiers vs printed',sum(n*sub(z[4]) for n,z in zip(c,J[m]))/nn,sub(T[m][8]))
    print(m,'m=1,3,7,15 random share (own denominator)',[sub(x)/sub(T[m][5]) for x in E[m][2:6]])
    if m==A:
        print('AB common W2 weighted tiers 1,2',sum(n*x[0] for n,x in zip(c[1:],v[1:]))/nc,'reported',common[6])
    print('N ranges iff same pool and complete product',[[(int(k.replace(',',''))//(14 if m==A else 31)+(14 if m==A else 31)) for k in x[3].split(' 至 ')] for x in w])
print('common H',sub(common[4]),sub(T[N][5]),sub(T[W][5]),'AB/N,WF/N',sub(common[4])/sub(T[N][5]),sub(T[W][5])/sub(T[N][5]))
lo,hi=[int(x) for x in H[A][0][3].split(' 至 ')]
def solve(y,r):return (na*y-no*r)/nc
def q(x):return Fraction(x.split()[0])
mn,mx=solve(q(T[A][6])-Fraction(1,20),hi),solve(q(T[A][6])+Fraction(1,20),lo)
print('AB common menu range conservative including rounding',float(mn),float(mx),'minimum percent fewer vs N or W',100*(1-float(mx)/(sub(T[N][6])-.05)),'if same pool',14*(sub(T[N][6])/31+17))
print('AB m15 upper on other',sub(other[4]),'common lower before rounding',solve(sub(E[A][5]),sub(other[4])))
err=Fraction(1,2000)
ab_floor=solve(q(E[A][5])-err,q(other[4])+err)
print('AB fixed 15 common: lower after rounding',float(ab_floor),'N and W points',sub(E[N][5]),sub(E[W][5]),'AB-N guaranteed difference (printed points only)',float(ab_floor-q(E[N][5])-err))
print('AB lower using all-window line / common',float((5858*(q(row(4,145)[5])-err)-no*(q(other[4])+err))/nc))
print('WF-N fixed15 point',sub(E[W][5])-sub(E[N][5]))
print('Single-menu examples with baseline zero: N=2m, one positive action vs all equal positives; kept half / full ratios',.5,1)
print('Near arbitrary cross-tab: speed P3 and k31 vs k14.')
counts=list(map(int,re.search(r'P3_counts stored=5858,([0-9,]+) ',cols(7)).group(1).split(',')))
print('P3 totals',counts)
dct={}
for m,i,j in [(A,104,113),(N,103,108)]:
    r=row(7,i); nn,ee=series(r[1]),series(r[2])
    check('sum and model',(r[0],sum(nn),sum(ee)),(m,sum(counts),ent(T[m][2])))
    cut=np.array([[float(x.strip()) for x in row(7,a)[3].split(',')] for a in range(j,j+5)])
    print(m,'ranges bracketing 0.5 and 5',cut[:,2].max(),cut[:,3].min(),cut[:,5].max(),cut[:,6].min())
    check('one crossing bin per threshold',bool(cut[:,2].max()<.5<cut[:,3].min() and cut[:,5].max()<5<cut[:,6].min()),True)
    def bounds(rng,u,t):
        n_left=t-sum(nn[h] for h in rng)
        elig=sum(ee[h] for h in rng)
        return (elig+max(0,n_left-(nn[u]-ee[u])),elig+min(n_left,ee[u]))
    l=bounds(range(3),3,counts[0]); h=bounds(range(7,10),6,counts[2])
    dct[m]=[(a,sum(ee)-a-b,b) for a in range(l[0],l[1]+1) for b in range(h[0],h[1]+1)]
    print(m,'eligible slow and fast',l,h,'not slow',sum(ee)-l[1],sum(ee)-l[0])
a=np.array(dct[A]);b=np.array(dct[N])
seen=np.zeros((3,3,2),dtype=int); seen[:,:,0]=10000
# exact ranges under these margins, no joint identifying assumption on speed order within crossing cells
count=0
for u in a:
    v=u-b; ok=(v>=0).all(axis=1) & (u<=counts).all()
    if ok.any():
        count+=ok.sum()
        seen[:,:,0]=np.minimum(seen[:,:,0], np.array([counts-u,v[ok].min(0),b[ok].min(0)]))
        seen[:,:,1]=np.maximum(seen[:,:,1], np.array([counts-u,v[ok].max(0),b[ok].max(0)]))
print('joint margins retained',count,'outer bounds for count by neither, AB-only, both; columns low/mid/high',seen.tolist())
top=ent(H[N][2][2])
print('K31 high-tier possible fast intersections from marginals only',max(0,top+int(seen[2,2,0])-nc),min(top,int(seen[2,2,1])))
print('K31 high-tier possible slow intersections from marginals only',max(0,top+int(seen[2,0,0])-nc),min(top,int(seen[2,0,1])))
# observational illustration: no actual outcomes added. Even signs can flip at same margins.
for x in [0,top]:
    last=[x,top-x]
    print('same 1240 low + 2007 non-low; capacity example [low, nonlow] top',last,'non-top',[1240-x,2007-top+x])
for i in (24,25):
    check('synthetic code digest on plan',src[i-1][1] in cols(19),True)
check('main excludes scores',all(x in cols(17) for x in ['F0-29','omit six numeric scores and the top-two gap','F0-36-weight6']),True)
check('pair share generator',all(x in cols(25) for x in ['sd > 0','-3, 3','score[m] > np.median(score[m])',"sides(name + '|A', X","sides(name + '|B', X",'nearest(menus[i], S0[i]']),True)
print('driver inputs',s[24][36:38])
print('eligible projection model ONLY. 7 hidden, 29 visible iid Gaussian, equal direction energy per column -> sign error',math.acos(math.sqrt(29/36))/math.pi)
rng=np.random.default_rng(128299)
w=rng.standard_normal((200000,36))
p=np.arccos(np.linalg.norm(w[:,:29],axis=1)/np.linalg.norm(w,axis=1))/np.pi
print('iid Gaussian, independent random direction, analytic conditional sign rate, simulated over weights only',p.mean(),np.quantile(p,[.05,.95]))
for scale in [0,.1,1,3,10]:
    print('hidden weight ratio per feature',scale,'ideal sign error',math.atan2(scale*math.sqrt(7),math.sqrt(29))/math.pi)
print('rho-independent view counterexample: visible z, omitted regressor z^2-1, z symmetric {-2,-1,1,2}.')
z=np.array([-2,-1,1,2]); g=z**2-(z**2).mean()
print('uncorrelated but perfectly reconstructible',np.mean(z*g),g.tolist())
print('ratio aggregation example',np.mean([1,.2]),(1+9*.2)/(1+9))
print('RESULT: PASS')