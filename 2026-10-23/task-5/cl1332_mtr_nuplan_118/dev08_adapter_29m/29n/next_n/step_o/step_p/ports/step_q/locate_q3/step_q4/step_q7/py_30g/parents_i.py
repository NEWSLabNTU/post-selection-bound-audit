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
    # Index only earlier administrative handoffs and PC source names. No SSH or raw logs.
    d={"C6220":["cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/HANDOFF_P06_CREATE_AND_MEASURE_29I.md","3952af60ff4d459272e76be146b5fa3da48e2f0bc7fa417705528266be576409"],"C6221":["cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_HANDOFF_P06_CREATE_AND_MEASURE_29I.txt","8054b4b38d38e1b1002bf96e71ff0da29b88fe22b073d325d2d7d3adb31eca8f"],"C6222":["cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DIRS_29I.sh","fe96a568145f42de62d375cc8821bb076d4662aaf401d63110372b98457e71f7"],"C6223":["cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DISKS_29I.sh","0c02438c2894dbba19d0899b9324e3fef245dbbfffff92f134457a01669d7d55"],"C5715":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P12_30H.md","f48b1f3e4b6b6fb68f82610590fda25651f24c71436871fb0b9f4d35ed7186b6"],"C5716":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P12_30H.txt","ba8e910b6dec1864d1cb706d1d7b5d71fb1215fad838f22700e2d4cc3a11a9c1"]}
    def item(k):return d['C'+str(k)]
    for k in [6220,5715]:
        p,h=item(k)
        doc=pair(T/p,h,item(k+1)[1])
        for n,line in enumerate(doc.splitlines(),1):
            if line.startswith(chr(96)*3):break
            if re.search('控制根|控制目录|空目录|双卷|1277[34]|12:16|home|12890|首步',line):log('ADMIN',k,n,line)
    for k in [6222,6223]:
        p,h=item(k)
        code=pin(T/p,h).decode('utf-8-sig')
        for n,line in enumerate(code.splitlines(),1):
            if re.search('control|CONTROL|dev0607_|01_s06_f3|mkdir|parent_dev|attempt|pause\\(',line):log('PC',k,n,line)
    log('SCOPE two previous administrative document pairs and two original scripts as text only, no live state.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
