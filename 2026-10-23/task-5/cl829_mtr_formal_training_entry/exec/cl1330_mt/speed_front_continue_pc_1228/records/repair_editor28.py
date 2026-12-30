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
d=rec/'root_editor_first'
ck('reason',sha((d/'reason.txt').read_bytes()),'0b4655970521b30c5619da038ac74d06c40b2241a63b9f8731eb8a39bd542b94')
old=(d/'original.js').read_bytes()
ck('original',sha(old),'af6f20fc24626b10ba179ef50ea1147953c627b43a60c1cda9f083f7f518964f')
ck('pattern count',old.count(b'|/mnt|/home|'),1)
new=old.replace(b'|/mnt|/home|',br'|\/mnt|\/home|')
diff=''.join(difflib.unified_diff(old.decode().splitlines(True),new.decode().splitlines(True),fromfile='original.js',tofile='fixed.js')).encode()
for name,b in [('fixed.js',new),('editor.diff',diff)]:
    with (d/name).open('xb') as f:f.write(b)
    ck(name,sha((d/name).read_bytes()),sha(b))
ck('after',sha(src.read_bytes()),sys.argv[1])
