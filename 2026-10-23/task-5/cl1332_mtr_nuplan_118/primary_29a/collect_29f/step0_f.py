"""P06 29F, only assigned PC sources. No references followed."""
from pathlib import Path
import sys,hashlib,json,re
W=Path(__file__).resolve().parent
T=W.parents[2]
P=T/'cl1332_mtr_nuplan_118'
D=P/'exec/dev0607_gate26_pc01'
pins={
 "C4600": [
  "cl_mainline_coord_resume_20261226/takeover/P06_ADMIN_COLLECTION_PREP_29F.md",
  "61b5e189305284777a2b089acd07997b26b65addff2725dfb70e1f908de46e38"
 ],
 "C4601": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_ADMIN_COLLECTION_PREP_29F.txt",
  "eecc091abdb6aeb0612fbd82bae1a872ad199d61dd260ed01a23923548849ecb"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C4602": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/HANDOFF_P06_29D.md",
  "5620de81c765cc74caf3a6b9c0c3a959c4e35e73385ee9c5e478234064b7ab75"
 ],
 "C4603": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/CLAIMS_HANDOFF_P06_29D.txt",
  "55a96cc90dccd92442526eff11742531458ba50a65be46534f7e4dc21c745668"
 ],
 "C4412": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/DELTA_AND_INPUTS_P06_29D.txt",
  "594bde4960a9dd06c23ca9c9c099dcfb7038a357362da4de2149fce59ebcffd5"
 ],
 "C4406": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/ADMIN06_29D.in.json",
  "0c41ca60f6986ca5ac20a2c48c64eb17913abc895096ce0a41030d09849f47a6"
 ],
 "C4407": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py",
  "6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"
 ],
 "C3201": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
  "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
 ],
 "C3323": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json",
  "8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"
 ],
 "C27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "Core": [
  "C:/Users/12254/.codex/skills/research-core/SKILL.md",
  "2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
 ],
 "Analysis": [
  "C:/Users/12254/.codex/skills/research-analysis/SKILL.md",
  "c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_f.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def read(k):
        path,pin=pins[k]
        f=T/path
        eq(k+' exists',f.is_file(),True)
        b=f.read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b.decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=read(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return read(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    order=pair('C4600','C4601')
    me()
    for key in ('C1800','C27','Core','Analysis'):read(key)
    pair('C4602','C4603')
    for key in ('C4412','C4406','C4407','C3201','C3323'):read(key)
    for i in (4,6,7,8):log('order',i,order[i-1])
    log('Ten designated materials plus release and both skills. No historical run log, measurement or linked data file.')
    me()
print('P06 29F PC step zero')
