from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
f=root/'cl_mainline_coord_resume_20261226/takeover/DISPATCH_WOMD_241_PRELABEL_20261226.md'
c=f.with_name('CLAIMS_'+f.stem+'.txt')
ck(c,c.is_file(),True)
raw=c.read_bytes()
ck('claims',sha(raw),'97af05c1cfe5394d121a771fce7886862f2f34cff996764dbefc02ea7ac5905c')
l=raw.decode('utf-8-sig').splitlines()
ck('last',l[-1],'RESULT: PASS')
ck('filled',[s for s in l if s.startswith('draft sha256 after fill: ')],['draft sha256 after fill: 8fedaf1fc4ecc02953b558450d08be82ff0f79f88db98b19ca9563a1cf4eb53c'])
b=f.read_bytes()
ck(f,sha(b),'8fedaf1fc4ecc02953b558450d08be82ff0f79f88db98b19ca9563a1cf4eb53c')
for n,line in enumerate(b.decode('utf-8-sig').splitlines(),1):say(n,line)
ck('after',sha(src.read_bytes()),sys.argv[1])
