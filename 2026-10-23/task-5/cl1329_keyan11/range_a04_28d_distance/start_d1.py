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
doc=pair(A/'DISPATCH_A04_DISTANCE_28D_01.md','bd4336b4092e134a61fb5512687f79da2f7a8b7f864d71959eeaf82218e3718b','8cf7dd912387ddc0e18156aaff4675508827da4fddba0b287a20fc7b5e382317')
answer=read(A/'records/distance_question_reply_28d.json','a3b352a7857272eab940dbd6fcff495e54d83d3702fa54451ca90580829bf799')
for key,h in [('research-core','2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2'),('research-analysis','c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f')]:
    read(Path.home()/'.codex/skills'/key/'SKILL.md',h)
read(T/'cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md','32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd')
for i,s in enumerate(doc,1):print(i,s)
for i,s in enumerate(answer,1):print('reply',i,s)
print('RESULT: PASS')
