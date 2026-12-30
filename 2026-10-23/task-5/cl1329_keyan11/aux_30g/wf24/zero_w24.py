from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name+' bound',hashlib.sha256(b).hexdigest()==h,True)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "5390": [
  "cl_mainline_coord_resume_20261226/takeover/PARALLEL_PORTS_30D.md",
  "5ac34154d9ed0e189717122d6ef3ccf85102249b9043ca99eb94a915445249c4"
 ],
 "5391": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PARALLEL_PORTS_30D.txt",
  "3e3ee0cb95342d1a697f16ec08b93f393599748aedeafe167ed17fb991cc99bd"
 ],
 "5412": [
  "cl1329_keyan11/aux_30d/HANDOFF_D.md",
  "0f76c9ae0ae31433064b3e3567fb40553af45f771c70e8926b83f4e2ad15b48e"
 ],
 "5413": [
  "cl1329_keyan11/aux_30d/CLAIMS_HANDOFF_D.txt",
  "49586bcca1da87de2d74f9c04b0d48e202caf64fdfe26ae995391f53dd28c76a"
 ],
 "7012": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "7013": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "7822": [
  "cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/HANDOFF_WF_Q5.md",
  "54662feae678def5e7a2fdf465eebceae7759a495eb97c227588482d37f1fead"
 ],
 "7823": [
  "cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/CLAIMS_HANDOFF_WF_Q5.txt",
  "6025d409997f06a9c678e0c8bfe4b1bcbb971d46f37b82a0c3ee656be23f91e1"
 ],
 "8281": [
  "cl_mainline_coord_resume_20261226/takeover/AUX_NEXT_29Q7.md",
  "9db761439fcf47f4a6c25e135e0c031294374426a0d6af38b0020c03a0c6ea41"
 ],
 "8282": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_AUX_NEXT_29Q7.txt",
  "cccb9a09dfe81d22c6432de0bebb1e795ddc8662a443af06ab4a6743c76aa658"
 ],
 "8283": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_A24_29M.md",
  "2215d352981dd56acc08794e5ec4203ce599861f6a221383a6ed15f87d016d27"
 ],
 "8284": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_A24_29M.txt",
  "48fbedf4fba0b85f6bf272e79822a31501813c034225a775cea36aa6e22ad7d4"
 ],
 "8651": [
  "cl1329_keyan11/aux_29m_a24/HANDOFF_A24_M.md",
  "e9ed5cfb75d9502a4740c933949877f8c113f281cf3df546bf6155b579ff5cf3"
 ],
 "8652": [
  "cl1329_keyan11/aux_29m_a24/CLAIMS_HANDOFF_A24_M.txt",
  "01463685cfd687df74d4c5eba85b52d5ce6a5b1c6fa75e6a3b3c279ca4aa6a77"
 ],
 "9000": [
  "cl_mainline_coord_resume_20261226/takeover/AUX_PRODUCE_30G.md",
  "5d172ca573dbc1c7c14170ffbf7a356df3fed799c2f9ec563368c926419157d2"
 ],
 "9001": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_AUX_PRODUCE_30G.txt",
  "2a5df3c665901e83827e9af412ed010c97eed5dc6beb7fed3c61b53d155bf008"
 ],
 "9075": [
  "cl1329_keyan11/aux_30g/HANDOFF_30G.md",
  "9454234e40fac493d634f1a6d3c6d9744c4ea6758cd9dd11de0276d9412c3f77"
 ],
 "9076": [
  "cl1329_keyan11/aux_30g/CLAIMS_HANDOFF_30G.txt",
  "a9e86e0cffaeb74cd408a710540f9328cc5c40d9c58d8b227559493d3a057cba"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])

import re
def clean(s):
    return re.sub(r'(?i)\b[a-f0-9]{24,}\b|(?:[A-Za-z]:[\\/]|/(?:home|mnt|root|opt|srv|var|tmp|scratch|data)/)\S+|(?:[a-z0-9_.\-]+[\\/]){3,}[\w./\\\-]+','<held>',s)
def cites(doc):
    return {int(v[0][1:]):[v[2].replace(chr(92),'/').removeprefix('T5/'),v[3]] for l in doc if ' | sha | ' in l and l.startswith('C') for v in [l.split(' | ')]}
def install(i,pair):
    ref[str(i)]=pair
    print('bind',i,pair[0],pair[1])
def desc(i,doc,show=lambda s:True):
    for n,l in enumerate(doc,1):
        if l.startswith(chr(96)*3+'claims'):break
        if l and show(l):print('note',i,n,clean(l))
    print('pointers',i,[(k,Path(p).name) for k,(p,h) in cites(doc).items() if p.endswith(('.md','.py','.tsv','.sh','.ps1'))])

def local(i,p):
    ck('named '+p.name,p.is_file(),True)
    install(i,[p.relative_to(T).as_posix(),hashlib.sha256(p.read_bytes()).hexdigest()])
def line(i,n,l):print('line',i,n,clean(l)[:390])
def view(i,pattern='',start=1,stop=5000):
    for n,l in enumerate(raw(i),1):
        if n>=start and n<=stop and l.strip() and re.search(pattern,l):line(i,n,l)

d=verified(8283,8284)
for l in raw(7012):print('discipline',l)
for row in raw(7013):
    if not row.strip():continue
    key,pin=row.split()
    if key in ('research-core','research-analysis'):
        read(Path('C:/Users/12254/.codex/skills')/key/'SKILL.md',pin)
        print('version',key,pin)
desc(8283,d)
for i,j in [(9000,9001),(5390,5391),(8281,8282),(7822,7823),(8651,8652),(5412,5413),(9075,9076)]:
    handoff=verified(i,j)
    if i==7822:desc(i,handoff)
    elif i==9075:print('prior return',i,clean(handoff[0]))
    else:desc(i,handoff,lambda l: 'A24' in l or 'Wayformer' in l or '分片' in l)
print('RESULT: PASS')
