"""Primary 29N item 1. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[2]
pins={
 "C7667": [
  "cl_mainline_coord_resume_20261226/takeover/CAPACITY_FIXTURE_29N.md",
  "84e127626b496a3200c448b0294529b46b68f69662da344bf59a2437cbcae3e1"
 ],
 "C7668": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_CAPACITY_FIXTURE_29N.txt",
  "e001298d1ba819d4fd9cce453b41f5b0c4b65ed8bf8cdb58bd1c8b2f31d644c5"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_fixture.txt').open('x',encoding='utf-8') as out:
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
    doc=pair('C7667','C7668')
    for i,line in enumerate(doc,1):log(i,line)
    me()
    log('RESULT: PASS')
