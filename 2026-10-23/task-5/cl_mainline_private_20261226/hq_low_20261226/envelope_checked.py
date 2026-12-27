# Independent supplement. Use the six-candidate envelope only on AutoBot nuPlan dev.
from pathlib import Path
from hashlib import sha256
import csv,json,sys
from statistics import mean
from decimal import Decimal as Q
F={"auditR":["cl_mainline_private_20261226/hq_low_20261226/records/audit.txt","8ca1960ae90bd09006fe54e1abee7eedfe8b0dc5eeb8e29142e3d300622c74e6"],"cl247":["cl247_bias_audit_native_rerank/REPORT_CL247.md","feed2fe898243aed02b3c451ed1ba806debdae454c333e0a35fa9b4fc3acbce4"],"Speed":["cl1329_keyan11/b2_1226/deliv3/B3_ITEM4B_SPEED_LAYERS_R2_20261226.md","bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470"],"WA":["cl428_womd_addendum04_freeze/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md","73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff"],"A31":["cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/scoring.py","0b5cd29df584a2491e69c55aa114da418c5a4c683398e1fcacc778013f9fd07e"],"HQ":["cl_mainline_threeway_20261226/JUDGEMENT_CODEX_HQ_BOUND_AND_LOWSPEED_20261226.md","e43fa40481e89e5298ed1e93558ce5333bb497cdad9b2420053e57539dd0fe1a"],"r887":["cl887_flip_definition_overlap_count/exec/RESULTS_CL887.json","7a401191eda5417f59a59c6d480bece55e73bd08a382fceaafb546a0742be210"],"c891json":["cl891_gain_by_flip_cell/exec/RESULTS_CL891.json","5e5639ec78d06b3e4bfbed3e45ddb5bc8d867f0aebcb93cf81ce59464a9afa0a"],"hh0":["cl182_seed1_scoring_store_b6/results/desc_fetch/desc/out/T1_B1.csv","943cc123af36976213473b165d41212ca613e4793c9865a76fabf7eb91209a49"],"bb0":["cl182_seed1_scoring_store_b6/results/desc_fetch/desc/out/T3_B4.csv","3281604f5025d7f3c378324590df27f78e0b93957c66dc36a5d50d53321a4f6e"],"tt0":["cl182_seed1_scoring_store_b6/results/r241/posthoc/s1/cl155_A/out/T4_A4_cross_metric.csv","db19b21e9ee4531ad2dd256d1b0dbe4cbd382596cd53de093a6abadfe883eebf"],"hh1":["cl152_seed2_oracle_descriptives/results/out/T1_B1.csv","f2b12f726994726ad575fd245d76448580b3fb3e40bc8b39d0e5c99f58bc1f67"],"bb1":["cl152_seed2_oracle_descriptives/results/out/T3_B4.csv","5d5bcdf5faf19253992dc5eb08a00feb73c00d2e180d251db59e8f5c00e47649"],"tt1":["cl155_seed2_posthoc_analyses/results/out/T4_A4_cross_metric.csv","10089f6cf4ebacc63cf8d97d193aba32c01df1a2c17afffc89c33d1aee04df7f"],"hh2":["cl167_seed3_scoring_and_descriptives/results/out/T1_B1.csv","630c9a2cd42f1eaded9074ee0eae0b0620196cfaca854927b21c116856473f8e"],"bb2":["cl167_seed3_scoring_and_descriptives/results/out/T3_B4.csv","4794805efe76597fcdf88daf43bfa61e0cdb6c967de7b41f848e00382e6a7615"],"tt2":["cl169_seed3_posthoc_replication/results/s3/cl155_A/out/T4_A4_cross_metric.csv","ff4c456098add719669b145af23ced6758c644738ddea0db972c4faa4493dd45"]}
def check(z,obs,exp):
    print('check',z,'observed',obs,'expected',exp)
    if obs!=exp:raise ValueError(z)
def body(k):return Path(F[k][0]).read_text(encoding='utf-8-sig')
def table(k):return list(csv.DictReader(body(k).splitlines()))
def row(k,n):return [x.strip() for x in body(k).splitlines()[n-1].strip('|').split('|')]
print('Python',sys.version,'deterministic, no sampling')
for k,(p,h) in F.items():check(k,sha256(Path(p).read_bytes()).hexdigest(),h)
nat=row('cl247',64)
check('eligible zero extension','可替换窗口，零扩展' in nat[0],True)
opp=json.loads(body('r887'))['systems']
allrows=[]
for i in range(3):
    x=str(20261006+i)
    a,b,t=[table(key+str(i)) for key in ['hh','bb','tt']]
    check(x+' H>0 counts',int(a[1]['value']),int(b[0]['n_windows']))
    opt=[r for r in t if r['item']=='best swap under minADE@6' and r['metric']=='minADE@6' and r['stat']=='day-equal mean' and r['stratum']=='all']
    check(x+' exactly one min6 day-equal row',len(opt),1)
    check(x+' min reoptimized',[opt[0][k] for k in ['item','metric','stratum','n_windows','n_days']],['best swap under minADE@6','minADE@6','all','2915','40'])
    h=float(a[0]['value']);same=float(b[6]['value']);m=float(opt[0]['value'])
    y=opp[x]['all_replacements']
    n=y['replaceable_windows'];anyid=y['windows_any_B'];ns=int(b[0]['value'])
    # 0.001 mm print rounding of eligible zero-extended native headroom.
    wn=float(nat[2+i].split()[0]);upper=wn+.0005+m
    print('coverage',x,'n eligible / no ID change possible / share certainly equal / winner changes / share possibly positive / pct all',n,n-anyid,(n-anyid)/n,ns,ns/n,ns/2915*100)
    allrows.append([h,same,m,wn,upper,h-upper,h-same])
for k,z in zip(['06','07','08','equal'],allrows+[list(map(mean,zip(*allrows)))]):
    print('envelope',k,'H Hsame min6 native6_E HQ_max V_min V_max',*z)
print('LOW display consistency. Each interval here is only an outer rounding envelope, never a CI.')
for model,idx,base,proposed in [('AutoBot',104,140,['9.014','0.012']),('NDPNet',103,125,['1.686','0.025'])]:
    ids=row('Speed',idx)
    check('model',ids[0],model)
    a,b=[list(map(int,col.split(','))) for col in ids[1:3]]
    for key,ix,target in [('low',range(0,3),proposed[0]),('rest',range(3,10),proposed[1])]:
        weights=sum(b[i] for i in ix);low=high=pt=alt=Q(0);half=Q('0.0005')
        for i in ix:
            parts=row('Speed',base+i)
            cg,s,d=[Q(parts[j].split()[0]) for j in (5,8,9)]
            lo,hi=max(d-half,s-cg-2*half),min(d+half,s-cg+2*half)
            check(model+parts[0]+' rounding',lo<=hi,True)
            low+=a[i]*lo;high+=a[i]*hi;pt+=a[i]*d;alt+=a[i]*(s-cg)
        print('display',model,key,'paired, separated, lower, upper, quoted, compatible on rounding alone',float(pt/weights),float(alt/weights),float(low/weights),float(high/weights),target,max(low/weights,Q(target)-half)<=min(high/weights,Q(target)+half))
print('RESULT: PASS')