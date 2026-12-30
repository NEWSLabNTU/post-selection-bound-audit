from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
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
 "2900": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29A_r2.md",
  "d5788d007b0b955e3d9a17f0a227756a953775b36fa56bc6d57e5adcd61e3046"
 ],
 "2901": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PRIMARY_29A_r2.txt",
  "1e8196367396bbd05c68aea7dbcb173582408106352bd265b34d5e9faf046a5c"
 ],
 "2902": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "2903": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md",
  "a679403f5a95b31c87cacac6df2f817b55d58bb0f93e7ecf4e0e1a072406e17b"
 ],
 "2904": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_COMMON_FOUR_R16_STUDENT_OWNER_28C.md",
  "12fcd8130428de0227e75764ced5c0f2fe7cc0698815d3644dad10407ea7174d"
 ],
 "2905": [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_STUDENT_AND_AUX_28C.md",
  "a2d34fd0f0811bbeeb856e3ebdc9d4ab760c3852f95d787fa771aa0dbf172f73"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
for i in (2900,2902,2903,2904,2905):
    lines=doc(i) if i==2900 else raw(i)
    body=True
    for j,s in enumerate(lines,1):
        if s.startswith(chr(96)*3+'claims'):body=False
        if body and (i!=2905 or j<=9 or '学生' in s or 'R16' in s or '共用' in s) or not body and ('cl1329_keyan11' in s or 'cl_mainline_second_use_' in s):
            print(i,j,s)
for name,h in [('research-core','2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2'),('research-analysis','c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f')]:
    read(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md',h)
    print('工具',name,h)
print('RESULT: PASS')
