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

f=root/'cl_mainline_coord_resume_20261226/takeover/DISPATCH_MTR_WOMD_SINGLE06_20261226_r2.md'
c=f.with_name('CLAIMS_'+f.stem+'.txt')
ck(c,c.is_file(),True)
raw=c.read_bytes()
ck('claims',sha(raw),'6d13337edbff15b9c8a6bbc0b1a19bd658226883413f19a45dd87b14e62133f2')
l=raw.decode('utf-8-sig').splitlines()
ck('last',l[-1],'RESULT: PASS')
dsha='fbed8c453aa7704d7d8204250d61e199d454aa90b2d14fbcafd1e60e0a632f76'
ck('filled',[s for s in l if s.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+dsha])
b=f.read_bytes()
ck(f,sha(b),dsha)
for n,line in enumerate(b.decode('utf-8-sig').splitlines(),1):say(n,line)
ck('after',sha(src.read_bytes()),sys.argv[1])
