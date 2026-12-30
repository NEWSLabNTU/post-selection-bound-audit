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

new=pair(A/'DISPATCH_COMMON_FOUR_R16_STUDENT_OWNER_28C.md','12fcd8130428de0227e75764ced5c0f2fe7cc0698815d3644dad10407ea7174d','b363e19dac743b8636aa6e1ed9826af70551a0a60ea040253d9d56ca1a0e8a51')
old=pair(A/'DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md','a679403f5a95b31c87cacac6df2f817b55d58bb0f93e7ecf4e0e1a072406e17b','6f86d153b9863742abc0a16bd24df571361928c950e37106b2e0189234b25b1f')
own=read(A/'records/owner_student28c.json','adab2c06d40894fcbafee094fbebea9d6fa01a2a7df4236568082bbe9446245a')
read(T/'cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md','32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd')
for k,h in [('research-core','2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2'),('research-analysis','c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f')]:
    read(Path.home()/'.codex/skills'/k/'SKILL.md',h)
for i,l in enumerate(new,1): print(i,l)
print('prior',old[9])
for i,l in enumerate(own,1):print('answer',i,l)
print('RESULT: PASS')
