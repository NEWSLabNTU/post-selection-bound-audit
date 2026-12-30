from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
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
 "185": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md",
  "437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"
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
 "2903": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md",
  "a679403f5a95b31c87cacac6df2f817b55d58bb0f93e7ecf4e0e1a072406e17b"
 ],
 "2916": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py",
  "377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"
 ],
 "2919": [
  "cl1329_keyan11/primary_29a/records/contract29.txt",
  "3e45a7209e3f1bf6c7f46ec6f00f092274d9827e18ebac04145bc142267955ac"
 ],
 "2920": [
  "cl1329_keyan11/primary_29a/gate_k.py",
  "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"
 ],
 "2924": [
  "cl1329_keyan11/primary_29a/p12_bridge.py",
  "d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d"
 ],
 "2940": [
  "cl1329_keyan11/primary_29a/records/session29.json",
  "3f92037fa626e68862be6b1d70af97059b36748ce3c0693e7bd6459d89376645"
 ],
 "2941": [
  "cl1329_keyan11/primary_29a/audit29.py",
  "85a20bfb5ec17336353e47758531a7f060e62ceadcc3be3f576894004ee9a9d3"
 ],
 "2942": [
  "cl1329_keyan11/primary_29a/records/audit29.txt",
  "b741eeed8755b835721c49a891bbee22bffcbeb9875d66ee1869a9821b5ba84a"
 ],
 "2943": [
  "cl1329_keyan11/primary_29a/HANDOFF_P12_29A.md",
  "8e20bffcaa61e99cefb92b6e4ea62f1dd64d2c3576cfd9cd702776eb0c59f5af"
 ],
 "2944": [
  "cl1329_keyan11/primary_29a/CLAIMS_HANDOFF_P12_29A.txt",
  "c632382aec51019dfe6d7d575ab74cfc36e0d6bf709d2c6ac8b638aea91e07c5"
 ],
 "2945": [
  "cl1329_keyan11/primary_29a/records/gate_end29.txt",
  "b8e217336333b3c9f5881e1a757bb84e384faf4042dad46dc42b806d8e61fadf"
 ],
 "2950": [
  "cl_mainline_coord_resume_20261226/takeover/P12_SHARED_TARGET_29A_ADD.md",
  "3cbe25b90ed4c2f9196e97bbc503023f1a16eddfd3e1d1472a70fa419a7abf98"
 ],
 "2951": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_SHARED_TARGET_29A_ADD.txt",
  "6fc8e21cad146d587a46283a34410b849eebee712800f635efb37061f3aa31db"
 ],
 "2952": [
  "cl1329_keyan11/range_a04_28e/CONDITIONAL_REGISTER_28E.md",
  "2914da6d920d6e769f4d2513ca764968dc332cc3228e2a442a638b92a9d70328"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
for i in (2950,2902,2952):
    for j,s in enumerate(doc(i) if i==2950 else raw(i),1):
        if s.startswith(chr(96)*3+'claims'):break
        if i!=2902:print(i,j,s)
for i in (2900,2943):doc(i)
for j,s in enumerate(raw(2924),1):
    if s.startswith('def ') or any(x in s for x in ('seed/','y=row','u=y-','y+=')):print(j,s)
print('RESULT: PASS')
