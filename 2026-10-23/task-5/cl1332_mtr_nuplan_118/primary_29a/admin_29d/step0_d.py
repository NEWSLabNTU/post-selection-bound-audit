"""P06 29D, only assigned PC sources. No references followed."""
from pathlib import Path
import sys,hashlib,json,re
W=Path(__file__).resolve().parent
T=W.parents[2]
P=T/'cl1332_mtr_nuplan_118'
D=P/'exec/dev0607_gate26_pc01'
pins={
 "C4400": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_FOLLOW_ON_29D.md",
  "cc7deb3fff338cfb0c22d0c5b7ca625222d39a9467ae3739d15739f868e6eed8"
 ],
 "C4401": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_FOLLOW_ON_29D.txt",
  "995b87fc071b56f24b37029e44e51b660beede7225663a572f147649a5056e35"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C4100": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29A_r2.md",
  "d5788d007b0b955e3d9a17f0a227756a953775b36fa56bc6d57e5adcd61e3046"
 ],
 "C4101": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PRIMARY_29A_r2.txt",
  "1e8196367396bbd05c68aea7dbcb173582408106352bd265b34d5e9faf046a5c"
 ],
 "C4402": [
  "cl1332_mtr_nuplan_118/primary_29a/HANDOFF_P06_29A_r2.md",
  "35d4a3ff6d1cf6180cd3340abe6f0b7c9574217f5dcbb8abb93e1479a4896100"
 ],
 "C4403": [
  "cl1332_mtr_nuplan_118/primary_29a/CLAIMS_HANDOFF_P06_29A_r2.txt",
  "4fd8d9d70d7102f1efdec3845c3fa736af9a5372f05656654ac35c49db47321d"
 ],
 "C3036": [
  "cl_mainline_coord_resume_20261226/takeover/REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md",
  "048de991e8d033d5e460228bf35fa06b0622c6e71bd6592665260592452277b0"
 ],
 "C3037": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.txt",
  "3b23e850b783b006c5d2518db0e2affba70eab80983f7eb0b392f1b4b5ede1ad"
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
with (W/'records/step0_d.txt').open('x',encoding='utf-8') as out:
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
    order=pair('C4400','C4401')
    me()
    for key in ('C1800','C27','Core','Analysis'):read(key)
    pair('C4100','C4101')
    pair('C4402','C4403')
    pair('C3036','C3037')
    for i in (4,8):log('scope',i,order[i-1])
    log('Eight designated files, existing review companion, release 07 and both skills. No other references followed.')
    me()
print('29D PC step zero')
