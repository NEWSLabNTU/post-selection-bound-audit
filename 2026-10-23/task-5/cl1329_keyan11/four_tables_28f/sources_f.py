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
doc=pair(A/'DISPATCH_WOMD_THREE_TABLE2_FIRST_28F.md','4d069a5968a7f58de35e1a18e2ab23591366c299b9ca9fceac78a2e455330bb3','14eb84908ab5e3e63e2369c026f2e23fbdef8b3ae21fe254de55abadef12c05f')
answer=read(A/'records/owner_28f.json','947183d2919a669331708eecce794cccff6ec1ef452a0b7126c624422a431f5b')
for key,h in [('research-core','2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2'),('research-analysis','c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f')]:
    read(Path.home()/'.codex/skills'/key/'SKILL.md',h)
read(T/'cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md','32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd')
ref={int(l.split(' | ')[0][1:]):l.split(' | ')[2:] for l in doc if l.startswith('C') and ' | sha | ' in l}
def prior(k):
    p,h=ref[k]
    return read(T/p[3:],h)
for i,j in [(735,736),(737,738),(716,717)]:
    rec=prior(j)
    ck('tail',rec[-1],'RESULT: PASS')
    ck('binding',rec[1],'draft sha256 after fill: '+ref[i][1])
    prior(i)
for i in [730,731,739,590,614,690,704,27]:
    prior(i)
for p,h in [('commit_gate.py','784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb'),
            ('review_rules.py','1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505')]:
    read(T/'cl958_reviewer_tools_v6/r3'/p,h)
print('RESULT: PASS')
