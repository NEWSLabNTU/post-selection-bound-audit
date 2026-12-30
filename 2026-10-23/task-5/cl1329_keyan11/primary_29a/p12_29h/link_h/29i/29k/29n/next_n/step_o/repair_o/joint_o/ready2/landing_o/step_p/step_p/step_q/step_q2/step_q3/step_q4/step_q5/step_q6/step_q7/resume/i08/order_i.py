from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[23]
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
 "9300": [
  "cl_mainline_coord_resume_20261226/takeover/ND_AUTHORITY_30I.md",
  "447881f1dd767bb298a995515c642c9f3f3d4e50272307022b53295f9c8f9bdf"
 ],
 "9301": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_AUTHORITY_30I.txt",
  "3d2265c2149c08dd3f86b9cc654bb67de869b6a33d451941921986b8f804513e"
 ],
 "9302": [
  "cl_mainline_coord_resume_20261226/takeover/records/P12_ND_29Q08_30I_register.json",
  "eb476cceaef3e07bef3e3fa29eda1f454899d83b0859f3800db949c15d036db7"
 ],
 "9314": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/i08/REVIEW_I.md",
  "051097366681fecf93a6db91831bd019a839c8bdad019b30aff2b754d1ba0c2a"
 ],
 "9315": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/i08/CLAIMS_REVIEW_I.txt",
  "4b4dcf0981e7aba018a76b40485a198edd2d2693821d402e6fca9777cc0c347c"
 ],
 "9352": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/public08i.txt",
  "c0cb5cba39fc1cb5cfd0f07c8d91a445674f8ef397e0cff7fd238468435d0a30"
 ],
 "9353": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/nd_issue_30i.py",
  "223f2123a5596ace830610ccf940777128703b76dbff296252603d7a86e1582e"
 ],
 "9356": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/dispatch08i.ps1",
  "79460a3e7b69f47234ea3aa1777517ce7142bceffa35eb1d17c8816459e722b1"
 ],
 "9357": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/pack08i.py",
  "0dd0026ce2ac8bb4830605956cbf29813d5a835c33887e0b469af7a4173bb295"
 ],
 "9358": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/foreground08i.py",
  "aad8cd5ecced526d6f610e38f28064673427a5c258afb6bd64384d956e5da932"
 ],
 "9359": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/image08i.json",
  "79e58379c97428b028609c24c1b28b3b351dfd8e03f9f941ccec99be3b3bd171"
 ],
 "9360": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/join08i.py",
  "14fce1e8ce55bbf9e51a1e8b168b498b69822987b9ac26b1894d3501a9cfddc1"
 ],
 "9361": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/side4.py",
  "3ed30856d83421b52b19c3aec598c57725b3d51dd5aadd54513459c2bc7250aa"
 ],
 "9362": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/side/service_q3.py",
  "ccdb8079f9bac741e2407be4f7f1e72f92a52a21e602cdfd4a6ca3c5f4f085b0"
 ],
 "9363": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/side/worker_q3.py",
  "dfcfdeefa75a2b8857c946cc8e95b09bfb4b12cfe7c4d18b20251034eeba0562"
 ],
 "9364": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/side/deploy_q2.py",
  "bd183011bf2d60ede35fc5276d9da9e59ca095deda778644ec61053257be8af8"
 ],
 "9367": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/local08.json",
  "a0d587f374af60a803c8d53ba547737ee771fb49722849a3232e6963e436cfb2"
 ],
 "9368": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/ordinary08.json",
  "eff2ff48593d45b0747c320c633d2a05a4a613a60c795328600d1b372cda42ec"
 ],
 "9381": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/rev/runtime_n.py",
  "c67daf2386f4cd64051adbd45e7800111bb435b88c8827df3a857d5283e336ca"
 ],
 "9394": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/release/support/parent/join2.py",
  "601c10e66127eef8e86d41ed5edca84ad55ae0b6be36d757a430b5df333b63bc"
 ],
 "9398": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/release/support/parent/parent_q.py",
  "c48397c30f6d96d745c7c12a828b563103140244adb71823a26436ee6d82febb"
 ],
 "9411": [
  "cl_mainline_coord_resume_20261226/takeover/ND_RUN_30I.md",
  "e24b7bd8c66f10de0bd0894f9c21e6ff8acfc459dc051b5d9117cabd88a6e49f"
 ],
 "9412": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_RUN_30I.txt",
  "b83811c92c56992eefcfe92eaf4dc9e88924c4e3baeca2f10a3f9896eda58cbe"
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

doc=verified(9411,9412)
a=cites(doc)
for n,l in enumerate(doc,1):
    if l.startswith(chr(96)*3+'claims'):break
    if l:print('order',n,clean(l)[:740])
for i in (9300,9301,9302,9314,9315,9352,9353,9356,9357,9358,9359,9360,9361,9362,9363,9364,9367,9368,9381,9398,9394):
    raw(i)
    p,h=ref[str(i)]
    m=[j for j,(f,_) in a.items() if Path(f)==Path(p)]
    print('matches in order',i,m)
    for j in m:ck('order binding '+str(j),a[j][1]==h,True)
print('RESULT: PASS')
