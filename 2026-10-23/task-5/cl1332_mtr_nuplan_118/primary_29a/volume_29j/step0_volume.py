"""P06 29J. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[2]
pins={
 "C6000": [
  "cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md",
  "ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb"
 ],
 "C6001": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_VOLUME_ORDER_29J.txt",
  "5c67993fa75a14c38ccf133d303d67e98d26d2c5697839b6c9e444b12a961263"
 ],
 "C6002": [
  "cl_mainline_coord_resume_20261226/takeover/budget29j/desk29j.py",
  "c1267faba86d53bfd94a4329b47151b268800eb42712d506a2ba9304651a6bad"
 ],
 "C6003": [
  "cl_mainline_coord_resume_20261226/takeover/budget29j/check29j.py",
  "1301ad62dc1cd87c3f8fd40ff18254a975ac5d45eadffbd712672c969cf452f4"
 ],
 "C6004": [
  "cl_mainline_coord_resume_20261226/takeover/budget29j/records/first.txt",
  "15cdd387c2f423770e021a11f91abe3b0ad7db173239243d8a446cffeeaf5923"
 ],
 "C6005": [
  "cl_mainline_coord_resume_20261226/takeover/budget29j/records/desk.diff",
  "406e3741ab35c892e8c62e443b69c86dba1616c79e6dffb95b943f78237686a9"
 ],
 "C6006": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/HANDOFF_P06_OUTER_29I.md",
  "6c3be62c02e6a6b35e78032cf9af048dd11079d8763afe725b6e976fee9fc51d"
 ],
 "C6007": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/CLAIMS_HANDOFF_P06_OUTER_29I.txt",
  "114c8cb451922e7f8fb175e112209660efefbc08ece255d0964eb4c43d50cc20"
 ],
 "C4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_volume.txt').open('x',encoding='utf-8') as out:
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
    order=pair('C6000','C6001')
    me()
    log('issued')
    for n,t in enumerate(order,1):log(n,t)
    pair('C6006','C6007')
    for k in ['C1800','C4038','C6002','C6003','C6004','C6005']:raw(k)
    log('ten assigned files, post-fill checks. No operational invocation.')
    me()
    log('RESULT: PASS')
print("29J local. Initial receipt and ten references only.")
