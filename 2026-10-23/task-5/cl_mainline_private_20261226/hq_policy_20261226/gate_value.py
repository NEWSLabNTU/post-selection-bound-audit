from pathlib import Path
from hashlib import sha256
from statistics import mean
import csv,json,sys
P={"newj":["cl_mainline_threeway_20261226/JUDGEMENT_CODEX_HQ_EVIDENCE_R2_20261226.md","8906ea903a626debc289cd80dc3d9025830d007de9005e695d2d6bdfa37d3247"],"lasthq":["cl_mainline_private_20261226/hq_low_20261226/HQ_EVIDENCE_20261226_r2.md","2babf6ed9d9bc124bc7a29e61c0330caebb998c9ae810c714adb12579036f754"],"B":["cl_mainline_board_dense_20261222/codex_science_20261226/MAINLINE_BOARD_6_20261226_r6.md","3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"],"AB":["cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md","9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd"],"WF":["cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md","405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e"],"A34":["cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md","291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"],"A30":["cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/registered_scores.py","74459d6e5716784bdb3c448908eecfb132f72e04295888a5fe9cebfccee887f9"],"cl247":["cl247_bias_audit_native_rerank/REPORT_CL247.md","feed2fe898243aed02b3c451ed1ba806debdae454c333e0a35fa9b4fc3acbce4"],"s247":["cl247_bias_audit_native_rerank/SPEC_CL247_v1_0.md","310613e7ee6d242c0d3a6453de226054516701334a449333036132beb38d4d8f"],"cl891":["cl891_gain_by_flip_cell/exec/REPORT_CL891.md","3be557a05f1127c151876696b9e1e661cfc6fdf0fe6b01ac094795cbd8fe2d63"],"c891json":["cl891_gain_by_flip_cell/exec/RESULTS_CL891.json","5e5639ec78d06b3e4bfbed3e45ddb5bc8d867f0aebcb93cf81ce59464a9afa0a"],"c891py":["cl891_gain_by_flip_cell/exec/gain_by_flip_cell.py","a564ac9a08e919c1f59e1c801f24df50d7534496f7f6166afbfa43e0b35c7200"],"r887":["cl887_flip_definition_overlap_count/exec/RESULTS_CL887.json","7a401191eda5417f59a59c6d480bece55e73bd08a382fceaafb546a0742be210"],"c887":["cl891_gain_by_flip_cell/exec/count_overlap_r2.py","4174ed2ef40abea80bb04ebd6af9ec14a08c0e52aadf38ee1b5fc9b1b46588c7"],"r900":["cl900_excess_over_displacement_bands/exec/REPORT_CL900.md","58b619ed131b6f9065bfb51837f5f5dcca6cccf63492c91f3ee317b32100332f"],"z900":["cl900_excess_over_displacement_bands/exec/RESULTS_CL900.json","964f38de99f92ded95f75e06a20abc04fa6bc73b4616a5119b1dde221155cff8"],"c900":["cl900_excess_over_displacement_bands/exec/excess_displacement.py","aa927fb18827f8171be10287d8483adbb57a75df514bb148523c57f039ba3384"],"cl152py":["cl152_seed2_oracle_descriptives/cl152_desc.py","072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59"],"hh0":["cl182_seed1_scoring_store_b6/results/desc_fetch/desc/out/T1_B1.csv","943cc123af36976213473b165d41212ca613e4793c9865a76fabf7eb91209a49"],"hh1":["cl152_seed2_oracle_descriptives/results/out/T1_B1.csv","f2b12f726994726ad575fd245d76448580b3fb3e40bc8b39d0e5c99f58bc1f67"],"hh2":["cl167_seed3_scoring_and_descriptives/results/out/T1_B1.csv","630c9a2cd42f1eaded9074ee0eae0b0620196cfaca854927b21c116856473f8e"],"bb0":["cl182_seed1_scoring_store_b6/results/desc_fetch/desc/out/T3_B4.csv","3281604f5025d7f3c378324590df27f78e0b93957c66dc36a5d50d53321a4f6e"],"bb1":["cl152_seed2_oracle_descriptives/results/out/T3_B4.csv","5d5bcdf5faf19253992dc5eb08a00feb73c00d2e180d251db59e8f5c00e47649"],"bb2":["cl167_seed3_scoring_and_descriptives/results/out/T3_B4.csv","4794805efe76597fcdf88daf43bfa61e0cdb6c967de7b41f848e00382e6a7615"],"cl182":["cl182_seed1_scoring_store_b6/REPORT_CL182.md","9284754f3b6c3e3d210fd8224ce70e2701b0b709e143a8c8edcb313f71744b79"],"cl152":["cl152_seed2_oracle_descriptives/REPORT_CL152.md","dafd75a5535648be0eb5f9871ffb3fbb3d3c6e927de3e6db7add677fd2ceeebd"],"cl167":["cl167_seed3_scoring_and_descriptives/REPORT_CL167.md","206ef91b27ddb77fc5112517101221cedcf5990b01cf0a4b4fde56496b928e35"],"run259":["cl259_direction_prior_selection_controls/code/cl259_run.py","f3b87a557afe080549f728d010978fec9ac8da18dcf4baa017b46599265a2291"],"c259":["cl259_direction_prior_selection_controls/code/cl259_core.py","1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68"],"r259":["cl259_direction_prior_selection_controls/REPORT_CL259.md","0704f6c6d00fc6920986f97abd2e89a294503786270033a348566a30b95cfb37"],"fr259":["cl259_direction_prior_selection_controls/CODE_FREEZE_CL259.md"],"g900":["cl903_gate_cl900_delivery/GATE_CL903_CL900_DELIVERY.md"],"wfde":["cl1001_wayformer_s07_s08_f3_scoring_prep/DELIVERY_CL1001_SUPP02_FDE_r2.md","fe82a27c10e96d7ad8557035188b50ed551514e48a93cb3023ae37d02e069735"],"wfrpt":["wayformer_posttraining_ports/policy31/cl1085_d2b_formal/REPORT_CL1085_WF_D2B_FORMAL_r3.md","2d4ef88c947f023fca916c325db787dd02fb173eece44be0a16a6eb59a76ab9a"],"g1088":["cl1088_gate_cl1085_wf_d2b_formal_return/GATE_CL1088_CL1085_WF_D2B_FORMAL_RETURN_r2.md"],"wfplan":["cl_mainline_operations_20261222/PLAN_WF_NUPLAN_7B_CALIBRATION_COSINE_v1.md","e4a3204dc89338b5938cb5f4253dca81e7bcecba11626a1486dcdaeec301cf10"],"wfplan2":["cl_mainline_operations_20261222/PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md","d00fde9356f3867d63a84490b8bb8352277271672cd9abcc9edc033782864438"],"P":["cl_mainline_threeway_20261226/PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md","1a2bc207471e8770ec7ed02fbc65f43831d1e0473660b176b160ca8627ae7d82"],"K":["cl_mainline_coord_resume_20261226/takeover/NOTE_COORD_STATIONARY_BEFORE_06_20261226.md","efaa0a8ba0c70e9f6579976e6a38313e9db6d0daddb8bba1923636a654dc9402"],"envR":["cl_mainline_private_20261226/hq_low_20261226/records/envelope_checked.txt","9489c98f798a48e9774459bb016df43262340921f2e14ec6472ad2e218e92577"],"auditR":["cl_mainline_private_20261226/hq_low_20261226/records/audit.txt","8ca1960ae90bd09006fe54e1abee7eedfe8b0dc5eeb8e29142e3d300622c74e6"],"nreceipts":["cl_mainline_private_20261226/hq_policy_20261226/receipts.py","40468111afcf869b3bdea2b8c71691ead8d96f15fba6627f3ac02c08e3453ba7"],"nreceiptsR":["cl_mainline_private_20261226/hq_policy_20261226/records/receipts.txt","8a9987d8044b2af014f320298c4d534f6c4fea64eba6418ef3b38cf4c3afde68"]}
print('python',sys.version,'deterministic. mm, ratios of means. No sampling. Correction CI displays below are outer projections only.')
def check(l,x,y):
    print('check',l,'observed',x,'expected',y)
    if x!=y:raise ValueError(l)
def eq(l,x,y,tol=1e-8):
    print('check',l,'observed',x,'expected',y,'tol',tol)
    if abs(x-y)>tol:raise ValueError(l)
def text(k):return Path(P[k][0]).read_text(encoding='utf-8-sig')
for key,v in P.items():
    dig=sha256(Path(v[0]).read_bytes()).hexdigest()
    if len(v)>1:check(key,dig,v[1])
    else:print('unpinned',key,dig)
def arm(i):return json.loads(text(i))['systems']
a,b,c=[arm(k) for k in ('c891json','z900','r887')]
def find(i,key,part):
    rows=[r for r in csv.DictReader(text(key+str(i)).splitlines()) if r['metric']=='Top-1 ADE' and r['stat']=='day-equal mean' and r['stratum']=='all' and part in r['item']]
    check(key+str(i)+' row',len(rows),1)
    r=rows[0];check('days/support',(r['n_days'],r['n_windows']),('40','2915'))
    check('nominal band','98.75%' in r['band_status'],True)
    return [float(r[f]) for f in ['value','band_low','band_high']]
def row247(n):
    x=text('cl247').splitlines()[n-1].split('|')[2]
    return list(map(float,x.replace('[',' ').replace(',',' ').replace(']',' ').split()))
def main():
    packs=[]
    for i in range(3):
        h,lo,hi=find(i,'hh','H (oracle headroom)');v,vl,vu=find(i,'bb','H^same')
        packs.append((h,v,lo,hi,vl,vu))
        print('marginal',6+i,'H Hs Hslo/Hhi Hshi/Hlo Llo Lhi',h,v,vl/hi,min(1,vu/lo),max(0,lo-vu),hi-vl)
    h,v,_,_,vl,vu=map(mean,zip(*packs))
    hp,lo,hi=row247(65);eq('CL247 H',h,hp,.000501)
    # Guard up to one final digit on printed CL247 endpoints; no optimism about rounding.
    lo-=.001;hi+=.001
    print('marginal pooled: H printed guarded lo hi, mean Hs endpoints, retention lo-hi, loss lo-hi, Hs-.8H',lo,hi,vl,vu,vl/hi,min(1,vu/lo),max(0,lo-vu),hi-vl,vl-.8*hi,vu-.8*lo)
    for pol,num in [('S-PI-med',32),('S-PI-mean',33)]:
        temp=[]
        for i,(h1,v1,*_) in enumerate(packs):
            seed=str(20261006+i);id_=seed+' '+pol
            s=a[seed][pol];d=b[seed][pol];z=c[seed]['selected'][pol]
            U=s['total_U'];y=s['cells']
            by=y['11']['U']+y['01']['U'];stay=y['10']['U']+y['00']['U']
            eq(id_+' four cells',stay+by,U)
            check(id_+' counts',{k:g['n'] for k,g in y.items()},z['cells'])
            eq(id_+' total',d['11']['acted_U_mm'],U)
            for k in ['10','11']:
                eq(id_+' '+k+' gain',d[k]['group_U_mm'],y[k]['U'])
                eq(id_+' '+k+' weight',d[k]['group_weight'],y[k]['weight'])
            D=d['11']['acted_displacement_mass_mm'];D11=d['11']['group_displacement_mass_mm']
            # For all calculations include the public 1e-6 mm per-window geometry tolerance in CL900.
            # D01>=0 is sufficient in the restricted proof. Use its upper bound only for the switch-only veto.
            eps=1e-6;D01max=y['01']['weight']*z['distance_mm']['01']['d_0'][-1]
            q=by
            check(id_+' absolute',abs(q)<=D11+D01max+eps and abs(stay)<=D-D11+eps and abs(y['01']['U'])<=D01max+eps,True)
            positiveUB=(D+U+eps)/2
            stayPositiveUB=(D-D11+stay+eps)/2
            vetoBplusUB=(D11+D01max+q+eps)/2
            temp.append((h1,v1,U,q,stay,D,D11,D01max,positiveUB,stayPositiveUB,vetoBplusUB))
        print('POLICY',pol)
        for name,vals in zip(['06','07','08','equal'],temp+[list(map(mean,zip(*temp)))]):
            h1,v1,U,q,stay,D,D11,D01max,bp,sp,bflip=vals
            r=U/h1;rs=stay/v1;L=h1-v1;F=h1-U
            eq(name+' share change',rs-r,r*L/v1-q/v1)
            eq(name+' gap identity',F,L-q+v1-stay)
            print('ratios',name,'G b Gstay original_pct restricted_pct delta_pp denominator_pp numerator_pp gap_fraction',U,q,stay,100*r,100*rs,100*(rs-r),100*r*L/v1,-100*q/v1,(v1-stay)/F)
            print('veto',name,'D D11 D01Upper unrestrictedPositiveUB pct HminusUB HminusUB/Gap nonSwitchPositiveUB pct_s HsMinusUB HsMinusUB/Gap HsMinusUB/restrictedGap marginAgainstHalfOrigGap',D,D11,D01max,bp,100*bp/h1,h1-bp,(h1-bp)/F,sp,100*sp/v1,v1-sp,(v1-sp)/F,(v1-sp)/(v1-stay),v1-sp-F/2)
            print('switchOnly',name,'posUB gainIncreaseUB UbestUB pctFullUB L-posUB',bflip,bflip-q,stay+bflip,100*(stay+bflip)/h1,L-bflip)
        um,ul,uu=row247(num);eq('CL247 pooled U',U,um,.000501)
        print('VsFullStrategy',pol,'limited denominator vs original strategy point ratio, separate projected upper, not the restricted policy',U/v,(uu+.001)/vl)
    print('RESULT: PASS')
main()