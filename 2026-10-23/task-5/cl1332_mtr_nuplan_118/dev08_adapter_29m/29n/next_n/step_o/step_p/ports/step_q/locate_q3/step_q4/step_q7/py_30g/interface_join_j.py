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
    ds={"C6717":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.request.in","2d3b09431eb555fa7913a399ef9c75a2af81c65e58e16d128dc22d2c5d4fb3c6"],"C884":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/runtime_706.py","62e4aa484b570c06c7690b5fd2133bb8d4083bb5074934393c5231f4121125e6"],"C8627":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/WORKER_06G.in.json","be31eb351f1a48572c12ee2a490562c18ce510ec1eb304d1ba8c7444f5aa9722"],"C8492":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/receive_f.py","be0ede484c68f1cd51438e336a65a56fa41e1ea947b882af02b90409a109e63f"],"C3895":["cl131_post_seed2_tools/phase_b/ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"C6127":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json","62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32"],"C6126":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in","1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"],"C5811":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/RUNTIME_06H.json","a62befca57997724f086bdc4f1b7a81b7371d72eb2bc83f32386b0050a054be5"],"C5046":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py","0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"],"C6111":["cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py","6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"],"C6315":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/REFERENCE_06I2.json","ac280e3f3b9cde2a53af9c9f12f552d374624203f3b4229d6bbdff2507265eef"],"C5013":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py","45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"],"C6319":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/CONTROL_06I2.tsv","b0148ea1152561faea5e4df22b2f5228802b13761ff676ddf6959a5865e17f29"],"C6123":["cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/volume29j.py","aa061b41c2e0bdbabd03a4bf1869770c4d08f6a532f1febb38290bb403a1fa6f"]}
    data={k:pin(T/p,h) for k,(p,h) in ds.items()}
    log('SCOPE PC templates and approved sources. No log body. No station.')
    for k in ('C884','C8492','C3895','C5046','C5013'):
        for i,s in enumerate(data[k].decode().splitlines(),1):
            if k=='C3895' and not any(w in s for w in ('timeout','request.txt','meta','argv','write_text','cmdline','script','stdout',' n =','args.')):continue
            if k in ('C5046','C5013') and not any(w in s for w in ('LOG','log=',"['log']",'def ','MODULES')):continue
            if k=='C5013' and 'LOG' in s: s=s.split('=')[0]+' (address omitted)'
            log('CODE',k,i,s[:550])
    for k in ('C6717','C8627','C6315'):
        obj=json.loads(data[k])
        log('KEYS',k,list(obj.keys()))
        if k=='C6717':
            for q in [obj]+[v for v in obj.values() if type(v) is dict]:
                if 'log' in q:
                    l=q['log']
                    log('ADDRESS',type(l).__name__,'absolute',str(l).startswith('/'),'fixed',str(l).endswith('/DEV_TRUTH_ACCESS_LOG.md'))
        if k=='C8627':
            for s in str(obj).split('\\n'):
                if s.startswith(('export ','ionice ','cd ')):log('ENV',s[:350])
    log('REF',json.loads(data['C6315']).get('runtime')==json.loads(data['C5811']))
    log('SUMMARY source only')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
