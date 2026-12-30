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

import difflib
a,b=rec/'lineage28.py',rec/'lineage_fixed28.py'
aa,bb=a.read_bytes(),b.read_bytes()
ck('a',sha(aa),'983024fafd94677472cd70fd038885ac35065a6cae0897760983e912f76cd27b')
ck('b',sha(bb),'83d5e9cb94e7322cb881ebce11cba22b85d72a3e4b08104b39f7058e2d1cb746')
diff=''.join(difflib.unified_diff(aa.decode().splitlines(True),bb.decode().splitlines(True),
                                fromfile=a.name,tofile=b.name))
say(diff)
ck('comparison tail',aa.split(b'for key,rx in [')[-1]==bb.split(b'for key,rx in [')[-1],True)
ck('after',sha(src.read_bytes()),sys.argv[1])
