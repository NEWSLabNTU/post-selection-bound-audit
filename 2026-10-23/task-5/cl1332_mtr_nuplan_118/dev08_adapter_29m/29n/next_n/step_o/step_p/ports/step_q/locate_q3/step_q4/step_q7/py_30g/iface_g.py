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
    data={"C9813":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/release_q4.py","ff43bf2180f1e689eb9a9492c06eae867554f38f6da75c49998e8ee948c0124c"],"C610":["cl829_mtr_formal_training_entry/exec/cl1330_mt/review5/code/deps241.py","9ea67514df1de7e1a78cb1fb770ecc7be6912567f5163dbae5ad2d474a4e3e60"],"C8476":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/host_q2.py","490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7"],"C8928":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/CURRENT_O_NUMPY.in.json","a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf"]}
    for num in [9813,610,8476,8928]:
        p,h=data['C'+str(num)]
        for i,s in enumerate(pin(T/p,h).decode('utf-8-sig').splitlines(),1):
            if (num==9813 and 31<=i<=39) or (num==610 and i in (6,7,13)) or (num==8476 and i<=32 and re.match('SITE|OWNER|VERSION|PYTHON|EXE',s)) or (num==8928 and ('"alias"' in s or '"python":' in s)):
                log(num,i,repr(s[:190]))
    log('SCOPE exception contract and literal names only')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
