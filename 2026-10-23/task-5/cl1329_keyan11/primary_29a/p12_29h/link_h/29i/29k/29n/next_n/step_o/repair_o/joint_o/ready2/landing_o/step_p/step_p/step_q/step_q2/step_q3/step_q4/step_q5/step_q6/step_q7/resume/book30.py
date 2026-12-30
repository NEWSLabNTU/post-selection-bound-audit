from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[22]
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
 "5314": [
  "cl_mainline_coord_resume_20261226/takeover/NDP_REVIEW_AND_WITNESS_30A.md",
  "1c65704de559654f7e69106a2f6e2964c2a520ba0b543e247181cbf311e3c399"
 ],
 "5315": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_NDP_REVIEW_AND_WITNESS_30A.txt",
  "68975f3ad32abcea238ec35000b6b9fde6d34f4b8da058bfec7f18d6481f4b69"
 ],
 "5340": [
  "cl_mainline_coord_resume_20261226/takeover/ND_BOOK_30A.md",
  "8cc50d0d82285f56b1b0104d8333835a892b6caebcffc78aa60ba42e7d3328ba"
 ],
 "5341": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_BOOK_30A.txt",
  "ec76e44bb500e034165bb99db4a852947382152f337c5811d1890c7de36ded61"
 ],
 "7948": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/foreground6_r3.py",
  "bb5956f4d2e34c4aa948c7202cf991353a5afea8b7db98eff164d8f4c0f45c4e"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])

import re
def safe(s):return re.sub(r'(?i)\b[a-f0-9]{32,}\b|(?:[A-Za-z]:[\\/]|/(?:home|mnt|root|opt|srv|var|tmp|scratch|data)/)\S+|(?:[\w.\-]+[\\/]){2,}[\w./\\\-]+','<held>',s)[:900]
for n,s in enumerate(verified(5340,5341),1):
    if ' | sha | ' not in s:print('book',n,safe(s))
    else:
        k,_,p,h=s.split(' | ')
        name=p.replace(chr(92),'/').split('/')[-1]
        if re.search(r'(?i)nd_(?:issue|frame|book|resource|reservation|rebind)|nd30|^nd.*30a|^NDP_REVIEW',name):print('ref',s.replace(chr(92),'/'))
        else:print('cite',n,k,name)
for n,s in enumerate(raw(7948),1):
    if n<18 and 'def' not in s: continue
    if re.search(r'^def |current|approv|witness|independent|match|auth|presign|obser|issue|scope|trust|match|grant|evidence|sign|approved|count|epoch|review|\.choose|\.start|\.install|\.clean|^ +(?:control|g)[ =]',s):print('live',n,safe(s))
print('RESULT: PASS')
