from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[13]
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
 "4721": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/HANDOFF_P.md",
  "35c3ba7633f03666add5d7914e476570b5b3d9c5f9df0e3acdfb7e255d79574e"
 ],
 "4722": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/CLAIMS_HANDOFF_P.txt",
  "e91060a749da5c0b4e447584743b41e762edf649e780a9d92803eb80b838be9f"
 ],
 "4724": [
  "cl_mainline_coord_resume_20261226/takeover/P12_OWNER_BRIDGES_29P.md",
  "15d6a2cce79f856bc4a62ce01a7e1d46edc5a45141c2f851db9a09cce0cd4fa6"
 ],
 "4725": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_OWNER_BRIDGES_29P.txt",
  "b6692fb2bcdb4d82bfa92328d0d2fe6741cac17a51800018a7cb9af2f9d18d38"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
order=pair(T/ref['4724'][0],ref['4724'][1],ref['4725'][1])
pair(T/ref['4721'][0],ref['4721'][1],ref['4722'][1])
raw(1800)
for l in raw(27):
    if l.strip():
        name,h=l.split()
        if name in ('research-core','research-analysis'):
            read(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md',h)
for n,l in enumerate(order,1):
    if n<=4 or l.startswith('3. ') or ' | sha | ' in l: print(n,l)
print('RESULT: PASS')
