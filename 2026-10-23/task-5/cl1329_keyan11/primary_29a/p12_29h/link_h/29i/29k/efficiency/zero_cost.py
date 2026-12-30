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
 "3231": [
  "cl1329_keyan11/primary_29a/p12_29h/meter_h.py",
  "d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce"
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
 "3260": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/chain_i.py",
  "91026305205d4f1fe458332b9da1985035d5e1870948fba9b40511cdcdf76949"
 ],
 "3286": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py",
  "377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"
 ],
 "3288": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/plane_29d.py",
  "2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71"
 ],
 "3319": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py",
  "6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b"
 ],
 "3325": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/wait_next.txt",
  "2da2667fa770a68cb64ba37633ee81a58e2487d2d55da07d52d480dba31e9322"
 ],
 "3371": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/HANDOFF_FULL_NEXT.md",
  "a3ca0be1a7e206e6f5a2099b93bdd3ce397496d109dc1dca3320494c934fe29e"
 ],
 "3458": [
  "cl1329_keyan11/primary_29a/block_29g/HANDOFF_BLOCK_29G.md",
  "dfd95c5b685687520fe0f6b519698b055cf0a96a09073148fd8d162178f5a633"
 ],
 "3460": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/HANDOFF_PLANE_29D_r2.md",
  "5f204999c1a3d9725ae69f523d7a8bd05ac0fab0ffe19c3ff64ae968928ffcad"
 ],
 "3500": [
  "cl_mainline_coord_resume_20261226/takeover/P12_METER_FIRST_29K.md",
  "2a35fca11abba2173159cfda3db9c0596c7967e6ad01dd91f3c72a798bd3785f"
 ],
 "3501": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_METER_FIRST_29K.txt",
  "6f541b36c76c5953641397975a030a6af2b72811266b241cbe7fa126c7277362"
 ],
 "3519": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "3526": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/HANDOFF_METER_29K_r2.md",
  "50ca4b371fc85ae4cf8ce9a72a21f8c95896c55fc458df88db5589a28cbddb6c"
 ],
 "3529": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/CLAIMS_HANDOFF_METER_29K_r2.txt",
  "f5e54b36a8db40f6cc30e1e5565b4dfc73a45c2bab3d435479ede8f552686a7a"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
for i in (3500,3202,3519,3232,3288,3239,3260,3231,3319,3233,3286,3371,3325,3458,3460,3526):
    if i in (3500,3526):
        f,h=ref[str(i)]
        lines=pair(T/f,h,ref[str(3501 if i==3500 else 3529)][1])
    else:lines=raw(i)
    if i==3202:continue
    for j,s in enumerate(lines,1):
        if s.startswith('```claims'):break
        if i in (3458,3460,3371,3325,3526) and not any(v in s.lower() for v in ('计时','耗时','用时','秒','rss','时长','peak','fraction','计量')):continue
        if i==3325:s=s[:300]
        if i==3519 and j>2:break
        if i in (3260,3231,3319,3286) and not s.startswith(('def ','from ','import ','class ')) and 'paired' not in s:continue
        print(i,j,s)
print('RESULT: PASS')
