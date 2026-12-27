from pathlib import Path
from statistics import mean
from hashlib import sha256
from itertools import permutations, product
import json, csv, sys, re, math
P={"mpnew":["cl_mainline_threeway_20261226/JUDGEMENT_CODEX_MENU_POLICY_20261226.md","3f285f195971b0fec72cb6ccd873b282f16448de2c5a6984dac23bd4b4014b6d"],"mpold":["cl_mainline_private_20261226/hq_policy_20261226/REVIEW_MENU_POLICY_20261226.md","d1c1eeb95d4e3286759543e8e77b4f735733316f60e958df4cb509c0b5c08fbc"],"B":["cl_mainline_board_dense_20261222/codex_science_20261226/MAINLINE_BOARD_6_20261226_r6.md","3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"],"AB":["cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md","9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd"],"p155":["cl155_seed2_posthoc_analyses/cl155_posthoc.py"],"wid0":["cl182_seed1_scoring_store_b6/results/r241/posthoc/s1/cl155_A/out/T1_A1_good_action_width.csv"],"wid1":["cl155_seed2_posthoc_analyses/results/out/T1_A1_good_action_width.csv"],"wid2":["cl169_seed3_posthoc_replication/results/s3/cl155_A/out/T1_A1_good_action_width.csv"],"w169":["cl169_seed3_posthoc_replication/REPORT_CL169.md"],"cl182":["cl182_seed1_scoring_store_b6/REPORT_CL182.md","9284754f3b6c3e3d210fd8224ce70e2701b0b709e143a8c8edcb313f71744b79"],"cl152":["cl152_seed2_oracle_descriptives/REPORT_CL152.md","dafd75a5535648be0eb5f9871ffb3fbb3d3c6e927de3e6db7add677fd2ceeebd"],"cl167":["cl167_seed3_scoring_and_descriptives/REPORT_CL167.md","206ef91b27ddb77fc5112517101221cedcf5990b01cf0a4b4fde56496b928e35"],"ran0":["cl182_seed1_scoring_store_b6/results/desc_fetch/desc/out/T2_B2.csv"],"ran1":["cl152_seed2_oracle_descriptives/results/out/T2_B2.csv"],"ran2":["cl167_seed3_scoring_and_descriptives/results/out/T2_B2.csv"],"hh0":["cl182_seed1_scoring_store_b6/results/desc_fetch/desc/out/T1_B1.csv","943cc123af36976213473b165d41212ca613e4793c9865a76fabf7eb91209a49"],"hh1":["cl152_seed2_oracle_descriptives/results/out/T1_B1.csv","f2b12f726994726ad575fd245d76448580b3fb3e40bc8b39d0e5c99f58bc1f67"],"hh2":["cl167_seed3_scoring_and_descriptives/results/out/T1_B1.csv","630c9a2cd42f1eaded9074ee0eae0b0620196cfaca854927b21c116856473f8e"],"bb0":["cl182_seed1_scoring_store_b6/results/desc_fetch/desc/out/T3_B4.csv","3281604f5025d7f3c378324590df27f78e0b93957c66dc36a5d50d53321a4f6e"],"bb1":["cl152_seed2_oracle_descriptives/results/out/T3_B4.csv","5d5bcdf5faf19253992dc5eb08a00feb73c00d2e180d251db59e8f5c00e47649"],"bb2":["cl167_seed3_scoring_and_descriptives/results/out/T3_B4.csv","4794805efe76597fcdf88daf43bfa61e0cdb6c967de7b41f848e00382e6a7615"],"rc183":["cl183_seed1_cross_seed_and_slices/REPORT_CL183.md","12a41cc6ce14e4068220ab16ac2a7b6e7970533ff3b9ef05178c2e6b42c0f085"],"rc168":["cl168_cross_seed_s2_s3/REPORT_CL168.md","db732e331bca89b1a605b064d09872137fe3a5ccc28587a1fe0de8ba1f262dce"],"p168":["cl168_cross_seed_s2_s3/cl168_cross.py"],"rc240":["cl240_placebo_truth_and_round2/REPORT_CL240.md","c32a34142216b54eabfc867d2d8763d4ab426e390a3720aa2f39b3acf5c4a4bf"],"choice":["cl_mainline_transfer_20261222/CHOICE_20261222.md","d5deebfd9794f88851c0a197dc1b8c04f83892eae6aa783d8469e07eb078ffdd"],"dp1":["cl1329_keyan11/deep_1225/deliv/DELIV_DEEPEN_B1_20261225_r2.md","8697b91d81cda55430df8358894a3c4fd7c68e27e8fc25acf2460b8d3f284463"],"dpcode":["cl1329_keyan11/deep_1225/deep_02.py","72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"],"b2a":["cl1329_keyan11/b2_1226/deliv/B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md","c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9"],"b2code":["cl1329_keyan11/b2_1226/b2_item4_03.py","890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30"],"c891json":["cl891_gain_by_flip_cell/exec/RESULTS_CL891.json","5e5639ec78d06b3e4bfbed3e45ddb5bc8d867f0aebcb93cf81ce59464a9afa0a"],"z900":["cl900_excess_over_displacement_bands/exec/RESULTS_CL900.json","964f38de99f92ded95f75e06a20abc04fa6bc73b4616a5119b1dde221155cff8"],"r900":["cl900_excess_over_displacement_bands/exec/REPORT_CL900.md","58b619ed131b6f9065bfb51837f5f5dcca6cccf63492c91f3ee317b32100332f"],"avout":["cl_mainline_private_20261226/hq_policy_20261226/records/available_actions.txt","1081f48a90dd95b20411a1ed2f17c15aeaecdd2f71b899e58f9d523f2d9a3415"],"seedout":["cl_mainline_private_20261226/hq_policy_20261226/records/seed_average.txt","d410c5868598ffe5e1bcb0bc8aa85b50aa2713960c26b3f864dbd855cadfd8d6"],"r259":["cl259_direction_prior_selection_controls/REPORT_CL259.md","0704f6c6d00fc6920986f97abd2e89a294503786270033a348566a30b95cfb37"],"dh":["cl_mainline_handover_codex_20261226/HANDOVER_TO_CODEX_MAINLINE2_20261226.md","ca5d0fa37fe619b57411058719e4c759458e58f3bf3640d4c5f255b3a3fee352"],"vpy":["cl_mainline_private_20261226/menu_signal_20261226/verify_source.py","e8a425c1219b4b33df531f7abc12cc44ee658e550b250f19063ac305fe88f55f"],"vout":["cl_mainline_private_20261226/menu_signal_20261226/records/verify_source.txt","0ed204d589e68927adec5adc38f91d9a6736e5decb4e2ab79516d65d6951625f"],"pri":["cl_mainline_private_20261226/menu_signal_20261226/PRIOR.md","dd8eea2588c49e4a5a48715099c658a5c9d42ec83a463b7e0ede686ee0f3b26c"],"priseal":["cl_mainline_private_20261226/menu_signal_20261226/records/prior_seal.txt","84a0b21b4d21dcaa55f148ba994662f835f8e6ba1929eb5073afc8a8c3b0d27a"],"quest":["cl_mainline_private_20261226/menu_signal_20261226/QUESTION.md","ab8999361561882c59d8e8ee918495401322482f24de47963fc817db48376b9c"],"api":["cl_mainline_private_20261226/menu_signal_20261226/consult.py","c698d18a36c5fd4cfc8f83b67b80207a3970e1e8567ce2c167979a39ffebe996"],"prefl":["cl_mainline_private_20261226/menu_signal_20261226/records/preflight.txt","2de0436fe429d4643d3de04a7c98060c00e57c6b6478ca3a4964ba01eba8cab0"],"mpreq":["cl_mainline_private_20261226/menu_signal_20261226/records/request.json","c71aa73e0c7818c30c1bac39ad0c23801a44fe5eca9275501fe87f0481241888"],"apilist":["cl_mainline_private_20261226/menu_signal_20261226/records/model_id.txt","e5203c4bdcc2d35d7e3a7905a74fdee943ba4f6185d70cde48802f5d8251c83c"]}
print('python',sys.version,'stdlib deterministic, mm, no external or raw reads, no bootstrap rerun')
def ck(what,x,ref):
    print('check',what,'observed',x,'expected',ref)
    if x!=ref: raise ValueError(what)
def eq(what,x,ref,tol=1e-8):
    print('check',what,'observed',x,'expected',ref,'tol',tol)
    if abs(x-ref)>tol: raise ValueError(what)
for k,r in P.items():
    digest=sha256(Path(r[0]).read_bytes()).hexdigest()
    if len(r)>1:ck(k,digest,r[1])
    else: print('observed SHA',k,digest)
def tx(k):return Path(P[k][0]).read_text(encoding='utf-8-sig')
def row(k,i):return [t.strip() for t in tx(k).splitlines()[i-1].strip('| ').split('|')]
def csvs(k):return list(csv.DictReader(tx(k).splitlines()))
def find(k,item,stat='day-equal mean'):
    rows=[x for x in csvs(k) if x['item']==item and x['stat']==stat and x['stratum']=='all' and x['metric']=='Top-1 ADE']
    ck(k+' '+item,len(rows),1)
    return rows[0]
def number(x):return float(x.replace('−','-').split(' ')[0])
def parts(x):return [float(a) for a in re.findall(r'[-+]?\d+\.\d+',x.replace('−','-'))[:3]]
def matdef(name,matrix,common=None):
    s=range(3)
    h=mean(matrix[i][i] for i in s)
    f=mean(matrix[i][j] for i,j in permutations(s,2))
    tr=mean(matrix[i][j]/matrix[j][j] for i,j in permutations(s,2))
    r=mean(map(mean,matrix));q=max(map(mean,matrix))
    eq('source random',r,(h+2*f)/3)
    print('TABLE',name,'H F T F/H R R/H row_means max_row max_row/H H-F',h,f,tr,f/h,r,r/h,list(map(mean,matrix)),q,q/h,h-f)
    if common is None:
        print('NU common_min H-C_upper C-F_lower conflict_fraction_cap recovery_fraction_floor',q,h-q,q-f,(h-q)/(h-f),(q-f)/(h-f))
    else:
        ck('reported common bracket',q<common<h,True)
        eq(name+' closure',(h-common)+(common-r),2/3*(h-f))
        print('COMMON',name,'C C/H H-C C-F C-R (H-C)/(H-F) (C-F)/(H-F) (H-C)/(H-R) (C-R)/(H-R) C-maxRow',common,common/h,h-common,common-f,common-r,(h-common)/(h-f),(common-f)/(h-f),(h-common)/(h-r),(common-r)/(h-r),common-q)
        # Display sensitivity using enclosing intervals for H,F,C (assume <= one unit of final shown digit).
        u=.001
        print('ENVELOPE',name,'H-C min,max, share of raw loss due to mandatory common action (min,max), C-F min,max',h-common-2*u,h-common+2*u,(h-common-2*u)/(h-f+2*u),(h-common+2*u)/(h-f-2*u),common-f-2*u,common-f+2*u)
    return h,f,r,q
m=float(re.search(r'M_REF\s*=\s*([0-9.]+)',tx('p155')).group(1))
print('M_REF',m)
keys=['06','07','08']
mnu=[[None]*3 for i in keys]
H=[];B=[];random=[]
for k,s in enumerate(keys):
    r=find('ran'+str(k),'random swap E_a[D_w(a)]')
    ck('uniform support '+s,(r['n_windows'],r['n_days']),('2915','40'))
    random.append(float(r['value']))
    b=find('bb'+str(k),'item 3: H^same (no-switch swaps)');B.append(float(b['value']))
    h=find('hh'+str(k),'H (oracle headroom)');H.append(float(h['value']));mnu[k][k]=H[k]
    w='wid'+str(k)
    ww=[find(w,t) for t in ('f_pos','f_neg','f_mid','q10','q50','q90','n_90','f_90','rel_gap')]
    eq('sum frequency',sum(float(x['value']) for x in ww[:3]),1)
    ck('all nonempty',all(x['n_windows']=='2455' and x['n_days']=='40' for x in ww[:6]),True)
    ck('above m',all(x['note']=='windows with H_w > m' and x['n_days']=='40' and x['n_windows']==ww[6]['n_windows'] for x in ww[6:]),True)
    print('WIDTH',s,'pos neg mid q10 q50 q90 n90 f90 relgap N90 raw_random lo hi',*[x['value'] for x in ww],ww[6]['n_windows'],random[-1],r['band_low'],r['band_high'])
print('RANDOM equal mean',mean(random))
for pos in (58,61):
    a,d,f=(row('rc183',i) for i in range(pos,pos+3))
    for col in (2,4,6):
        i,j=[keys.index(v[-2:]) for v in a[col].split(' -> ')]
        ck('row order',(d[col],f[col]),(a[col],a[col]))
        mnu[i][j]=float(a[col+1]);eq('target H',float(d[col+1]),H[j])
        eq('direction ratio',float(f[col+1]),mnu[i][j]/H[j])
        print('DIRECTION',keys[i],keys[j],mnu[i][j],mnu[i][j]/H[j])
nu=matdef('ABnu',mnu)
for col in (3,5,7):
    print('PAIR Hrank Drank same proportion',row('rc183',40)[col],row('rc183',47)[col],int(row('rc183',69)[col])/2455)
for level in range(3):
    a=[number(row('rc240',258+i*10+level*2+j)[-1]) for i in range(3) for j in range(2)]
    print('PT4',level+1,a,mean(a))
D= json.loads(tx('z900'))['systems'];U=json.loads(tx('c891json'))['systems']
for p in ('S-PI-med','S-PI-mean'):
    vs=[];gap=[];obs=[]
    for t,key in enumerate(keys):
        k='202610'+key
        d=D[k][p]['11']['acted_displacement_mass_mm'];g=U[k][p]['total_U']
        cap=(d+g+1e-6)/2
        vs.append(cap);gap.append(B[t]-cap)
        obs.extend(mnu[i][t]-cap for i in range(3) if i!=t)
        print('VETO',p,key,'caps sameMinusCap minMobilityDisadvantage',cap,gap[-1],min(mnu[i][t]-cap for i in range(3) if i!=t))
    print('VETO_MEAN',p,'P Hs-P F-P R-P maxrow-P minDirectional',mean(vs),mean(gap),nu[1]-mean(vs),nu[2]-mean(vs),nu[3]-mean(vs),min(obs))
for item,n in enumerate(['NDPNet','AutoBot','Wayformer']):
    head=row('dp1',126+item);ck('common source',head[0],n)
    cm,hs=float(head[2]),float(head[3]);mat=[[None]*3 for _ in keys]
    for idx in range(132+6*item,138+6*item):
        r=row('dp1',idx);ck('direction source',r[0],n)
        i,j=(keys.index(e) for e in r[1].split('→'))
        mat[i][j]=number(r[3])
        if mat[j][j] is not None:eq('target equal',mat[j][j],float(r[2]))
        mat[j][j]=float(r[2])
    print('MATRIX',n,mat)
    eq('display mean of diagonal',mean(mat[i][i] for i in range(3)),hs,.00101)
    h,f,r,q=matdef(n,mat,cm)
    print('ALIGNED using displayed H',n,hs,cm,f,'loss (total, restriction, rest)',hs-f,hs-cm,cm-f,'conflict_frac',(hs-cm)/(hs-f))
    if n!='Wayformer':
        for sr in (132+item*2,133+item*2):
            d=row('b2a',sr);ck('menu model',d[0],n)
            a,b,c=[parts(v) for v in d[2:5]]
            print('SELECT',n,d[1],'chosen sameOutgoing random | overall incoming outgoing | endpoint projections overall incoming outgoing',a,b,c,a[0]-c[0],a[0]-b[0],b[0]-c[0],a[1]-c[2],a[1]-b[2],b[1]-c[2])
# Synthetic: 3 private keys, 2 commons, no action. Hindsight and pre-decision observation separated.
# All trajectories may be constant 1D. Common scalar endpoint determines whether x or y is useful.
for obs in [True,False]:
    outcomes=[]
    for z in [-1,1]:
        # native at 0. In each fit only private i moves +-100 toward future?
        # table construction uses identity of the good common or private slot tied to latent future;
        # use two signed private actions per system. Other systems' outputs remain at zero.
        m=[]
        for i in range(3):
            pred=[0]+[j*100 if a==i else 0 for a in range(3) for j in [-1,1]]+[-99,99]
            m.append([100-abs(100*z-v) for v in pred])
        win=[u.index(max(u)) for u in m]
        diag=mean(max(u) for u in m)
        off=mean(m[j][win[i]] for i,j in permutations(range(3),2))
        common=[mean(q) for q in zip(*m)]
        outcomes.append(common)
        print('EX',obs,z,diag,off,max(common),win,'mean gains by common action',common)
    val=mean(map(max,outcomes)) if obs else max(map(mean,zip(*outcomes)))
    ck('scene value with signal' if obs else 'scene value no signal',val,99 if obs else 0)
print('RESULT: PASS')