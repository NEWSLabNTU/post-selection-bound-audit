from pathlib import Path
import sys,hashlib,json,re,os,traceback
src=Path(__file__).resolve()
home=src.parent.parent
root=Path(r'D:\Codex\2026-10-23\task-5')
rec=home/'records'
tc=root/'cl_mainline_coord_resume_20261226/takeover'
d='PREP_CARDS_AND_NONLABEL_ID_20261227'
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
doc=(tc/(d+'.md')).read_bytes()
claims=(tc/('CLAIMS_'+d+'.txt')).read_bytes()
ck('dispatch',sha(doc),'7e05ea3646a9518fa8a9a0c4fb29733841a26c70e7a9f3dc796464945fc0e3f2')
ck('proof',sha(claims),'c89042ac9512b7c9407f5df5a87dfe757e8ae288805c039f14f0f69a96810e22')
c=claims.decode('utf-8-sig').splitlines()
names={};vals={}
for s in doc.decode('utf-8-sig').splitlines():
    if not s.startswith('C') or ' | sha | ' not in s:continue
    k,what,f,h=s.split(' | ')
    path=root/f[3:]
    ck(k+' receipt binding',[x for x in c if x.startswith(k+' ')],[f'{k} sha {path} expected {h} | observed {h} | MATCH'])
    names[k]=path
    vals[k]=h
ck('all binding rows / receipt',len(names),int(next(line for line in c if line.startswith('claims: ')).split()[1]))
files={}
for k in 'C13 C1800 C1925 C2002 C2004 C2003 C2008 C2009 C2010 C27'.split():
    p=names[k];ck(str(p),p.is_file(),True)
    b=p.read_bytes();ck(k+' own current bytes',sha(b),vals[k])
    files[k]=b.decode('utf-8-sig').splitlines()
ck('role receipt last',files['C2004'][-1],'RESULT: PASS')
ck('role binding',[x.split()[-1] for x in files['C2004'] if x.lower().startswith('draft sha256 after fill:')],[vals['C2003']])
for k in 'C13 C2002 C2003 C2008 C1925 C2009 C2010 C27'.split():
    say('ADMIN source',k,names[k],len(files[k]))
    for n,line in enumerate(files[k],1):
        if k in ('C13','C2002') or (k=='C2003' and n<=7) or re.search(r'139|01a2747b-2e5c|(?i:mtr|allow|host|gate_all\.py|(^|\s)CARD27)|四岗|撤回|原岗|许可',line):
            say(k,n,line[:1800])
say('Thread',os.environ.get('CODEX_THREAD_ID'))
ck('script after',sha(src.read_bytes()),sys.argv[1])
