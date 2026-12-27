from pathlib import Path
import sys,csv,json,hashlib
from statistics import mean as avg
print(sys.version, 'stdlib. No resampling. Top1 ADE, three systems.')
P={"hh0":["cl182_seed1_scoring_store_b6/results/desc_fetch/desc/out/T1_B1.csv","943cc123af36976213473b165d41212ca613e4793c9865a76fabf7eb91209a49"],"hh1":["cl152_seed2_oracle_descriptives/results/out/T1_B1.csv","f2b12f726994726ad575fd245d76448580b3fb3e40bc8b39d0e5c99f58bc1f67"],"hh2":["cl167_seed3_scoring_and_descriptives/results/out/T1_B1.csv","630c9a2cd42f1eaded9074ee0eae0b0620196cfaca854927b21c116856473f8e"],"bb0":["cl182_seed1_scoring_store_b6/results/desc_fetch/desc/out/T3_B4.csv","3281604f5025d7f3c378324590df27f78e0b93957c66dc36a5d50d53321a4f6e"],"bb1":["cl152_seed2_oracle_descriptives/results/out/T3_B4.csv","5d5bcdf5faf19253992dc5eb08a00feb73c00d2e180d251db59e8f5c00e47649"],"bb2":["cl167_seed3_scoring_and_descriptives/results/out/T3_B4.csv","4794805efe76597fcdf88daf43bfa61e0cdb6c967de7b41f848e00382e6a7615"],"c891json":["cl891_gain_by_flip_cell/exec/RESULTS_CL891.json","5e5639ec78d06b3e4bfbed3e45ddb5bc8d867f0aebcb93cf81ce59464a9afa0a"],"z900":["cl900_excess_over_displacement_bands/exec/RESULTS_CL900.json","964f38de99f92ded95f75e06a20abc04fa6bc73b4616a5119b1dde221155cff8"],"r887":["cl887_flip_definition_overlap_count/exec/RESULTS_CL887.json","7a401191eda5417f59a59c6d480bece55e73bd08a382fceaafb546a0742be210"],"gateout":["cl_mainline_private_20261226/hq_policy_20261226/records/gate_value.txt","d364f54f3a7fae97fb1254732ad675c1604ba94208c7856049b419c87698ee12"]}
def chk(a,b,c):
    print('check',a,'observed',b,'expected',c)
    if b!=c:raise ValueError(a)
def val(k):return Path(P[k][0]).read_text(encoding='utf-8-sig')
for k,(p,d) in P.items():chk(k,hashlib.sha256(Path(p).read_bytes()).hexdigest(),d)
def items(n):return list(csv.DictReader(val(n).splitlines()))
def output(group,rows):
    print('fields',group)
    for i,row in zip(('06','07','08','seed_mean'),rows+[list(map(avg,zip(*rows)))]):print('metric',i,*row)
hs=[]
for i in range(3):
    b=items('bb'+str(i));a=items('hh'+str(i))
    chk('B1',('H (oracle headroom)' in a[0]['item'],a[0]['stat']), (True,'day-equal mean'))
    chk('B4',('share of H from switching windows' in b[5]['item'],'H^same' in b[6]['item']), (True,True))
    h=float(a[0]['value']);t=float(b[6]['value']);m=h*float(b[5]['value'])
    hs.append((h,t,m,h-t,t/h,1-t/h,(m-h+t)/m))
output('H Hsame switchingContribution L kept lost recovery',hs)
print('pooled ratios kept, recovery',sum(x[1] for x in hs)/sum(x[0] for x in hs),1-sum(x[3] for x in hs)/sum(x[2] for x in hs))
X,W,Q=[json.loads(val(k))['systems'] for k in ('c891json','z900','r887')]
for name in ('S-PI-med','S-PI-mean'):
    rr=[]
    for i,(h,t,m,L,*_) in enumerate(hs):
        key=str(20261006+i);z=X[key][name]['cells']
        full=sum(x['U'] for x in z.values());good=sum(z[k]['U'] for k in ('10','00'));dif=full-good
        a=W[key][name]['11']
        base=a['acted_displacement_mass_mm'];both=a['group_displacement_mass_mm']
        cap01=z['01']['weight']*Q[key]['selected'][name]['distance_mm']['01']['d_0'][-1]
        cap=good+.5*(dif+both+cap01+1e-6)
        stay=.5*(good+base-both+1e-6)
        den=full*L/(h*t);num=-dif/t
        chk('higher share iff',good/t>full/h,dif<(full/h)*L)
        chk('veto direct limits',(cap>=full and stay>=good and cap<=h and stay<=t),True)
        rr.append((full/h,good/t,good/t-full/h,den,num,(t-good)/(h-full),cap/h,stay/t,(t-stay)/(t-good),(cap-full)/(h-full),t-good))
    output(name+' G/H stay/Hs change den num gapRetention maxSwitchVeto/H maxStayVeto/Hs minRemainingStayGap maxSwitchRepairFraction stayGap_mm',rr)
print('RESULT: PASS')