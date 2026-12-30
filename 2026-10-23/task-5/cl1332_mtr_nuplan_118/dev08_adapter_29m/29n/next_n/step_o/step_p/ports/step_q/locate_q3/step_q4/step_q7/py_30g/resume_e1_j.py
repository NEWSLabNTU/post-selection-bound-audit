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
    ds={"C6700":["cl_mainline_coord_resume_20261226/takeover/P06_JOIN_30J.md","8ca2fd08a3466cd1346d7939754836e6d4f93ab0b8572b4205167e2c62fda3c5"],"C6701":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_JOIN_30J.txt","3ca9ecdf04313c5d1b8e01d4521c10fd53ae6b88f9715fff0f445a39bad51bec"],"C6734":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/PLAN_JOIN_30J.md","29922a9dc6e9bf5fb6bc983084eb257d69e503cd5181dc0f031aa290fa78fe75"],"C6735":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_PLAN_JOIN_30J.txt","af3895c79f46d3c378f5e7b63b34feea8d22141e61ffa5166f78af0645f0a6f5"],"C6866":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/accept_join_j_posix.py","bfc47762aa6163139423f3f57be9e4e6a4eeeedd51b09fb9b2a32f49bf52fa10"],"C6867":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/accept_join_j_posix.txt","0a7056cb1c21ceb0846c2d3c52c86696a72d907e84ad72e0f023d1ce2178bf03"],"C6877":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/fix_e1_j.txt","0ca375697f621b378e2ba965e38c634049585bb0e2ce63b46ef0a79d9aecb586"],"C6878":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/fixture_j_e1.diff","f85c8724aecc201eca1d8cffe4fba1f8737e3fd1514f73cdd9f6795631388b40"],"C6879":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/accept_join_j_e1.py","a2b55c7b74ec1bd3f68932045d466cc17d688e5e932e46c39f56407029f39898"]}
    for i in (6700,6734):
        p,h=ds['C'+str(i)]
        pair(T/p,h,ds['C'+str(i+1)][1])
    data={k:pin(T/p,h) for k,(p,h) in ds.items()}
    log('SCOPE original 37 cases. Read back prior 31 A-D. Resume synthetic E1-E6, common input setup only. Never call a shell, a station or a log.')
    rows=[x for x in data['C6867'].decode().splitlines() if re.match('^[A-D][0-9]+ ',x)]
    prior=[x.split()[0] for x in rows]
    eq('prior ordered cases',prior,[k+str(i) for k,n in zip('ABCD',(7,4,5,15)) for i in range(1,n+1)])
    for row in rows:
        title,rest=row.split(' observed= ',1)
        observed,expected=rest.rsplit(' expected= ',1)
        eq('prior only '+title,observed,expected)
    src=data['C6879'].decode().splitlines(keepends=True)
    segments=[(32,61),(77,104),(114,136),(142,153),(202,233)]
    log('resume segments',segments)
    body=['\n']*len(src)
    body[30]='def continue_group_e():\n'
    for i,j in segments:body[i-1:j]=src[i-1:j]
    body.append('    return cases\n')
    scope=dict(globals())
    exec(compile(''.join(body),'accept_join_j_e1.py','exec',dont_inherit=True),scope)
    names=scope['continue_group_e']()
    eq('new ordered cases',[x.split()[0] for x in names],['E1','E2','E3','E4','E5','E6'])
    eq('total covered',len(prior)+len(names),37)
    for k,(p,h) in ds.items():eq('post '+k,sha((T/p).read_bytes()),h)
    log('SUMMARY previous 31 plus current 6. No issue, booking, authorization or access.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
