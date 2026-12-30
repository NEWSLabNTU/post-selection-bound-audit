from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[23]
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
 "1575": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/kit_o.py",
  "d65a97df04196056bb3844cec3ce5f270d177ed36d3daed07adc717d1ded746b"
 ],
 "5327": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/join2.py",
  "4ae07b274eb1a494d1c9c63a1f58a02af0ccbad4f95d980d9fb23e3ebeae4a6b"
 ],
 "5331": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/parent_q.py",
  "09cd6f4d1bc0804125740bf679606768929c5b8cd10cabf54c45eed061d85a30"
 ],
 "5361": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/ordinary30a.json",
  "33ae51c3342e463395cd58f09188e155e08026135a3f29a9c1c7f3fe0a163672"
 ],
 "5437": [
  "cl1329_keyan11/primary_29a/p12_29h/r4/entry_h.py",
  "d8e7301d671fb131f8cf878c5a9b182fa3a6c7e97b9df6b7be8186618f24163c"
 ],
 "7308": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/assemble.py",
  "2e4282cff7add8cebe8dde02bbe8e0ffe4bd31c099d0c928a985e942773ad5f1"
 ],
 "7406": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/control_joint.py",
  "c184e9dcff045a6000564af3f680a1ff106ac155ab1f28de978d308b0b01811e"
 ],
 "7926": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/SOFTWARE.tsv",
  "8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790"
 ],
 "8320": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/local8.json",
  "c468de6fa291bf8add492360de8878f6bc8b43fcb5cd522eae02994c5f6cabb8"
 ],
 "8414": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_issue_30a.py",
  "4a78ec0124c73617a598a951d1c4fcca99b006bfdfcea9f14fbb12616d95a6c7"
 ],
 "8862": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o\\ready2\\issuance_o\\step_p\\step_q\\step_q2\\r2\\step_q3\\phase.py",
  "df542e45da8c18898dfd314c7f72ed2c6fe30e4d7dc5731a5a56aaa9ce79775b"
 ],
 "9106": [
  "cl1329_keyan11\\primary_29a\\p12_29h\\link_h\\29i\\29k\\29n\\next_n\\step_o\\repair_o\\joint_o\\ready2\\landing_o\\step_p\\step_p\\step_q\\step_q2\\deploy_q2.py",
  "f9a7216a09117e83c674f706e80a7a23afb2ecabbec402051b0e1d27cde3298b"
 ],
 "9108": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/live_q2.py",
  "17b5657b388918d3d9d094a124554562bd2e9b19ce89de11b9fd227d2b9a5d71"
 ],
 "9133": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/join07h.py",
  "1d9235a25cd5eafbe03de8a7eb0509073981c3613321c4c13b481c7e500d8ed8"
 ],
 "9137": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/pack07.py",
  "08b70caa77fc50601d82e8a50f257fe9732dc0a55bf82f95ee5c26a8d333f2da"
 ],
 "9138": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/foreground07.py",
  "48b550a0d598f6cf0e2e23961c0cf6b475e2241c4e893b996926868fe610db99"
 ],
 "9300": [
  "cl_mainline_coord_resume_20261226/takeover/ND_AUTHORITY_30I.md",
  "447881f1dd767bb298a995515c642c9f3f3d4e50272307022b53295f9c8f9bdf"
 ],
 "9301": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_AUTHORITY_30I.txt",
  "3d2265c2149c08dd3f86b9cc654bb67de869b6a33d451941921986b8f804513e"
 ],
 "9302": [
  "cl_mainline_coord_resume_20261226/takeover/records/P12_ND_29Q08_30I_register.json",
  "eb476cceaef3e07bef3e3fa29eda1f454899d83b0859f3800db949c15d036db7"
 ],
 "9317": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/SOFTWARE08.tsv",
  "c162c3c8447008a85d561a4fc1f5de10ae5012b6930e60db0b0fe94a87d2e5f0"
 ],
 "9334": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/i08/records/SW08_PINS.tsv",
  "1691070a9d14a1362f6a02a66513ea5dd884d99d02dd3f6112c22a34bd3c834f"
 ],
 "9351": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/i08/records/SW08_ENV.tsv",
  "d8c695fdf04ecb026d02979a205d112c848dff196ae6f0bae777b6ba8bb63718"
 ],
 "9352": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/public08i.txt",
  "c0cb5cba39fc1cb5cfd0f07c8d91a445674f8ef397e0cff7fd238468435d0a30"
 ],
 "9353": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/nd_issue_30i.py",
  "223f2123a5596ace830610ccf940777128703b76dbff296252603d7a86e1582e"
 ],
 "9356": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/dispatch08i.ps1",
  "79460a3e7b69f47234ea3aa1777517ce7142bceffa35eb1d17c8816459e722b1"
 ],
 "9357": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/pack08i.py",
  "0dd0026ce2ac8bb4830605956cbf29813d5a835c33887e0b469af7a4173bb295"
 ],
 "9358": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/foreground08i.py",
  "aad8cd5ecced526d6f610e38f28064673427a5c258afb6bd64384d956e5da932"
 ],
 "9359": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/image08i.json",
  "79e58379c97428b028609c24c1b28b3b351dfd8e03f9f941ccec99be3b3bd171"
 ],
 "9360": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/join08i.py",
  "14fce1e8ce55bbf9e51a1e8b168b498b69822987b9ac26b1894d3501a9cfddc1"
 ],
 "9361": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/side4.py",
  "3ed30856d83421b52b19c3aec598c57725b3d51dd5aadd54513459c2bc7250aa"
 ],
 "9362": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/side/service_q3.py",
  "ccdb8079f9bac741e2407be4f7f1e72f92a52a21e602cdfd4a6ca3c5f4f085b0"
 ],
 "9363": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/side/worker_q3.py",
  "dfcfdeefa75a2b8857c946cc8e95b09bfb4b12cfe7c4d18b20251034eeba0562"
 ],
 "9364": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/side/deploy_q2.py",
  "bd183011bf2d60ede35fc5276d9da9e59ca095deda778644ec61053257be8af8"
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

import ast,json,difflib
verified(9300,9301)
def src(i):return (T/ref[str(i)][0]).read_bytes()
def load(i):return json.loads('\n'.join(raw(i)))
def value(i,n):
    return ast.literal_eval(next(v.value for v in ast.parse(src(i)).body if isinstance(v,ast.Assign) and getattr(v.targets[0],'id',None)==n))
def h(b):return hashlib.sha256(b).hexdigest()
q=(T/ref['9352'][0]).parent
for i in (9302,9352,9353,9356,9357,9358,9359,9360,9361,9362,9363,9364):raw(i)
for n,i in [('MAIN',9358),('MAP',9359),('JOIN',9360)]:ck('pack '+n,value(9357,n),ref[str(i)][1])
ck('issue pin',value(9360,'ISSUE30'),ref['9353'][1])
for i,n in [(9367,'local08.json'),(9368,'ordinary08.json')]:
    p=q/'fixed'/n
    pin=re.search("read\\(d/'"+re.escape(n)+"','([a-f0-9]{64})'",src(9360).decode()).group(1)
    install(i,[p.relative_to(T).as_posix(),pin])
    raw(i)
im=load(9359);loc=load(9367);main=load(9368)
prev={**load(5361),**load(8320)}
ck('scope',(set(loc),set(main))==(set(load(8320)),set(load(5361))),True)
pin_by_leaf={n:p for _,n,_,p in [l.split('\t') for l in raw(9334)[1:]]}
ck('main image same release',all(im[k]==v for k,v in main.items()),True)
for group,g in [('local',loc),('main',main)]:
    for k,v in g.items():
        print('descriptor',group,k,Path(v[0]).name,'same previous',v==prev[k],'same pin',v[1]==prev[k][1])
seen={v[0].replace(chr(92),'/'):int(k) for k,v in ref.items()}
n=9370
for tag,(path,pin) in {**im,**loc}.items():
    f=T/path
    # Only named public software in Q08; do not chase older holdings.
    if not f.is_relative_to(q):continue
    ck('ordinary software only',f.suffix in ('.py','.tsv') and '..' not in f.parts,True)
    path=f.relative_to(T).as_posix()
    if path not in seen:
        seen[path]=n;install(n,[path,pin]);n+=1
    i=seen[path]
    ck('public item '+str(i),ref[str(i)][1]==pin,True)
    raw(i)
    print('member',i,f.name,tag.split('/')[0],len(src(i)),'equal to base 08 projection',pin_by_leaf.get(f.name)==pin)
    if f.suffix=='.py':compile(src(i),f.name,'exec',dont_inherit=True)
def dif(i,j):
    a=raw(i);b=raw(j)
    for op,l1,l2,r1,r2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if op=='equal':continue
        print('diff',i,j,op,l1+1,l2,r1+1,r2)
        for n in range(r1,min(r2,r1+16)):line(j,n+1,b[n])
for i,f in [(5331,'parent_q.py'),(9106,'deploy_q2.py'),(5437,'entry_h.py'),(8862,'phase.py'),(7406,'control_joint.py'),(7308,'assemble.py'),(9108,'live_q2.py')]:
    for p,j in seen.items():
        if Path(p).name==f and (T/p).is_relative_to(q):dif(i,j)
for i,a,b in [(9358,175,207),(9358,247,268),(9360,288,312),(9360,373,395),(9362,291,305),(9364,48,68),(9356,6,20)]:view(i,start=a,stop=b)
print('summary',len(im),len(loc),len(main),n)
print('RESULT: PASS')
