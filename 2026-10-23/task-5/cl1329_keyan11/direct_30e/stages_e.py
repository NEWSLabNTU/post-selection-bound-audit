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
 "5361": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/ordinary30a.json",
  "33ae51c3342e463395cd58f09188e155e08026135a3f29a9c1c7f3fe0a163672"
 ],
 "5428": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r3/fit_n_r3.py",
  "e7494f82a46ad9b74e974c3d9485aee62cf7fae867b0a8a9fad2f85d9e4e9f3a"
 ],
 "5429": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/chain_i.py",
  "91026305205d4f1fe458332b9da1985035d5e1870948fba9b40511cdcdf76949"
 ],
 "5430": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py",
  "6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b"
 ],
 "5438": [
  "cl1329_keyan11/primary_29a/p12_29h/r4/reduced_h.py",
  "6904fd4f76ad5d0f93dd4dd6e10ae1624941a16e573771655640bc69ea492b3d"
 ],
 "5447": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/reader_n.py",
  "79a546750d92ca081096cdb171e6a7f03903b8b6bc911ce9a7b7347ef6799cdc"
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
 "7888": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/HANDOFF_NDP_NEXT_N.md",
  "eec37a7dc77b2c2bb06d3ed6e6a5281f248678c81f239090f573fa5d8c9bd450"
 ],
 "7889": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/CLAIMS_HANDOFF_NDP_NEXT_N.txt",
  "0ab8b4b780a63f10caf78b01afb3c68dee5ea6ff35d5bb7acf6b91d4701b72ed"
 ],
 "8419": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_resource_30a.json",
  "aa9cf31659ca3c19bc8b266d31353fde74d0a6979e4bb455d3002b79491d5ca7"
 ],
 "8804": [
  "cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md",
  "60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945"
 ],
 "8810": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12879_10.4.42.241/stdout.txt",
  "eb0776eb9e4aa0c7ee06d042e4d84d32862aa6c9664d8dafeddb078d5450e77b"
 ],
 "8811": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12879_10.4.42.241/meta.json",
  "5c509dcd9183ab945037d6cfb1c9cab172ff0d3b46edbdaba96c99ca44ab8825"
 ],
 "8812": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12880_10.4.42.241/stdout.txt",
  "bad6ebaf573d3152d89eb5fc1db15acd8c1b002871ab9d437b11d9fe661ce904"
 ],
 "8813": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12880_10.4.42.241/meta.json",
  "2a45869e6b034a203dce30030addd677512005f663768bb59895e8ef7d8425b1"
 ],
 "8814": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12881_10.4.42.241/stdout.txt",
  "d515f70cf7d950fe3c1bcfe56046de2ead50b7a5397f6af736c534c7b09c909d"
 ],
 "8815": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12881_10.4.42.241/meta.json",
  "2182f4e1ddd8f01c23af9ab7a6ea5fab2a01b4a0d42112923b2b59fb2021a29c"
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
for j in (8810,8812,8814):
    meta=json.loads('\n'.join(raw(j+1)))
    print('admin',j,[(k,x) for k,x in meta.items() if re.fullmatch(r'(?i)(exit_code|rc|returncode|time|end|start|ts|start_time|end_time|duration_s|timeout|timeout_s)',k)])
    rows=raw(j)
    print('admin lines',j,len(rows))
    for n,l in enumerate(rows,1):
        if re.search(r'(?i)mem|free|elapsed|available|timeout|budget|active|deadline|rss|pid|cpu|wall|quota|limit|hours|swap|tasks|^time|status|^now|^end|^start|^proc|^load|^(?:[0-9]+[ \t]+){2}',l) and len(l)<700:
            line(j,n,l)
refs=cites(raw(8804))
for k,j in [(5012,8820),(6054,8821),(6071,8822),(6137,8823),(6140,8824),(6148,8825)]:
    install(j,refs[k])
    d=raw(j)
    desc(j,d,lambda s:bool(re.search('(?i)内存|开支|工作集|预算|时限|墙钟|缓存|进程|门限|余量|空间|字节|分块|天|中间|time|bytes|ram|memory|limit|cache|GiB|MiB|RSS|deadline',s)))
desc(7888,verified(7888,7889),lambda s:bool(re.search('(?i)内存|开支|工作集|预算|时限|墙钟|缓存|进程|门限|余量|空间|字节|分块|天|中间|time|bytes|ram|memory|limit|cache|GiB|MiB|RSS|deadline',s)))
for i in (5428,5429,5430,5447,5455,5456,5457,5438):
    view(i,r'^(class|def) |np\.|yield|range\(|chunk|BLOCK|\.copy\(|batch_size|reduc|bank|limit|memory|memmap|del |dtype|\.append\(|list\(|tuple\(|\.shape|teacher\(')
for p in (T/ref['5428'][0]).parents[:1]:
    print('r3',sorted(x.name for x in p.iterdir() if x.suffix in ('.md','.tsv','.py')))
for i in (8419,5361):
    j=json.loads('\n'.join(raw(i)))
    if type(j)==dict:print('format',i,sorted(j.keys())[:42])
print('RESULT: PASS')
