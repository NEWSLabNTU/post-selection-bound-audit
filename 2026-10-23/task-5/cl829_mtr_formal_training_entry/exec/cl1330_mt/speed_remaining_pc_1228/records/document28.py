from pathlib import Path
import sys,hashlib,json,re,os,traceback
src=Path(__file__).resolve()
home=src.parent.parent
root=Path(r'D:\Codex\2026-10-23\task-5')
rec=home/'records'
tc=root/'cl_mainline_coord_resume_20261226/takeover'
d='RESOURCE_RULE_PARALLEL_20261228'
out=(rec/(src.stem+'_'+sys.argv[2]+'.txt')).open('x',encoding='utf8')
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

import subprocess
nm=sys.argv[2]
doc=home/(nm+'.md')
proof=home/('CLAIMS_'+nm+'.txt')
tool=root/'cl958_reviewer_tools_v6/r3/gate_all.py'
ck('v6 entry sha',sha(tool.read_bytes()),'9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6')
ck('input',sha(doc.read_bytes()),sys.argv[3])
ck('receipt unused',proof.exists(),False)
args=[sys.executable,'-B',str(tool),str(doc),'--t5',str(root),'--expect-sha',sys.argv[3]]
say('command',args)
q=subprocess.run(args,cwd=root,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,env=dict(os.environ,PYTHONIOENCODING='utf-8',PYTHONDONTWRITEBYTECODE='1'))
say(q.stdout.decode('utf8','replace'))
say('gate observed',q.returncode,'expected',0)
ck('after',sha(src.read_bytes()),sys.argv[1])
if q.returncode:sys.exit(q.returncode)
b=proof.read_bytes()
v=b.decode('utf-8-sig').splitlines()
ck('last',v[-1],'RESULT: PASS')
ck('receipt bound',[l.split()[-1] for l in v if l.startswith('draft sha256 after fill:')],[sha(doc.read_bytes())])
say('final',sha(doc.read_bytes()),'claims',sha(b))
