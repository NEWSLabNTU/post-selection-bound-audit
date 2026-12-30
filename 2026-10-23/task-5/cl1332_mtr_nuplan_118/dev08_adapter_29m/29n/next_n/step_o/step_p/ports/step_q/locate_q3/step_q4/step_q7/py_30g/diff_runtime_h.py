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
    ds={"C5811":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/RUNTIME_06H.json","a62befca57997724f086bdc4f1b7a81b7371d72eb2bc83f32386b0050a054be5"],"C5814":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/RUNTIME_07H.json","e6a959fdfa030c9b6d737366afd796f2751f86fcffe371ff107114602472feab"]}
    rt=[]
    for k in ['C5811','C5814']:
        f,h=ds[k]
        rt.append(json.loads(pin(T/f,h)))
    def compare(a,b,p):
        if type(a) is dict and type(b) is dict:
            for name in sorted(set(a)|set(b)):
                if name not in a or name not in b:log('field presence',p+'.'+name,name in a,name in b)
                else:compare(a[name],b[name],p+'.'+name)
        else:
            total[0]+=1
            if type(a) is not type(b) or a!=b:
                total[1]+=1
                log('DELTA',p,'06:',a,'07:',b)
    total=[0,0]
    compare(rt[0],rt[1],'runtime')
    log('SUMMARY all common leaves and differences',*total,'expected per original per-step source, no requirement of cross-step equality')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
