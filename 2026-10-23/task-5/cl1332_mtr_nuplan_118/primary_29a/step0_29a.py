"""29A primary only. PC administrative dispatch, v4, named local orders."""
from pathlib import Path
import sys,hashlib
W=Path(__file__).resolve().parent
T=W.parents[1]
pins={
 "C4100": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29A_r2.md",
  "d5788d007b0b955e3d9a17f0a227756a953775b36fa56bc6d57e5adcd61e3046"
 ],
 "C4101": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PRIMARY_29A_r2.txt",
  "1e8196367396bbd05c68aea7dbcb173582408106352bd265b34d5e9faf046a5c"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C3725": [
  "cl_mainline_mtr_nuplan_dev_20261226/GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.md",
  "c7a508bfb2102d0b1266a498b307ffac081aedd20feb4b35eb1c7eea1e80bfc8"
 ],
 "C3734": [
  "cl_mainline_coord_resume_20261226/takeover/PREP_DEV0607_LAST_MILE_PC_20261228.md",
  "60bc493653d346bf954a473aff174759708fbbc5eb8bb0725b829d4ef9ce87c4"
 ],
 "C3726": [
  "cl_mainline_mtr_nuplan_dev_20261226/CLAIMS_GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.txt",
  "5d281853bf7c2570a96423dc22287b3dab3b3278586e5faf5307dae330497292"
 ],
 "C3735": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PREP_DEV0607_LAST_MILE_PC_20261228.txt",
  "35aece53aae8d777165b9fc1c7fd97615489e221b55d839df831c4f0039f245b"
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
(W/'records').mkdir(exist_ok=False)
with (W/'records/step0_29a.txt').open('x',encoding='utf-8') as out:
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
    first=pair('C4100','C4101')
    eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    for k in ('C1800','C27','Core','Analysis'):read(k)
    pair('C3725','C3726')
    pair('C3734','C3735')
    log('Five named inputs, two historical sidecars, release and skills. No linked references.')
    eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    for i,l in enumerate(first,1):
        if l.startswith('```claims'):break
        if i<=5 or 'MTR' in l or '118' in l or '核对' in l or '本机' in l:log('order',i,l)
print('29A PC step zero')
