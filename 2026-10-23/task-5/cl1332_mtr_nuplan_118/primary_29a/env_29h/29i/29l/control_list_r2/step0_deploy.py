"""P06 29L deployment evidence. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[5]
pins={
 "C7000": [
  "cl_mainline_coord_resume_20261226/takeover/P06_DEPLOY_READ_29L.md",
  "9d75ff08c944fdbd67174c2c4fe147c0fe34ea68c272fe74674125a59d29b0da"
 ],
 "C7001": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DEPLOY_READ_29L.txt",
  "bdc61fe7d780c5c95eac0eb85e21508a174f5ed3a8fece8588b0e60ba56fd351"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_deploy.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    from datetime import datetime, timezone, timedelta
    me()
    order=pair('C7000','C7001')
    log('local time',datetime.now(timezone(timedelta(hours=8))).isoformat())
    for n,row in enumerate(order,1):log(n,row)
    me()
    log('RESULT: PASS')
print('P06 deploy order only.')
