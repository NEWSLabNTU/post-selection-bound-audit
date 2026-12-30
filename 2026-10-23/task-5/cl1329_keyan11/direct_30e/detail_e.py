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
 "5330": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/client_q.py",
  "288dac210246e2b732e786e56125450aefe7d8423339b9d03e9585b0c11e6319"
 ],
 "5331": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/parent_q.py",
  "09cd6f4d1bc0804125740bf679606768929c5b8cd10cabf54c45eed061d85a30"
 ],
 "5426": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/training_j.py",
  "ae5ff76960defea2eba8bfb6a6a80561ddc87badcd1b6dd3a59293960dee4dde"
 ],
 "5428": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r3/fit_n_r3.py",
  "e7494f82a46ad9b74e974c3d9485aee62cf7fae867b0a8a9fad2f85d9e4e9f3a"
 ],
 "5443": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/engine.py",
  "dc3759e46cf301b7911aee379f04781e815710eaf932ea0ab01b337fd17a6810"
 ],
 "5447": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/reader_n.py",
  "79a546750d92ca081096cdb171e6a7f03903b8b6bc911ce9a7b7347ef6799cdc"
 ],
 "5454": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/joint_n/teacher_r3/single_r3.py",
  "cbeded58a8fdc023edbd29bb668af3f5d492fd665d5f2763a743091753b9ead9"
 ],
 "5455": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/ndp_m.py",
  "16480e6dcec13cbf5f716c399af717bc849b70c280cc03f18335716bf67ee6d3"
 ],
 "5457": [
  "cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/r2/job29r2.py",
  "a89ac8a4119869e1bea592762c6433ada5a44c35d1f0972c490b504889e0d5e6"
 ],
 "7896": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/parent30.py",
  "25388e06669a5d84ef07cfba561617f8709fddd9a3a433f4f1178def9cb39da4"
 ],
 "8412": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_30a.py",
  "ccb10f5ca53fec7345b070935053a89600dcab5fdcaa7b345bd4789e5b65eb0e"
 ],
 "8810": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12879_10.4.42.241/stdout.txt",
  "eb0776eb9e4aa0c7ee06d042e4d84d32862aa6c9664d8dafeddb078d5450e77b"
 ],
 "8828": [
  "cl1329_keyan11/primary_29a/p12_29h/paired_h.py",
  "27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b"
 ],
 "8829": [
  "cl1329_keyan11/primary_29a/block_29g/reduce_29g.py",
  "596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa"
 ],
 "8830": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/demand.py",
  "36ba268e2640ee0b9441e2674dd864c0489c0e3ce14852a6abc0ae03b036d421"
 ],
 "8831": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/run_budget.py",
  "77098e407ea46ec1783fa5a4a1031fce0495dc97bb017f9cf33d8a4e32d8454b"
 ],
 "8832": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/r9_input.py",
  "421a4f0aa5c289ec986d30042499175318fc477be4772bec3e84834495271fdb"
 ],
 "8834": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n2/load_n2.py",
  "fdd117e91071bbfc735b24e1cab6ecb16c506d70cc242fd9abc74d655bf4edd7"
 ],
 "8842": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/measured_wf_k.py",
  "42e76f7e2d332a869fcd42dccc12dea66d9589c89b4bcdd91c8185ddca308f78"
 ],
 "8844": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py",
  "ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e"
 ],
 "8866": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/PARENT_ONLY.tsv",
  "48d9d928ee00a8eb78f76ee7865bc8336fe7b6149a370ad0000cb0a9f5e9bea9"
 ],
 "8867": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/HANDOFF_JOINT_O.md",
  "9a0735ca5418f250c501c47f8fb8660a6cbe20101b14b1adf940aaddb56292e0"
 ],
 "8868": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/CLAIMS_HANDOFF_JOINT_O.txt",
  "bbe0f2f2a7e522bce361a5e16a8b5ac6d5091f4a4478a912b621286faa9bd641"
 ],
 "8903": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl243_core.py",
  "5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8"
 ],
 "8904": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl244_core.py",
  "97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c"
 ],
 "8905": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl245_core.py",
  "d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb"
 ],
 "8907": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl253_core.py",
  "e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2"
 ],
 "8908": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl259_core.py",
  "1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68"
 ],
 "8909": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/analysis_core.py",
  "7f1d6e0349f81cf6af88cc50285bd141653e4ee1f1f3b572018a802ecba66267"
 ],
 "8922": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/student28c.py",
  "e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca"
 ],
 "8927": [
  "cl1329_keyan11/primary_29a/block_29g/blocks_29g.py",
  "f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4"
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

def local(i,p):
    ck('named '+p.name,p.is_file(),True)
    install(i,[p.relative_to(T).as_posix(),hashlib.sha256(p.read_bytes()).hexdigest()])
def line(i,n,l):print('line',i,n,clean(l)[:390])
def view(i,pattern='',start=1,stop=5000):
    for n,l in enumerate(raw(i),1):
        if n>=start and n<=stop and l.strip() and re.search(pattern,l):line(i,n,l)

import json,ast
for i,lo,hi in [(8903,64,71),(8904,59,82),(8905,17,39),(8907,17,24),(8908,151,183),(8909,49,68),(8922,7,89),(8927,71,161),(5330,1,15),(5330,81,158),(8834,1,45),(5447,18,57),(5447,86,95),(5454,58,68),(8829,55,145),(8844,129,150),(8842,117,155)]:
    view(i,'',lo,hi)
for i in (5426,8832,5443,7896,8834,5455,5457):
    view(i,r'(?i)max_|outside|^ *(?:def|class) |limits|hashlib|from.* import|\.read\(|digest|gc\.|collection|\.copy\(')
for n,l in enumerate(raw(8866),1):
    print('ordinary source',n,[Path(x).name for x in l.split() if x.endswith('.py')])
desc(8867,verified(8867,8868),lambda s:bool(re.search('GiB|TREE|资源|预算|内存|控制|秒',s)))
for n,l in enumerate(raw(8412),1):
    if any(k in l for k in ('_root','desk.','reserve.','32','WALL','TREE')):line(8412,n,l)
for j in (8830,8831):
    doc=raw(j)
    if j==8830:nums={n.targets[0].id:n.value.value for n in ast.parse('\n'.join(doc)).body if isinstance(n,ast.Assign) and isinstance(n.value,ast.Constant)}
n,a,r=nums['WINDOWS'],nums['LIVE'],nums['ROWS']
g=2**30
k=nums['OUTSIDE']*31
p=30*2*8
arrays=4*k*p+4*n*p+3*n*29*8
resident=arrays-k*p
py=3*r*256
input_base=2*g
overhead=2*g
schedule=2000*n*8
held=4*3*a*65536
draw=4*g
wire=r*2933
manifest=29034607205-3*wire
prior=arrays+wire+manifest+py+input_base+schedule+held+draw+overhead
ck('earlier budget, raw sums',prior,29220745337)
margin=32*g-prior
avail=json.loads('\n'.join(raw(8810)))['frame']['sample']['usable_bytes']
for k1,v in dict(raw_arrays=arrays,one_menu=k*p,after_projection=resident,objects=py,decode=input_base,overhead=overhead,schedule=schedule,held=held,draw=draw,wire=wire,manifest=manifest,margin=margin,prior=prior).items():print('component',k1,v,v/g)
for name,x in [('read excluding transient',arrays+manifest+py+input_base+overhead),
               ('post project, base retired',resident+py+schedule+held+draw+overhead),
               ('post project, all decoded still charged',resident+py+schedule+held+draw+overhead+input_base+manifest),
               ('post project, all but stream kept',prior-wire)]:
    print('cost',name,'bytes',x,'GiB',x/g,'original-margin GiB',(x+margin)/g,'available over original margin',avail-20*g-x-margin,'available over 2GiB margin',avail-20*g-x-2*g)
print('RESULT: PASS')
