from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[16]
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
 "5100": [
  "cl_mainline_coord_resume_20261226/takeover/JOINT_LIVE_SOURCES_29Q.md",
  "2e20834dc08c465aca24c6e27d41f02a0069e8e487cd42c1c3ce0bdf0ebb8d0a"
 ],
 "5101": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_JOINT_LIVE_SOURCES_29Q.txt",
  "5d4bdfad336777bc3bd0b7358338c99504296f9bc6f690327721d8748d7f3f22"
 ],
 "5127": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/HANDOFF_LIVE_Q2.md",
  "ca21d1bd6cb04147fe500f03ca8f5b20d944da75040fb66d42319dc28ab954e4"
 ],
 "5128": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/CLAIMS_HANDOFF_LIVE_Q2.txt",
  "d849f9866e46bba27fb3167311a4f52aa6f0bc2bc6d61c7a58246173374b758f"
 ],
 "5130": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_ASSEMBLY_29Q.md",
  "dc1a3ca99df1510bb4f46e10c0ae3f44efb33641c4209ec1e770deaec375e2ee"
 ],
 "5131": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_ASSEMBLY_29Q.txt",
  "e99287d880c67f0daf88fd670ed5f37889dd53e40a9150ad737822e189188af9"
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
order=pair(T/ref['5130'][0],ref['5130'][1],ref['5131'][1])
for i in (5127,5100):
    pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(i+1)][1])
raw(7012)
for l in raw(7013):
    if l.strip():
        name,h=l.split()
        if name in ('research-core','research-analysis'):
            read(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md',h)
for n,l in enumerate(order,1):
    if ' | sha | ' in l or not l.startswith(('3. ','4. ')):print(n,l)
print('RESULT: PASS')
