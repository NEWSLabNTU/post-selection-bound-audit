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

f=root/'cl_mainline_coord_resume_20261226/takeover/POSTJOINT_PLAN_HEADER_20261227.md'
c=f.with_name('CLAIMS_'+f.stem+'.txt')
ck(c,c.is_file(),True)
raw=c.read_bytes()
ck('claims',sha(raw),'4c5b0d498f6c243f810be53a799446b7389c77c2ffa7a3bec676a7c0636d234c')
l=raw.decode('utf-8-sig').splitlines()
ck('last',l[-1],'RESULT: PASS')
dsha='b46b7e9348c1db9484a49a63c312daa02b869d0f448c5e231d336ab4f17dab80'
ck('filled',[s for s in l if s.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+dsha])
b=f.read_bytes()
ck(f,sha(b),dsha)
for n,line in enumerate(b.decode('utf-8-sig').splitlines(),1):say(n,line)
ck('after',sha(src.read_bytes()),sys.argv[1])
