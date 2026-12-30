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
    ck(p.name+' bound',hashlib.sha256(b).hexdigest()==h,True)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "5265": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/review7.py",
  "fde0a8997ae9929d591ce6bc34cec0d740f55698850b3a0c866d84d47f476649"
 ],
 "7892": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/records/ordinary_q6.tsv",
  "1581c9a5015e3d4c0f38f6cecb8492b79c13ee42ae4854b4b397fdd93ece9b30"
 ],
 "8005": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/side4.py",
  "dc8a082a9c0922644c4edc8015a4a992529720dff50248c3eb20aa4435e923c0"
 ],
 "8143": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/join8.py",
  "d493fe9e1800f52447e87c3aa0746af1215ae84fb8b667f7e6682ca6949b7042"
 ],
 "8319": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/ordinary8.json",
  "f99c106f46464234b9a4a5c8115345a4ec4372dc0747d43b267c27efc3c6a5b1"
 ],
 "8320": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/local8.json",
  "c468de6fa291bf8add492360de8878f6bc8b43fcb5cd522eae02994c5f6cabb8"
 ],
 "8322": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/pack8.py",
  "a47bf2910699da8976d1deb3ec34bb13909f9f3388dc9db0500ecece049163a8"
 ],
 "8330": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/CALL8.txt",
  "3bdfafc90f01ef63b9150aaee41aba1903a812b6ce57dcf941ce77b7727ad399"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])

import re,ast,json
def safe(s):return re.sub(r'(?i)\b[a-f0-9]{32,}\b|(?:[A-Za-z]:[\\/]|/(?:home|mnt|root|opt|srv|var|tmp|scratch|data)/)\S+|(?:[\w.\-]+[\\/]){2,}[\w./\\\-]+','<held>',s)[:300]
for i in [8319,8320]:
    d=json.loads('\n'.join(raw(i)))
    for k,v in d.items():
        if not(isinstance(v,list) and len(v)==2):continue
        p,h=v
        if p.endswith('.py') and not re.search('(?i)reference_n|landing_pin|secret|private|sealed|archive|reject|truth|restricted|score|label',p):
            print('module',i,k,Path(p).name)
            if Path(p).name in ('join2.py','service_q3.py','parent_q.py','client_q.py','foreground6_r3.py','issuer_joint.py','worker_q3.py','book7.py','owner4.py','deploy_q2.py','lease_q.py','event_q.py','phase.py'):print('public',k,p,h)
for n,s in enumerate(raw(7892),1):
    if re.search(r'(?i)parent_q|client_q|service_q3|join2|foreground|count|watch|observer|issuer_joint|worker_q3|event',s):
        print('ordinary trace',n,re.findall(r'\w+\.py\b',s),safe(s[:22]))
for i in [8330,8322,8005]:
    for n,s in enumerate(raw(i),1):
        if i==8330 or re.search('^(?:class|def) |auth|signature|evidence|observer|count|approval|independent|sign|review|control|trust|verify\\(|statvfs|quota|CUSTODY|FROM|UNTIL|CLOSE',s,re.I):
            print('ordinary',i,n,safe(s))
for i in (5265,8143):
    for n,s in enumerate(raw(i),1):
        if any(z in s for z in ['12866','ADMITTED_NS','PUBLIC =','EVIDENCE =','ATTEMPT=','ATTEMPT =','ORDER =','OLD_END=','additional=','plan.additional']):print('variable',i,n,safe(s))
print('RESULT: PASS')
