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
 "8412": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_30a.py",
  "ccb10f5ca53fec7345b070935053a89600dcab5fdcaa7b345bd4789e5b65eb0e"
 ],
 "8413": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_frame_30a.py",
  "6fa97e6e44591fa37b17b44c7eb2dcc46f3b0e88683bdd298de0e421960f7e63"
 ],
 "8610": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/worker_q3.py",
  "dfcfdeefa75a2b8857c946cc8e95b09bfb4b12cfe7c4d18b20251034eeba0562"
 ],
 "8826": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/side/service_q3.py",
  "ccdb8079f9bac741e2407be4f7f1e72f92a52a21e602cdfd4a6ca3c5f4f085b0"
 ],
 "9353": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/nd_issue_30i.py",
  "223f2123a5596ace830610ccf940777128703b76dbff296252603d7a86e1582e"
 ],
 "9362": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/side/service_q3.py",
  "ccdb8079f9bac741e2407be4f7f1e72f92a52a21e602cdfd4a6ca3c5f4f085b0"
 ],
 "9364": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/side/deploy_q2.py",
  "bd183011bf2d60ede35fc5276d9da9e59ca095deda778644ec61053257be8af8"
 ],
 "9367": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/local08.json",
  "a0d587f374af60a803c8d53ba547737ee771fb49722849a3232e6963e436cfb2"
 ],
 "9502": [
  "cl_mainline_coord_resume_20261226/takeover/records/P12_ND_29Q09_30J_register.json",
  "dad093104bd8de833fb6ca8fcb8019697b17320be3f9ac7516551f28ae4e7c4d"
 ],
 "9510": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/manifest.txt",
  "4cb5153e43edd84e46f50bac19ae6ad2df83e0852e90cea704d3be14beda1030"
 ],
 "9511": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/dispatch09.ps1",
  "4d225d795302bbb32fa48c3663b5c58c4c8ce9e11f231a952cb053869429765f"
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
 "9518": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/ordinary09.json",
  "b4f34a29c98af5eee15eb6ec04ed623fe79e903ebc7624b5f2be309be9af3aae"
 ],
 "9519": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/side4.py",
  "8e6467fae9e401381710938c1106e9376f9a81e0385e3b33ad82200c8adfd356"
 ],
 "9520": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/phase.py",
  "ee5188afe54e7ef6982c80ae625a5ed2a4e1b9a758cfee58da8f564b0dbc3ee0"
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
 ],
 "9810": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/l10/records/scope10.txt",
  "6ccb0b9022012d5aa48d7a744bbc1c99d1a968bf426147b4b81059fd72f37a0e"
 ],
 "9811": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/l/c/manifest.txt",
  "6df8b06d0d460cb75f48b6720bcf3c369eb0ef35266c345a7bd56b114d112968"
 ],
 "9812": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/l/c/dispatch10.ps1",
  "74eeea199b3ee89620327fae080eca97be61b7d44883098ee04741b5ddb69553"
 ],
 "9813": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/l/c/pack10.py",
  "cb623539b5979f37cc33b3a8758a34e8d0e7cbd99f43e1f5cb4e1706e49318a9"
 ],
 "9814": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/l/c/foreground10.py",
  "0999d9ac0887bc7533ed4b8c011e10357b92ecce26b6fc46f5e82119ffd962e8"
 ],
 "9815": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/l/c/image10.json",
  "fa81e5a45ee7bcba521f1f4b106c5fce3bc8f25eff111f4aa06cfd8d3311d7be"
 ],
 "9816": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/l/c/join10.py",
  "68378f140b3bbc7dc61ed42f710ec350014e4c7c4a825c7daa27396dd2372ec6"
 ],
 "9818": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/l10/records/diff10.txt",
  "02f66131a3f7dd8429ae3d0e6ec380a35ff9c91cdc38e89870864eb49b7feb10"
 ],
 "9819": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/l/c/local10.json",
  "b7736124bcee6fb063475eeed6bc9c623b141f47c6edf6c428cb66ba7cb17abc"
 ],
 "9820": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/l/c/ordinary10.json",
  "ff2a086f4bbd35429acc3a60c480bce1bfd6a7616a5d9385225bd1a95fe99cdf"
 ],
 "9821": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/l/c/issue_l.py",
  "65ac19efd0fdc9f6a386aee2aa5773f4a99e6ff8e0f5d74d4eb8e14a8a187796"
 ],
 "9822": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/l/c/phase.py",
  "774f1781978dec07b39ef8e507d46ab578901a834efa62da24c105985421a0dc"
 ],
 "9823": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/l/c/side4.py",
  "f88a864ed0a9612ecda0ef95ff6dc3b6e1108747b24402bc6337786a293d80bb"
 ],
 "9824": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/l/c/side/service_q3.py",
  "f977bc47f7a378cbcb7c84bc60ad502a71e245fd78fad95f3166e6c418971534"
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

import json,ast,difflib
doc=verified(9800,9801)
ck('delta records',raw(9818)[-1],'exit observed 0 expected 0')
def pin(i):return ref[str(i)][1]
def src(i):return '\n'.join(raw(i))
def val(text,k):
    return ast.literal_eval(next(n.value for n in ast.parse(text).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)==k))
def info(k,b):print('source fact',k,b)
j=src(9816)
im=json.loads(src(9815))
for i in [9819,9820]:
    ck('inventory ref '+str(i),pin(i) in j,True)
for k,i in [('issue',9821),('phase',9822),('side',9823),('side/service_q3.py',9824)]:
    ck('image ref '+k,[im[k][0].replace(chr(92),'/'),im[k][1]]==ref[str(i)],True)
for old,new in [(9367,9819),(9518,9820)]:
    a,b=json.loads(src(old)),json.loads(src(new))
    info('table changes',(new,len(a),len(b),sorted(k for k in set(a)|set(b) if a.get(k)!=b.get(k))))
    for k in b:
        if a.get(k)!=b[k]:
            print('named',k,Path(b[k][0]).name,'pin matches',[i for i in (9821,9822,9823,9824,9353,9362) if pin(i)==b[k][1]])
for old,new in [(9353,9821),(9520,9822),(9519,9823),(9362,9824)]:
    a,b=src(old),src(new)
    ast.parse(b)
    print('diff',old,new)
    for t in difflib.unified_diff(a.splitlines(),b.splitlines(),n=1):
        print('>',clean(t)[:340])
info('ISSUE30 matches prior',val(j,'ISSUE30')==pin(9353))
info('ISSUE30 matches candidate',val(j,'ISSUE30')==pin(9821))
for i,st,en in [(9816,24,66),(9816,292,335)]:
    view(i,'',st,en)
for i in (9813,9814,9816):
    view(i,'desk30|ISSUE30|Q[ ]*=|issue[^a-z]|bind10|reviewer30|\.connect\\(|[.](open_plan|check)\\(')
print('Observation only. A stale used binding must hold approval, no execution.')
print('END OF STATIC OBSERVATIONS')
