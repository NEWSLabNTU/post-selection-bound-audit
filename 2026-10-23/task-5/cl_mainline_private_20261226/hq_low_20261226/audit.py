from pathlib import Path
from hashlib import sha256
from statistics import mean
import csv,json,re,math,sys
F={"HQ":["cl_mainline_threeway_20261226/JUDGEMENT_CODEX_HQ_BOUND_AND_LOWSPEED_20261226.md","e43fa40481e89e5298ed1e93558ce5333bb497cdad9b2420053e57539dd0fe1a"],"Prev":["cl_mainline_private_20261226/science_order_speed_20261226/MTR_ORDER_STATIONARY_REVIEW_20261226.md","346df6cf301c7296eb7a8542c5d7b98c4db3dff5bf1a1afcdcb318ed7d539fd1"],"B":["cl_mainline_board_dense_20261222/codex_science_20261226/MAINLINE_BOARD_6_20261226_r6.md","3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"],"AB":["cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md","9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd"],"WF":["cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md","405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e"],"R3":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md","e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd"],"A34":["cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md","291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"],"A30":["cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/registered_scores.py","74459d6e5716784bdb3c448908eecfb132f72e04295888a5fe9cebfccee887f9"],"Speed":["cl1329_keyan11/b2_1226/deliv3/B3_ITEM4B_SPEED_LAYERS_R2_20261226.md","bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470"],"P":["cl_mainline_threeway_20261226/PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md","1a2bc207471e8770ec7ed02fbc65f43831d1e0473660b176b160ca8627ae7d82"],"S":["cl_mainline_private_20261226/review_stationary_20261226/OPINION_STATIONARY_MTR_WOMD_20261226.md","756a2cafd6838b2f634359d4970af5347655dea19d76663b6939d19170942420"],"K":["cl_mainline_coord_resume_20261226/takeover/NOTE_COORD_STATIONARY_BEFORE_06_20261226.md","efaa0a8ba0c70e9f6579976e6a38313e9db6d0daddb8bba1923636a654dc9402"],"calcR":["cl_mainline_private_20261226/science_order_speed_20261226/records/calc.txt","2c9fb7c218d9dc0b6f4110d23d24529fa2d534f6dad809eb6b7e41e98ecd50a5"],"witR":["cl_mainline_private_20261226/science_order_speed_20261226/records/witness.txt","c0230fc0d9dc730398d81a81d27802e8bf408f44d3a4c3594cc7303f98188b8c"],"hh0":["cl182_seed1_scoring_store_b6/results/desc_fetch/desc/out/T1_B1.csv","943cc123af36976213473b165d41212ca613e4793c9865a76fabf7eb91209a49"],"bb0":["cl182_seed1_scoring_store_b6/results/desc_fetch/desc/out/T3_B4.csv","3281604f5025d7f3c378324590df27f78e0b93957c66dc36a5d50d53321a4f6e"],"tt0":["cl182_seed1_scoring_store_b6/results/r241/posthoc/s1/cl155_A/out/T4_A4_cross_metric.csv","db19b21e9ee4531ad2dd256d1b0dbe4cbd382596cd53de093a6abadfe883eebf"],"hh1":["cl152_seed2_oracle_descriptives/results/out/T1_B1.csv","f2b12f726994726ad575fd245d76448580b3fb3e40bc8b39d0e5c99f58bc1f67"],"bb1":["cl152_seed2_oracle_descriptives/results/out/T3_B4.csv","5d5bcdf5faf19253992dc5eb08a00feb73c00d2e180d251db59e8f5c00e47649"],"tt1":["cl155_seed2_posthoc_analyses/results/out/T4_A4_cross_metric.csv","10089f6cf4ebacc63cf8d97d193aba32c01df1a2c17afffc89c33d1aee04df7f"],"hh2":["cl167_seed3_scoring_and_descriptives/results/out/T1_B1.csv","630c9a2cd42f1eaded9074ee0eae0b0620196cfaca854927b21c116856473f8e"],"bb2":["cl167_seed3_scoring_and_descriptives/results/out/T3_B4.csv","4794805efe76597fcdf88daf43bfa61e0cdb6c967de7b41f848e00382e6a7615"],"tt2":["cl169_seed3_posthoc_replication/results/s3/cl155_A/out/T4_A4_cross_metric.csv","ff4c456098add719669b145af23ced6758c644738ddea0db972c4faa4493dd45"],"cl152py":["cl152_seed2_oracle_descriptives/cl152_desc.py","072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59"],"cl155py":["cl155_seed2_posthoc_analyses/cl155_posthoc.py","4ae24d7d31d4bcfb439c609bb118b48a79329ebad95acb7bfdeb146875495640"],"r887":["cl887_flip_definition_overlap_count/exec/RESULTS_CL887.json","7a401191eda5417f59a59c6d480bece55e73bd08a382fceaafb546a0742be210"],"c887":["cl891_gain_by_flip_cell/exec/count_overlap_r2.py","4174ed2ef40abea80bb04ebd6af9ec14a08c0e52aadf38ee1b5fc9b1b46588c7"],"c891py":["cl891_gain_by_flip_cell/exec/gain_by_flip_cell.py","a564ac9a08e919c1f59e1c801f24df50d7534496f7f6166afbfa43e0b35c7200"],"c891json":["cl891_gain_by_flip_cell/exec/RESULTS_CL891.json","5e5639ec78d06b3e4bfbed3e45ddb5bc8d867f0aebcb93cf81ce59464a9afa0a"],"cl891":["cl891_gain_by_flip_cell/exec/REPORT_CL891.md","3be557a05f1127c151876696b9e1e661cfc6fdf0fe6b01ac094795cbd8fe2d63"],"cl247":["cl247_bias_audit_native_rerank/REPORT_CL247.md","feed2fe898243aed02b3c451ed1ba806debdae454c333e0a35fa9b4fc3acbce4"],"s247":["cl247_bias_audit_native_rerank/SPEC_CL247_v1_0.md","310613e7ee6d242c0d3a6453de226054516701334a449333036132beb38d4d8f"],"g891":["cl892_gate_cl891_delivery/GATE_CL892_CL891_DELIVERY.md"],"ABH":["cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/supplementary/a.json","6e254bba1038fe102a0dced7413b5201bba6494e4835784433d96240ebb1df24"],"HOplan":["cl999_heldout_protected_build_prep/PLAN_HO7B_SUPPLEMENTARY_ANALYSES_v1.md","02e6fcfd8e03dd8ecbe0285b2148709e692a2650806547966150adf0db39886d"],"hold":["cl999_heldout_protected_build_prep/READING_7B_HELDOUT_SUMMARIES_20261211.md","f21c2c8a0cba7a06b8de57dfd7c4e2027c9ad9c98bf40f7e1b8334f06f31c048"],"wfde":["cl1001_wayformer_s07_s08_f3_scoring_prep/DELIVERY_CL1001_SUPP02_FDE_r2.md","fe82a27c10e96d7ad8557035188b50ed551514e48a93cb3023ae37d02e069735"],"wft0":["cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/summaries/placebo_s06_SUMMARY.json","e4dd9f390f506beb5961f0c2589f67156f2c0cae9db99e2119f7b01e706c7af1"],"wft1":["cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/summaries/placebo_s07_SUMMARY.json","cd81f723dc82b737ddd232acedb29285ccb6c0db49022b7d1d0e0c4df3a859d6"],"wft2":["cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/summaries/placebo_s08_SUMMARY.json","e4b9696f13810d8b64b1e9b01efb982eb1d83e3ebea39e9ceebc89dcce3935f4"],"wfrpt":["wayformer_posttraining_ports/policy31/cl1085_d2b_formal/REPORT_CL1085_WF_D2B_FORMAL_r3.md","2d4ef88c947f023fca916c325db787dd02fb173eece44be0a16a6eb59a76ab9a"],"Wread":["cl989_keyan3_dispatch_womd_open_readings/exec/READINGS.json","1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6"],"Wsup":["cl_mainline_meeting_20261223/SUPPLEMENT.txt","78b4d9aa3ead0f26318004b6dd3fcd74462ce12932d9b00190f928410c0c7edc"],"Nsup":["cl1329_keyan11/prow_1225/MAINLINE_NDP_T1_PRIMARY_ROWS_20261225_SUPP01.md","e38a2d17656e3c64802bf4b1da6d1e968056ba0979e670ef3898d445ed7906d5"],"cl182":["cl182_seed1_scoring_store_b6/REPORT_CL182.md"],"cl152":["cl152_seed2_oracle_descriptives/REPORT_CL152.md"],"cl167":["cl167_seed3_scoring_and_descriptives/REPORT_CL167.md"],"cl169":["cl169_seed3_posthoc_replication/REPORT_CL169.md"]}
def ck(label,val,ref):
    print('CHECK',label,'observed',val,'expected',ref)
    if val!=ref: raise ValueError(label)
def near(label,val,ref):
    print('CHECK',label,'observed',val,'expected',ref,'absolute tolerance 1e-8')
    if abs(val-ref)>1e-8: raise ValueError(label)
def read(k):return Path(F[k][0]).read_text(encoding='utf-8-sig')
def uid(k):return json.loads(read(k))
def ctab(k):return list(csv.DictReader(read(k).splitlines()))
def tab(x):return ' '.join('%0.9f'%t for t in x)
print('Python',sys.version,'only approved summaries and referenced texts; all earnings in mm')
for k,pair in F.items():
    h=sha256(Path(pair[0]).read_bytes()).hexdigest()
    if len(pair)==2 and pair[1]:ck(k,h,pair[1])
    else:print('OBS',k,h,'unrestricted original report, no prior pin')
r=uid('r887')['systems']; c=uid('c891json')['systems']
oracle=[];acts={p:[] for p in ('S-PI-med','S-PI-mean')}
for i in range(3):
    u=str(20261006+i)
    a,b,t=[ctab(q+str(i)) for q in ('hh','bb','tt')]
    h=float(a[0]['value']);hs=float(b[6]['value']);l=h-hs; share=float(b[5]['value']); w=h*share
    ck(u+' main supports',all((z['stratum'],z['n_windows'],z['n_days'])==('all','2915','40') for z in [a[0],b[5],b[6]]+[t[n] for n in [0,2,4,21,23,25]]),True)
    ck(u+' B4 winner ties',float(b[3]['value']),0)
    ck(u+' B4 basis',('ratio of day-equal means' in b[5]['stat'],'H^same' in b[6]['item']), (True,True))
    ck(u+' re-evaluate',[(t[n]['item'],t[n]['metric']) for n in [0,2,4,21,23,25]],[(q,m) for q in ['best swap under Top-1 ADE','best same-mode swap (Top-1 ADE)'] for m in ('Top-1 ADE','prob-weighted ADE','minADE@6')])
    near(u+' H and T4',float(t[0]['value']),h);near(u+' Hsame and T4',float(t[21]['value']),hs)
    pw,mi=[float(t[n]['value'])-float(t[21+n]['value']) for n in (2,4)]
    x=r[u]['all_replacements'];ne=x['replaceable_windows'];op=x['windows_any_B'];ns=int(float(b[0]['value']))
    ck(u+' replaceable',ne,2455);ck(u+' nested',0<=ns<=op<=ne and 0<=l<=w<=h,True)
    print('EVENT',u,'H>0, winner changed, eligible, any change, opportunity rate, event/opportunity',b[0]['n_windows'],ns,ne,op,op/ne,ns/op)
    oracle.append((h,hs,l,w,pw,mi))
    for p in acts:
        y=c[u][p];cells=y['cells'];rc=r[u]['selected'][p]
        ck(u+p+' B cells in independent summaries',{z:v['n'] for z,v in cells.items()},rc['cells'])
        g=y['total_U'];bc=cells['01']['U']+cells['11']['U'];g0=cells['00']['U']+cells['10']['U']
        near(u+p+' all cells',g0+bc,g)
        bcount=cells['01']['n']+cells['11']['n']
        near(u+p+' B rate',bcount/y['acted_n'],rc['B'])
        print('ACTED',u,p,'total actions, index changes, changes/opportunity, eligible-weighted overall B mass',y['acted_n'],bcount,bcount/op,cells['01']['weight']+cells['11']['weight'])
        acts[p].append((g,bc,g0,cells['10']['U'],cells['11']['U'],h,hs))
def extended(data):return list(zip(['06','07','08','equal'],data+[tuple(map(mean,zip(*data)))]))
print('ORACLE: id H Hsame L retained W W/H W-L (W-L)/W L/W H-W L/H dPW dMin')
for k,(h,hs,l,w,pw,mi) in extended(oracle):
    print('ORACLE',k,tab([h,hs,l,hs/h,w,w/h,w-l,(w-l)/w,l/w,h-w,l/h,pw,mi]))
print('ACT: policy id G b Gstay U10 U11 b/G U10/G H-G Hsame-Gstay gapRetained (L-b) Gstay/Hsame')
for p,rows in acts.items():
    for k,(g,bc,g0,ge,gb,h,hs) in extended(rows):
        near('gap '+p+k,h-g,(hs-g0)+(h-hs-bc))
        print('ACT',p,k,tab([g,bc,g0,ge,gb,bc/g,ge/g,h-g,hs-g0,(hs-g0)/(h-g),h-hs-bc,g0/hs]))
def want(v,k):
    if isinstance(v,dict):
        if k in v:yield v[k]
        for s in v.values():yield from want(s,k)
    elif isinstance(v,list):
        for s in v:yield from want(s,k)
z=uid('ABH'); hold=[];dev=[]
for i in range(3):
    seed=str(20261006+i);a=z[seed]['H'];e=a['mean_type_difference']['point'];rr=a['ratio']['theta']
    hold.append(e/(1-rr));dev.append(uid('wft'+str(i))['swap']['Hbar_day_equal'])
    print('DERIVE',seed,'AB heldout delta/rho/H',e,rr,hold[-1],'WF dev H',dev[-1])
print('SUPPORT ABH windows_without_pool, nonfinite_v0_excluded',list(want(z,'windows_without_pool')),list(want(z,'nonfinite_v0_excluded')))
print('MEAN AB heldout H via ratio',mean(hold),'WF dev H',mean(dev))
for k in ['ABH','hold','wfde','wft0','wft1','wft2','wfrpt','Wread','Wsup','Nsup']:
    found=re.findall(r'H[_^ -]?(?:same|no.?switch)|same.?mode|no.?switch|同首选上界|同模态上界',read(k),re.I)
    print('NAME_COUNT',k,len(found),'literal search only')
L=read('Speed').splitlines()
def fields(n):return [j.strip() for j in L[n-1].strip('|').split('|')]
for mdl,idx,first in [('AutoBot',104,140),('NDPNet',103,125)]:
    q=fields(idx);ck('B3 model',q[0],mdl)
    n,elig=[list(map(int,v.split(','))) for v in q[1:3]]
    layers=[fields(first+i) for i in range(10)]
    ck('B3 layer n',[int(row[1]) for row in layers],n)
    ck('N all',sum(n),5858)
    pairs=[]
    for ix in [range(3),range(3,10)]:
        N=sum(n[i] for i in ix); E=sum(elig[i] for i in ix)
        def sm(j):return sum(n[i]*float(layers[i][j].split()[0]) for i in ix)
        d,s,g=sm(9),sm(8),sm(5)
        print('LOW',mdl,'N E eligible D d roundingHalfWidth viaArms s g amount',N,E,tab([E/N,d/N,d/E,.0005*N/E,(s-g)/E,s/N,g/N,d/5858]))
        pairs.append((d/N,s/N,g/N,d/E,N/E))
    (d0,s0,g0,x0,a0),(d1,s1,g1,x1,a1)=pairs;pi=sum(n[:3])/sum(n)
    eq=pi*d0+(1-pi)*d1
    print('INTERACTION',mdl,'D0-D1 d0-d1 roundingHalfWidth D R lossByCG D+pi*g0',tab([d0-d1,x0-x1,.0005*(a0+a1),eq,pi*s0+(1-pi)*d1,-pi*g0,eq+pi*g0]))
print('RESULT: PASS')