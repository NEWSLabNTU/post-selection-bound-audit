"""29O P12 and P06 local engineering. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[4]
pins={
 "C8750": [
  "cl_mainline_coord_resume_20261226/takeover/P12_HOME_OBSERVE_29O_r2.md",
  "d42b53513caa7602a91826dd30401ead197223c3eade8a2f8c42d443c9d22c40"
 ],
 "C8751": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_HOME_OBSERVE_29O_r2.txt",
  "fde05f2708b21c52ae44c80dfa331c7c7ffcb95fa3ab5d6308d3548279eec723"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=True)
with (W/'records/step0_q29o01.txt').open('x',encoding='utf-8') as out:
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
    for i,t in enumerate(pair('C8750','C8751'),1):log(i,t)
    me()
    log('RESULT: PASS')
