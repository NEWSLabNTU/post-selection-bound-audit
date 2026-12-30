from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[5]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "3202": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "3203": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "3238": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md",
  "f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"
 ],
 "3244": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md",
  "7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"
 ],
 "3245": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md",
  "5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"
 ],
 "3297": [
  "C:/Users/12254/.codex/skills/research-core/SKILL.md",
  "2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
 ],
 "3298": [
  "C:/Users/12254/.codex/skills/research-analysis/SKILL.md",
  "c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
 ],
 "3420": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py",
  "ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e"
 ],
 "3437": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/HANDOFF_SUP_OPEN.md",
  "9a5c8e4998f2eaf6c33c9c48241c20c6a5525538bfaaf92ffd5b957a7ba2a473"
 ],
 "3438": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/CLAIMS_HANDOFF_SUP_OPEN.txt",
  "9aef29a6b9d10b82ff2fd806b15212c6e284f00ee84b3902a04a8c5dfc710428"
 ],
 "3440": [
  "cl_mainline_coord_resume_20261226/takeover/P12_PER_CELL_29J_r3.md",
  "4304ce4fb78103de7761f95b12bdb7ac6ffa235e7bf4ca9e02f3777006562bfd"
 ],
 "3441": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_PER_CELL_29J_r3.txt",
  "c0d8903e9b139a714a6d20b1002cd610d5e7c508a1bbe6383fbde92048e04437"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)

for i in (3440,3202,3203,3297,3298,3420,3437,3238,3244,3245):
    lines=doc(i) if i in (3440,3437) else raw(i)
    if i in (3420,3437,3203):continue
    for j,line in enumerate(lines,1):
        if i in (3238,3244,3245) and line.startswith('```claims'):break
        if i in (3238,3244,3245) and ' | sha | ' in line:continue
        print(i,j,line)
print('RESULT: PASS')
