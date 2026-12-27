"""Offline reconciliation. Inputs are authorized aggregates, methods and prior reviews only."""
from pathlib import Path
import sys, json, hashlib, csv, math, re, os
from itertools import product
from fractions import Fraction as F
here=Path(__file__).resolve().parent
inputs={
 158:["cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/difficulty.json","be286a704b1f18e1a7337bb55afcfea8e9fc3345d62febe6d05ba3bf830de6cc"],
 420:["cl999_heldout_protected_build_prep/exec_glue/cl999g/s04/code/join_registered.py","7072f8834f0eb65525be55c8f80fa5e8a4585c7685172765cf9113f854cb2fa7"],
 439:["cl999_heldout_protected_build_prep/exec_glue/cl999g/s04/code/join_labels.py","421c42acf07ab734f92b39e4d816331241069846de7f9766a1322abd672ac425"],
 443:["cl162_policy_pipeline_code/code/cl162/report.py","96f859966533474638c144a3a2a90a2e8dcce50582d58d50c41f5d889c70c2fa"],
 444:["cl162_policy_pipeline_code/code/cl162/core.py","44d0ecd497666e39da15241f794acdd37fc676ac73e54ea621d8b1ce041e1eca"],
 107:["cl999_heldout_protected_build_prep/exec_glue/cl999h/SHA256SUMS_SUMMARIES_CL999H_02.txt","db138cb27b06739d725ff1b6add6b7fe280c13b5351bba9483ee80d75f6d27f5"],
 446:["cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md","739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87"],
 91:["cl943_keyan2_heldout_v1_1_freeze/HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_FROZEN.md","3e82ce313b4b16e5aa93b10db45913297cebbf914139399c4b579f3838b26164"],
 170:["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md","e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd"],
 90:["cl783_mtr_design_r10/DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md","e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a"],
 100:["cl155_seed2_posthoc_analyses/REPORT_CL155.md","1b710607672e920479a2f2bdd5637547f17d20bb4b91327fdd10fd7521c39a93"],
 464:["cl_mainline_radius_20261221/STRATA.tsv","1e4de436d876f07a827f7ef3d3bb4eff4119b02eb4257757cd0790c5cc14908a"],
 463:["cl_mainline_radius_20261221/CHECKS.txt","587656056a2d925c23b3b31ee98fa33c5e32c224ddea759955260f9f48577db1"],
 67:["cl_mainline_radius_20261221/REPORT_r2.md","5d4aacbb8cea2b32dc59da484e7c2f16b67b1b45af55cabe87f3b7c8b1f05137"],
}
def read(k):
    f,h=inputs[k]
    b=(here.parent/f).read_bytes()
    assert hashlib.sha256(b).hexdigest()==h
    return b.decode('utf-8-sig')
for k in inputs:read(k)
assert inputs[158][1]+' *registered/difficulty.json' in read(107)
print('Python',sys.version.split()[0], 'standard library, deterministic. Command at T5: python -IB -X utf8 cl_mainline_synthesis_20261221/check.py')
print('Read only existing releases; no raw outcomes. Pin count',len(inputs))
for k,(f,h) in inputs.items():print(h,f)
d=json.loads(read(158))
old={(r['split'],r['seed'],str(r['Q']),r['band']):r for r in csv.DictReader(read(464).splitlines(),delimiter='\t')}
bands=['L=1-26','L=27-52','L>=53']
for split in ['P_diff','actual_J']:
    cases={'S':[],'N6':[]}
    n=0; counts={k:0 for k in ['H/J','Srate','W2']}
    all_bias=[]
    for s in ['20261006','20261007','20261008']:
        u=d[split][s]
        assert len(u['cells'])==15 and sum(row['counts']['windows'] for row in u['cells'].values())==4081
        for q in range(1,6):
            rows=[]
            for band in bands:
                m=u['cells'][f'Q{q}|'+band]
                def val(key):
                    a=m[key]
                    if 'day_equal' in a:a=a['day_equal']
                    assert all(a[f]==m['counts'][f] for f in ('windows','recordings','days'))
                    return a['value']
                j,h,b,t,w,rate=map(val,['J_native','H_native','C-med - S0','N6 - C-med','S - N6','S_rate'])
                assert j>0
                n+=1
                prior=old[split,s,str(q),band]
                assert all(abs(v-float(prior[k]))<1e-8 for k,v in [('J',j),('H',h),('W4',t),('W2',w),('B',b),('T_S',b+t+w)])
                rows.append({'H/J':h/j,'Srate':rate,'W2':w})
                all_bias.append((abs(b),s[-2:],q,band,b))
                for arm,v in [('S',math.fsum((b,t,w))),('N6',math.fsum((b,t)))]:
                    if v>h: cases[arm].append((s[-2:],q,band,m['counts']['windows'],m['counts']['days'],h,v,v-h))
            for k in counts:counts[k]+=rows[0][k]<rows[1][k]<rows[2][k]
    print(split,n,'strictly increasing out of 15',counts,'largest |mean B| (not the mean displacement):',max(all_bias))
    for arm,case in cases.items():
        print(arm,'exceptions',len(case),'of',n,'-- seed,Q,L,n,days,H,total gain,total-H')
        for c in case:print(*c)
    print("union size",len(set(c[:3] for cc in cases.values() for c in cc)))
# Planar motion in one dimension, copied to each scoring frame. Zero action included.
def geom(y,c,A):
    u=min(abs(y-a) for a in A)
    v=min(abs(y-c-a) for a in A)
    raw=abs(y)-u
    B=abs(y)-abs(y-c)
    cal=abs(y-c)-v
    tot=abs(y)-v
    assert tot==cal+B and abs(B)<=abs(c)
    assert abs(tot-raw)<=abs(c) and -abs(c)-B<=cal-raw<=abs(c)-B
    assert abs(cal-raw)<=2*abs(c)
    return raw,cal,tot,B
for y,c,d,e in product(range(-4,5),repeat=4):geom(y,c,[0,d,e])
print('H(raw) Hcal(increment) total(raw-origin) B',geom(2,1,[0,2]),geom(1,-1,[0,2]))
# Same shown CL155 values, constructed geometry, not inferred trajectories.
x=read(100).splitlines()
print('CL155 input',x[92],x[93],sep='\n')
def menu(z,A):
    D=[abs(z)-abs(z-a) for a in A]
    return max(D),-min(D),max(abs(a) for a in A)
z=100000
base=[0,66328,-92863]
for E in [[78997,-104445],[78997,-104445,304445]]:
    a,b=menu(z,base),menu(z,base+E)
    assert a[:2]==(66328,92863) and b[:2]==(78997,104445)
    print('constructed delta U,W,R in mm',*[float(F(v-u,1000)) for u,v in zip(a,b)])
# Necessity counterexample and sharp alternative
for z in [1,100]:
    p=1;D=[0,1];xx=1
    print('true gap, target error, pseudo-target regret',abs(z-xx)-min(abs(z-d) for d in D),abs(z-p),abs(p-xx)-min(abs(p-d) for d in D))
print('PASS')
