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
    ds={"C5800":["cl_mainline_coord_resume_20261226/takeover/MTR_WF_ENGINEERING_30H.md","629dc98d61007186545ef06d5578c46a0cc0514cdbb4d79e8d7f6a246dbc6b70"],"C5801":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_MTR_WF_ENGINEERING_30H.txt","a211d46bd91d72401f7b222b473ffeac7c25bca3e05c2219d3a1e4e3c072e9fc"],"C5803":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/zero_mtrh.txt","804a4d3c237da43b0e128070ec226bdb4882ad802b841bdf663b511901e9100b"],"C5820":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_ENV_30H.md","dfb38553d458dfdad8e305a8d8e5793863bce57e0c7ed7e46cb3edfb8d8b776c"],"C5821":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_ENV_30H.txt","ef92b7ff1649e69ddb1b85104a99c86828f00839a2751ba0a34a025e3086fda8"],"C6100":["cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md","ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb"],"C6101":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_VOLUME_ORDER_29J.txt","5c67993fa75a14c38ccf133d303d67e98d26d2c5697839b6c9e444b12a961263"],"C6102":["cl_mainline_coord_resume_20261226/takeover/P09_P06_APPOINTMENTS_29H.md","11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35"],"C6103":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_P06_APPOINTMENTS_29H.txt","73ffed96d256d03e637eca93e0843f8da4b71ec3fd56de67e3f7a14508200f57"],"C6104":["cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/HANDOFF_P06_29J.md","ec926f50191aeb736cdf75e31973bfa66388add07952360fd0ebfca47bd2f020"],"C6105":["cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/CLAIMS_HANDOFF_P06_29J.txt","df95837a5e023deebe1437d403eaae5ad749f98b2f0dad8ca8e228439f972f38"],"C6106":["cl1332_mtr_nuplan_118/primary_29a/admin_29d/HANDOFF_P06_29D.md","5620de81c765cc74caf3a6b9c0c3a959c4e35e73385ee9c5e478234064b7ab75"],"C6107":["cl1332_mtr_nuplan_118/primary_29a/admin_29d/CLAIMS_HANDOFF_P06_29D.txt","55a96cc90dccd92442526eff11742531458ba50a65be46534f7e4dc21c745668"],"C6108":["cl1332_mtr_nuplan_118/primary_29a/env_29h/HANDOFF_P06_29H.md","8391e825fe5ee5c08d04870be3bf5fe4e6dbae7975d8bdfb1a748a4f5c03e01e"],"C6109":["cl1332_mtr_nuplan_118/primary_29a/env_29h/CLAIMS_HANDOFF_P06_29H.txt","b4b8dddadba1433f52b5b6500f14758951acb8843e2199cec99e9631394c2c3d"],"C6110":["cl_mainline_coord_resume_20261226/takeover/budget29j/desk29j.py","c1267faba86d53bfd94a4329b47151b268800eb42712d506a2ba9304651a6bad"],"C6111":["cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py","6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"],"C6112":["cl1332_mtr_nuplan_118/primary_29a/admin_29d/ADMIN06_29D.in.json","0c41ca60f6986ca5ac20a2c48c64eb17913abc895096ce0a41030d09849f47a6"],"C6113":["cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py","69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6"],"C6114":["cl_mainline_coord_resume_20261226/takeover/REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md","048de991e8d033d5e460228bf35fa06b0622c6e71bd6592665260592452277b0"],"C6115":["cl_mainline_coord_resume_20261226/takeover/PREP_DEV0607_LAST_MILE_PC_20261228.md","60bc493653d346bf954a473aff174759708fbbc5eb8bb0725b829d4ef9ce87c4"],"C6116":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_PREP_DEV0607_LAST_MILE_PC_20261228.txt","35aece53aae8d777165b9fc1c7fd97615489e221b55d839df831c4f0039f245b"],"C6117":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json","8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"],"C6118":["cl1332_mtr_nuplan_118/primary_29a/HANDOFF_P06_29A_r2.md","35d4a3ff6d1cf6180cd3340abe6f0b7c9574217f5dcbb8abb93e1479a4896100"],"C6119":["cl1332_mtr_nuplan_118/primary_29a/CLAIMS_HANDOFF_P06_29A_r2.txt","4fd8d9d70d7102f1efdec3845c3fa736af9a5372f05656654ac35c49db47321d"],"C7015":["cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json","e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"],"C916":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py","8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf"],"C5013":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py","45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"],"C5046":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py","0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"]}
    def info(k):return ds['C'+str(k)]
    def read(k):
        f,h=info(k)
        return pin(T/f,h).decode('utf-8-sig')
    for k in [5800,5820,6100,6102,6104,6106,6108,6115,6118]:
        p,h=info(k)
        s=pair(T/p,h,info(k+1)[1])
        for n,line in enumerate(s.splitlines(),1):
            if k in (5800,5820) and not re.search(r'三　P06|本机工程|核销|首次核',line):continue
            if k==6102 and not re.search(r'P06|118|日志|录用|委托|监督|双卷',line):continue
            if line.startswith('C') and ' | ' in line and not (' | sha | ' in line and re.search('desk|log|volum|admin|bind|control|handoff|launch|prepare|f3|tmpl|compose|request|issue|record|disk|start|reconcil|gate|reader',line,re.I)):continue
            if not line.startswith('SUPERSEDED-OK'): log('DOC',k,n,line)
    for k in [6110,6111,6112,6113,6114,6117,916,5013,5046]:
        s=read(k)
        for n,line in enumerate(s.splitlines(),1):
            if k==5013 and not (1<=n<=20 or 106<=n<=159):continue
            if k==6114 and not re.search(r'日志|控制|独立|241|双卷|贴签|核销|许可|实发|启动',line):continue
            log('RAW',k,n,line)
    lines=read(7015).splitlines()
    for n,line in enumerate(lines,1):
        if re.search(r'日志|双卷|环境测量|P06',line):
            log('APPT',n, [m.group() for m in re.finditer(r'.{0,60}(?:日志|双卷|环境测量|P06).{0,60}',line)])
    log('SCOPE named authorized local ordinary programs, template and administrative handoffs. No station, log contents, real input or tests.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
