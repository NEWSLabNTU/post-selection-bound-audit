from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[11]
O=W.parents[6]
R=O/'ready2_link_r2'
A=O/'ready2'
H=T/'cl_mainline_coord_resume_20261226/takeover'
Z=W/'records'
Z.mkdir(exist_ok=True)
def sha(b): return hashlib.sha256(b).hexdigest()
def log(*a): print(*a,file=out,flush=True)
def eq(k,x,y):
    log(k,'observed=',x,'expected=',y)
    if x!=y: raise ValueError(k)
def pin(p,h):
    eq(str(p)+' exists',p.is_file(),True)
    b=p.read_bytes()
    eq(str(p),sha(b),h)
    return b
def pair(p,h,c):
    b=pin(p.with_name('CLAIMS_'+p.stem+'.txt'),c).decode('utf-8-sig').splitlines()
    eq(p.name+' last',b[-1],'RESULT: PASS')
    row=[x for x in b if h in x]
    log('receipt line',row)
    eq(p.name+' recorded SHA',any(h in x for x in row),True)
    return pin(p,h).decode('utf-8-sig')
def put(p,b):
    with p.open('xb') as f: f.write(b)
    eq(str(p),sha(p.read_bytes()),sha(b))
def run():
    ds={"C6704":["cl_mainline_coord_resume_20261226/takeover/records/P06_pair_30i.py","0a2dbb696021a38846bf3f5b90bf1f0b1a7db0271317fe7d8dfceeba90aaf27c"],"C6705":["cl_mainline_coord_resume_20261226/takeover/records/P06_pair_30i.txt","e8fdc23c415069c8193872a8f71d7964a3d8ec8d1bf1ccc5481548adb03da2e6"],"C6706":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/HANDOFF_08_N.md","0af554d955fcbc1cf57b692d44eba1cfd9fa62173dfafe88696aeb8973ec1136"],"C6707":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/CLAIMS_HANDOFF_08_N.txt","a07d6aa799aceec9a4c5385f2e8b6ed585f92a95befe0c5b2fdb4cf99313a732"],"C6708":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/HANDOFF_FIELD_29N_r2.md","4dd2e203c17600ecc65ae5dec92d2d5a422e502913f8f3bdaf552c99e907b949"],"C6709":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/CLAIMS_HANDOFF_FIELD_29N_r2.txt","d085c70f05f54007750a5fac5e56aa342caed0896a202c5da8f8a50c2646b1b1"],"C6710":["cl_mainline_coord_resume_20261226/takeover/DISPATCH_MTR_08_HELDOUT_29M.md","7a64e249438b94d73cc20c528bbcd6f5555f37e0e6e7b4388cb59ce1168d12ff"],"C6711":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_MTR_08_HELDOUT_29M.txt","e790d9afb351eb60b725a18eea5f577d33f17e52fd0fa33a87a292b393529ebe"],"C6712":["cl_mainline_coord_resume_20261226/takeover/P06_DISKS_ORDER_29I_r6.md","ec92bbcb446291b408dd11f1dd1151cb5b95ba450e2f511f4f44ad0341679887"],"C6713":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DISKS_ORDER_29I_r6.txt","a65c301a08e8df7706253ba90bb879826d5902dca980497942cc45e0ca0e33b1"],"C6714":["cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py","82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"],"C6430":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P06_CONTROL_I.md","dc000fe6b83ecfe66332234f0c457cbbc412149f95d6c36bc578bdeffd80a673"],"C6431":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P06_CONTROL_I.txt","e55f727a7ec280f21da09766407d29094a7c2eb4d47a053aa99df402faae2b01"],"C7012":["cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"C7013":["cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"C7014":["cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"C7015":["cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json","e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"],"C6100":["cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md","ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb"],"C6101":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_VOLUME_ORDER_29J.txt","5c67993fa75a14c38ccf133d303d67e98d26d2c5697839b6c9e444b12a961263"],"C6102":["cl_mainline_coord_resume_20261226/takeover/P09_P06_APPOINTMENTS_29H.md","11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35"],"C6103":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_P06_APPOINTMENTS_29H.txt","73ffed96d256d03e637eca93e0843f8da4b71ec3fd56de67e3f7a14508200f57"],"C6113":["cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py","69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6"],"C6117":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json","8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"],"C6223":["cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DISKS_29I.sh","0c02438c2894dbba19d0899b9324e3fef245dbbfffff92f134457a01669d7d55"],"C5010":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py","74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"],"C5811":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/RUNTIME_06H.json","a62befca57997724f086bdc4f1b7a81b7371d72eb2bc83f32386b0050a054be5"],"C8627":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/WORKER_06G.in.json","be31eb351f1a48572c12ee2a490562c18ce510ec1eb304d1ba8c7444f5aa9722"],"C6304":["cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py","bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"],"C6111":["cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py","6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"],"C6122":["cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/sources29j.py","c0b20e2bad7d902b2dbef48e3b698e5060e66c1e5d38f6bcc03c29f30ff56043"],"C6123":["cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/volume29j.py","aa061b41c2e0bdbabd03a4bf1869770c4d08f6a532f1febb38290bb403a1fa6f"],"C3895":["cl131_post_seed2_tools/phase_b/ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"C6127":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json","62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32"],"C5013":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py","45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"],"C5046":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py","0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"],"C6315":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/REFERENCE_06I2.json","ac280e3f3b9cde2a53af9c9f12f552d374624203f3b4229d6bbdff2507265eef"]}
    log('SCOPE signed local administrative references, source identity, ordinary handoffs. No remote, log body or data.')
    for k,(p,h) in ds.items():
        i=int(k[1:])
        if i in (6706,6708,6710,6712,6430,6100,6102):
            src=pair(T/p,h,ds['C'+str(i+1)][1]).split('```claims')[0]
        elif i in (6704,6705,6714,6113,6117,6223,5010,5811,8627,6304,6111,6122,6123,3895,6127,5013,5046,6315):
            src=pin(T/p,h).decode('utf-8-sig')
        else:
            pin(T/p,h)
            continue
        if i in (6704,3895,6127,5013,5046,6315,6430,6117,6111,6304): continue
        for n,line in enumerate(src.splitlines(),1):
            if i==6705 and not ('PASS' in line or 'RESULT' in line): continue
            if i in (6710,6102) and not any(s in line for s in ['08','留出','118','241','委托','授权','禁止']): continue
            if i in (8627,6223) and len(line)>1300: line=line[:180]+'…'
            log('SRC',i,n,line)
    log('SUMMARY current task and prior approvals match the scoped 118 post. No authorization to use a station or log.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
