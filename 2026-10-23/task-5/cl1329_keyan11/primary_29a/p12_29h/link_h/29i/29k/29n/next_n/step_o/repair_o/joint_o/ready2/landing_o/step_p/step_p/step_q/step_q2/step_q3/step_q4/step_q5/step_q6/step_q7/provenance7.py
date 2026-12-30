from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[21]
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
 "709": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n2/pair_n2.py",
  "5ff22d480f47b4e401c5824cfb3da12a5e246adba3f615f4d7970f76bf1771c0"
 ],
 "710": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n2/load_n2.py",
  "fdd117e91071bbfc735b24e1cab6ecb16c506d70cc242fd9abc74d655bf4edd7"
 ],
 "1211": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/SOFTWARE.tsv",
  "8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790"
 ],
 "1249": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ISSUER_INTERFACE.json",
  "00f638888cf9d24f8876aa2fb6dcd7acf8b4a4170276ba65651eeaf82e3f5121"
 ],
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
 "4852": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n2/owner_n2.py",
  "6ac8c9676f912fcf08d5fc32078f57c3082d7e8d2271612f61a2edacd1ffab55"
 ],
 "5236": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/records/verify_q6.txt",
  "6576d2bc1c600b1541f6d02d4e7f274abed6fd58afdc68750ab14cfce7962eca"
 ],
 "7001": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/HANDOFF_ND_KIT_r2.md",
  "239aa6203827aa6709b194d3b9e0302fd83bec8257089781b9fe3994b63f4663"
 ],
 "7019": [
  "cl_mainline_coord_resume_20261226/takeover/P12_ND_ORIGINAL_KIT_29O.md",
  "f58e97f7b918c26d284e2c517f5d90d2197a2ae2678b2760c67f6f6ced2380b3"
 ],
 "7026": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/CLAIMS_HANDOFF_ND_KIT_r2.txt",
  "8e36a20e53d2f6efc8aa7563c21c0c1503b9319fda2870496384e8b5edf28f45"
 ],
 "7037": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_ND_ORIGINAL_KIT_29O.txt",
  "8cba639f3c6c489490ccc0d6640a0d4c99b38e4a9ab7b39a3086861944a6c483"
 ],
 "7129": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/HANDOFF_ND_29P_r2.md",
  "6bc63ee065d4f099ac522ab651d87dc5407ff62bcd21ac8f2b5c243ddd5c1c8e"
 ],
 "7130": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/CLAIMS_HANDOFF_ND_29P_r2.txt",
  "be0e07d38dca64a51a88a786a4df87ae060060dccaee49c9d136beefe1690e73"
 ],
 "7230": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/HANDOFF_ND_29Q.md",
  "33dd5a1260db44e7593dad41cb9939a62d90e312e58ea282270af4fd8e0e59b2"
 ],
 "7231": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/CLAIMS_HANDOFF_ND_29Q.txt",
  "73e1bd5e0be6df01344b6257381deedee1a1950b31120fca6fe6c9a052fa22e6"
 ],
 "7308": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/assemble.py",
  "2e4282cff7add8cebe8dde02bbe8e0ffe4bd31c099d0c928a985e942773ad5f1"
 ],
 "7310": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/owner_q2.py",
  "ea9f60f072babc3b45e5dd961d42da99254e52adae4dcf90bed950833fab83b3"
 ],
 "7406": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/control_joint.py",
  "c184e9dcff045a6000564af3f680a1ff106ac155ab1f28de978d308b0b01811e"
 ],
 "7542": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/HANDOFF_ND_JOINT_R2.md",
  "fab7ccba2516a2cf6439b954181b8c215a1a49dd97d2e4ebf76e956f54d47544"
 ],
 "7543": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/CLAIMS_HANDOFF_ND_JOINT_R2.txt",
  "05860b9a539ac03be1747a705a2b5ee85ece216bc6453aab0cccd027eeac081f"
 ],
 "7712": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/HANDOFF_ND_Q4.md",
  "b7e53f7dc26beaf278abb91629add016a30ea8d5aacff247f38f72795f7d0995"
 ],
 "7713": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/CLAIMS_HANDOFF_ND_Q4.txt",
  "3133608b1ad10634913777cff750715a250e01ca228a57ded5f49a7d826326b4"
 ],
 "7717": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/owner4.py",
  "40b612bbbf2a9db0f8173d40d8b01abd9c72288f7780a64703d148f86cc3aaf7"
 ],
 "7761": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/HANDOFF_P12_29Q5_r2.md",
  "58d01c3386593274cf0e7520c1daf9f08d413215b4aceef161e13abeec00cdc4"
 ],
 "7762": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/CLAIMS_HANDOFF_P12_29Q5_r2.txt",
  "1303182744ac3755f488395bcc750d31f720cb064051137151663f6003f813cd"
 ],
 "7786": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/port5.py",
  "66f57fd63db29b51bb6a69ab07a2469a66cced54eba1a1f4f712488f7a029252"
 ],
 "7787": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/PORT5.txt",
  "d86252cbd7c43123447b287eed9fd2fe4bf850a2d3b7a367fbc8f712f1412629"
 ],
 "7788": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/RECEIPT_ND_SIDE3_Q5.md",
  "f765720a5b572ff3997443d91a6871c174ce73f6d829624949291476c9608170"
 ],
 "7789": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/CLAIMS_RECEIPT_ND_SIDE3_Q5.txt",
  "30dcd05dc0f5bc0e01d44b5056bf013f64b48cdadbccaf63c5fee548de44a7a2"
 ],
 "7795": [
  "cl_mainline_coord_resume_20261226/takeover/P12_REAL_ADMISSION_29Q6.md",
  "679d4c2eff3d9b8758260ade3ddd281efc297514fe62a1ff7ef93f948017282b"
 ],
 "7796": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_REAL_ADMISSION_29Q6.txt",
  "d35677d98b5b404fc92fb9844c6811cbb16ed34843f1d6250897d21bdead84b1"
 ],
 "7890": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/HANDOFF_Q6.md",
  "bff0094201e1d3d85dc9676f21acb45458fb594133c4dcbc83f792afdfdb8346"
 ],
 "7891": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/CLAIMS_HANDOFF_Q6.txt",
  "909e08eb0f926599a85adb75af6a862565c69721c1b70c48da4ea20459fc919d"
 ],
 "7892": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/records/ordinary_q6.tsv",
  "1581c9a5015e3d4c0f38f6cecb8492b79c13ee42ae4854b4b397fdd93ece9b30"
 ],
 "8005": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/side4.py",
  "dc8a082a9c0922644c4edc8015a4a992529720dff50248c3eb20aa4435e923c0"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import re,ast,json
def evidence(i,j):return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])
def clean(l):
    l=re.sub(r'[a-fA-F0-9]{64}','<version>',l)
    l=re.sub(r'\b\d{2,}\b','<number>',l)
    l=re.sub(r'(?:[A-Za-z]:\\|T5\\|/home/|/mnt/)\S+','<location>',l)
    return l
lines=evidence(7890,7891)
prior=evidence(7795,7796)
raw(7892)
for i,j in [(7788,7789),(7761,7762)]:
    evidence(i,j)
raw(5236)
for i,j in [(7019,7037),(7001,7026),(7129,7130),(7230,7231),(7542,7543),(7712,7713)]:
    doc=evidence(i,j)
    for n,l in enumerate(doc,1):
        if ' | ' in l and l.startswith('C'):
            f=l.split(' | ')[2].split(chr(92))[-1]
            if re.search('source|reference|landing|length|size|release|ledger|original|bind',f,re.I):
                print('named reference only',i,n,l.split()[0],f if f.endswith(('.md','.py','.txt')) else 'other')
        elif re.search('原源|两源|原件|两份|长度|原锁|reference_n|landing_pin|original_sizes|发布|私件',l):
            print('admin',i,n,clean(l[:550]))
for i in [709,710,1211,1249,1555,1575,1606,7310,7406,7717,8005,4852,7308,7787,7786]:
    data=raw(i)
    if i==1211:
        for n,l in enumerate(data,1):
            if n in (48,50):print('bill',n,'fields',len(l.split('\t')),'numeric fields',[x.isdecimal() for x in l.split('\t')])
    elif i==1249:
        a=json.loads('\n'.join(data))
        print('admin description types',list(map(type,a['administrative_bytes'])))
        print('admin source size field names', [k for k in a if 'size' in k or 'length' in k])
    else:
        for n,l in enumerate(data,1):
            if re.search('ref_blob|landing_blob|source_sizes|original_sizes|\\blengths\\b|\\breference_n\\b|\\blanding_pin\\b|def presign|def current|side_receipt|approved_trust|manifest_bytes|pair\\[|^def (project|members|independent|originals|reviewer|pack|pair)\\(',l) or (i==8005 and 64<=n<=70):
                print('src',i,n,clean(l[:320]))
print('Scope: only named ordinary software and existing administrative statements. No listed dependencies followed. No source contents, release sizes, private signatures or identities fetched. No synthetic replay.')
print('RESULT: PASS')
