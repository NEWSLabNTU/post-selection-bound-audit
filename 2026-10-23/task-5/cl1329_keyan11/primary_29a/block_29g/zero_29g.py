from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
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
 "181": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md",
  "7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"
 ],
 "183": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md",
  "5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"
 ],
 "2902": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "2988": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/plane_29d.py",
  "2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71"
 ],
 "2998": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/HANDOFF_PLANE_29D_r2.md",
  "5f204999c1a3d9725ae69f523d7a8bd05ac0fab0ffe19c3ff64ae968928ffcad"
 ],
 "2999": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/CLAIMS_HANDOFF_PLANE_29D_r2.txt",
  "2d54dbf791df2a50a6a6a940450e8257d04d52c606ba526630d40cadd021d622"
 ],
 "3000": [
  "cl_mainline_coord_resume_20261226/takeover/P12_BLOCK_PLANE_29G.md",
  "58bb626f676096300d59ed1f81d511c5f8a94eace6d6de61e34ca9aec12820b4"
 ],
 "3001": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_BLOCK_PLANE_29G.txt",
  "5c212218453f318ee2bf093a44b94a2e86d7e26bf80d8c61fcc0be33857be7ea"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
for i in (3000,2902,2998,2988,181,183):
    rows=doc(i) if i in (3000,2998) else raw(i)
    for j,s in enumerate(rows,1):
        if s.startswith(chr(96)*3+'claims'):break
        if i in (3000,2902) or i==2998 and '未覆盖' in s or i==2988 and s.startswith(('def ','class ')) or i==181 and j in (34,38,39,40,47,61,75,76,311,315,320,321,322) or i==183 and (9<=j<=20 or 28<=j<=33):
            print(i,j,s)
for name,h in [('research-core','2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2'),('research-analysis','c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f')]:
    read(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md',h)
    print('工具',name,h)
print('RESULT: PASS')
