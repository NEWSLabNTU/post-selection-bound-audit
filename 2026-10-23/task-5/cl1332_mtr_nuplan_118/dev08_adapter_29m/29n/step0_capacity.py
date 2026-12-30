"""Primary 29N item 1. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[2]
pins={
 "C7630": [
  "cl_mainline_coord_resume_20261226/takeover/CAPACITY_ORDER_29N.md",
  "f21a542559dc9e9506c46286b1f9e3cf9752f68d4c8033c61c5e17ec9ef713f2"
 ],
 "C7631": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_CAPACITY_ORDER_29N.txt",
  "980ff96afbdf9a9a744d16d88f6a341f37219a4a902d8654431830167cd29df7"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_capacity.txt').open('x',encoding='utf-8') as out:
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
    me()
    doc=pair('C7630','C7631')
    for i,line in enumerate(doc,1):log(i,line)
    me()
    log('RESULT: PASS')
