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
    ds={"C6700":["cl_mainline_coord_resume_20261226/takeover/P06_JOIN_30J.md","8ca2fd08a3466cd1346d7939754836e6d4f93ab0b8572b4205167e2c62fda3c5"],"C6701":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_JOIN_30J.txt","3ca9ecdf04313c5d1b8e01d4521c10fd53ae6b88f9715fff0f445a39bad51bec"],"C6730":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/probe_join_j.py","76ed299b48052c1df1eae043b5252a1744215925fc900f8a4eea2e0cb8c870fb"],"C6731":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/pack_join_j.py","18a78166cee2dc9224acb6900d4d7a31b46b9a89263ad9c4e597159ceada439e"],"C6732":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/receive_join_j.py","ca6199c03f8a3fbca8578bc888074235025036f31ef0683ae85b14978eac4c99"],"C6733":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/accept_join_j.py","6d31b544b074f46ecb9c16f523605a86489c7018805df003a3e33df2bc0a63bd"],"C6734":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/PLAN_JOIN_30J.md","29922a9dc6e9bf5fb6bc983084eb257d69e503cd5181dc0f031aa290fa78fe75"],"C6735":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_PLAN_JOIN_30J.txt","af3895c79f46d3c378f5e7b63b34feea8d22141e61ffa5166f78af0645f0a6f5"],"C6737":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/accept_join_j.txt","12376dce516edf459adaa6ad3960c080b2912e436d04bbbc7da2b56487399da9"],"C6738":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/terminal_accept_join_j.txt","26bf3e68919cd170072f7e8035ea8dade15936bc98f17bb85949ec3022fe6ced"],"C6739":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/diag_join_j.py","0c28fba3428e66f366882985d2a50824520056a49915938feeee1f3613367bbd"],"C6740":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/diag_join_j.txt","e2ad0ab1742eda9e86d2e1906c2af911d9326c2983ac38a78193ab66be751f97"]}
    for i in (6700,6734):
        p,h=ds['C'+str(i)]
        pair(T/p,h,ds['C'+str(i+1)][1])
    data={k:pin(T/p,h) for k,(p,h) in ds.items()}
    log('SCOPE renewed 30J dispatch: Windows-only fixture correction under POSIX semantics, no request or tests run here.')
    src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
    for i,raw in enumerate(src.open('rb'),1):
        if i<37565 or not raw.endswith(b'\n'): continue
        r=json.loads(raw)
        x=r.get('payload',{})
        if not isinstance(x,dict) or x.get('type') not in ('function_call_output','custom_tool_call_output'):continue
        body=str(x.get('output',''))
        marker='解除 D14 本机异平台夹具停点'
        if marker in body:log('AUTH',i,r.get('timestamp'),body[body.index(marker):body.index(marker)+95])
    log('REASON D14 retained test output and diag_join_j.txt L78-83 show ntpath not posixpath on the synthetic Windows caller. Change the runner OS namespace only, prior to the sole new run.')
    old=data['C6733']
    key=b"    runner=load('C6730')\n"
    eq('single fixture site',old.count(key),1)
    add=b"    import posixpath\n    runner.os=NS(path=posixpath)\n"
    new=old.replace(key,key+add)
    eq('all input, 37 cases and expectations preserved',new.replace(key+add,key)==old,True)
    diff=''.join(difflib.unified_diff(old.decode().splitlines(True),new.decode().splitlines(True),'accept_join_j.py','accept_join_j_posix.py'))
    log('CHANGE',diff)
    put(Z/'fixture_j.diff',diff.encode())
    put(W/'accept_join_j_posix.py',new)
    log('SUMMARY new fixture only',sha(new),'original',sha(old))
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
