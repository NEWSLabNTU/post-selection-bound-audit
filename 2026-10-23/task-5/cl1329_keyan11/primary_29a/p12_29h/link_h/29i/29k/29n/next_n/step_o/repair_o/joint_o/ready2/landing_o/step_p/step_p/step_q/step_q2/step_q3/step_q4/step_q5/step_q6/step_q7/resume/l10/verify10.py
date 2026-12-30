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
 "8414": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_issue_30a.py",
  "4a78ec0124c73617a598a951d1c4fcca99b006bfdfcea9f14fbb12616d95a6c7"
 ],
 "8610": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/worker_q3.py",
  "dfcfdeefa75a2b8857c946cc8e95b09bfb4b12cfe7c4d18b20251034eeba0562"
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
 "9802": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_register_30l.py",
  "6a5600a368f92720f372d3f764703c2aa576e50765956aadef760f91e3405b29"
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
 ],
 "9826": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/l10/records/linked10.txt",
  "6ad7d01fb13f18994381141f1fc653a0b16b9b40088d6ef5f7537bf160cfe9d5"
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
verified(9800,9801)
prev=cites(verified(9527,9528))
def eq(k,x,y):ck(k,x==y,True)
def path(i):return T/ref[str(i)][0]
def pin(i):return ref[str(i)][1]
b={}
for i in map(int,ref):
    p=path(i)
    buf=p.read_bytes()
    eq('bound '+str(i),hashlib.sha256(buf).hexdigest(),pin(i))
    b[i]=buf
def src(i):return b[i].decode('utf-8-sig')
def val(i,key):
    return ast.literal_eval(next(n.value for n in ast.parse(b[i]).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)==key))
def fn(i,name):
    f=next(n for n in ast.walk(ast.parse(b[i])) if isinstance(n,ast.FunctionDef) and n.name==name)
    return ast.get_source_segment(src(i),f)
def seq(code,terms):
    p=0
    for s in terms:
        n=code.find(s,p)
        if n<0:return False
        p=n+len(s)
    return True
def obj(i):return json.loads(b[i])
for i in (9510,9511,9512,9513,9514,9515,9518,9519,9520,9522):
    eq('reference chain '+str(i),prev[i],ref[str(i)])
eq('manifest exact',[s.split() for s in src(9811).splitlines()],[[path(i).name,pin(i)] for i in range(9812,9817)])
root=path(9816).parent
eq('binding depth',root.parents[7].parents[18],T)
eq('reviewed support base',root.parents[1],path(9515).parent.parents[1])
eq('dispatcher base',root.parents[19],path(9511).parent.parents[19])
eq('PS binder',pin(9813) in src(9812).lower(),True)
eq('single-use before after',seq(src(9812),["$reply=Read-QStage 'before'","Write-ExclusiveBytes $usedQ","& $python -I -B -X utf8 $instanceQ","$afterQ=Read-QStage 'after'"]),True)
eq('binder triple',[val(9813,k) for k in ('MAP','JOIN','MAIN')],[pin(i) for i in (9815,9816,9814)])
eq('wrapper unchanged',val(9813,'WRAP'),val(9512,'WRAP'))
eq('same launcher and environment',val(9813,'HEAD'),val(9512,'HEAD').replace('ND_FOREGROUND_09','ND_FOREGROUND_10'))
eq('request guard',fn(9813,'validate_transport'),fn(9512,'validate_transport'))
eq('only worker omitted',fn(9813,'compose'),fn(9512,'compose').replace('ND_FOREGROUND_09','ND_FOREGROUND_10'))
job='P12_ND_29Q10'
audit='P12_ND_29Q_AUDIT10'
epoch=job+'_E30L'
ck('attempt and epoch',(val(9816,'ATTEMPT'),val(9816,'EPOCH')),(job,epoch))
ck('front index',val(9814,'INDEX'),('NDPNet','control-supervise',job,audit,1))
ck('control header',val(9813,'PREFIX'),['NDP_CONTROL_ONCE',job,audit,'1','241','172800'])
eq('foreground normalized',src(9814),src(9513).replace('P12_ND_29Q09_E30J',epoch).replace('P12_ND_29Q09',job).replace('P12_ND_29Q_AUDIT09',audit).replace('ND09_FAIL','ND10_FAIL'))
eq('view',val(9816,'VIEW'),val(9515,'VIEW').replace('P12_ND_29Q09',job))
eq('baseline only, register name, pin and time',all(w in fn(9816,'bind10') for w in ('frame_number==12873',path(9804).name,pin(9804),str(obj(9804)['admitted_ns']))),True)
ck('registered ns',obj(9804)['admitted_ns'],1798610943111245000)
eq('desk modules distinct from current signer',[val(9816,k) for k in ('FRAME30','BOOK30','ISSUE30')],[pin(i) for i in (8413,8412,9353)])
eq('reservation source',pin(8414) in src(9802).splitlines()[26],True)
for i in (8414,9353,9821):
    eq('B pin '+str(i),val(i,'PINS')['B'],pin(8412))
    for k in (('open_plan','check','same') if i==8414 else ('open_plan','check','same','choose','handover')):
        eq('same allocator '+str(i)+' '+k,fn(i,k),fn(9353,k))
eq('desk and compare',all(fn(9816,k)==fn(9515,k) for k in ('desk30','connect','compare30','debit_echo')),True)
eq('same evidence scopes',[val(9816,k) for k in ('EVIDENCE30','LOCAL','SOFT')],[val(9515,k) for k in ('EVIDENCE30','LOCAL','SOFT')])
eq('inventory map pins',all(pin(i) in fn(9816,'inventory') for i in (9819,9820)),True)
a,o,im=obj(9819),obj(9820),obj(9815)
ck('tables',(len(a),len(o),len(im)),(19,14,44))
eq('exclusive namespaces',set(a)&set(o),set())
for i,j,exp in [(9819,9367,['S']),(9820,9518,['issue','phase','side']),(9815,9514,['issue','phase','side','side/service_q3.py'])]:
    x,y=obj(i),obj(j)
    eq('same keys '+str(i),set(x),set(y))
    ck('changed '+str(i),sorted(k for k in x if x[k]!=y[k]),exp)
for k,i in [('issue',9821),('phase',9822),('side',9823),('side/service_q3.py',9824)]:
    eq('same approved source '+k,[(T/im[k][0],im[k][1]),(T/(a|o)['S' if k.startswith('side/') else k][0],(a|o)['S' if k.startswith('side/') else k][1])],[(path(i),pin(i))]*2)
eq('phase change only',src(9822),src(9520).replace('P12_ND_29Q09',job))
eq('side receipt and name only',src(9823),src(9519).replace('P12_ND_29Q09',job).replace(pin(9362),pin(9824)))
eq('issuer service only',src(9821),src(9353).replace(pin(9362),pin(9824)))
sp=val(9823,'PINS')
eq('current side',sp,{'service_q3.py':pin(9824),'worker_q3.py':pin(8610),'deploy_q2.py':pin(9364)})
eq('new service helper',val(9824,'GUARD'),pin(8610))
eq('current phase helper',val(9822,'ZPIN'),pin(9364))
eq('live issue check',all(val(9821,'PINS')[k]==(a|o)[k][1] for k in ('S','M','A','U','P','K','J','Z')),True)
eq('image pin continuity',all(im['side/'+k][1]==v for k,v in sp.items()),True)
eq('support maps',all(im['support/parent/'+k][1]==a[k][1] for k in ('client_q.py','parent_q.py')),True)
eq('prior source check then new review',fn(9816,'reviewer30'),fn(9515,'reviewer30').replace('proposed09(inv)','proposed10(inv)'))
eq('proposal intake',fn(9816,'proposed10'),fn(9515,'proposed09').replace('proposed09','proposed10').replace("HERE.parents[1]/'fixed/side'","HERE/'side'"))
for name in ('source30','prior_receipts','scope30','access30','listed30','reviewed30','control30','assemble30','desk30','compare30'):
    eq('retained '+name,fn(9816,name),fn(9515,name))
eq('comparison issuer',fn(9821,'compare'),fn(9353,'compare'))
eq('service decision and logged refusal unchanged',all(fn(9824,k)==fn(9362,k) for k in ('decide','record','readable','put','start')),True)
eq('original import and write rules',all(x in src(9824) for x in ('from pathlib import Path, PurePosixPath','def __init__(self,guard,g,trust,entry,attempt,root,bill):','self.list_reported=False','self.tx=Journal(')),True)
eq('record after refusal once then re-raise',seq(fn(9824,'decide_and_record'),['self.decide(','self.record(','except PermissionError:',"kind=='list' and category=='imports' and not ok and not self.list_reported","who in ('parent','child') and not self.tx.broken",'self.list_reported=True',"self.tx.put('list-origin',who,self.list_origin(value),36,252,","309 if who=='parent' else 325)",'raise']),True)
eq('lexical category only',not any(k in fn(9824,'list_origin') for k in ('resolve(','.open(','.stat(','return value','return p','listdir(','scandir(')),True)
for i,n,word in [(8610,36,"'list'"),(9824,252,"'imports'"),(9824,309,"self.decide_and_record('parent'"),(9824,325,"self.decide_and_record('child'")]:
    eq('trace line '+str(n),word in src(i).splitlines()[n-1],True)
worker='side/worker_q3.py'
eq('transmission membership',seq(src(9813),["key='side/worker_q3.py'",'h(raw[key])==pins[key]','if k!=key','ascii(raw),ascii(pins)','return validate_transport(request)']),True)
ck('held copy raw bytes',len(b[8610]),3252)
ck('modules before and after',(len(im),len(im)-1),(44,43))
print('omitted one raw dict item ascii incl separator, bytes',len((ascii({worker:b[8610]})[1:-1]+', ').encode('ascii')))
print('five ordinary files total, current and prior',sum(len(b[i]) for i in range(9812,9817)),sum(len(b[i]) for i in range(9511,9516)))
print('static review only, not real request size. No live observation, issue or debit.')
print('RESULT: PASS')
