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

f=root/'cl_mainline_coord_resume_20261226/takeover/RECEIPT_JOINT_AND_POSTJOINT_PC_20261227.md'
c=f.with_name('CLAIMS_'+f.stem+'.txt')
ck(c,c.is_file(),True)
raw=c.read_bytes()
ck('claims',sha(raw),'17c0b6781a864465edfe36cfa929b9ae9dfc764bba7737fac06d02d171279287')
l=raw.decode('utf-8-sig').splitlines()
ck('last',l[-1],'RESULT: PASS')
dsha='fe3b7816571baf38fc2182ac7e97d0f029c31c419bb4d96e44c9f07f94466f67'
ck('filled',[s for s in l if s.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+dsha])
b=f.read_bytes()
ck(f,sha(b),dsha)
for n,line in enumerate(b.decode('utf-8-sig').splitlines(),1):say(n,line)
ck('after',sha(src.read_bytes()),sys.argv[1])
