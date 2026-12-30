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
 "3226": [
  "cl1329_keyan11/primary_29a/p12_29h/intake_h.py",
  "6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf"
 ],
 "3228": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/common_link.py",
  "78c7ab85c6584dd2a6d46350d4db0847595bd79c4e61b42a458f1fdd2b35c3ae"
 ],
 "3230": [
  "cl1329_keyan11/primary_29a/p12_29h/r4/entry_h.py",
  "d8e7301d671fb131f8cf878c5a9b182fa3a6c7e97b9df6b7be8186618f24163c"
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
 "3237": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/student28c.py",
  "e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca"
 ],
 "3239": [
  "cl1329_keyan11/primary_29a/block_29g/reduce_29g.py",
  "596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa"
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
 "3287": [
  "cl1329_keyan11/primary_29a/shared/shared_target.py",
  "1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361"
 ],
 "3288": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/plane_29d.py",
  "2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71"
 ],
 "3307": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/custody_i.py",
  "771c4273f6e1fb41dbd95d15306e0f689e5b458aba846beb98b173926fbaa7d6"
 ],
 "3319": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py",
  "6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b"
 ],
 "3325": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/wait_next.txt",
  "2da2667fa770a68cb64ba37633ee81a58e2487d2d55da07d52d480dba31e9322"
 ],
 "3353": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/stage_r2/autobot_next_r2.py",
  "241d0b7074afa11e3921f2125296d4752d2e7f8fd5f038a4e8c22468a295c82c"
 ],
 "3361": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/stage_r2/records/verify_packets_r2.txt",
  "039ff2b0283b18128ef98d1b0b4790028f14d98e6011c5cb9582de5d3faabd30"
 ],
 "3404": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/next/owner_next_r2.py",
  "c55c529788c4d52638dc1a7d188ab50b1a9f3b5943e4458e976c21778b650ba8"
 ],
 "3420": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py",
  "ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e"
 ],
 "3426": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/runtime_open.tsv",
  "bf3f4c1e7d95d035240cabd4998026e9c778f14c0bf745070f7510ca14e5af33"
 ],
 "3431": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/check_sup.txt",
  "702da5bd4c0b9758609b5180c04ba7e01bd91421446fef4a53cd783e79dfe7cc"
 ],
 "3504": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/AB_29J_STAGE.tsv",
  "3b2d530a3a4b5de812673d130f4851c4314c541a7681bf33423e7c2ccc84d776"
 ],
 "3508": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/deps_next.tsv",
  "4c7e7ada176354f2fd2a99a6c589f794feda57b57f5c7cada7dbaa9c5bd99d01"
 ],
 "3509": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/worker_ab_29j.py",
  "92250e76597923fbf8649d81b53c5066b4c2315b2d21dae6d1fef65bf0a84ff3"
 ],
 "3511": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/autobot_c436_owner_r2.py",
  "3ccc6ddeeadb747d71d5ba6b535a7b470cb40fac82cd10ec8280fa43f99e26c3"
 ],
 "3512": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/autobot_source_29i_r2.py",
  "d1531c99765a691e1dc28168a5a71d82fde532e1802c097f8da89f1a1acca065"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)

from pathlib import PurePosixPath as P
import ast,csv
def parse(i):
    return list(csv.DictReader(raw(i),delimiter='\t'))
def constants(i):
    lines=raw(i);tree=ast.parse('\n'.join(lines));v={}
    for n in tree.body:
        if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name):
            try:v[n.targets[0].id]=ast.literal_eval(n.value)
            except (ValueError,TypeError):pass
    return v
def path(i):return P(ref[str(i)][0])
stage={x['path']:x['sha256'] for x in parse(3504)}
dep=parse(3508)
rt=raw(3426)
for j,s in enumerate(rt,1):print('runtime',j,s)
for i in (3404,3307,3228,3226,3287):
    for j,s in enumerate(raw(i),1):
        if i in (3404,3307) and not (s.startswith(('def ','class ','from ','import ')) or 'require(' in s or 'sys.' in s):continue
        print(i,j,s)
a=constants(3509);b=constants(3511);w=constants(3250);c=constants(3260);m=constants(3319)
for p in (3509,3511):
    ck('layout T5 '+str(p),str(path(p).parent.parents[6]),'.')
ck('source of owner',stage[str(path(3511))],a['OWNER_SHA'])
ck('deps source',stage[str(path(3508))],b['TABLE_SHA'])
ck('AutoBot worlds',a['WORLDS'],tuple(k for k,v in w['ORDER']))
ck('three seeds',c['TAGS'],('06','07','08'))
ck('common draws',constants(3232)['N'],2000)
for key in ('ab','wf'):
    allow={'common','wf_pinned_common'}
    if key=='ab':allow.update({'ab_io','ab_bridge','ab_pure'})
    else:allow.add('wf_owner')
    needed=[x for x in dep if x['role'] in allow]
    for x in needed:
        p=x['source'];h=x['sha256']
        if key=='ab':ck('AB stage '+p,stage.get(p),h)
        else:
            ck('WF shared list '+p,any(p in s and h in s for s in rt),True)
        ck('posix '+p,not P(p).is_absolute() and '..' not in P(p).parts and str(P(p))==p,True)
        # Source code only, no execution or data import.
        if p.endswith('.py'):
            lines=read(T/p,h)
            ast.parse('\n'.join(lines),filename=p)
    print(key,'required',len(needed),'unique',len(set(x['source'] for x in needed)))
for i in (3420,3231,3353,3239,3288,3233,3237,3259,3230):raw(i)
for i in (3431,3361,3325):
    lines=raw(i)
    print('previous only',i,lines[-3:])
print('RESULT: PASS')
