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
 "8610": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/worker_q3.py",
  "dfcfdeefa75a2b8857c946cc8e95b09bfb4b12cfe7c4d18b20251034eeba0562"
 ],
 "8826": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/side/service_q3.py",
  "ccdb8079f9bac741e2407be4f7f1e72f92a52a21e602cdfd4a6ca3c5f4f085b0"
 ],
 "9083": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/HANDOFF_ND_ADMIN09K.md",
  "9b43c41abcacab87b1fc453e78d8d7c7421318672dbca8307c02542f09d82771"
 ],
 "9084": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/CLAIMS_HANDOFF_ND_ADMIN09K.txt",
  "8ed0543d377b6978cc4f67259a0dd9914f026e53bf1184f9f37cc0e92ea13a57"
 ],
 "9353": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/nd_issue_30i.py",
  "223f2123a5596ace830610ccf940777128703b76dbff296252603d7a86e1582e"
 ],
 "9512": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/pack09.py",
  "37640ee3da9f3c4b34a7e8176f1574f0f7011882769b425d461919bec9f5b936"
 ],
 "9513": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/foreground09.py",
  "7aba9759f721d0f8561d0dd10040db6e3a5be2c83b1035204d4f35bd4dcca8df"
 ],
 "9514": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/image09.json",
  "fe60dfe6225779f201ffd5b141af7ac3deaed369d84ee8cf58fee585b3c1d0cb"
 ],
 "9515": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/join09.py",
  "63356c8dd39e22cd383430c3aada922950fbf3543553b5638c10565756f94eaa"
 ],
 "9519": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/side4.py",
  "8e6467fae9e401381710938c1106e9376f9a81e0385e3b33ad82200c8adfd356"
 ],
 "9522": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/records/check09.txt",
  "7f07a950ed3dc6fe48c2b717242cac9f9595d3b555b2ee9782843ab467c38aa0"
 ],
 "9527": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/CONFIRM_J.md",
  "76127508fc0c0856d340b851087c8d78809261caa6a2124c3f6b82ad3c54af7a"
 ],
 "9528": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/CLAIMS_CONFIRM_J.txt",
  "de9a6ad8e5c1e3899f24c5aebba6ac212e33c9dacae544632beebf6310d121b0"
 ],
 "9800": [
  "cl_mainline_coord_resume_20261226/takeover/ND_AUTHORITY_30L.md",
  "ba134d1f07f98330bf3d739b09aa883acff8ee6dd24e4024a9b919fa662cf941"
 ],
 "9801": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_AUTHORITY_30L.txt",
  "d1f21a2821f7b436e7b95da2a41f84de5004483acbf9abde4d8c064723182107"
 ],
 "9804": [
  "cl_mainline_coord_resume_20261226/takeover/records/P12_ND_29Q10_30L_register.json",
  "b2883a1e94d025dc3d544cf9dbda4c531372c15c35909f1aa5c49002ec773af1"
 ],
 "9808": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/l10/records/intake10.txt",
  "146d46674c8bc8234a896d85a6aa8c06478b6e3280122451013aa7a71d4b02a9"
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

import ast,json
doc=verified(9800,9801)
ck('register proof only',raw(9808)[-1],'exit observed 0 expected 0')
old=cites(verified(9527,9528))
def source(i):
    z=raw(i)
    return '\n'.join(z)
for i in (9512,9513,9514,9515,9519,9522,9353):
    ck('09 decision scope '+str(i),old.get(i)==ref[str(i)],True)
def scalar(src,name):
    return ast.literal_eval(next(n.value for n in ast.parse(src).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)==name))
image=json.loads(source(9514))
s,w,p,f,j,y=[source(k) for k in (8826,8610,9512,9513,9515,9519)]
key='side/worker_q3.py'
h=ref['8610'][1]
ck('legacy omitted software binding',h==image[key][1]==scalar(s,'GUARD')==scalar(y,'PINS')['worker_q3.py'],True)
ck('legacy omitted key',("key='"+key+"'") in p and 'if k!=key' in p and 'key not in software and set(pins)==set(software)|{key}' in f,True)
print('Prior raw worker file bytes',len((T/ref['8610'][0]).read_bytes()),'before packaging, excluding framing, compression or current candidates')
ck('prior logical and transported modules',(len(image),len(set(image)-{key})),(44,43))
for i,src in [(8610,w),(8826,s),(9513,f)]:
    for n,l in enumerate(src.splitlines(),1):
        if ((i==8610 and (17<=n<=44 or 51<=n<=84)) or
             (i==8826 and (178<=n<=196 or 243<=n<=300 or 414<=n<=430)) or
             (i==9513 and (149<=n<=158 or 309<=n<=348))):
            line(i,n,l)
for i,c,names in [(9515,j,['reviewer30','assemble30','reviewed30','source30','prior_receipts','proposed09','bind09','scope30','control30']),(9353,source(9353),['compare'])]:
    for node in ast.parse(c).body:
        if isinstance(node,ast.FunctionDef) and node.name in names:
            print('bound function',i,node.name,node.lineno,node.end_lineno)
            if node.name in ('compare','reviewer30','assemble30','reviewed30'):
                for n,l in enumerate(c.splitlines(),1):
                    if node.lineno<=n<=node.end_lineno:line(i,n,l)
print('The 09 review cannot sign 10. Static evidence only. No log or business read.')
print('RESULT: PASS')
