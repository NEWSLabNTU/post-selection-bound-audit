from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[21]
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
 "5245": [
  "cl_mainline_coord_resume_20261226/takeover/ND_SCOPE_29Q7.md",
  "b6fd7a19c62a1907dc66bf99680482bcb2526cedee9689249b05e88ddea778fe"
 ],
 "5246": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_SCOPE_29Q7.txt",
  "8530a4117b5500d4c098e38b74d740cef889477ea6c436649ef68e15eaeb90e6"
 ],
 "5249": [
  "cl_mainline_coord_resume_20261226/takeover/ND_BOOK_29Q7.md",
  "ce1508f4891cdc741e46d3f03c46a1dc489725e7f3782c6bfe372b2989bc1d6a"
 ],
 "5250": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_BOOK_29Q7.txt",
  "896be7444a970417dd073fc45a89e3b101b1e5f12c0f6d5b12c75aa8654415e6"
 ],
 "5261": [
  "cl_mainline_coord_resume_20261226/takeover/ND_TWO_BYTES_29Q7.md",
  "70b613aa07fa3ff39f68102b1f68d9b0d23225ddef08d8e6929a04ec4ace2156"
 ],
 "5262": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_TWO_BYTES_29Q7.txt",
  "b42696868548f590e88d0c93a72e0ced583cda7561a59e19ec9fba7774edc274"
 ],
 "5279": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/HANDOFF_Q7.md",
  "fcf9ebc0e08a9b19d65a321ffa4c18bf1ef6bfd552ed62e7f4e641ed31acf6d0"
 ],
 "5280": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/CLAIMS_HANDOFF_Q7.txt",
  "804b9d08d9251b9d7d3f5a4c36a2b70a928ca20a69b9c1fa82d4b3e9fd24314f"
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
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])
for i,j in ((5245,5246),(5249,5250),(5261,5262),(5279,5280)):
    lines=verified(i,j)
    for n,s in enumerate(lines,1):
        if ' | sha | ' in s: print('ref',i,s)
        elif i==5279: print('prior',n,s)
for line in raw(7013):
    if line.strip():
        name,h=line.split()
        if name in ('research-core','research-analysis'):
            doc=read(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md',h)
            print('skill',name,len(doc))
            for n,s in enumerate(doc,1):print(name,n,s)
for n,s in enumerate(raw(7012),1):print('v4',n,s)
print('No time extension or authority supplied. Earlier record only.')
print('RESULT: PASS')
