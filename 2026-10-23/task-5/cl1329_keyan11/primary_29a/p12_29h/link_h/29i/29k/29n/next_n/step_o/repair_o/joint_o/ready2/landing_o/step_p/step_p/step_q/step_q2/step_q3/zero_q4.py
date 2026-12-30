from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[17]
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
 "5161": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/HANDOFF_Q3.md",
  "499fd6399e381d31a4ec3420a7549c5bf1655f8285af08632acdc1dd356046e7"
 ],
 "5162": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/CLAIMS_HANDOFF_Q3.txt",
  "551d10cf9fe419c4e0a68a3cde380f821cd189f60518c886cb170a6615cbcabb"
 ],
 "5164": [
  "cl_mainline_coord_resume_20261226/takeover/JOIN_AND_ISSUE_29Q4_r2.md",
  "705e7e738491f79a0fadd573c05c9602c3d0eceb1bb743a84780d3db2bb64fb3"
 ],
 "5165": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_JOIN_AND_ISSUE_29Q4_r2.txt",
  "2630368c107fe5fd2e72543a049cfe0f9d8a4c74c7045459117fcc3dab899cc1"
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
order=pair(T/ref['5164'][0],ref['5164'][1],ref['5165'][1])
pair(T/ref['5161'][0],ref['5161'][1],ref['5162'][1])
for n,l in enumerate(order,1):
    if not l.startswith(('1. ','3. ','4. ','5. ')):print(n,l)
for l in raw(7013):
    if l.strip():
        name,h=l.split()
        if name in ('research-core','research-analysis'):
            lines=read(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md',h)
            for n,s in enumerate(lines,1):print(name,n,s)
for n,s in enumerate(raw(7012),1):print('v4',n,s)
print('RESULT: PASS')
