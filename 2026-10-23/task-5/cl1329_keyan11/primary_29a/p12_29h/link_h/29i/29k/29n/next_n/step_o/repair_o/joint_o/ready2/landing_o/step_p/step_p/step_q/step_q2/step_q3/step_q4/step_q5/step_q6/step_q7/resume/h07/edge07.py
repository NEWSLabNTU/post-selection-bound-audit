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
 "1555": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/landing_o/first_use.py",
  "f48a49d26ff641c05a88c7fa40639ce6952bb8d57ac0283e82d6ecbaf848df93"
 ],
 "1575": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/kit_o.py",
  "d65a97df04196056bb3844cec3ce5f270d177ed36d3daed07adc717d1ded746b"
 ],
 "1606": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/owner_p.py",
  "09170a423a17b16e11e3c6c8c8cc8c81d3c489299069e99b96e8f6d32564c00a"
 ],
 "5257": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/live_source7.py",
  "8803dd327723121f6414ebb3257f0d88574855c26dd868a180e94b65ba24ef31"
 ],
 "5265": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/review7.py",
  "fde0a8997ae9929d591ce6bc34cec0d740f55698850b3a0c866d84d47f476649"
 ],
 "5314": [
  "cl_mainline_coord_resume_20261226/takeover/NDP_REVIEW_AND_WITNESS_30A.md",
  "1c65704de559654f7e69106a2f6e2964c2a520ba0b543e247181cbf311e3c399"
 ],
 "5327": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/join2.py",
  "4ae07b274eb1a494d1c9c63a1f58a02af0ccbad4f95d980d9fb23e3ebeae4a6b"
 ],
 "5328": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/service_q3.py",
  "01bedb289774f01412c04cf359d55c6e33e0ca0f85320ceb17acef7bf594405d"
 ],
 "5329": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/worker_q3.py",
  "dfcfdeefa75a2b8857c946cc8e95b09bfb4b12cfe7c4d18b20251034eeba0562"
 ],
 "5331": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/parent_q.py",
  "09cd6f4d1bc0804125740bf679606768929c5b8cd10cabf54c45eed061d85a30"
 ],
 "5359": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/join_live.py",
  "0d7983f5d63eef6ce9d90f4fd172fbe48f593d9ae239ea60bdcff66213ec8b6c"
 ],
 "5360": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/pack_live.py",
  "32710db2035612145ca5d454de78d5db93ea9e6de729521ac778833cf3d7f9f8"
 ],
 "5361": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/ordinary30a.json",
  "33ae51c3342e463395cd58f09188e155e08026135a3f29a9c1c7f3fe0a163672"
 ],
 "5443": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/engine.py",
  "dc3759e46cf301b7911aee379f04781e815710eaf932ea0ab01b337fd17a6810"
 ],
 "5444": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/owner_bridge.py",
  "737f3125ec8f109309ae7c8f16d1983f993b027c8af0d056ddaa6d50bfd93c9a"
 ],
 "5445": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/start_n.py",
  "f7dcd0694141700249d70029053f55b3f36d33ebdd396b84c6a71da4b7c325a0"
 ],
 "5446": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/preflight_n.py",
  "7f3c7cf34e13693d77ea02b1e5a8dbbf8a4890d40d754df883221fa505fe514b"
 ],
 "5449": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/runtime_n/runtime_n.py",
  "b4fa356a10fa485c45f35e4a19b8a52cdb99016fcb97e746e981a0ce6151d664"
 ],
 "7310": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/owner_q2.py",
  "ea9f60f072babc3b45e5dd961d42da99254e52adae4dcf90bed950833fab83b3"
 ],
 "7406": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/control_joint.py",
  "c184e9dcff045a6000564af3f680a1ff106ac155ab1f28de978d308b0b01811e"
 ],
 "7717": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/owner4.py",
  "40b612bbbf2a9db0f8173d40d8b01abd9c72288f7780a64703d148f86cc3aaf7"
 ],
 "7752": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/issue_q5.py",
  "36c249d946c1d5710e572c4040bfadf715681f2fd7836f434b11337853906c67"
 ],
 "7786": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/port5.py",
  "66f57fd63db29b51bb6a69ab07a2469a66cced54eba1a1f4f712488f7a029252"
 ],
 "7925": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n2/load_n2.py",
  "fdd117e91071bbfc735b24e1cab6ecb16c506d70cc242fd9abc74d655bf4edd7"
 ],
 "7926": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/SOFTWARE.tsv",
  "8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790"
 ],
 "7948": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/foreground6_r3.py",
  "bb5956f4d2e34c4aa948c7202cf991353a5afea8b7db98eff164d8f4c0f45c4e"
 ],
 "7980": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/HANDOFF_ND_29Q7.md",
  "52f887df9265c4e354f7a992dcb9114a9b34af2db5a2c03de2dec0150796d4b8"
 ],
 "7981": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/CLAIMS_HANDOFF_ND_29Q7.txt",
  "d653d8e1d7b47a8114774d4091ead09e3f72ba6605f6d57a0cecfa7a10fca9cf"
 ],
 "8141": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/HANDOFF_ND_29Q8.md",
  "6829c1511b5ecdd83a68c6af40590e6bbbf96e52af5a7e6e0002fd1a7daf372f"
 ],
 "8142": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/CLAIMS_HANDOFF_ND_29Q8.txt",
  "412825183e665dca99a233fd6e47f1dbc1ef36998aea9a763f230158296a1378"
 ],
 "8320": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/local8.json",
  "c468de6fa291bf8add492360de8878f6bc8b43fcb5cd522eae02994c5f6cabb8"
 ],
 "8412": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_30a.py",
  "ccb10f5ca53fec7345b070935053a89600dcab5fdcaa7b345bd4789e5b65eb0e"
 ],
 "8414": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_issue_30a.py",
  "4a78ec0124c73617a598a951d1c4fcca99b006bfdfcea9f14fbb12616d95a6c7"
 ],
 "8418": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_resource_30a_r2.py",
  "2916eaf19ac2a93eb7f3e5f56347b8c1e8ad4b209ab06ffa518f3e6908e1e17b"
 ],
 "8830": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/demand.py",
  "36ba268e2640ee0b9441e2674dd864c0489c0e3ce14852a6abc0ae03b036d421"
 ],
 "8831": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/run_budget.py",
  "77098e407ea46ec1783fa5a4a1031fce0495dc97bb017f9cf33d8a4e32d8454b"
 ],
 "8833": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n2/owner_n2.py",
  "6ac8c9676f912fcf08d5fc32078f57c3082d7e8d2271612f61a2edacd1ffab55"
 ],
 "8834": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n2/load_n2.py",
  "fdd117e91071bbfc735b24e1cab6ecb16c506d70cc242fd9abc74d655bf4edd7"
 ],
 "8835": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n2/pair_n2.py",
  "5ff22d480f47b4e401c5824cfb3da12a5e246adba3f615f4d7970f76bf1771c0"
 ],
 "8841": [
  "cl1329_keyan11/primary_29a/p12_29h/meter_h.py",
  "d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce"
 ],
 "8844": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py",
  "ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e"
 ],
 "8862": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o\\ready2\\issuance_o\\step_p\\step_q\\step_q2\\r2\\step_q3\\phase.py",
  "df542e45da8c18898dfd314c7f72ed2c6fe30e4d7dc5731a5a56aaa9ce79775b"
 ],
 "8872": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/preflight_o.py",
  "83fff191b12f7a9469a583c91cedccdd7fe1c4b707f7684504a06f2b408cd7b8"
 ],
 "8873": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/engine.py",
  "dc3759e46cf301b7911aee379f04781e815710eaf932ea0ab01b337fd17a6810"
 ],
 "8875": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/desk_o.py",
  "89097db33764166efb9648ac8e0fbd0890200ff98859b2247aaea7a6bc4dd926"
 ],
 "8876": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/foreground_29n.py",
  "ac586a02ae007b992277673645a4faa110a360d4b79fffe7f7b2c09ac5fd3164"
 ],
 "8877": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/run_approved.py",
  "4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66"
 ],
 "8878": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/joint_budget.py",
  "7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6"
 ],
 "8879": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py",
  "14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40"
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
for j in (7980,8141):
    doc=verified(j,j+1)
    for n,l in enumerate(doc[:10],1):
        if '29Q' in l or '原署' in l or '1078' in l:line(j,n,l)
ck('reference version',cites(raw(5314))[7979],ref['5265'])
for j in (5361,8320):
    inv=json.loads('\n'.join(raw(j)))
    print('software',j,[(k,Path(p).name) for k,(p,h) in inv.items()])
for j in [5265,5359,5360,7948,8414,5328,5331,5257,7310,7406,5327,5329,1606,8418,1555,8412,7717,7786,1575,7752,8872,8873,8875,8876,8877,8878,8879,8841,8844,5443,5444,5445,5446,5449,8830,8831,8833,8834,8835,8862,7925]:
    rows=raw(j)
    for n,l in enumerate(rows,1):
        if l.strip() and ((j==5265 and n<85) or
            (j==5359 and re.search(r'\bVIEW\b|ATTEMPT|authenticated_attempt|AUDIT|29Q06',l)) or
            (j==5360 and (n<=75 or 108<=n<=160)) or
            (j==7948 and n<17) or (j==5328 and n>=190) or (j==5331 and 245<=n<=288)
            or re.search(r'(?i)\bbegan|ru_maxrss|RUSAGE_CHILDREN|\.fork\(|\.popen\(|\bspawn\(|\bsubprocess\.|reserved\b|29Q06|AUDIT06|\.independent\(',l)):
            line(j,n,l)
print('No launch, dynamic module execution, access to private evidence or data.')
print('RESULT: PASS')
