from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
f=root/'cl_mainline_coord_resume_20261226/takeover/RESOURCE_241_NOTE_20261226_r3.md'
c=f.with_name('CLAIMS_'+f.stem+'.txt')
ck('exists',c.is_file(),True)
b=c.read_bytes()
ck('claims',sha(b),'c845ffc75684f75009092987d1307173f36e921355ced83c469348e3480e35be')
lines=b.decode('utf-8-sig').splitlines()
ck('last',lines[-1],'RESULT: PASS')
pin='092d403b86ccb08299b86be554bcacf79275376b0c0bb35eed0374d3398187e8'
ck('filled',[s for s in lines if s.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+pin])
d=f.read_bytes()
ck(f,sha(d),pin)
for n,s in enumerate(d.decode('utf-8-sig').splitlines(),1):
    if s.startswith(chr(96)*3+'claims'):break
    say(n,s)
ck('after',sha(src.read_bytes()),sys.argv[1])
