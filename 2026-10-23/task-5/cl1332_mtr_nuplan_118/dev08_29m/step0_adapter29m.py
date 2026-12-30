"""Dev 08 29M item 2. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[1]
pins={
 "C7400": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_DEV08_ADAPTER_29M.md",
  "ee30113e8bb04fb744c20edeaaf7cdd1cc60b21e1e658de5ea2840e667fea876"
 ],
 "C7401": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_DEV08_ADAPTER_29M.txt",
  "94d97aec453cb66951d69cf4423f0ee498612d7f95b8b00db5149d2046c67900"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_adapter29m.txt').open('x',encoding='utf-8') as out:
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
    doc=pair('C7400','C7401')
    for n,row in enumerate(doc,1):log(n,row)
    me()
    log('RESULT: PASS')
print('29M dev 08 adapter step zero.')
