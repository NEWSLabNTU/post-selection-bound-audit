"""P06 29K. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[4]
pins={
 "C6400": [
  "cl_mainline_coord_resume_20261226/takeover/P06_P09_ORIGIN_29K.md",
  "1c499e9671f60f26cbda58f5e810cf26cc6a15fb1a7e8a86b7d69baaf863976d"
 ],
 "C6401": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_P09_ORIGIN_29K.txt",
  "e5e12d6a1463b42bc95a655ee35fb5fa426c2d38b76dc8d2e177b03efeb1379b"
 ],
 "C4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C6402": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/HANDOFF_P06_29J.md",
  "ec926f50191aeb736cdf75e31973bfa66388add07952360fd0ebfca47bd2f020"
 ],
 "C6403": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/CLAIMS_HANDOFF_P06_29J.txt",
  "df95837a5e023deebe1437d403eaae5ad749f98b2f0dad8ca8e228439f972f38"
 ],
 "C6000": [
  "cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md",
  "ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb"
 ],
 "C6001": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_VOLUME_ORDER_29J.txt",
  "5c67993fa75a14c38ccf133d303d67e98d26d2c5697839b6c9e444b12a961263"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_29k.txt').open('x',encoding='utf-8') as out:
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
    order=pair('C6400','C6401')
    me()
    log('BEGIN ORDER')
    for i,v in enumerate(order,1):log(i,v)
    log('END ORDER')
    pair('C6402','C6403')
    pair('C6000','C6001')
    raw('C4038')
    eq('received',len(pins),7)
    me()
    log('RESULT: PASS')
print('29K, 7 PC sources, 3 pairs only.')
