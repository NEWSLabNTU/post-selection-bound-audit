"""P06 29L. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[4]
pins={
 "C6600": [
  "cl_mainline_coord_resume_20261226/takeover/P06_BASE_ONLY_29L.md",
  "2a41a2f2b1f427f337f31f89a967f1f150db1231f8becac0f655c2f244b78a3b"
 ],
 "C6601": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_BASE_ONLY_29L.txt",
  "96cc36ed70d265c0f0ccbad58cfcafd45fb4be3f0bf58e345e22a544223396b5"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_29l.txt').open('x',encoding='utf-8') as out:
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
    import datetime as dt
    def stamp():return dt.datetime.now(dt.timezone(dt.timedelta(hours=8))).isoformat()
    log('Taipei PC at step0',stamp())
    me()
    order=pair('C6600','C6601')
    log('BEGIN ORDER')
    for i,v in enumerate(order,1):log(i,v)
    log('END ORDER')
    for v in lines('C6601'):
        if 'exec' in v or 'deferred' in v:log('receipt',v)
    me()
    log('Taipei PC after step0',stamp())
    log('RESULT: PASS')
print('29L original pair only.')
