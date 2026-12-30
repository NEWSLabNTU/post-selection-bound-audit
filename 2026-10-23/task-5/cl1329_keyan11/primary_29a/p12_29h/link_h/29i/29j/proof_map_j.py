from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[5]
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
 "3230": [
  "cl1329_keyan11/primary_29a/p12_29h/r4/entry_h.py",
  "d8e7301d671fb131f8cf878c5a9b182fa3a6c7e97b9df6b7be8186618f24163c"
 ],
 "3232": [
  "cl1329_keyan11/primary_29a/p12_29h/paired_h.py",
  "27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b"
 ],
 "3233": [
  "cl1329_keyan11/primary_29a/block_29g/blocks_29g.py",
  "f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4"
 ],
 "3235": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/sample28c.py",
  "19e13011b500fe07774a45f125cb255634926594034ce9306aad220d5c6f2365"
 ],
 "3237": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/student28c.py",
  "e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca"
 ],
 "3239": [
  "cl1329_keyan11/primary_29a/block_29g/reduce_29g.py",
  "596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa"
 ],
 "3247": [
  "cl1329_keyan11/primary_29a/p12_bridge.py",
  "d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d"
 ],
 "3248": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/book16.py",
  "6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83"
 ],
 "3250": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/worlds_i.py",
  "86b142b20631eb9e070728ebeb2b745f18a0d0ab5f37436f371bbd373e89de2a"
 ],
 "3259": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/weights_i.py",
  "08c4adff64cc61b38f6a0bdfd7719a7dbead65eb75b9dbeb43e3fdecb9dc4906"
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
 "3295": [
  "cl958_reviewer_tools_v6/r3/commit_gate.py",
  "784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb"
 ],
 "3296": [
  "cl958_reviewer_tools_v6/r3/review_rules.py",
  "1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505"
 ],
 "3302": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/HANDOFF_COMMON_29I.md",
  "1f57b3fa297f3af4c91b5fb7198d56a892ddbcd09a9ac13b80ff78618b95b04d"
 ],
 "3303": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/CLAIMS_HANDOFF_COMMON_29I.txt",
  "204567afc85419080c5bc49a50e2294aa85653922cc2f70cbd52d58cbcce788f"
 ],
 "3318": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/gate_next.py",
  "2d14abf45f9c076c2be93a2bf0c83c5e59e962bb02113cdf42039a28fbcfbf16"
 ],
 "3319": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py",
  "6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b"
 ],
 "3352": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/stage_r2/ab_collect_r2.py",
  "9cc86888907f7f932c53e1bd7b12ddb9089edbd0697d79c97c0c2ae425de2e33"
 ],
 "3353": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/stage_r2/autobot_next_r2.py",
  "241d0b7074afa11e3921f2125296d4752d2e7f8fd5f038a4e8c22468a295c82c"
 ],
 "3371": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/HANDOFF_FULL_NEXT.md",
  "a3ca0be1a7e206e6f5a2099b93bdd3ce397496d109dc1dca3320494c934fe29e"
 ],
 "3372": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/CLAIMS_HANDOFF_FULL_NEXT.txt",
  "db5675fbcc081cdb9337931799f6972d14523589846cbdd680c80b64a92360a1"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)

import ast
root=T/'cl1329_keyan11'
p=root/'primary_29a'
for folder in [(T/ref['3248'][0]).parent,(T/ref['3237'][0]).parent,p,p/'shared',p/'block_29g',p/'plane_29d_r2',p/'p12_29h/r4',p/'p12_29h/link_h']:
    print('ordinary index',folder.relative_to(T),[x.name for x in folder.iterdir() if x.suffix=='.md' and x.name.startswith(('HAND','PLAN','REPORT','DELIVER','ACCEPT'))])
for i in (3302,3371):doc(i)
for n in (3248,3237,3247,3232,3233,3239,3260,3259,3288,3286,3353,3319,3230,3250,3235,3352):
    lines=raw(n)
    t=ast.parse('\n'.join(lines))
    for f in t.body:
        if isinstance(f,(ast.ClassDef,ast.FunctionDef)):print('function',n,f.name,f.lineno,f.end_lineno)
    if n in (3232,3233,3239,3248,3288,3260,3237,3353,3259):
        for j,s in enumerate(lines,1):print(n,j,s)
print('RESULT: PASS')
