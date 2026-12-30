from pathlib import Path
import sys,hashlib,json,re,os,traceback
src=Path(__file__).resolve()
home=src.parent.parent
root=Path(r'D:\Codex\2026-10-23\task-5')
rec=home/'records'
tc=root/'cl_mainline_coord_resume_20261226/takeover'
d='RESOURCE_RULE_PARALLEL_20261228'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
from datetime import datetime,timezone,timedelta
say('PC',datetime.now(timezone(timedelta(hours=8))).isoformat())
mt=home.parent
def bind(f,h,r,rh):
    ck(str(r),r.is_file(),True)
    b=r.read_bytes();ck('claims sha',sha(b),rh)
    v=b.decode('utf-8-sig').splitlines()
    ck('last',v[-1],'RESULT: PASS')
    ck('bound',[x.split()[-1] for x in v if x.lower().startswith('draft sha256 after fill:')],[h])
    ck(str(f),f.is_file(),True)
    a=f.read_bytes();ck('body sha',sha(a),h)
    return a.decode('utf-8-sig').splitlines()
def order(k,h,rh):return bind(tc/(k+'.md'),h,tc/('CLAIMS_'+k+'.txt'),rh)


o=["MT241_PLANTED_DIRECTORY_DIAG_PC_20261228","23473ef06904ccb67def52f1ee30da4af10534acce1a62307b4aba97adf88e82","9f8a7dc4b57bc56af3a7686be4e8b844e8a27728a1fc012101c65348c8b48389"]
ds=order(*o)
tab={p[0]:(root/p[2][3:],p[3]) for p in (l.split(' | ') for l in ds) if len(p)==4 and p[1]=='sha' and p[2].startswith('T5'+chr(92))}
def known(k):
    f,h=tab[k]
    raw=f.read_bytes()
    ck(k+' '+f.name,sha(raw),h)
    return raw

import ast
def software(k,a,ranges):
    rows=a.decode('utf-8-sig').splitlines()
    for start,end in ranges:
        for i in range(start,end+1):say(k,i,rows[i-1])
    return rows
folder=mt/'first_read_pre06/rehearsal'
for key,h,rr in [
('pre06_54.py','e6192f7d36ee5cea1c0d4cd8ade9304f5025a35f29f1ab103247a6cfffe5a363',[(86,87),(102,103),(110,110),(126,128)]),
('issue41.py','3ab8e081dde0f74f2c1db46a75f76fc68eb66fe09cb55601ad8c51d87f81385a',[(62,62),(73,81)])]:
    data=(folder/key).read_bytes()
    ck(key,sha(data),h)
    software(key,data,rr)
for key,rr in [('C3101',[(24,28),(306,306)]),('C3102',[(79,86)]),
               ('C3098',[(164,174),(179,180),(183,186),(331,335)]),
               ('C3100',[(61,69),(81,88)]),('C3094',[(149,155)])]:
    software(key,known(key),rr)
doc=ast.parse(known('C3101').decode('utf8'))
vals={a.targets[0].id:ast.literal_eval(a.value) for a in doc.body if type(a) is ast.Assign and type(a.targets[0]) is ast.Name and a.targets[0].id in ('ROOTS','CASES','SEEDS')}
ck('roles',vals['CASES'],('planted','blank','formal'))
for idx,k in enumerate(vals['CASES'][:2]):
    b=vals['ROOTS'][idx]
    ck('common parent and root name for '+k,b,vals['ROOTS'][0].rsplit('/',2)[0]+'/'+k+'/root')
    say('PC declared root only',k,b,'records directory under primary',b+'/records_%d/'%vals['SEEDS'][0],
        'expected stage_%02d where ordinal comes from the original issuer, no stage number selected here')
say('No deployment equivalence, physical aliasing, ownership or content established by this comparison.')
ck('after',sha(src.read_bytes()),sys.argv[1])
