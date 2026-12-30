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
def refs(k):
    v=(tc/(k+'.md')).read_text(encoding='utf-8-sig').splitlines()
    return {x.split(' | ')[0]:(root/x.split(' | ')[2][3:],x.split(' | ')[3]) for x in v if x.startswith('C') and ' | sha | T5' in x}
def admin(r,k):
    f,h=r[k];b=f.read_bytes();ck(k+' '+f.name,sha(b),h)
    return b.decode('utf-8-sig').splitlines()
def excerpts(tag,v,rx):
    say('ADMIN',tag)
    for i in [59,67,172,183,184,185,199,200]:
    l=v[i-1]
    if i<172:say('C3017-summary',i,clean(l))
    else:
        fields=l.split(' | ')
        say('C3017-ref',i,fields[0],fields[1],Path(fields[2]).name)
for key,rx in [('C331',r'def |json|READ|HANDED|folder|open\(|REVIEW_|print\(|sha256'),
    ('C401',r'^(def |class )|receipts|HANDED|CHECK|PRELABEL|bind|ack'),
    ('C690',r'^(def |class )|admin|HANDED|CHECK|folders|closed|release'),
    ('C691',r'^(def |class )|receipt|folder|stage_|finish_'),
    ('C17',r'^def |HELD lines name|ACCEPTED|folders'),('C19',r'^def |receipt|records_|RELEASE'),
    ('C18',r'^def |PRELABEL|CHECK|HANDED|receipt|RELEASE|SUMMARY|EXIT_|manifest')]:
    vv=admin(p,key)
    excerpts(key,vv,rx)
ck('after',sha(src.read_bytes()),sys.argv[1])
