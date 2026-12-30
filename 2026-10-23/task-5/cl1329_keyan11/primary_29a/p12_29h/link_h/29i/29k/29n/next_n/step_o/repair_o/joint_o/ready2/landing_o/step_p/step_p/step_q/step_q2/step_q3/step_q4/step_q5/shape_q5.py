from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[19]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "7595": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_29q.py",
  "c5cce54414cd62178b81a87428b3c03da1c52b07aa1a47d572a5ef1449b8b51f"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import sys,dataclasses
from types import ModuleType
ck('interpreter',sys.version_info[:2],(3,12))
ck('isolated',sys.flags.isolated,1)
ck('no cache',sys.dont_write_bytecode,True)
def software(i):
    p,h=ref[str(i)]
    p=T/p
    body=p.read_bytes()
    ck(p.name,hashlib.sha256(body).hexdigest(),h)
    m=ModuleType('synthetic_'+p.stem)
    m.__file__=str(p)
    exec(compile(body,str(p),'exec'),m.__dict__)
    return m
seen=[]
def files(event,args):
    if event=='open' and type(args[0]) is str:
        p=Path(args[0])
        if p.is_absolute() and p.is_relative_to(T):
            name=str(p.relative_to(T))
            if name not in seen:
                seen.append(name)
sys.addaudithook(files)
B=software(7595)
N=B.desk.U.b.Need
print('Need module',N.__module__)
print('dataclass fields',tuple(f.name for f in dataclasses.fields(N)))
for name in ('work','rss_limit'):
    v=vars(N).get(name)
    print('class entry',name,type(v).__name__)
    if isinstance(v,property):print('compiled names',name,v.fget.__code__.co_names)
print('nd_terms names',B.desk.nd_terms.__code__.co_names)
for f in seen: print('ordinary or bound dependency',f)
print('RESULT: PASS')
