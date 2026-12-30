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


o=["CUSTODY_AND_ROOT_CONTINUE_20261228","20903b89976057f91d6c5cc86db8cf6fef8232454b449584f9aa8c998645445b","8662f4611b4c3bcaf02066d7928cbd2234a63e5f5022b16bdc1587f1179557ce"]
ds=order(*o)
tab={p[0]:(root/p[2][3:],p[3]) for p in (l.split(' | ') for l in ds) if len(p)==4 and p[1]=='sha' and p[2].startswith('T5'+chr(92))}
def known(k):
    f,h=tab[k]
    raw=f.read_bytes()
    ck(k+' '+f.name,sha(raw),h)
    return raw

check_path=rec/'issued_root28.txt'
ck('issued software trace',sha(check_path.read_bytes()),'694317a7a530521cce7c8bd8f7e874947f6f3324bb1d3dfba30c59b7dc69b586')
for d in [mt,mt/'first_read_pre06',mt/'first_read_pre06/records']:
    for pat in ['*PRE06*.md','*B01*.md','*B02*.md','*PRE06*.py','*B01*.py','*B02*.py','*RECEIPT*.md','*DEPLOY*.md','*BIND*.md','*REGISTR*.md']:
        say('own PC admin names only, nonrecursive Get-ChildItem -File -Filter',d.name,pat,sorted(p.name for p in d.glob(pat) if p.is_file()))
for d in [mt/'first_read_pre06',mt/'first_read_pre06/records']:
    say('administrative names only matching pack and gate',d.name,sorted(f.name for f in d.glob('*.py') if re.search('deploy|pack|call|gate|issue|start|watch|receipt|bind|register|b0|claim',f.name,re.I)))
ck('after',sha(src.read_bytes()),sys.argv[1])
