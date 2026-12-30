"""Trace released ordinary text and static literal headers. Never import a producer or a reader."""
import ast
from hashlib import sha256
from pathlib import Path

listed=[
 [
  "cl_mainline_coord_resume_20261226/takeover/AUX_51_OWNERS_28I.html",
  "68e090368e586dd8a27763f276cd0ca23699c5cd91836c90d15abbc5a52635df"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/dense_subset118/DELIVERY_CL1187_118_SUBSET_01M_PACKAGE_20261214.md",
  "b068101fb9b25af34020bcb9464725c229385176877a830a2be02fc6eb892d6b"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/dense_subset118/scripts/arm118_subset_02.sh",
  "07b29035fe61851a06f5cf4fd9108cfc418003e89e41bbc4ac954414e02d6fa9"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/dense_subset118/scripts/baseline_main118_118_subset_02.sh",
  "0b1a662d0ffa7050d878b974d58b8bebbb22ff5461a4c872f01f5654d0a520bf"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/dense_subset118/scripts/baseline_reader133_118_subset_02.sh",
  "b012c1e641f274b6d0a54cf725ec6e13c0a70117bf21fa31a7fff32a39ba6f19"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/dense_subset118/code/subset_job.sh",
  "73736ba86c7a82c43581a0dbf1995add45b0ee1b88161884cfcc0a5ba2443c9a"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/dense_subset118/code/check_pos.py",
  "246af0f71430aacc5ad474225d46d7a21c40ca088694fd439d0e7c6ecf8a02d8"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/dense_subset118/code/run_shard.py",
  "5ab2cd5f58ed830db9f5dbf0e48db828e7a55f491ba062bb77e2af544d36e37e"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/dense_subset118/code/total_subset.py",
  "8609defbceccb5d9df19248162f22ddf5ed8c4b8209c77c79fc47494bdfa3f7f"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1315_dense/STATUS_CL1315_DENSE.md",
  "9faec031098d61aa7a16386d3c9d936d4b53b5bcb10dbbfc04f11489e9d339f5"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/bridge/reader.py",
  "8f2c53e73df5139130c93025d1262664d3deb7ce97e4af0fe7d2b322f74a08c8"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/bridge/transfer.py",
  "c6f495a0544599765f84f6566cd7a3ea15f15c0362549d9ce944a3e08b9e15d4"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/bridge/anchors22.py",
  "3557cd679d76de6b6e1f08c8b6f524d5c7f2527f324f6cfa3525b1ff29d0d8b3"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/bridge/source22.py",
  "cc97a152a1452ad7185150053150ef6f2e57b68b2476e9023abd9241a3dc9b71"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main_candidate_CL1318.py",
  "76f42e625658c69535c9ed8fdc28584e843221fd9e3da1945c3e0dffd8e36968"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/r9_input.py",
  "f1f19dbf0a33db89cd7f1d5eeb80161b122938149b7c5f2b7e4d281552782bb1"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/primitives.py",
  "dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/k31_cl1027/cl1084_g/candidate/ledger.py",
  "5c902d953522e011a8abc7fc709ad70ee99e5627b207e99a5cd9a58bda0504e4"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/k31_cl1027/cl1084_g/candidate/reader_r2.py",
  "520f92d4f31bf653d0872ed0b2630c73815e634de444cbfebb7ae8f64d48ca5e"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/k31_cl1027/cl1114_h/policies/policies.py",
  "23fa02647aa2c3fc865d7d3c90c65d8f9f347d82ad8f598907323a9829b4b455"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/k31_cl1027/cl1114_h/projection/projected.py",
  "5fb6d2b0e44c24f52a04f8379b9ab6295a93704f58df239fdfcebc418a28c3e1"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/items18.py",
  "0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/wrappers.py",
  "04d531e3a355d53c6ecfadad2eb30b43ee927c420c34db949b7f5cfcc15b1783"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/registrar24.py",
  "45f4110fb50b269e19a414a6cfe2342debe140025fec8f2cd94500ee62ab7c03"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/t1_receiver29.py",
  "4c64a8b16f2793af9dbf48840b85fbb2142c95d9ad32ef77f4928e4a8531ef6f"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/paper23.py",
  "7494b89d6367200de35b0c48620ae596f7eacdc001d3b33dddb8dbf66ff3df78"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/paper24.py",
  "b9b5eb2f87fa240f72e5b548955609fa4f87d93f55dd064d3b5fb947ec8f3169"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/paper29.py",
  "743418030a7118b3b44f916201a531bca2f808f39456aea5ae4ef37e7c400bba"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/outer30_r2/summary30.py",
  "16f6c8e833527202c158fbc595e1b4fad443e5027d87d9ce23faf32df94a5dac"
 ]
]
docs={}
def check(k,v,e):
    print(k,'observed='+repr(v),'expected='+repr(e),flush=True)
    if v!=e:
        raise AssertionError(k)

for n,(file,expected) in enumerate(listed,27):
    b=Path(file).read_bytes()
    check('C%d'%n,sha256(b).hexdigest(),expected)
    docs[n]=b.decode('utf-8-sig')

def source(n,line):
    return docs[n].splitlines()[line-1]

def field(n,key):
    for node in ast.parse(docs[n]).body:
        if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id==key for t in node.targets):
            return node.value
    raise AssertionError(key)

def assigned(n,key):
    return ast.literal_eval(field(n,key))

def member(n,line,words):
    check('C%d.%d'%(n,line),all(x in source(n,line) for x in words),True)

for num in (29,30,31):
    name,pin=listed[num-27]
    check('C28:entry:'+str(num),next((line.rsplit('|',1)[1].strip() for line in docs[28].splitlines()
         if '| sha |' in line and name.replace('/','\\') in line),None),pin)
for i,n in [(1538,33),(1541,34),(1543,32),(1544,35)]:
    file,pin=listed[n-27]
    check('C29:'+str(i),source(29,i).split(),[pin,'code/'+Path(file).name])
check('C29:1539 r7 from C28:37',source(29,1539).split()[0] in source(28,37),True)
member(29,1663,['sha256sum -c','subset_job.sh check'])
member(29,1664,['tmux new-session','subset_job.sh'])
for num,chosen in [(30,'main118'),(31,'reader133')]:
    member(num,3,['BASELINE','exit 1'])
    member(num,4,['echo '+chosen,'BASELINE'])
member(32,49,['run_shard.py'])
member(32,60,['total_subset.py'])
member(32,91,['nothing else is started'])
member(34,21,['check_pos.ARMS.values()', 'n0_ledger_r7.py'])
member(34,22,["'--arms', arms"])
arms=assigned(33,'ARMS')
check('original-arm-map',list(arms.values()),[('N1',.1,1,0),('N1b',.1,3,0),('N2',.01,2,0),('N2',.1,2,1)])
check('total-keys',list(k.value for k in field(35,'want').keys),list(arms))
member(35,26,["baseline=recs[0]",'list_sha256=','shards='])
member(36,7,['Original subset','both lanes exiting zero'])
for n,k in ((42,'R9'),(43,'PRIMITIVES'),(45,'READER')):
    check('bridge-'+k,assigned(37,k),listed[n-27][1])
member(37,51,['outside'])
member(37,53,['speed','slots'])
member(42,119,['outside'])
member(41,100,['B4 input agreement'])
member(41,101,['B4 order'])
member(45,156,['max(0.', 'D.max()'])
member(45,164,['Hcomb','Hdel'])
member(41,192,['cl197_bootstrap','PREFIX_ROWS'])
member(48,189,['mean=', 'ci95='])
member(47,246,['build_matrix'])
member(46,179,['acted=', 'int(v.sum())'])
for n in (51,52,53,54):
    file,pin=listed[n-27]
    check('registrar:'+str(n),assigned(50,'PINS')[Path(file).stem],pin)
names=assigned(52,'HEAD')+assigned(53,'EXTRA')+assigned(54,'SIGNED')
check('columns per writer',[len(assigned(n,k)) for n,k in [(52,'HEAD'),(53,'EXTRA'),(54,'SIGNED')]],[13,5,15])
check('writer_to_recipient',list(names),ast.literal_eval(field(55,'HEAD').func.value).split())
member(54,67,['head + SIGNED'])
member(51,22,['paper29.safe'])
member(55,50,['==HEAD'])
member(37,145,['independent_unlabelled_match'])
member(37,156,['bound_entry','ledgers'])
member(41,97,['accepted','readback_sha'])
member(41,362,['private(out,p,z)'])
member(50,170,['main.accepted'])
member(50,232,['complete','primary','supplement'])
print('28J ordinary static links done')
