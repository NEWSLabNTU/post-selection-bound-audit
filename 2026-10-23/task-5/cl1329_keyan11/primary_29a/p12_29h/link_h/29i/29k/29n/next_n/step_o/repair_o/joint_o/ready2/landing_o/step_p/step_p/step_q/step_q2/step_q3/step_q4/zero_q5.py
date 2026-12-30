from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[18]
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
 "5184": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/HANDOFF_Q4.md",
  "c9d22143b72f302f81621681873ec95c55d5d160ed2594c2b3b6d94539a9eb17"
 ],
 "5185": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/CLAIMS_HANDOFF_Q4.txt",
  "dbcef21392bfba60a21c6ce26cda88b56ba4218ba0a072ee02d89a3851ce1b8f"
 ],
 "5187": [
  "cl_mainline_coord_resume_20261226/takeover/P12_CALL_FIX_29Q5.md",
  "6d0ca2a492a3561186763e9d3ab81a81d1d484f99334a4ed5b591de4a58208ce"
 ],
 "5188": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_CALL_FIX_29Q5.txt",
  "3e8612965c34cdca2fb227c416d2951e0e936d7fa96e7d687addc16db32ccb29"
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
order=pair(T/ref['5187'][0],ref['5187'][1],ref['5188'][1])
pair(T/ref['5184'][0],ref['5184'][1],ref['5185'][1])
for n,l in enumerate(order,1):
    if not l.startswith(('2. ','3. ','4. ','5. ')):print(n,l)
for l in raw(7013):
    if l.strip():
        name,h=l.split()
        if name in ('research-core','research-analysis'):
            read(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md',h)
raw(7012)
print('RESULT: PASS')
