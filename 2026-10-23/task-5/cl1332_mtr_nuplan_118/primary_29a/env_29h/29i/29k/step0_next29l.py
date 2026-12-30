"""P06 NEXT 29L. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[4]
pins={
 "C6800": [
  "cl_mainline_coord_resume_20261226/takeover/P06_P09_NEXT_29L.md",
  "9878618d2c98e1c4a3213b0df53872c6cfcc8bf1b83f2f7d383c015ee8af8363"
 ],
 "C6801": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_P09_NEXT_29L.txt",
  "60c1075f9176c34cac588d54ee70499f00c0adb2010fe1b649283aadd69e9fa9"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_next29l.txt').open('x',encoding='utf-8') as out:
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
    order=pair('C6800','C6801')
    log('BEGIN ORDER')
    for i,v in enumerate(order,1):log(i,v)
    log('END ORDER')
    me()
    log('RESULT: PASS')
print('29L next PC pair.')
