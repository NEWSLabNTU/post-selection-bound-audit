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
(cf,ch),(df,dh)=[["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MTR_SCG_RESUME_ONCE_20261227.txt","a210b251d03fbf196bf3c76e9b3c832af06188810b7c37806941a94ac0e9c0f7"],["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_SCG_RESUME_ONCE_20261227.md","8a4594044deeb126e3df9505ced228d2c5c4fcde8966107406edeb8a1a9c29de"]]
ck(cf,(root/cf).is_file(),True)
c=(root/cf).read_bytes()
ck('proof',sha(c),ch)
ck('last',c.splitlines()[-1],b'RESULT: PASS')
ck('bound',[x.split()[-1] for x in c.decode('utf-8-sig').splitlines() if x.lower().startswith('draft sha256 after fill:')], [dh])
ck(df,(root/df).is_file(),True)
d=(root/df).read_bytes()
ck('dispatch',sha(d),dh)
for i,line in enumerate(d.decode('utf-8-sig').splitlines(),1):say(i,line)
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
