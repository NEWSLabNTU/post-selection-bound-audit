from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[19]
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
 "5215": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/HANDOFF_Q5.md",
  "bd02d3ceae7aa8eb85ca6a7af44c27f6b5ce4c3175b9efbb44d7338df4d81e37"
 ],
 "5216": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/CLAIMS_HANDOFF_Q5.txt",
  "f8a7d2167da300d8779d91787a05aefa4320f17e0fef5a44ef6a15bcf6176d6d"
 ],
 "5218": [
  "cl_mainline_coord_resume_20261226/takeover/P12_REAL_ADMISSION_29Q6.md",
  "679d4c2eff3d9b8758260ade3ddd281efc297514fe62a1ff7ef93f948017282b"
 ],
 "5219": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_REAL_ADMISSION_29Q6.txt",
  "d35677d98b5b404fc92fb9844c6811cbb16ed34843f1d6250897d21bdead84b1"
 ],
 "7012": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "7013": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
order=pair(T/ref['5218'][0],ref['5218'][1],ref['5219'][1])
pair(T/ref['5215'][0],ref['5215'][1],ref['5216'][1])
for n,l in enumerate(order,1):
    print(n,l)
for l in raw(7013):
    if l.strip():
        name,h=l.split()
        if name in ('research-core','research-analysis'):
            lines=read(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md',h)
            print('skill',name,len(lines))
            for n,line in enumerate(lines,1):print(name,n,line)
for n,line in enumerate(raw(7012),1):print('v4',n,line)
print('RESULT: PASS')
