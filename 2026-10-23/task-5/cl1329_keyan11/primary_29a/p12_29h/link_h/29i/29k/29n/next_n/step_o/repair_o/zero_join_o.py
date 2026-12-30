from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[9]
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
 "4550": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/HANDOFF_REPAIR_O.md",
  "4aab07d27a7a5af9f0dd838b059e2074310066d51de73b49f919953fd26d437c"
 ],
 "4551": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/CLAIMS_HANDOFF_REPAIR_O.txt",
  "1587099e31b63243324314d94ca5a3d4c98efd84f60252acec463f6e3444b9b8"
 ],
 "4553": [
  "cl_mainline_coord_resume_20261226/takeover/P09_JOIN_P12_ADMISSION_29O.md",
  "941485d5b9cf1d1cd0bb1289a1d9fdc15f8cce89b130094b708f9514cb365005"
 ],
 "4554": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_JOIN_P12_ADMISSION_29O.txt",
  "992c8d2e157851982a181418b91a7a8082ac34987cab62de03da721daf97c81a"
 ],
 "4555": [
  "cl_mainline_coord_resume_20261226/takeover/P12_EFFECTIVE_SPACE_29O.md",
  "2fdfe9997728743e55a8d17cfa358adf5c252551effb40b9ddb9331c22216ee8"
 ],
 "4556": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_EFFECTIVE_SPACE_29O.txt",
  "1e2ef38c1f808f47d06130a18de23dc527672c1d4a5c9616b36ab98b884047f2"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def bound(i):return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(i+1)][1])
orders=[bound(i) for i in (4553,4555)]
bound(4550)
read(T/'cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md','32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd')
for line in read(T/'cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv','36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b'):
    if line.strip():
        name,h=line.split()
        if name in ('research-core','research-analysis'):
            read(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md',h)
for body in orders:
    print('order')
    for i,v in enumerate(body,1):print(i,v)
print('RESULT: PASS')
