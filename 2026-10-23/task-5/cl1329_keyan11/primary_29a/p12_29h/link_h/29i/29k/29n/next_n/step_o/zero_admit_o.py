from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[8]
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
v=pair(T/'cl_mainline_coord_resume_20261226/takeover/P12_ND_AND_ADMISSION_29O.md','b66844944ecf7ecda859e0f6bbb09dff5cfb5a39027e583facd1620907164243','dfa728a0007b6c92ee4a1b2e513e30c6e5916024af54d2ceb114e4e57cb29abd')
read(T/'cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md','32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd')
for line in read(T/'cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv','36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b'):
    if line.strip():
        name,h=line.split()
        if name in ('research-core','research-analysis'):
            read(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md',h)
print('order')
for i,s in enumerate(v,1):
    if s.startswith('```claims'):break
    print(i,s)
print('RESULT: PASS')

for s in v:
    if ' | sha | ' in s:print('source',s)
