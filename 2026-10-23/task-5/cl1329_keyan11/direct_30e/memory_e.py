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
 "5359": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/join_live.py",
  "0d7983f5d63eef6ce9d90f4fd172fbe48f593d9ae239ea60bdcff66213ec8b6c"
 ],
 "5424": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/packet_fields_j.py",
  "7f0c7291d1697621e5db6f1c19267ea63cd415e1cab0d0cf005021d637b54219"
 ],
 "5425": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/packet_j.py",
  "b4cfdab1e87efa9a0a2a5660a09a1fa90a948f59f5c613abe5d5fdab8222b118"
 ],
 "5428": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r3/fit_n_r3.py",
  "e7494f82a46ad9b74e974c3d9485aee62cf7fae867b0a8a9fad2f85d9e4e9f3a"
 ],
 "5434": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/common_link.py",
  "78c7ab85c6584dd2a6d46350d4db0847595bd79c4e61b42a458f1fdd2b35c3ae"
 ],
 "5443": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/engine.py",
  "dc3759e46cf301b7911aee379f04781e815710eaf932ea0ab01b337fd17a6810"
 ],
 "5447": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/reader_n.py",
  "79a546750d92ca081096cdb171e6a7f03903b8b6bc911ce9a7b7347ef6799cdc"
 ],
 "5455": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/ndp_m.py",
  "16480e6dcec13cbf5f716c399af717bc849b70c280cc03f18335716bf67ee6d3"
 ],
 "5457": [
  "cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/r2/job29r2.py",
  "a89ac8a4119869e1bea592762c6433ada5a44c35d1f0972c490b504889e0d5e6"
 ],
 "7888": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/HANDOFF_NDP_NEXT_N.md",
  "eec37a7dc77b2c2bb06d3ed6e6a5281f248678c81f239090f573fa5d8c9bd450"
 ],
 "7896": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/parent30.py",
  "25388e06669a5d84ef07cfba561617f8709fddd9a3a433f4f1178def9cb39da4"
 ],
 "8412": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_30a.py",
  "ccb10f5ca53fec7345b070935053a89600dcab5fdcaa7b345bd4789e5b65eb0e"
 ],
 "8413": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_frame_30a.py",
  "6fa97e6e44591fa37b17b44c7eb2dcc46f3b0e88683bdd298de0e421960f7e63"
 ],
 "8414": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_issue_30a.py",
  "4a78ec0124c73617a598a951d1c4fcca99b006bfdfcea9f14fbb12616d95a6c7"
 ],
 "8419": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_resource_30a.json",
  "aa9cf31659ca3c19bc8b266d31353fde74d0a6979e4bb455d3002b79491d5ca7"
 ],
 "8810": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12879_10.4.42.241/stdout.txt",
  "eb0776eb9e4aa0c7ee06d042e4d84d32862aa6c9664d8dafeddb078d5450e77b"
 ],
 "8812": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12880_10.4.42.241/stdout.txt",
  "bad6ebaf573d3152d89eb5fc1db15acd8c1b002871ab9d437b11d9fe661ce904"
 ],
 "8814": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12881_10.4.42.241/stdout.txt",
  "d515f70cf7d950fe3c1bcfe56046de2ead50b7a5397f6af736c534c7b09c909d"
 ],
 "8820": [
  "cl_mainline_coord_resume_20261226/takeover/P12_ACTIVE_29K_r2.md",
  "3e837531e82324b859b26488758fee0a42ba4e9cdfd7afb26a66ebf9637887af"
 ],
 "8823": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/HANDOFF_RUNTIME.md",
  "783912e2d5ac3926ae669cbcd544d015a16981f6af331976b061c116280513d9"
 ],
 "8827": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "8828": [
  "cl1329_keyan11/primary_29a/p12_29h/paired_h.py",
  "27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b"
 ],
 "8829": [
  "cl1329_keyan11/primary_29a/block_29g/reduce_29g.py",
  "596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa"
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

import json
for i in (8810,8812,8814):
    o=json.loads('\n'.join(raw(i)))
    print('keys',i,tuple(o.keys()))
    if i==8810:
        for k,v in o.items():
            if not re.search(r'(?i)dir|root|target|path|sha|dev|bind|place|inode|file|host|id$',k):print('resource',k,clean(str(v))[:1000])
    else:
        print('meter',i,[(k,v) for k,v in o.items() if k in ('worker','hz','start_ns','sample_ns','state','attempt')])
        if 'start_ns' in o and 'sample_ns' in o:print('wall',i,(o['sample_ns']-o['start_ns'])/1e9,'seconds, prior observation')
for j,keys in [(7888,[(912,8830),(913,8831),(118,8832),(711,8833),(710,8834),(709,8835)]),(8820,[(4777,8836),(4856,8837),(4710,8838),(4835,8839),(4774,8840),(4667,8841),(4787,8842),(4783,8843)]),(8823,[(4513,8844)])]:
    r=cites(raw(j))
    for k,i in keys:install(i,r[k])
for i in (8830,8831):view(i)
for i in (8836,8837):
    d=raw(i)
    desc(i,d,lambda l:bool(re.search('(?i)时[限间]|墙钟|起时|到期|截止|timeout|重开|留存|复用|进程|中间|保存|缓存|只回|真退|秒|小时|内存|断开|时长',l)))
for i in (8838,8839,8840,8841,8842,8843,8844,8827):
    view(i,'(?i)timeout|wait[(]|deadline|exit_code|cache|checkpoint|SIGALRM|alarm|86400|172800|subprocess.run|retai[n]|save|_completed|stdout|runtime|rlimit|persist')
for i in (8832,8833,8834,8835,5443,5447,5455,5457,5424,5425,5434,8828,8829,7896):
    view(i,r'^(class|def) |np\.|yield|BLOCK|\.copy\(|chunk|[0-9]+<<|\.read\(|\.seek\(|memmap|del |dtype|\.append\(|\.shape|byte|\.stack|\.keep|cache|retain|_fixed|row_size|ALPHAS|\.itemsize|held\[')
view(5428,'',75,163)
for i in (8412,8413,8414,5359):view(i,'(?i)TREE|32\\s*\\*|[0-9]+\\*G|memory|preflight|reservation|allocated_bytes')
print('RESULT: PASS')
