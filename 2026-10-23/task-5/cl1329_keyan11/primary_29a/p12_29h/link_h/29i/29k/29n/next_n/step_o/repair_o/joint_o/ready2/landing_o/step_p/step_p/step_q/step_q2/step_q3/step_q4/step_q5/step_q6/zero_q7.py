from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[20]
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
 "5242": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/HANDOFF_Q6.md",
  "bff0094201e1d3d85dc9676f21acb45458fb594133c4dcbc83f792afdfdb8346"
 ],
 "5243": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/CLAIMS_HANDOFF_Q6.txt",
  "909e08eb0f926599a85adb75af6a862565c69721c1b70c48da4ea20459fc919d"
 ],
 "5245": [
  "cl_mainline_coord_resume_20261226/takeover/ND_SCOPE_29Q7.md",
  "b6fd7a19c62a1907dc66bf99680482bcb2526cedee9689249b05e88ddea778fe"
 ],
 "5246": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_SCOPE_29Q7.txt",
  "8530a4117b5500d4c098e38b74d740cef889477ea6c436649ef68e15eaeb90e6"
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
order=pair(T/ref['5245'][0],ref['5245'][1],ref['5246'][1])
pair(T/ref['5242'][0],ref['5242'][1],ref['5243'][1])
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
