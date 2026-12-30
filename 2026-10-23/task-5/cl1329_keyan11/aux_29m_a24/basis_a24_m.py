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
 "13": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "3725": [
  "cl1329_keyan11/aux_29l/HANDOFF_AUX_29L.md",
  "c1292364f0785df010202dbb9020ab2b2493ced033ed74c9f234f32a01195cbd"
 ],
 "3726": [
  "cl1329_keyan11/aux_29l/CLAIMS_HANDOFF_AUX_29L.txt",
  "701ddb8f9a5e09a2a745e4e4c368ecc947928c30c7cd2172d29586fc5060bde0"
 ],
 "3800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_main_29.json",
  "6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20"
 ],
 "3975": [
  "cl1329_keyan11/aux_29l_site/HANDOFF_AB01_29M.md",
  "73b64c5bfc107c5ea7b4e69a5152be2b12e1754aa21d749a6552b148e4ff19b8"
 ],
 "3976": [
  "cl1329_keyan11/aux_29l_site/CLAIMS_HANDOFF_AB01_29M.txt",
  "c84992ebdca9c3ce34e3809fa8ef857c5e7749089cb1830d1fedd38fda4f1006"
 ],
 "3977": [
  "cl1329_keyan11/aux_29l_site/HANDOFF_WF01_29M.md",
  "4f291f2b82116e410c31dcb8603f7c6b51c3d7038084a0eca961c329048e3ecd"
 ],
 "3978": [
  "cl1329_keyan11/aux_29l_site/CLAIMS_HANDOFF_WF01_29M.txt",
  "fdf62bf1ae13d2aa4e8d1a22bf479a2323c5d91c23a2e9bdc0e4ca7e63628955"
 ],
 "3980": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_A24_29M.md",
  "2215d352981dd56acc08794e5ec4203ce599861f6a221383a6ed15f87d016d27"
 ],
 "3981": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_A24_29M.txt",
  "48fbedf4fba0b85f6bf272e79822a31501813c034225a775cea36aa6e22ad7d4"
 ],
 "5100": [
  "cl_mainline_coord_resume_20261226/takeover/ORDER_SEPARATE_CELLS_29C.md",
  "017b2aa7378f5f0517b34a5918799eba59b5c274cbab0d2a78544041557340f0"
 ],
 "5117": [
  "cl1329_keyan11/aux_nd_28k_pass/HANDOFF_ONE_PASS_K.md",
  "174de5cf03d9abcbec5c83a5b077b5554be10ee0222b1678413ad44925d6f483"
 ],
 "5119": [
  "cl1329_keyan11/aux_nd_28k/HANDOFF_AUX_K.md",
  "bdee24b47dde9b3a257b2e7ed512529ae139b55e8fdceaacc21a0db0fb3744ec"
 ],
 "5160": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_AUX_PARALLEL_29L.md",
  "4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41"
 ],
 "5514": [
  "cl1329_keyan11/aux_29l_site/records/HANDOFF_ND01.md",
  "1f8107ecc3b963399d1abdc319ce4eb4d8e6db0e67a46c28e186e357b443e96d"
 ],
 "5515": [
  "cl1329_keyan11/aux_29l_site/records/CLAIMS_HANDOFF_ND01.txt",
  "3392b579dd096a50c6cc60a591fbc7ac1ca4c38794a65e27835b6424d3fbec10"
 ],
 "5517": [
  "cl_mainline_coord_resume_20261226/takeover/records/check_ND_29L.txt",
  "3dca6548693a383616660e2799b7b62a6fa5e9d13f217bbff46e2a5ebb628a7c"
 ],
 "5666": [
  "cl_mainline_coord_resume_20261226/takeover/records/review_dev08_and_AB_29m.txt",
  "482db70c123eeaccd7a3b7709769ce527875b9572ef6a5fe2c336a8d6908575c"
 ],
 "5697": [
  "cl_mainline_coord_resume_20261226/takeover/records/check_wf_store_29m.txt",
  "680ed58314c52ebbf3880d8006e53a26812fb2b80c806525506906e512f4af2d"
 ],
 "5716": [
  "cl_mainline_coord_resume_20261226/takeover/AUX_35_ASSIGNMENTS_28K_r2.md",
  "5fdbcc2c990d30cce114ba1006cef88a6573d3bf27b53888c217cb27a3af9b5a"
 ],
 "5717": [
  "cl_mainline_coord_resume_20261226/takeover/records/pending_owner_28k.json",
  "1f53cae4ea945fb06bc9c6abdf1c7b45231a1005338c7403da5c5e0545192172"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
p,h=ref['3980']
paper=pair(T/p,h,ref['3981'][1])
for i in (13,27,1800,3800,5100,5117,5119,5160,5517,5666,5697,5716,5717):
    j=str(i)
    line,=[l for l in paper if l.startswith('C'+j+' | ')]
    _,k,p,h=line.split(' | ')
    ck('source '+j,(k,p[3:].replace(chr(92),'/'),h),('sha',*ref[j]))
    v=raw(i)
    if i==3800:
        for w in ['同意 A24','另准限名单的既有无标签轨迹','排在第 2 项之后']:
            ck(w,any(w in l for l in v),True)
for i,n in [(5514,12808),(3975,12814),(3977,12815),(3725,0)]:
    p,h=ref[str(i)]
    v=pair(T/p,h,ref[str(i+1)][1])
    if n:ck('prior '+str(n),any(str(n) in l for l in v),True)
print('RESULT: PASS')
