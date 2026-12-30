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
    ds={"C7930":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/HANDOFF_P06_LINK_29Q6.md","920703196b31b3fdbca270af817f06e065453ee87974dcef4f267a735229337a"],"C7931":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/CLAIMS_HANDOFF_P06_LINK_29Q6.txt","fd63ffe742c598e047cc37697428953eee27dc0d4510c14cd3285927423a5b2a"],"C6328":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/HANDOFF_P06_SOFT_N.md","ae59dc5afc3c4878f59e8a9e9380883c8e6c628cdee64e0d7ec38a8f3d9e9920"],"C6329":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/CLAIMS_HANDOFF_P06_SOFT_N.txt","239b84ddcbd5ce6d6bdf52154c9598f71f6d830e17e3a329ecf6f95a1a6ff088"],"C4809":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/P06_ID_29Q7.sh","3eca62f4b0db5d32159cad97ba5c29ee0c331b8f51faa9914f2e4038ee3640d9"],"C9813":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/release_q4.py","ff43bf2180f1e689eb9a9492c06eae867554f38f6da75c49998e8ee948c0124c"],"C8443":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/step_30d/step_30f/REQUEST_30F.txt","fcd86b66c8bb67fbd16e824602364059cd1ef7843295a2463cd94abbffc1d903"],"C8300":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/HANDOFF_ID7.md","ddb43e1388aec08082a1bf4af3e59b2a6ea5b9ed4e22d030ec8475219cb42c65"],"C8310":["cl_mainline_coord_resume_20261226/takeover/P06_CLOSURE_29Q7.md","889e2c960834cd95bb0f383e08ab9b23cc0d1e27f14bc1367b07a571e8fa8abf"],"C8474":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/STOP_PYTHON_30E.md","504e6d651c3152daf41e22a34c95dd7a1a8f8953cd8ae644b4e180a7a08615f7"],"C4810":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/receive_id7.py","55ab4c60251d022b31980b96de473054c8e594be6064c0ac90f892ee494bdca1"]}
    for m,r in [(7930,7931),(6328,6329)]:
        p,h=ds['C'+str(m)]
        lines=pair(T/p,h,ds['C'+str(r)][1]).splitlines()
        for i in (4,16) if m==7930 else (4,11):
            log('LINE',m,i,lines[i-1])
    for m in [4809,9813,8443,8300,8310,8474,4810]:
        p,h=ds['C'+str(m)]
        lines=pin(T/p,h).decode('utf-8-sig').splitlines()
        for i,s in enumerate(lines,1):
            if (m==4809 and re.search('executable|python3.10|reported|version_info|BIN=|resolve|bin/python ',s)) or (m==9813 and 45<=i<=66) or (m==8443 and 1<=i<=7) or (m==8300 and i==20) or (m==8310 and i==5) or (m==8474 and i<15 and '51546' in s) or (m==4810 and 70<=i<=88):
                log('LINE',m,i,s)
    log('SCOPE selected ordinary sources for original software interface and historical patch name, no host calls')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
