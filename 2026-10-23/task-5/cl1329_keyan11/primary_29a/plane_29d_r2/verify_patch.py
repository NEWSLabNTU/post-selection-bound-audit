from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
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
 "16": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/book16.py",
  "6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83"
 ],
 "17": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/account16.py",
  "0ef43c0977cde01e0bb7e64dc78f5722b620b13e864f4b3f712ec5f4c8c93cde"
 ],
 "181": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md",
  "7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"
 ],
 "183": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md",
  "5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"
 ],
 "185": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md",
  "437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"
 ],
 "187": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md",
  "f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"
 ],
 "2900": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29A_r2.md",
  "d5788d007b0b955e3d9a17f0a227756a953775b36fa56bc6d57e5adcd61e3046"
 ],
 "2901": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PRIMARY_29A_r2.txt",
  "1e8196367396bbd05c68aea7dbcb173582408106352bd265b34d5e9faf046a5c"
 ],
 "2902": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "2915": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/accept16.py",
  "2c512d7752283bfae11fa8337933849d9b1556e276b6f4744d156acb266ec484"
 ],
 "2916": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py",
  "377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"
 ],
 "2917": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/oracle16.py",
  "e39ec44a650abb231fb5b3dba0d3de2b9866f98c0fcd8ce78e74aea54558e791"
 ],
 "2919": [
  "cl1329_keyan11/primary_29a/records/contract29.txt",
  "3e45a7209e3f1bf6c7f46ec6f00f092274d9827e18ebac04145bc142267955ac"
 ],
 "2924": [
  "cl1329_keyan11/primary_29a/p12_bridge.py",
  "d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d"
 ],
 "2943": [
  "cl1329_keyan11/primary_29a/HANDOFF_P12_29A.md",
  "8e20bffcaa61e99cefb92b6e4ea62f1dd64d2c3576cfd9cd702776eb0c59f5af"
 ],
 "2955": [
  "cl1329_keyan11/primary_29a/shared/shared_target.py",
  "1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361"
 ],
 "2957": [
  "cl1329_keyan11/primary_29a/shared/gate_k.py",
  "fafeede4a0e31752479749c83ef7d4fd0bf4740b9b7624294efdeff2ef8d20d8"
 ],
 "2966": [
  "cl1329_keyan11/primary_29a/shared/HANDOFF_SHARED_29A.md",
  "ec57da8c266a770838a04339b94b1550b65e4f31fbbaf7f50393f9d220ab2033"
 ],
 "2967": [
  "cl1329_keyan11/primary_29a/shared/CLAIMS_HANDOFF_SHARED_29A.txt",
  "b32fec2beeaeb10aa0c54118fbe1e24889797ba0b556e0dfe75a7eed89aa90f4"
 ],
 "2970": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_FOLLOW_ON_29D.md",
  "cc7deb3fff338cfb0c22d0c5b7ca625222d39a9467ae3739d15739f868e6eed8"
 ],
 "2971": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_FOLLOW_ON_29D.txt",
  "995b87fc071b56f24b37029e44e51b660beede7225663a572f147649a5056e35"
 ],
 "2972": [
  "cl1329_keyan11/primary_29d/zero_29d.py",
  "27e14924818e97d9513a9f98b808566f8f9943be7ea16d3db9e9003692c75407"
 ],
 "2973": [
  "cl1329_keyan11/primary_29d/records/zero_29d.txt",
  "ff59a50015e1ed95e26efd33d7e102302649ca560a63f4b056970ddcb8ccb87c"
 ],
 "2974": [
  "cl1329_keyan11/primary_29a/plane_29d/contract_29d.py",
  "92d6d509064f27cdb877f7c5ca952a66adb60904dea9decc8e29c9cec9fa2b68"
 ],
 "2975": [
  "cl1329_keyan11/primary_29a/plane_29d/records/contract_29d.txt",
  "07c4b48718289c1e241f7f3e12985108677c9955f6d5b40c9b6b470d0f8e8fc2"
 ],
 "2976": [
  "cl1329_keyan11/primary_29a/plane_29d/routes_29d.py",
  "bf41ba981c831bf960ccfb525e3a58f7d35f5d81457430a8fd38adc1c7f92b1e"
 ],
 "2977": [
  "cl1329_keyan11/primary_29a/plane_29d/records/routes_29d.txt",
  "79ec199cf5027abfa18500cd3dbd1723924fd4c215305db58b31159604cdbf12"
 ],
 "2978": [
  "cl1329_keyan11/primary_29a/plane_29d/plane_29d.py",
  "3bce433884b7d3a430fdf1c7c042ff41e1c9328d6a9ea6b6cd9e98e832248073"
 ],
 "2979": [
  "cl1329_keyan11/primary_29a/plane_29d/verify_plane.py",
  "5199be12938b34ec5972ea38475655795fb707d29ddddb2882a76a47cf8f2b63"
 ],
 "2980": [
  "cl1329_keyan11/primary_29a/plane_29d/gate_k.py",
  "fafeede4a0e31752479749c83ef7d4fd0bf4740b9b7624294efdeff2ef8d20d8"
 ],
 "2981": [
  "cl1329_keyan11/primary_29a/plane_29d/PLAN_PLANE_29D.md",
  "7933cc857a4b08f952a793cfec473ec5f9e11b4f05cb725f25ac13287e36e6ae"
 ],
 "2982": [
  "cl1329_keyan11/primary_29a/plane_29d/CLAIMS_PLAN_PLANE_29D.txt",
  "8af43d9937be829b1933db17c47fb8948446d7514626e99e514dbc044b5add8e"
 ],
 "2983": [
  "cl1329_keyan11/primary_29a/plane_29d/records/gate_plan_29d.txt",
  "83a4ce7bd939177d69839ad3d928fb92d5ac471bb6069307ac000f50014b4fec"
 ],
 "2984": [
  "cl1329_keyan11/primary_29a/plane_29d/records/verify_plane.txt",
  "717ecc9bf3f031aa91b9ae1056eeb4e84672ce88be7804df8cfa0269f5c0d93e"
 ],
 "2985": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/zero_fix.py",
  "5194a7510d77238cf7e9142e71762f7b762424a74c234f06dfff490f3393e038"
 ],
 "2986": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/records/zero_fix.txt",
  "f92c26170e064351aa7490221eecc32cdce3587d79a30dabcece938daa89f2ca"
 ],
 "2987": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/records/decision_fix.txt",
  "835974dd15a03d2f0685224df6a0cc66e33d00d636b09d5316cff8d01432a0fb"
 ],
 "2988": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/plane_29d.py",
  "2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71"
 ],
 "2989": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/verify_plane.py",
  "18e79040b0e0cf681757168ac5e238e1c1458780637a7f187c8ca6d5526c34b0"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
from difflib import unified_diff
for k in (2970,2981):doc(k)
for k in (2984,2985,2986,2987,16,2916,2924,2955):raw(k)
def bytes_of(i):
    p,h=ref[str(i)]
    data=(T/p).read_bytes()
    ck(p,hashlib.sha256(data).hexdigest(),h)
    return data
for a,b,line in [(2978,2988,109),(2979,2989,23)]:
    src,dst=bytes_of(a),bytes_of(b)
    x,y=src.splitlines(keepends=True),dst.splitlines(keepends=True)
    ck('line count',len(y),len(x))
    ck('different lines',[i for i,(first,second) in enumerate(zip(x,y),1) if first!=second],[line])
    expected=src
    if a==2978:
        changes=[('max(sum(map(abs,r)))','max(sum(map(abs,row)) for row in r)')]
    else:
        changes=list(zip(ref['2978'],ref['2988']))
    for old,new in changes:
        ck('source multiplicity '+old,src.count(old.encode()),1)
        expected=expected.replace(old.encode(),new.encode())
    for row in unified_diff(src.decode().splitlines(),dst.decode().splitlines(),ref[str(a)][0],ref[str(b)][0],lineterm=''):
        print(row)
    ck('exact bytes',dst==expected,True)
    ck('approved substitution',hashlib.sha256(dst).hexdigest(),hashlib.sha256(expected).hexdigest())
print('RESULT: PASS')
