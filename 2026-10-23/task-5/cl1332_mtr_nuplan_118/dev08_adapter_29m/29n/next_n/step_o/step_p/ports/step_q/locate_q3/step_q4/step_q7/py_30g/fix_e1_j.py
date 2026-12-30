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
    ds={"C6700":["cl_mainline_coord_resume_20261226/takeover/P06_JOIN_30J.md","8ca2fd08a3466cd1346d7939754836e6d4f93ab0b8572b4205167e2c62fda3c5"],"C6701":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_JOIN_30J.txt","3ca9ecdf04313c5d1b8e01d4521c10fd53ae6b88f9715fff0f445a39bad51bec"],"C6720":["cl_mainline_coord_resume_20261226/takeover/P06_AUTH_30J.md","f97d2c1c18461a7c672fbc786bad1cecd1ee7a14a048a2928ff9adf40d090672"],"C6721":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_AUTH_30J.txt","2360c4e548130b2f3ee8922665f98eeb8981f4543449dc2b53f9dba0509fa41a"],"C6734":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/PLAN_JOIN_30J.md","29922a9dc6e9bf5fb6bc983084eb257d69e503cd5181dc0f031aa290fa78fe75"],"C6735":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_PLAN_JOIN_30J.txt","af3895c79f46d3c378f5e7b63b34feea8d22141e61ffa5166f78af0645f0a6f5"],"C6730":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/probe_join_j.py","76ed299b48052c1df1eae043b5252a1744215925fc900f8a4eea2e0cb8c870fb"],"C6731":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/pack_join_j.py","18a78166cee2dc9224acb6900d4d7a31b46b9a89263ad9c4e597159ceada439e"],"C6732":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/receive_join_j.py","ca6199c03f8a3fbca8578bc888074235025036f31ef0683ae85b14978eac4c99"],"C6733":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/accept_join_j.py","6d31b544b074f46ecb9c16f523605a86489c7018805df003a3e33df2bc0a63bd"],"C6866":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/accept_join_j_posix.py","bfc47762aa6163139423f3f57be9e4e6a4eeeedd51b09fb9b2a32f49bf52fa10"],"C6867":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/accept_join_j_posix.txt","0a7056cb1c21ceb0846c2d3c52c86696a72d907e84ad72e0f023d1ce2178bf03"],"C6868":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/terminal_accept_join_j_posix.txt","a00bd847be701b16d9edfd8b317e2a39c1ec09cd5cb3d7437245b59e94bb3b35"],"C6875":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/diag_join_j_e1_v2.txt","d3caf3fbbd1cca34d459d6557d37f37f7f3ef3903323b1a6f73b6872537ced8a"],"C6129":["cl1332_mtr_nuplan_118/primary_29a/entry29.py","f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8"],"C6113":["cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py","69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6"],"C6117":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json","8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"],"C6745":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/readback_fixtures_j.txt","8c8f5bb46bea553ba24f6a1f3f683fa1a5f21a1d4cdeea1ae68dbe28b6c94d59"]}
    for i in (6700,6720,6734):
        p,h=ds['C'+str(i)]
        pair(T/p,h,ds['C'+str(i+1)][1])
    data={k:pin(T/p,h) for k,(p,h) in ds.items()}
    log('SCOPE 30J E1-only replacement for synthetic desk. Continue at E1, no A-D replay or field work.')
    src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
    for i,raw in enumerate(src.open('rb'),1):
        if i<37639 or not raw.endswith(b'\n'):continue
        r=json.loads(raw)
        x=r.get('payload',{})
        if not isinstance(x,dict) or x.get('type') not in ('function_call_output','custom_tool_call_output'): continue
        body=str(x.get('output',''))
        marker='解除 E1 本机夹具误传 None'
        if marker in body: log('AUTH',i,r.get('timestamp'),body[body.index(marker):body.index(marker)+103])
    log('REASON 205 supplied None to entry29.py 57 before comparison. Existing 224 uses NS with the same two parents from cfg, also present in disks06.py and PREFLIGHT_241.in.json. Supply it only at 205. No value, program, or criterion changes.')
    old=data['C6866']
    key=b'entry._sample(admin,None,sample_final'
    newkey=b"entry._sample(admin,NS(PARENTS=cfg['parents']),sample_final"
    eq('one exact E1 site',old.count(key),1)
    eq('source line',key in old.splitlines()[204],True)
    new=old.replace(key,newkey)
    eq('all other bytes identical',new.replace(newkey,key)==old,True)
    eq('other original desk',b"NS(PARENTS=cfg['parents'])" in old.splitlines()[223],True)
    diff=''.join(difflib.unified_diff(old.decode().splitlines(True),new.decode().splitlines(True),'accept_join_j_posix.py','accept_join_j_e1.py'))
    log('CHANGE',diff)
    log('CONTINUATION read back original A1 through D15 observations at previous SHA. Recreate common in-memory inputs (32-61,77-104,114-136,142-153) and execute only 202-233, E1-E6. Do not execute A/B/C/D test calls.')
    put(Z/'fixture_j_e1.diff',diff.encode())
    put(W/'accept_join_j_e1.py',new)
    log('SUMMARY full fixture retained',sha(new),'prior',sha(old))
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
