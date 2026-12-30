"""Primary 29N item 1. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[2]
pins={
 "C8160": [
  "cl_mainline_coord_resume_20261226/takeover/P12_RESOURCE_ONLY_29N.md",
  "2071d874f195c060079bcf968af81732d5cd87908cab5a02e0c1c2bd2add8541"
 ],
 "C8161": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_RESOURCE_ONLY_29N.txt",
  "7e111644a0678de72d7c3d600188cda91e2c812fc4c590d84f6c9f4d64ca4aad"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/res_zero_29n.txt').open('x',encoding='utf-8') as out:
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
    for i,t in enumerate(pair('C8160','C8161'),1):log(i,t)
    me()
    log('RESULT: PASS')
