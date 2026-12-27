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

refs={};pins={}
for s in b.decode('utf-8-sig').splitlines():
 a=s.split(' | ')
 if len(a)==4 and a[1] in ('sha','exec'):
    p=root/a[2][3:]
    ck(a[0]+' '+str(p),sha(p.read_bytes()),a[3])
    refs[a[0]]=p
    pins[a[0]]=a[3]
for x,y in [('C17','C16'),('C64','C63'),('C37','C36')]:
 rows=refs[x].read_text('utf-8-sig').splitlines()
 ck(x,rows[-1],'RESULT: PASS')
 ck(x+' '+y,pins[y] in '\n'.join(rows),True)

import ast,os
ck('bindings',len(refs),62)
for key in ('C16','C63','C47','C35','C84','C94','C95'):
 lines=refs[key].read_text('utf-8-sig').splitlines()
 say(key,'text' if key in ('C16','C63') else 'last')
 for l in (lines if key in ('C16','C63') else lines[-3:]):say(l)
carrier=ast.literal_eval(next(n.value for n in ast.parse(refs['C67'].read_bytes()).body if isinstance(n,ast.Assign) and n.targets[0].id=='pins'))
for k in ('C03','C05','C06','C07','C09','C10','C11','C14'):
 p=refs[k]
 ck(k+' carrier',carrier[p.name],pins[k])
 label='once' if k in ('C05','C07') else '0001'
 ck('unused '+p.name,os.path.lexists(rec/('wire_'+p.name+'_'+label+'.txt')),False)
ck('install rc',json.loads(refs['C23'].read_bytes())['rc'],0)
ck('install readback',len(refs['C24'].read_bytes().splitlines()),91)
ck('after',sha(src.read_bytes()),sys.argv[1])
