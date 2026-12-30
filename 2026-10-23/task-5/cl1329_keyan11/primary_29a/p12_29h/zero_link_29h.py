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
 "2902": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "2952": [
  "cl1329_keyan11/range_a04_28e/CONDITIONAL_REGISTER_28E.md",
  "2914da6d920d6e769f4d2513ca764968dc332cc3228e2a442a638b92a9d70328"
 ],
 "3020": [
  "cl_mainline_coord_resume_20261226/takeover/P12_FIRST_PAIR_29H.md",
  "fa2f07285bed93a8f79b7abe57d12fbae792fe13637dd714ca44af7493f14067"
 ],
 "3021": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_FIRST_PAIR_29H.txt",
  "84aab60699b9bdf57b1a7e431b827cc3d046f2492d4f94ec5361bbf30742e89c"
 ],
 "3030": [
  "cl1329_keyan11/primary_29a/p12_29h/gate_k.py",
  "fafeede4a0e31752479749c83ef7d4fd0bf4740b9b7624294efdeff2ef8d20d8"
 ],
 "3031": [
  "cl1329_keyan11/primary_29a/p12_29h/CONTRACT_P12_29H.md",
  "9c3cc4afb200d7ad3a3cbc116c3542cc02dc19796b7bc67e122e2c0f8aa24b4c"
 ],
 "3032": [
  "cl1329_keyan11/primary_29a/p12_29h/CLAIMS_CONTRACT_P12_29H.txt",
  "6929085c0b8be9b67e202e017fae20286e9d999643b2d3594ba8e19024bbc039"
 ],
 "3039": [
  "cl1329_keyan11/primary_29a/p12_29h/intake_h.py",
  "6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf"
 ],
 "3040": [
  "cl1329_keyan11/primary_29a/p12_29h/meter_h.py",
  "d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce"
 ],
 "3041": [
  "cl1329_keyan11/primary_29a/p12_29h/paired_h.py",
  "27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b"
 ],
 "3074": [
  "cl1329_keyan11/primary_29a/p12_29h/r4/reduced_h.py",
  "6904fd4f76ad5d0f93dd4dd6e10ae1624941a16e573771655640bc69ea492b3d"
 ],
 "3075": [
  "cl1329_keyan11/primary_29a/p12_29h/r4/entry_h.py",
  "d8e7301d671fb131f8cf878c5a9b182fa3a6c7e97b9df6b7be8186618f24163c"
 ],
 "3079": [
  "cl1329_keyan11/primary_29a/p12_29h/r4/records/verify_groups_h.txt",
  "d4b0bdac46dae89b82bcc19e88d566ec347c3d27b048eb179b64267ac46ea8c8"
 ],
 "3084": [
  "cl1329_keyan11/primary_29a/p12_29h/HANDOFF_P12_29H.md",
  "32903089f0da9ea5a4fca641427a09f32e6304765839c5d4a800e09deb501096"
 ],
 "3085": [
  "cl1329_keyan11/primary_29a/p12_29h/CLAIMS_HANDOFF_P12_29H.txt",
  "204a9cb53f48d4120f2f000791376c455a87046cda2244b1013d15e76a26c882"
 ],
 "3086": [
  "cl1329_keyan11/primary_29a/p12_29h/records/gate_end_29h.txt",
  "54eb062b6407ed403cad04c674c43cdd260433a60b8431d5ecf45de012c61d98"
 ],
 "3090": [
  "cl_mainline_coord_resume_20261226/takeover/P12_COMMON_LINK_29H.md",
  "cb74de472afea145c095bdb5e52d54ea196aab50b797f6fde3164139a758d60f"
 ],
 "3091": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_COMMON_LINK_29H.txt",
  "ca921e6ea012716a22f59e38b9907f81d3abe82c32127ab143bd37517f84a3cf"
 ],
 "3092": [
  "cl_mainline_coord_resume_20261226/takeover/P12_FIT_LINK_29H.md",
  "31c04314f3b7d64bf6bf32517b40895b7f9c410ede2aca680b3505fa00a63849"
 ],
 "3093": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_FIT_LINK_29H.txt",
  "1cfc15ff2cba76ad583f02a4daf9790060aba8d7acb46836a1aa065838a05d83"
 ],
 "3094": [
  "cl_mainline_coord_resume_20261226/takeover/records/p12_two_ports_29h.txt",
  "b7e76c6b83411bb5bb900ccfde3c80ef3853aa1a961e57d035e266fd175b5dab"
 ],
 "3095": [
  "cl1329_keyan11/primary_29a/shared/HANDOFF_SHARED_29A.md",
  "ec57da8c266a770838a04339b94b1550b65e4f31fbbaf7f50393f9d220ab2033"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
for i in (3090,3092,2902,3031,3094,3079,3075,3074,3040,3041,2952,3095,3084,3086,3020,3030,3039):
    rows=doc(i) if i in (3090,3092,3031,3084,3020) else raw(i)
    for j,s in enumerate(rows,1):
        if s.startswith(chr(96)*3+'claims') and i!=3090:break
        if i in (3090,3092,2902,3094,3095,2952) or i==3079 and s.startswith(('RESULT','exit ','shape ')) or i==3084 and '入口' in s:
            print(i,j,s)
for name,h in [('research-core','2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2'),('research-analysis','c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f')]:
    doclines=read(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md',h)
    print('工具',name,h)
    for j,s in enumerate(doclines,1):print(name,j,s)
print('RESULT: PASS')
