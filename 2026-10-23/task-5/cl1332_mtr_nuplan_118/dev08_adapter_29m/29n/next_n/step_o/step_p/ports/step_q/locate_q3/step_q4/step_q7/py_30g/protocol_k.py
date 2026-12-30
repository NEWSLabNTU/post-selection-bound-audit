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
    ds={"C9107":["cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/mtr_binding.py","e0e3b3c5b0de9e2d69e91504cee377ddc81750a9dee47be38aaa5f7b43698bde"],"C9108":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md","223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"],"C9109":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.bindings.in","9428ffa0f59645f299cc146b47606a2af43c2dd33115606dcfa09811282184ff"],"C9110":["cl_mainline_coord_resume_20261226/takeover/MTR_NUPLAN_EXISTING_A_29P.md","bc5d60dfa90d4457d85efb4e853c85ccad29d19dbdcb633bd6e454b348f0afb0"],"C9111":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_MTR_NUPLAN_EXISTING_A_29P.txt","f5924e2157363952b2d8d7532379c6e13bb9c0bba1fb47d76f360145de7b0e8d"],"C9112":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/enter_request06_j.py","c39daa521e56ec60bbe9971de8a36648903873620bd66ecc8190868e0a8232a2"],"C9113":["cl131_post_seed2_tools/tools/cl131/common.py","26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa"],"C9070":["cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md","291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"],"C9012":["cl1001_wayformer_s07_s08_f3_scoring_prep/exec/gen_real_f3.py","ef29b3e02041055af83e7833794cd692fde41ff27d250463412d589ab50fcb0d"],"C9014":["cl1001_wayformer_s07_s08_f3_scoring_prep/exec/reconcile_real_f3.py","48be03d174fdf95f9ce12b864f319be13acdc409be8e2e1e5c99e5642bfe52be"],"C9060":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CALL_GATE_ENTRY_J.txt","2ec153bce20bf2f95cf3196830b77f27ec384fb36b3f7fc8c1e7e65cb1395b6d"],"C6717":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.request.in","2d3b09431eb555fa7913a399ef9c75a2af81c65e58e16d128dc22d2c5d4fb3c6"],"C6724":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_FIRST_06H_r2.md","cd3d9c8aeb01176872daa35d165f2289e9d16ebbeabacb462642d30851ed0af2"],"C6729":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/owner_offline_j.txt","31aa349061f6fd12495179f63352378f83c53738ab4931389a544e89b287ed67"],"C8867":["cl_mainline_coord_resume_20261226/takeover/P09_P06_APPOINTMENTS_29H.md","11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35"],"C9043":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P06_JOIN_30J.md","9201c97146f986b70fcdd01644fc9fc9a3cef3f0db19ef49a798a25550ee2a82"],"C8912":["cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py","bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"]}
    pair(T/ds['C9110'][0],ds['C9110'][1],ds['C9111'][1])
    log('SCOPE original provisions, first request consumer, precedent source only. No approval objects or private material, no import or issue.')
    for k,(p,h) in ds.items():
        lines=pin(T/p,h).decode('utf-8-sig').splitlines()
        for n,s in enumerate(lines,1):
            if k=='C9113' and 46<=n<=80 or k=='C9112' or k=='C9110' and n<13 or k=='C9108' and 32<=n<=38 or k=='C9070' and n in (85,397,401) or k=='C9107' and re.search('PLAN_SHA|^SEED',s) or k=='C9012' and 52<=n<=58 or k=='C9014' and re.search(r'unlock|approv|authorize|signed|purpose|registration|draft|reconcil',s,re.I) or k=='C6724' and n in (5,12,18,19,20) or k=='C8912' and 37<=n<=56:
                log('SRC',k,n,s[:1500])
        if k in ('C9109','C6717'):
            o=json.loads('\n'.join(lines))
            log('FIELDS',k,sorted(o))
            for key in ('unlocks','seed','split','purpose','plan_sha256','registration_sha256','mode'):
                if key in o:log('FIELD',k,key,o[key])
    for k,(p,h) in ds.items():eq('post '+k,sha((T/p).read_bytes()),h)
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
