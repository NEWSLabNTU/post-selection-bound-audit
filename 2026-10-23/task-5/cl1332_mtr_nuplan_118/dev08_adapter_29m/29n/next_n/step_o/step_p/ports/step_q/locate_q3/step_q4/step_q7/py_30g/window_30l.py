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
    ds={"C6110":["cl_mainline_coord_resume_20261226/takeover/budget29j/desk29j.py","c1267faba86d53bfd94a4329b47151b268800eb42712d506a2ba9304651a6bad"],"C6111":["cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py","6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"],"C6123":["cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/volume29j.py","aa061b41c2e0bdbabd03a4bf1869770c4d08f6a532f1febb38290bb403a1fa6f"],"C6129":["cl1332_mtr_nuplan_118/primary_29a/entry29.py","f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8"],"C5046":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py","0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"],"C6732":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/receive_join_j.py","ca6199c03f8a3fbca8578bc888074235025036f31ef0683ae85b14978eac4c99"],"C6730":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/probe_join_j.py","76ed299b48052c1df1eae043b5252a1744215925fc900f8a4eea2e0cb8c870fb"],"C9068":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper06.py","a088c16e58e5163bcb9a829078e11fe24d9e8c7523e37f2153c3f8c095b6037a"],"C9426":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_ISSUE_30K_r2.md","923091991111964ab18bfd306943701937ac648d60de43f96def2c2efdb57e16"],"C9427":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_ISSUE_30K_r2.txt","6623e08370c03bbdf67718161288b1f036ff2ed1c796123770fd14bab2a528cc"],"C9422":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/P06_JOIN_30J.sh","40449877ecd723aa4df2bd2b4371f9ca44ea80aae9e38dc566dc40dc0d5dbb8c"]}
    pair(T/ds['C9426'][0],ds['C9426'][1],ds['C9427'][1])
    spans={'C6110':[(44,53),(81,91)],'C6111':[(75,87),(141,164),(167,220)],
           'C6123':[(92,126),(172,203)],'C6129':[(82,137)],'C5046':[(81,109)],
           'C6730':[(15,22),(54,70)],'C6732':[(27,32),(64,100)],
           'C9068':[(95,106),(145,186)]}
    for k,ranges in spans.items():
        lines=pin(T/ds[k][0],ds[k][1]).decode('utf-8-sig').splitlines()
        for a,b in ranges:
            for i in range(a,min(b,len(lines))+1):log('SRC',k,i,lines[i-1])
    log('SCOPE Interface source locations only. No access to any business item, log, remote resource or live ticket.')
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
