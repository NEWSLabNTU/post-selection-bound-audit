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
    ck(p.name+' bound',hashlib.sha256(b).hexdigest()==h,True)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "5340": [
  "cl_mainline_coord_resume_20261226/takeover/ND_BOOK_30A.md",
  "8cc50d0d82285f56b1b0104d8333835a892b6caebcffc78aa60ba42e7d3328ba"
 ],
 "5341": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_BOOK_30A.txt",
  "ec76e44bb500e034165bb99db4a852947382152f337c5811d1890c7de36ded61"
 ],
 "5390": [
  "cl_mainline_coord_resume_20261226/takeover/PARALLEL_PORTS_30D.md",
  "5ac34154d9ed0e189717122d6ef3ccf85102249b9043ca99eb94a915445249c4"
 ],
 "5391": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PARALLEL_PORTS_30D.txt",
  "3e3ee0cb95342d1a697f16ec08b93f393599748aedeafe167ed17fb991cc99bd"
 ],
 "5412": [
  "cl1329_keyan11/aux_30d/HANDOFF_D.md",
  "0f76c9ae0ae31433064b3e3567fb40553af45f771c70e8926b83f4e2ad15b48e"
 ],
 "5413": [
  "cl1329_keyan11/aux_30d/CLAIMS_HANDOFF_D.txt",
  "49586bcca1da87de2d74f9c04b0d48e202caf64fdfe26ae995391f53dd28c76a"
 ],
 "5428": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r3/fit_n_r3.py",
  "e7494f82a46ad9b74e974c3d9485aee62cf7fae867b0a8a9fad2f85d9e4e9f3a"
 ],
 "5449": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/runtime_n/runtime_n.py",
  "b4fa356a10fa485c45f35e4a19b8a52cdb99016fcb97e746e981a0ce6151d664"
 ],
 "5454": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/joint_n/teacher_r3/single_r3.py",
  "cbeded58a8fdc023edbd29bb668af3f5d492fd665d5f2763a743091753b9ead9"
 ],
 "5455": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/ndp_m.py",
  "16480e6dcec13cbf5f716c399af717bc849b70c280cc03f18335716bf67ee6d3"
 ],
 "5456": [
  "cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/f029.py",
  "1cbc510b4dafeef45146ddb0c8e95be69d228bb5d86a25155379e7acc17bb7b9"
 ],
 "5457": [
  "cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/r2/job29r2.py",
  "a89ac8a4119869e1bea592762c6433ada5a44c35d1f0972c490b504889e0d5e6"
 ],
 "8412": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_30a.py",
  "ccb10f5ca53fec7345b070935053a89600dcab5fdcaa7b345bd4789e5b65eb0e"
 ],
 "8419": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_resource_30a.json",
  "aa9cf31659ca3c19bc8b266d31353fde74d0a6979e4bb455d3002b79491d5ca7"
 ],
 "8420": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_delta_30a_result.txt",
  "5ef70ca6b01781844989f2e3db28f347512c2558ac43ebc3b92b99712aee1fd4"
 ],
 "8800": [
  "cl_mainline_coord_resume_20261226/takeover/DIRECT_30E.md",
  "a415a6b12185db8654400037a41f81ffb4ffa8f4156789db13d2a52539c837e7"
 ],
 "8801": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DIRECT_30E.txt",
  "40ed21ff83331029930239dc0fcc46350023296ca5c917cc0f22347200a2850d"
 ],
 "8804": [
  "cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md",
  "60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945"
 ],
 "8805": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_BUDGET_29N.txt",
  "f0edb78049d8f814f3232a89759ac1cbbef25aff7ce50bf19d85ddb6622bd3c7"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])

import re
def clean(s):
    return re.sub(r'(?i)\b[a-f0-9]{24,}\b|(?:[A-Za-z]:[\\/]|/(?:home|mnt|root|opt|srv|var|tmp|scratch|data)/)\S+|(?:[a-z0-9_.\-]+[\\/]){3,}[\w./\\\-]+','<held>',s)
def cites(doc):
    return {int(v[0][1:]):[v[2].replace(chr(92),'/').removeprefix('T5/'),v[3]] for l in doc if ' | sha | ' in l and l.startswith('C') for v in [l.split(' | ')]}
def install(i,pair):
    ref[str(i)]=pair
    print('bind',i,pair[0],pair[1])
def desc(i,doc,show=lambda s:True):
    for n,l in enumerate(doc,1):
        if l.startswith(chr(96)*3+'claims'):break
        if l and show(l):print('note',i,n,clean(l))
    print('pointers',i,[(k,Path(p).name) for k,(p,h) in cites(doc).items() if p.endswith(('.md','.py','.tsv','.sh','.ps1'))])

a=cites(verified(8800,8801))
for k,j in [(8168,5340),(8169,5341),(8158,8412),(8288,5390),(8289,5391)]:ck('source link '+str(k),a[k],ref[str(j)])
for j,k in enumerate([8319,8320,8323,8324,8327,8328],8810):
    f,h=a[k]
    print('administrative reference',k,Path(f).name,Path(f).parent.name.split('_')[0],Path(f).suffix)
    install(j,[f,h])
for i in (5340,8804):
    d=verified(i,i+1)
    desc(i,d)
d=verified(5412,5413)
print('existing D',[(n,clean(l)[:120]) for n,l in enumerate(d,1) if '## R2' in l or 'prior(' in l or '原基表' in l or '实物未核' in l])
for i in (8412,8419,5428,5449,5454,5455,5456,5457):
    for n,l in enumerate(raw(i),1):
        if i==8419 and len(l)>500:continue
        if re.search('(?i)TREE|[0-9]\\s*\\*\\s*G\\b|WALL|memory|reserve|budget|private|^(class|def) |batch_size|BLOCK|deadline|timeout|chunk|581?58|5858|GiB|MiB',l):
            print('excerpt',i,n,clean(l)[:320])
root=T/'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k'
for rel in ('.','29n','29n/next_n','29n/next_n/step_o','29n/next_n/step_o/repair_o','29n/next_n/step_o/repair_o/joint_o'):
    p=root/rel
    if p.is_dir():
        print('local candidates',rel,sorted(x.name for x in p.iterdir() if x.suffix in ('.md','.tsv','.py') and re.search('(?i)budget|estimate|cost|reserve|workset|space|hand[o0]ff|resource|resident|memory|measure|meter|bound|live|runtime',x.name)))
print('RESULT: PASS')
