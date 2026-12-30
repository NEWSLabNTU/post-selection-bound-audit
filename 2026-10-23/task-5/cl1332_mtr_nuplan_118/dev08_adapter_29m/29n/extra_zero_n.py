"""Primary 29N item 1. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[2]
pins={
 "C7862": [
  "cl_mainline_coord_resume_20261226/takeover/P06_EXTRA_29N_ORDER_r3.md",
  "539d5f954e8040e9edf8de2e38ad9704754bc423185b68f2497a74382d25f9a9"
 ],
 "C7863": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_EXTRA_29N_ORDER_r3.txt",
  "5c810071668ab54d3d35c98c1867cdb6981c54ec52ad749da70865aa00afe46d"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/extra_zero_n.txt').open('x',encoding='utf-8') as out:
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
    for i,t in enumerate(pair('C7862','C7863'),1):log(i,t)
    me()
