from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[6]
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
 "3202": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "3232": [
  "cl1329_keyan11/primary_29a/p12_29h/paired_h.py",
  "27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b"
 ],
 "3233": [
  "cl1329_keyan11/primary_29a/block_29g/blocks_29g.py",
  "f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4"
 ],
 "3239": [
  "cl1329_keyan11/primary_29a/block_29g/reduce_29g.py",
  "596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa"
 ],
 "3248": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/book16.py",
  "6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83"
 ],
 "3286": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py",
  "377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"
 ],
 "3288": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/plane_29d.py",
  "2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71"
 ],
 "3519": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "3552": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/one_block.py",
  "384bdf89c4306c8112ba58ff793ce78d7781b8244c3a18d76a80c2368855a472"
 ],
 "3553": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/cap_cost.py",
  "12fa1c3b84005c4cf4911ccfd2c7cf22cb77eda536ad5adc41d39f64cc8ac341"
 ],
 "3558": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/records/cost_2.txt",
  "abd2ceb9a9f61a1cba06ed00dcc752e4e88c2c32cd4197b61e95bbec4aff91a3"
 ],
 "3559": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/records/cost_4.txt",
  "08a0832fb4f4ee44aa6b6385cd847d33bc90f7e5bc2f909385783b7454eae0d3"
 ],
 "3560": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/records/cost_8.txt",
  "bb6873c7647115513363ab731a70f359e3053fea09c3a563f9634f344eb36831"
 ],
 "3567": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/HANDOFF_COST_29K.md",
  "eea8174b9a155a9f5753aa18a5344b0339b35cd4f9ed2f662199fcc8af333045"
 ],
 "3568": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/CLAIMS_HANDOFF_COST_29K.txt",
  "39364c474b32933a4ffb87c829b02a98986fcfd58587143858ef0c69b60454b2"
 ],
 "3570": [
  "cl_mainline_coord_resume_20261226/takeover/P12_PC_INNER_BAND_29K.md",
  "2d912b598e68321797555535956938e4fd3d0c2a7dfbf943b87f6abed91082a1"
 ],
 "3571": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_PC_INNER_BAND_29K.txt",
  "47d887a77f38d7aa14242d302ea27fed1c30ad01f4189c3320d5f9d8e69a0f28"
 ],
 "3572": [
  "cl_mainline_coord_resume_20261226/takeover/p12_exact_inner_k/plane_29d.py",
  "9a614677395284455cf1055c61ae5ee19bb7f4311483b481740fbb0e2353bacb"
 ],
 "3573": [
  "cl_mainline_coord_resume_20261226/takeover/p12_exact_band_k/band_k.py",
  "b0dfe0138f426ceeb6ad84956f5853c6997554f21cbcd0c4ddd83da630872659"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import difflib
for k in (3570,3202,3519,3572,3573,3567,3552,3553,3558,3559,3560,3232,3233,3239,3248,3286,3288):
    if k in (3570,3567):
        p,h=ref[str(k)]
        s=pair(T/p,h,ref[str(k+1)][1])
    else:s=raw(k)
    if k in (3570,3573):
        for j,line in enumerate(s,1):print(k,j,line)
    if k==3572:cand=s
    if k==3288:print('\n'.join(difflib.unified_diff(s,cand,'original','candidate',lineterm='')))
    if k in (3558,3559,3560):
        ck(str(k)+' previous exit',s[-1],'exit observed 0 expected 0')
        ck(str(k)+' previous tail',s[-3],'RESULT: PASS')
print('RESULT: PASS')
