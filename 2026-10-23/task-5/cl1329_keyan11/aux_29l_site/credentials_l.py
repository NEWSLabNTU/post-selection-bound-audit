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
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "3295": [
  "cl958_reviewer_tools_v6/r3/commit_gate.py",
  "784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb"
 ],
 "3296": [
  "cl958_reviewer_tools_v6/r3/review_rules.py",
  "1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505"
 ],
 "3709": [
  "cl1329_keyan11/aux_29l/entry29l.py",
  "fbbb897f5dd741dbe5716b3ae1bfd7f833d9787ec6a1371b3072a0c163bbc55a"
 ],
 "3711": [
  "cl1329_keyan11/aux_29l/request_ab29l.py",
  "194efd0c9f8c2554965f050ef23a3fa7b855c278a5b39b83064fbee99382a597"
 ],
 "3712": [
  "cl1329_keyan11/aux_29l/request_wf29l.py",
  "1353dd9e7b2d0c6fdc11f3a201837e35fdb71fcaf16908b348d1085018e332ce"
 ],
 "3719": [
  "cl1329_keyan11/aux_29l/records/verify_ab_l.txt",
  "fd38b30f44a969a5bfa44c7f7f68c7e5945c907905197cff45f9048b16fad0f7"
 ],
 "3720": [
  "cl1329_keyan11/aux_29l/records/verify_wf_l.txt",
  "b06fc96071cb306a67820cefb78438ab0b70eb0021200488ded0a3947f282047"
 ],
 "3725": [
  "cl1329_keyan11/aux_29l/HANDOFF_AUX_29L.md",
  "c1292364f0785df010202dbb9020ab2b2493ced033ed74c9f234f32a01195cbd"
 ],
 "3726": [
  "cl1329_keyan11/aux_29l/CLAIMS_HANDOFF_AUX_29L.txt",
  "701ddb8f9a5e09a2a745e4e4c368ecc947928c30c7cd2172d29586fc5060bde0"
 ],
 "3749": [
  "cl1329_keyan11/aux_29l_site/gate_site.py",
  "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"
 ],
 "3783": [
  "cl1329_keyan11/aux_29l_site/records/after_nd01.txt",
  "eb2f360bca4b796e85b758aad01e4de32b20b8ddf3ae0e261ef7b9d44b090e21"
 ],
 "3784": [
  "cl1329_keyan11/aux_29l_site/records/claimed_nd_site.json",
  "48eb2670f416dde87b5aeefe4f985c771d786d94ca88dcc18ae3478ba97771b9"
 ],
 "3785": [
  "cl1329_keyan11/aux_29l_site/records/admin_nd_site.json",
  "40d11ed4862c6221f5a7aa641f00ac65d98bcd70e390d8806d209ee80f34480c"
 ],
 "3791": [
  "cl1329_keyan11/aux_29l_site/records/HANDOFF_ND01.md",
  "1f8107ecc3b963399d1abdc319ce4eb4d8e6db0e67a46c28e186e357b443e96d"
 ],
 "3792": [
  "cl1329_keyan11/aux_29l_site/records/CLAIMS_HANDOFF_ND01.txt",
  "3392b579dd096a50c6cc60a591fbc7ac1ca4c38794a65e27835b6424d3fbec10"
 ],
 "3793": [
  "cl1329_keyan11/aux_29l_site/records/gate_end_nd01.txt",
  "154e5bbbb0cd7aff04861d26ad58273e5e55b701bab9c9de0e8c1b5794c2bacb"
 ],
 "3800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_main_29.json",
  "6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20"
 ],
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "5114": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_aux_29l.json",
  "6e26bd29e13ba275e853521550eb6cdafb2dfff7461a13347aebe4d4432e14df"
 ],
 "5160": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_AUX_PARALLEL_29L.md",
  "4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41"
 ],
 "5161": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt",
  "e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76"
 ],
 "5411": [
  "cl1329_keyan11/aux_29l_site/axis_nd.py",
  "3508efe3b18b1c30384c01a2570ffc3524cddb5a6d237052afe4a1461dc8cac4"
 ],
 "5414": [
  "cl1329_keyan11/aux_29l_site/receive_nd_v2.py",
  "e8cde34c0a8de18dcbd673e94df9c2d25dc57bb8e2b52e60dc5a3f6576bcab66"
 ],
 "5418": [
  "cl1329_keyan11/aux_29l_site/PLAN_ND_SITE.md",
  "6b17ef29836dfd80af5e6a75dfb1e460aaf3f8e08ab3af2535f36c22a467522f"
 ],
 "5419": [
  "cl1329_keyan11/aux_29l_site/CLAIMS_PLAN_ND_SITE.txt",
  "a5483ffd3bff38fa26c35fbbb02f95ec580b0979592c7c69a5fca694f69c3217"
 ],
 "5420": [
  "cl1329_keyan11/aux_29l_site/records/verify_site.txt",
  "95f2317d7313c9f64770a62be2cbddc8145d2ad46ba38403eb60bb3b111c6fb3"
 ],
 "5435": [
  "cl1329_keyan11/aux_29l_site/PLAN_ND_DELTA.md",
  "2e3bcfd47d2121f33cf2dd2cc8ab6714d2a51720ab56a50d526682ff3dcc7255"
 ],
 "5436": [
  "cl1329_keyan11/aux_29l_site/CLAIMS_PLAN_ND_DELTA.txt",
  "348e90de953a9ba9f5041d5074bf1b65160efa346ac60109eaa59690b9e1bb39"
 ],
 "5438": [
  "cl1329_keyan11/aux_29l_site/records/verify_v2.txt",
  "3963f6d0483a2b125b7a534907dc1582dbcdc7895e430d938beaed0e10cb778f"
 ],
 "5446": [
  "cl1329_keyan11/aux_29l_site/HANDOFF_ND_SITE_V2.md",
  "5a61fa48b463b0b36b7fdd9b2759171f98c031559ebde120681dd8c0c12576c8"
 ],
 "5447": [
  "cl1329_keyan11/aux_29l_site/CLAIMS_HANDOFF_ND_SITE_V2.txt",
  "39c1910da1ffec76a143478a98e6496569b4d8fb7d6129a4b05a4637b2f670f7"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import ast,json
pairs=(5160,3725,3791,5418,5435,5446)
v={}
for i in pairs:
    f,h=ref[str(i)]
    v[i]=pair(T/f,h,ref[str(i+1)][1])
for k in ref:
    if int(k) not in v:v[int(k)]=raw(k)
def tied(doc,i):
    p,h=ref[str(i)]
    line,=[a for a in v[doc] if a.startswith('C'+str(i)+' | ')]
    tag,kind,path,digest=line.split(' | ')
    ck('C%d in C%d'%(i,doc),(kind,path.replace(chr(92),'/'),digest),('sha','T5/'+p,h))
for i in (3783,3784,3785,3895,5411,5414,5446,5447):tied(3791,i)
for i in (3709,3711,3712,3719,3720):tied(3725,i)
for i in (3719,3720,3783,3793,5420,5438):
    ck('prior exit C'+str(i),('RESULT: PASS' in v[i],v[i][-1]),(True,'exit observed 0 expected 0'))
owner='\n'.join(v[3800])
for token in ('同意 A25、A26、A27 三项，分格独立交付','不要为此单独开流'):
    ck('owner '+token,token in owner,True)
ck('parallel','可以并行跑就并行跑' in '\n'.join(v[5114]),True)
claim,admin=[json.loads('\n'.join(v[i])) for i in (3784,3785)]
ck('prior order and state',[claim['order'],admin['order'],admin['state'],admin['n'],admin['rc']],['AUX29L-ND01','AUX29L-ND01','STORED',12808,0])
ck('prior request tie',claim['sha']==admin['request'],True)
def literals(i):
    return {getattr(a.targets[0],'id',None):a.value.value for a in ast.parse('\n'.join(v[i])).body
            if isinstance(a,ast.Assign) and isinstance(a.value,ast.Constant)}
r=literals(5414)
ck('original receiver pins',(r['PIN']==claim['sha'],r['WRAP']==ref['3895'][1],r['HOST']==admin['host']),(True,True,True))
for i,model in ((3711,'AutoBot'),(3712,'Wayformer')):
    ck('cell C'+str(i),literals(i)['MODEL'],model)
    ck('model imports common bytes',ref['3709'][1] in '\n'.join(v[i]),True)
print('bound inputs',len(ref),'document pairs',len(pairs),'status checks',6)
print('RESULT: PASS')
