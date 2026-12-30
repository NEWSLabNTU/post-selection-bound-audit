"""Independent desk review of the MTR scope; no production import or source data."""
from decimal import Decimal as D, getcontext
from hashlib import sha256
from pathlib import Path
import sys, ast
print('Python',sys.version)
getcontext().prec=55
def eq(name,x,y):
    print('CHECK',name,'obs',x,'expected',y)
    if x!=y: raise ValueError(name)
bound=[["cl_mainline_mtr_nuplan_heldout_20261225\\SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.md","44057ae45b5a944d65c5ed7ac6639ac36386c955c5b235a22f9841b44cc0afc5"],["cl_mainline_second_use_20261226\\NOTE_TO_COORDINATOR_50II_AND_HELDOUT_SPACE_20261229.md","2bd514b205fd58b1e97e754ad6a9d6a0b3c1f0a2fe8e4729f69c0564bc1a29c5"],["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\MAINLINE_BOARD_6_20261228_r7_4.md","456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2"],["cl858_handoff_wayformer_review_4\\nuplan_142_short\\posttraining_consult\\executor_prep\\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md","291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"],["cl858_handoff_wayformer_review_4\\nuplan_142_short\\posttraining_consult\\signatures_v2\\SIGNATURE_A_NUPLAN.md","52a2caa2770be117925fd28730f5219f57bf379c5bcc386b801bd0bade151258"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md","35c3e7eae713dbf8d2cb92f5da2d8dc1caac2ecfd4c8819458aca6e7806f5f8a"],["cl_mainline_coord_resume_20261226\\takeover\\mtr_fit_29m\\HANDOFF_MTR_FIT_29M_r2.md","31bc01c0a3d71969f6fd83881c215805537a96c952f2f08257c1bde1612f55a1"],["cl_mainline_coord_resume_20261226\\takeover\\records/ledger_locations_aux28.txt","25f5ee7b09fed74ff846486928fad45d8a6aeb369e6c71692da6b3e8268748d3"],["cl_mainline_coord_resume_20261226\\takeover\\OWNER_MTR_08_SIGN_29M.txt","2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3"],["cl_mainline_mtr_nuplan_heldout_20261225\\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md","730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1"],["cl1332_mtr_nuplan_118\\exec\\WALK_MTR_NUPLAN_HELDOUT_20261225_r2.md","7adefbf80f80fe0c14a836c785dda13177f34f435b7189b5ac3ed7bde4008ac4"]]
for file,digest in bound:
    eq(file, sha256(Path(file).read_bytes()).hexdigest(),digest)
files=["cl413_rulings_1635_freeze_heldout\\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md","cl1332_mtr_nuplan_118\\exec\\heldout_chain\\join_r2\\code\\join_mtr.py","cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m\\join3.py","cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_STATUS_29M_r4.md","cl_supp04_paired_futures_20261229\\HANDOFF_29J_B3_CLOCK.md","cl_supp04_paired_futures_20261229\\HANDOFF_29J_B3_FIXED_R2.md","cl_mainline_coord_resume_20261226\\takeover\\mtr_cache_29m\\REPORT_CACHE_29M.md","cl779_wayformer_amendment_03_packing\\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md","cl_mainline_owner_20261225\\OWNER_MTR_NUPLAN_HELDOUT_DECISIONS_20261225.txt","cl_mainline_owner_20261225\\OWNER_ROUND_APPROVALS_1423_20261225.txt","cl_mainline_owner_20261225\\OWNER_SELECTOR_STANDARD_AND_NUPLAN_ORIGIN_2332_20261225.txt","cl1345_ndp_t1_cl176_coordinator_20261225\\OWNER_MTR_NUPLAN_FOUR_ITEMS_20261225.txt","cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m\\HANDOFF_JOIN3_r2.md","cl1331_wf_nuplan_142\\pc_join_1226\\three_join.py","cl_mainline_mtr_nuplan_dev_20261225\\JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md","cl1332_mtr_nuplan_118\\exec\\WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md","cl1330_keyan10\\wf\\WF241_RECEIPT_r2.md"]
for fn in files:
    print('source',fn,'sha256',sha256(Path(fn).read_bytes()).hexdigest())
j=ast.parse(Path(files[1]).read_text('utf-8-sig'))
arms=[ast.literal_eval(k.value) for k in j.body if isinstance(k,ast.Assign) and any(isinstance(t,ast.Name) and t.id=="TRAJECTORY_ARMS" for t in k.targets)]
eq('r2 stored arm names at line 41',arms,[('S0','C-med','N6','n6u','M1','M2','N6-1se')])
eq('r3 consumes previous list plus S','for arm in (*j2.TRAJECTORY_ARMS,"S"):' in Path(files[2]).read_text('utf-8-sig'),True)
print("The preceding check applies to the two inspected programs only.")
# Re-derive the forced-action ranking from all points. No deployed policy gate here.
X=(D(1),D(0)); Y=(D(0),D('0.8')); O=(D(0),D(0))
H=[(-X[0],X[1])]*80+[X]*80+[O]*41
V=[(b,a) for a,b in H]
menu=[X,Y]
def risk(data,choice):
    return sum(((x-choice[0])**2+(y-choice[1])**2).sqrt() for x,y in data)/D(len(data))
def pick(data):
    return min(range(len(menu)), key=lambda i:risk(data,menu[i]))
def gain(data,j):
    return risk(data,O)-risk(data,menu[j])
pool=H+V
eq('panel sizes note lines 14-17',(len(H),len(V),len(pool)),(201,201,402))
eq('common expected risks to 6 decimals note 29',[f'{risk(pool,d):.6f}' for d in menu],['1.164861','1.070895'])
def metrics(common):
    a=b=D(0)
    for i,grp in enumerate([H,V]):
        q,c,n=pick(grp),pick(common[i]),pick([O])
        g=[gain(grp,j) for j in (q,c,n)]
        if common[0] is pool:
            eq(f'note {26+i} Q/shared/near menu indices zero based',(q,c,n),[(0,1,1),(1,1,1)][i])
            eq(f'note {26+i} signed gains',[f'{v:.6f}' for v in g],[['-0.203980','-0.386567','-0.386567'],['-0.163184']*3][i])
        a+=(g[1]-g[2])/2
        b+=(g[0]-g[1])/2
    return a,b
score,shape=metrics((pool,pool))
eq("note 29 scoring",score,D('0'))
eq("note 29 shape 10 decimals",f'{shape:.10f}','0.0912934716')
closed=(160*D('1.64').sqrt()+41*D('.8')-201)/402
eq("independent analytic expression for 1 changing group", abs(shape-closed)<D('1e-50'),True)
eq("r5 property 50ii",f'{shape:.4f}','0.0913')
eq("note 31 altered only shared donor set",metrics((H,V))[1],D(0))
print("forced example with real gate >0 would act in",sum(gain(g,pick(g))>0 for g in (H,V)),"of 2; no evidence of production gains")
print("Synthetic illustration only: no change to registered arm errors when varying an unrecorded comparator.")
# show why a correction comparison cannot silently change its comparator
def disp(J_CG):
    loss={'old_S':D('3'),'CG':D(J_CG),'new_Q':D('2'),'new_R':D('2.5'),'N6':D(4)}
    f1=loss['new_R']-loss['new_Q']
    f2=loss['old_S']-loss['new_Q']
    f3=loss['CG']-loss['new_R']
    eq('same-support identity CG='+J_CG,loss['CG']-loss['old_S']+f2-f3,f1)
    print('Synthetic ADEs',loss,'F1 F2 F3',f1,f2,f3)
    return f1,f2,f3
case1,case2=disp('2'),disp('4')
eq('other registered quantities can agree and F3 sign change',case1[:2]==case2[:2] and case1[2]<0<case2[2],True)
print('Size model in decimal GB, not a new measurement; cited cache report 29M 6,25,34, old status 29M 20.')
payload=6*4975485*(15360+256+7)
eq('six payload estimate',payload,466392012930)
eq('historical gap before extras',payload-361018445824,105373567106)
print('Approximate total with extras before headroom', (payload+50*(2**30))/1e9, 'GB')
print('Illustrative after four copies freed against previous snapshot', 361.018445824-2*46+6*45.7,'GB; do not count 08 twice or assume a valid layout')
print('PASS scope sources, local arithmetic and forced 50(ii) example only')
