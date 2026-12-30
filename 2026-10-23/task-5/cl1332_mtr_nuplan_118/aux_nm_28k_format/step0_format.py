"""28K format. Only the assigned documents. Do not follow any source references."""
from pathlib import Path
import hashlib,sys,json
W=Path(__file__).resolve().parent
T=W.parents[1]
pins={
 "C4000": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_N10_FORMAT_28K.md",
  "7cce5281aaa1987a0c3166c20433dd3794f1444181fdfd0ad159177e9dbcf84c"
 ],
 "C4001": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_N10_FORMAT_28K.txt",
  "cd6414a4f1ee70b70b137a9492c8a7ade552ae4fb334ca6dec277bfc6dff1340"
 ],
 "C3770": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_ONE_PASS_AND_SEPARATE_RECEIPTS_28K.md",
  "48bf9338a01895eaa76919d51a688041c62e47113d912d174bc5ee71090e13ed"
 ],
 "C3771": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_ONE_PASS_AND_SEPARATE_RECEIPTS_28K.txt",
  "ea3e3c3fe5ab5655b29f939c20b1d88bd60d96900e46bd08a0167f55235f800c"
 ],
 "C4002": [
  "cl_mainline_coord_resume_20261226/takeover/records/nmk_interface_28k.json",
  "c1c007a4144f15a0fec8fbe81904771d50f9dc849eef66888dff07c75133a2ed"
 ],
 "C27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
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
with (W/'records/step0_format.txt').open('x',encoding='utf-8') as out:
    def eq(k,a,b):
        print(k,'observed',a,'expected',b,file=out,flush=True)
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
    first=pair('C4000','C4001')
    eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    for k in ('C27','C1800','Core','Analysis'):read(k)
    pair('C3770','C3771')
    obs=read('C4002')
    print('Assigned administrative reference: field names only',list(json.loads('\n'.join(obs)))[:15] if obs and obs[0].lstrip().startswith('{') else 'other format',file=out)
    eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    print('Five named files, release, v4 and skills. No nested sources.',file=out)
    for i,l in enumerate(first,1):
        if l.startswith('```claims'):break
        print('order',i,l,file=out)
print('28K format step zero')
