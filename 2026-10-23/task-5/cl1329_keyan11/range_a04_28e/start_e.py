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
fix=pair(A/'ENGINEERING_RESUME_PC_WRITER_28E.md','5f2ff8816dde86efa6092f1a32fe1edb5ef3c8c5f3823fc43aed0c21287df98b','5fce38619e110890914b9e141a2e1ef31f8936d0c084b3a9a8f95015da14da54')
doc=pair(A/'DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md','bb0ef784a45d06cd6e2009f9cd1217809023ba74416f712afd366e682cc82b7f','74570f8737dd50f7b5297316418d0a5ba6ad38dd620e61bbb76a54946101e7a4')
read(A/'records/pc_writer_stop_28e.json','44c35529051714f1d610e9e32859b78860cf2870c2ea5b19527659dd41ef8391')
answer=read(A/'records/owner_28e.json','ba7a10376cba9fe000901bf6dd950619cbf56454c770175af843183f7c8d0d12')
for i,s in enumerate(fix,1):print('resume',i,s)
for key,h in [('research-core','2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2'),('research-analysis','c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f')]:
    read(Path.home()/'.codex/skills'/key/'SKILL.md',h)
read(T/'cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md','32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd')
for i,s in enumerate(doc,1):print(i,s)
for i,s in enumerate(answer,1):print('reply',i,s)
print('RESULT: PASS')
