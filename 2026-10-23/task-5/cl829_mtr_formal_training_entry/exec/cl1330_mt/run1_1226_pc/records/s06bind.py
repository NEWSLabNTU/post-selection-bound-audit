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

import ast,os,time
refs={}; pins={}
for line in b.decode('utf-8-sig').splitlines():
 a=line.split(' | ')
 if len(a)==4 and a[1] in ('sha','exec'):
    p=root/a[2][3:]
    ck(a[0]+' '+str(p),sha(p.read_bytes()),a[3])
    refs[a[0]]=p
    pins[a[0]]=a[3]
ck('bindings',len(refs),64)
for k,j in [('C17','C16'),('C19','C18'),('C64','C63'),('C08','C02')]:
    rows=refs[k].read_text('utf-8-sig').splitlines()
    ck(k,rows[-1],'RESULT: PASS')
    ck(k+' '+j,pins[j] in '\n'.join(rows),True)
for n,r in [(16,6),(17,7),(19,9)]:ck('line '+str(n),'R1.P'+str(r)+' ' in refs['C63'].read_text('utf-8-sig').splitlines()[n-1],True)
for k in ['C50','C55']:
    a=json.loads(refs[k].read_bytes())
    say(k,a)
    ck(k+' exit',a['rc'],0)
for k in ('C48','C54','C47','C58','C94','C16','C63'):
    say(k+' evidence')
    a=refs[k].read_text('utf-8-sig').splitlines()
    for line in (a if k in ('C16','C63') else a[-10:]):say(line)
v=json.loads(refs['C92'].read_bytes())
say('RELEASE keys',list(v))
for k in ('run','root','seeds','code_root','code_sha256','valid_from_ns','expires_ns','windows','mode','authority'):say(k,str(v.get(k))[:170])
ck('effective',v['valid_from_ns']<=time.time_ns()<v['expires_ns'],True)
carrier=ast.literal_eval(next(n.value for n in ast.parse(refs['C67'].read_bytes()).body if isinstance(n,ast.Assign) and n.targets[0].id=='pins'))
for k,tag in [('C03','0002'),('C11','0009'),('C14','0001'),('C68','once'),('C75','0001'),('C76','0001')]:
    p=refs[k]
    ck(k+' carrier',carrier[p.name],pins[k])
    ck('unused '+p.name+' '+tag,os.path.lexists(rec/('wire_'+p.name+'_'+tag+'.txt')),False)
ck('local FIRST_READ_PACE','FIRST_READ_PACE' in os.environ,False)
ck('after',sha(src.read_bytes()),sys.argv[1])
