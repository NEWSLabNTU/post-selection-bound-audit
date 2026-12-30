"""Local scientific review. Only cited aggregates, public definitions, deterministic examples and fixed-seed simulated draws."""
import sys,math,hashlib,json,re
from pathlib import Path
import numpy as np
def check(k,o,e):
 print(k,'observed',o,'expected',e)
 assert o==e
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
sources=[["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_CODEX_RANGE_AND_PREVIEW_20261228.md","dcfe90e9f3acbcb4d8a60cfdca0642480e5793f7e01aa62f51937da8a393b200"],["cl_mainline_private_20261226\\cl_dg_1227\\CLAIMS_JUDGEMENT_CODEX_RANGE_AND_PREVIEW_20261228_2.txt","8beeadab29b0234b10cb8d4efa6e69e1afb050b5e26e6274a01d6356187b98ae"],["cl1329_keyan11\\b2_1226\\deliv3\\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md","bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470"],["cl1329_keyan11\\b2_1226\\b2_item4b_01.py","b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"],["cl_mainline_range_table_20261224\\NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md","1ba0d3576973573575ca2867fae170ca9f993340ee853397d1b592ab587b00fc"],["cl_mainline_owner_20261224\\OWNER_REPLY_WORDING_H11_20261224.txt","efe20dff5ce5a160a75e0bf0d744f6ab73a29716d42ab33153f7d91267ae85b4"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md","7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md","5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"],["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\PLAN_STUDENT_28C.md","7f532855ce892393ea33690bf8573b48138a4d97a5a01950d92eb56096d7935f"],["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\contract_r3_frozen\\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md","e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md","104ce8a1026d4b2e2bc6ec219f1861d5a8e27580c5439252fb3abc21793e53ec"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\records\\PLAN_DIGEST_r2_231601.txt",""],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\truths53.py","f8a24cbced751d840d6975f2a76c9a3f97d2dfb9fba04fab1de784756c8cbe2b"],["cl_mainline_private_20261226\\cl_dg_1227\\crowding_check.py",""],["cl_mainline_private_20261226\\cl_dg_1227\\crowding_check.txt",""],["cl_mainline_private_20261226\\cl_dg_1227\\prior_ablation_check.txt",""],["cl_mainline_private_20261226\\range_and_student_1228_01\\STUDENT_RANGE_OPINION_20261228.md","a0d91ff07555ec20dcd843338cc7f5007b27a409fafa60f913b392d3cc41c4f9"],["cl1329_keyan11\\ndp_s5_port\\nl04\\code\\tree\\cl436_womd_reader_implementation\\s12\\records\\cl885_candidate_and_A\\candidate\\dev35\\cl298\\cl240_core.py","beca066fc2fb5d3f193d3e5d080d1c359fffa7c20d23f235f4ab51027a5ad138"],["cl_mainline_coord_resume_20261226\\takeover\\AUX_REGISTER_20261228_r3.md","7eda3b6e6b11f958e31435579448e8510af800a70184c4e298ccc2a99d5c2001"]]
print('versions',sys.version,np.__version__)
for i,(p,h) in enumerate(sources):
    a=sha(p)
    if h:check('file %d'%(i+1),a,h)
    else:print(i+1,'unbound documentary input',p,a)
    sources[i][1]=a
def lines(i):return Path(sources[i-1][0]).read_text(encoding='utf-8-sig').splitlines()
b=lines(3)
row=lambda j:[s.strip() for s in b[j-1].strip('|').split('|')]
check('common counterpart proof','other=1725 ter0=1725 both=1725 same_set=yes' in b[185],True)
check('common is intersection of the four', 'logical_and.reduce' in lines(4)[881],True)
check('P3 counts match all six',sum('1963,1439,2456' in l for l in b[86:92]),6)
print('Only published point summaries are used. Denominator 5858.')
A=[]
for label,ln in [('AutoBot',104),('NDPNet',103)]:
    x=row(ln)
    check('model',x[0],label)
    n,e=(np.array(list(map(int,c.split(',')))) for c in x[1:3])
    low=1963-n[:3].sum()
    opts=np.array([e[:3].sum()+j for j in range(low+1) if j<=e[3] and low-j<=n[3]-e[3]])
    A.append((e.sum(),opts))
    print(label,'all',n.sum(),'elig',e.sum(),'low',opts.min(),opts.max())
a,bn=A[0][0],A[1][0]
check('NDP mask = intersection because sizes coincide',int(a-1725),int(bn))
sets=np.array([[1963-u,u-v,v] for u in A[0][1] for v in A[1][1]])
sizes=np.array([5858-a,a-bn,bn]); rates=sets/sizes
print('outer envelope, possibly not jointly sharp',len(sets),'supports',sizes,'low counts',sets.min(0),sets.max(0),'shares %',rates.min(0)*100,rates.max(0)*100,'minimum adjacent differences pp',np.diff(rates,axis=1).min(0)*100)
check('low fraction ordered in outer envelope',bool((np.diff(rates,axis=1)>0).all()),True)
print('low fraction densely eligible minus neither, min pp',100*np.min(rates[:,2]-rates[:,0]))
for first in [176,179,182]:
    tri=[row(i) for i in range(first,first+3)]
    w=[int(x[2]) for x in tri]
    ps=[float(x[4].split()[0]) for x in tri]
    print('H weighted point from displayed entries',tri[0][0],sum(w),np.average(ps,weights=w),'Wayformer uses increment nonzero')
    k=14 if first==179 else 31
    print('inferred N ranges ONLY given N=K+R/K',[(tuple(int(m)//k+k for m in r[3].split('–')),weight) for r,weight in zip(tri,w)])
for n in (15,31,32,44,45,46,270):
    print('common roster conditional arithmetic at N',n,'R14',14*max(n-14,0),'R31',31*max(n-31,0))
print('criterion for a crossover',14*(45-14),31*(45-31),'difference sign 17*(45-N) for N>=31')
print('implied counts in common support for 32..44,45..51,52..64,65+, only if same pool',[1133,1600-1133,1071-(1600-1133),1043])
def fitq(x,se):
 w=se**-2
 q=float(w@(x-(x@w/w.sum()))**2)
 return q,math.exp(-q/2)*(1+q/2+q*q/8)
def sf(z):return math.erfc(abs(z)/math.sqrt(2))
for label,start in [('AutoBot',140),('NDPNet',125)]:
 data=np.array([[float(row(i)[1])]+[float(u) for u in re.findall(r'-?\d+\.\d+',row(i)[9])] for i in range(start+3,start+10)])
 w,x,lo,hi=data.T
 sigma=(hi-lo)/3.92
 print(label,'v3-v9 raw displayed n,mean,lo,hi',data)
 print('midpoint minus point',.5*(lo+hi)-x)
 q,p=fitq(x,sigma)
 print('normal surrogate Q(df6),analytic survival',q,p,'left/right half-width sensitivity',fitq(x,(x-lo)/1.96),fitq(x,(hi-x)/1.96))
 check('Q at two decimals',round(q,2),19.13 if label=='AutoBot' else 4.13)
 # K=6 candidate cuts, signed higher minus lower. No additional data.
 C=np.array([np.r_[-w[:k]/w[:k].sum(),w[k:]/w[k:].sum()] for k in range(1,7)])
 SE=np.linalg.norm(C*sigma,axis=1); obs=C@x/SE
 print('signed higher minus lower, Z per cut',C@x,obs)
 print('v7..v9 minus v3..v6,approx SE,two-sided p if prespecified', (C@x)[3],SE[3],sf(obs[3]))
 z=float(max(abs(obs)));arg=int(np.argmax(abs(obs)))
 print('max |z| at cut',arg+1,'two-sided unadjusted',sf(z),'six-cut Bonferroni',min(1.,6*sf(z)))
 for seed,B in [(2,20000),(28122028,1000000)]:
    rng=np.random.default_rng(seed)
    hit=0
    for k in range(B//20000):
        y=rng.standard_normal((20000,7))
        hit+=int((np.max(np.abs((y*sigma)@C.T/SE),axis=1)>=z).sum())
    print('scan under independent Gaussian equal means fixed widths',seed,B,hit,hit/B,'MC standard error',math.sqrt((hit/B)*(1-hit/B)/B))
 print('CI scale factors to p=.05, Q and scan(fixed four-three, Bonf 6 simulated separately)',math.sqrt(q/12.59158724374398),abs(obs[3])/1.95996398454)
 for scale in [1.,1.25,1.5]:
    print('sensitivity, arbitrary common se factor',scale,'Q p',fitq(x,scale*sigma)[1],'fixed z p',sf(obs[3]/scale),'Bonf max',min(1.,6*sf(z/scale)))
 print('observed v8-v6 =',x[5]-x[3],'v8 lower - v6 upper (not a confidence limit)',lo[5]-hi[3])
print('Same m, same squared error, V=0, constant positive teacher step. Five equally sized folds, identical frequencies in both speed groups, every seed, one-axis absolute loss repeated for 30 frames.')
r=.1
t=math.sqrt(r)
for m in [1.,.75,.35]:
 h=np.array([1+t,1+t,1-t,1-t,1-t])
 # inactive windows student and S are zero, target 0, all losses vanish
 W=[]
 for a in range(5):
    u=np.delete(h,a); candidates=np.r_[0.,1/u]
    W.append(float(candidates[np.argmin(abs(1-candidates[:,None]*u).mean(1))]))
 B=m;V=0.; J=m*np.mean(abs(h*np.array(W)-1));F=m*np.mean(abs(h-1))
 print('m',m,'r',m*np.mean((h-1)**2)/m,'claimed floor',1-math.sqrt(r/m),'held-out w',W,'fixed-w recovery',1-F/B,'refit recovery',1-J/B)
 check('fixed passes and OOF refit can fall below',bool(1-F/B+1e-12>=1-math.sqrt(r/m)>1-J/B),True)
print('Weak teacher example even if fitted population risk is minimized exactly')
probs=np.array([.51,.49]); Y=np.array([1.,0.]); S=np.ones(2);T=np.array([1-t,1+t])
opt=lambda Z:min((probs@abs(Y-a*Z),a) for a in [0.,1.,1./Z[0]])
B=probs@abs(Y);V,av=opt(S);J,aj=opt(T);F=probs@abs(Y-av*T)
print('m=1. r',probs@((S-T)**2),'B,V,F,J',B,V,F,J,'w',av,aj,'recovery',(B-J)/(B-V),'F-V',F-V)
check('positive alpha and zero recovery',bool(B>V and B==J),True)
for p,h in sources: assert sha(p)==h
print('All inputs above unchanged',len(sources))
with (Path(__file__).parent/'records'/'premises.json').open('x',encoding='utf-8') as out:json.dump(sources,out,ensure_ascii=False)
print('RESULT: PASS')