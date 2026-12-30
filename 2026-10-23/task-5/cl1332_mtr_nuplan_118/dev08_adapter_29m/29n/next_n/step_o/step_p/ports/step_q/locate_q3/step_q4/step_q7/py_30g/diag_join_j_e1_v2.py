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
    ds={"C6866":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/accept_join_j_posix.py","bfc47762aa6163139423f3f57be9e4e6a4eeeedd51b09fb9b2a32f49bf52fa10"],"C6867":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/accept_join_j_posix.txt","0a7056cb1c21ceb0846c2d3c52c86696a72d907e84ad72e0f023d1ce2178bf03"],"C6868":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/terminal_accept_join_j_posix.txt","a00bd847be701b16d9edfd8b317e2a39c1ec09cd5cb3d7437245b59e94bb3b35"],"C6129":["cl1332_mtr_nuplan_118/primary_29a/entry29.py","f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8"],"C6110":["cl_mainline_coord_resume_20261226/takeover/budget29j/desk29j.py","c1267faba86d53bfd94a4329b47151b268800eb42712d506a2ba9304651a6bad"],"C6117":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json","8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"],"C6113":["cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py","69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6"],"C6733":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/accept_join_j.py","6d31b544b074f46ecb9c16f523605a86489c7018805df003a3e33df2bc0a63bd"]}
    raw={k:pin(T/p,h).decode('utf-8-sig') for k,(p,h) in ds.items()}
    log('SCOPE raw lines only for the E1 fixture. No invocation of acceptance, probe, receiver, or business.')
    for k in ('C6733','C6866','C6867','C6129','C6110','C6113','C6117'):
        for i,s in enumerate(raw[k].splitlines(),1):
            if ((k in ('C6733','C6866') and ('entry._sample(' in s or 'NS(PARENTS=' in s)) or
                    k=='C6867' and (s.startswith(('D14','D15','AttributeError','script after')) or 'entry._sample' in s) or
                    k=='C6129' and 40<=i<=68 and ('desk' in s or 'def ' in s) or
                    k in ('C6110','C6113') and ('PARENTS =' in s or 'PARENTS=' in s or '/dev0607_26' in s) or
                    k=='C6117' and 34<=i<=36):
                log('SRC',k,i,s)
    log('RAW',json.loads(raw['C6117'])['scope_only']['parents'])
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
