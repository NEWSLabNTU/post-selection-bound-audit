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
    ds={"C6200":["cl_mainline_coord_resume_20261226/takeover/P06_DEPLOYMENT_30I.md","1f026bc80fb480efc33ac71ccdecf42b0efa76b49b2e8aacc1d2417335cf052f"],"C6201":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DEPLOYMENT_30I.txt","a24195c7b00dfa30dbec0e169afca1fc039a14d4a831ec819ec5e7d1c9075bc2"],"C6202":["cl_mainline_coord_resume_20261226/takeover/P06_IMPORTS_30I.md","2d03761075f8a25df35f2a7e3b20476f7ecd069300b93b16a9f2258c9e786660"],"C6203":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_IMPORTS_30I.txt","9469cc0347ee3a3470ccaaa384d39c7d23acb067db5e09b1275a2a620c03b6a0"]}
    for k in [6200,6202]:
        f,h=ds['C'+str(k)]
        s=pair(T/f,h,ds['C'+str(k+1)][1])
        for n,l in enumerate(s.splitlines(),1):log('APPROVAL',k,n,l)
    log('SCOPE two administrative software reviews only')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
