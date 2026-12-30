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
d=rec/'root_report_first'
ck('cause',sha((d/'cause.txt').read_bytes()),'21347ce6db18af26b84c209d2a2187a499b9d467c7e9e87269411889f3d16507')
b=(rec/'coverage_root28.py').read_bytes()
ck('origin',sha(b),'ea3bc81f47c9ad4a0fa3926ae11c5a8ebf0c5e3f8d667c5b55d5be990bcd4023')
lines=b.splitlines(keepends=True)
new=[re.sub(br'\bout\b',b'script_bytes',v) if i in (53,55,57,59) else v for i,v in enumerate(lines,1)]
ck('lines',[i for i,(x,y) in enumerate(zip(lines,new),1) if x!=y],[53,55,57,59])
data=b''.join(new)
ck('same except symbol',sha(data.replace(b'script_bytes',b'out')),sha(b))
diff=''.join(difflib.unified_diff(b.decode().splitlines(True),data.decode().splitlines(True),fromfile='coverage_root28.py',tofile='collect_versions28.py')).encode()
for f,b0 in [(rec/'collect_versions28.py',data),(d/'renamed.diff',diff)]:
    with f.open('xb') as stream:stream.write(b0)
    ck(f.name,sha(f.read_bytes()),sha(b0))
ck('after',sha(src.read_bytes()),sys.argv[1])
