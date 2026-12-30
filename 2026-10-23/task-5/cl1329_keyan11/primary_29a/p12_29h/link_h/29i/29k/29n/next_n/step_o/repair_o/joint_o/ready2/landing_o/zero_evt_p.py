from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[12]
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
 "27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "4700": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_CONTACT_29P.md",
  "dda09333b57c1af86d934317f0d4e930d5737d432f5acce12ef778d0e31c4cd7"
 ],
 "4701": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_CONTACT_29P.txt",
  "1820c8d0fe00e5294b06ea175ffa328175cd789737fb441bf3e768315898789a"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
order=pair(T/ref['4700'][0],ref['4700'][1],ref['4701'][1])
print('order')
for n,v in enumerate(order,1):
    if n<=4 or v.startswith('1. ') or ' | sha | ' in v: print(n,v)
print('discipline')
print('\n'.join(raw(1800)))
for line in raw(27):
    if line.strip():
        name,h=line.split()
        if name in ('research-core','research-analysis'):
            print('skill',name)
            print('\n'.join(read(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md',h)))
print('RESULT: PASS')
