from pathlib import Path
import sys,hashlib,json,re,os
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

import traceback
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
file,h=["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MTR_SCG_VISIT_AUTH_20261227.txt","923af945158e9adf82fb173c64eeafacda31f266273273c6e2aad65e6c5988dc"]
p=root/file
ck('claims exists',p.is_file(),True)
b=p.read_bytes()
ck('claims sha',sha(b),h)
v=b.decode('utf-8-sig').splitlines()
ck('last',v[-1],'RESULT: PASS')
file,expected=["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_SCG_VISIT_AUTH_20261227.md","bd00e9d00f65fca3f441344b26763ae52660715fe1c6c2ccf963b3b62f74061a"]
marked=[x for x in v if x.lower().startswith('draft sha256 after fill:')]
ck('bound',[line.split()[-1] for line in marked],[expected])
p=root/file
ck('order exists',p.is_file(),True)
b=p.read_bytes()
ck('order sha',sha(b),expected)
for i,line in enumerate(b.decode('utf-8-sig').splitlines(),1):say(i,line)
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
