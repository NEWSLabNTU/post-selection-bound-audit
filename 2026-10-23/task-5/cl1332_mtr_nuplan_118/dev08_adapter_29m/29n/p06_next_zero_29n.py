"""Primary 29N item 1. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[2]
pins={
 "C8190": [
  "cl_mainline_coord_resume_20261226/takeover/P06_08_P09_NEXT_29N.md",
  "e0514c4260ee8b36bb33e63d172bc46a84f79bec64a8b999d41c189597fb1ad6"
 ],
 "C8191": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_08_P09_NEXT_29N.txt",
  "b9d0c19516afbe049f1e4a0f5838b5a4d89de55a5ea3f0df3ecded018544d821"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/p06_next_zero_29n.txt').open('x',encoding='utf-8') as out:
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
    for i,t in enumerate(pair('C8190','C8191'),1):log(i,t)
    me()
    log('RESULT: PASS')
