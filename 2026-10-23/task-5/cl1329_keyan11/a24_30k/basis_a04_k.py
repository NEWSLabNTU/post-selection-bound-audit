from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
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
 "7014": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "7015": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "8483": [
  "cl_mainline_coord_resume_20261226/takeover/AUX_PRODUCE_30G.md",
  "5d172ca573dbc1c7c14170ffbf7a356df3fed799c2f9ec563368c926419157d2"
 ],
 "8484": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_AUX_PRODUCE_30G.txt",
  "2a5df3c665901e83827e9af412ed010c97eed5dc6beb7fed3c61b53d155bf008"
 ],
 "8900": [
  "cl1329_keyan11/aux_30g/HANDOFF_30G.md",
  "9454234e40fac493d634f1a6d3c6d9744c4ea6758cd9dd11de0276d9412c3f77"
 ],
 "8901": [
  "cl1329_keyan11/aux_30g/CLAIMS_HANDOFF_30G.txt",
  "a9e86e0cffaeb74cd408a710540f9328cc5c40d9c58d8b227559493d3a057cba"
 ],
 "8914": [
  "cl_mainline_coord_resume_20261226/takeover/SOURCE_DUTY_30J.md",
  "a950685b98fda44b12f6eef6aa21142e1f5f363fe80179ab92120f2956e82820"
 ],
 "8915": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_SOURCE_DUTY_30J.txt",
  "0ebc16090fc188e880a33549e467c3245fbca7435a89cb8983a05d1a17564692"
 ],
 "8973": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/step_30g/step_30j/read_ab_a04_all_30j.py",
  "d5e76f083409cb4f05fb982a1f0180430fa66795b0e4dec36b528b63ba3f1a22"
 ],
 "9035": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/step_30g/step_30j/REQUEST_AB_A04_SOURCE_30J_r4.md",
  "d0c0224988f0d5be60a1a3ed6f3419e62ba1e709505bc4e58c2dbca1529e62a4"
 ],
 "9036": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/step_30g/step_30j/CLAIMS_REQUEST_AB_A04_SOURCE_30J_r4.txt",
  "3f3ea24544b427b24f3d8d0d3e6d970c45b429e61e98b862921140dc3cd4888f"
 ],
 "9037": [
  "cl1329_keyan11/direct_30e/records/a04_held_e.tsv",
  "b971cc7bb6c31a5b624cf103d04a63e6d5e0ee39003ed06aab9d4521f9c2f5ca"
 ],
 "9038": [
  "cl_mainline_coord_resume_20261226/takeover/records/OWNER_W06_AB_30K.json",
  "f4d832f5750652c5aef8a55907a86e127f7196e9f43b97873a782c739eb111b5"
 ],
 "9700": [
  "cl_mainline_coord_resume_20261226/takeover/W06_A24_SCOPE_30K.md",
  "de6a79293f3f1634d5f86fba0830c895df00d1ebcc802978dd4d9b43c19b2286"
 ],
 "9701": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_W06_A24_SCOPE_30K.txt",
  "a678119637d77796246dbcb543d766fb2cdc8c61f7ab816d9350a48ef04d8bb9"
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


import json
order=verified(9700,9701)
references=cites(order)
for i in (9038,9035,9036,9037,8973,8900,8901,8914,8915,8483,8484,7014,7015):
    ck('original '+str(i),references.get(i)==ref[str(i)],True)
ck('role',all(w in order[7] for w in ('第三项','科研十一','仅核 A04','不得弱化')),True)
ck('scope',all(w in order[8] for w in ('第二项的授权不用于第三项','未向任一方发出')),True)
print('applicability',order[4][:160])
def owner(z):
    if isinstance(z,(list,tuple)):
        for v in z:owner(v)
    elif isinstance(z,dict):
        for v in z.values():owner(v)
    elif isinstance(z,str):
        for l in z.splitlines():
            if any(w in l for w in ('同意','仅限','A04','统计')):print('scope',clean(l)[:180])
owner(json.loads('\n'.join(raw(9038))))
a=verified(9035,9036)
desc(9035,a)
for i,j in [(8900,8901),(8914,8915),(8483,8484)]:
    d=verified(i,j)
    if i!=8900:
        for n,l in enumerate(d,1):
            if l.startswith(chr(96)*3+'claims'):break
            if 'A04' in l or '科研十一' in l or 'CL436' in l or '全窗' in l:line(i,n,l)
for n,l in enumerate(raw(9037),1):
    if n==1 or 'AutoBot' in l or 'WOMD' in l:line(9037,n,l)
view(8973)
print('RESULT: PASS')
