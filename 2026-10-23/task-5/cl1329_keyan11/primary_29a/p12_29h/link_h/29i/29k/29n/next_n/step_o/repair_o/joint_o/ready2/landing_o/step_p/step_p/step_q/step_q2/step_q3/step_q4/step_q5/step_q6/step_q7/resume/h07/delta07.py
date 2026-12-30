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
 "5265": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/review7.py",
  "fde0a8997ae9929d591ce6bc34cec0d740f55698850b3a0c866d84d47f476649"
 ],
 "5328": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/service_q3.py",
  "01bedb289774f01412c04cf359d55c6e33e0ca0f85320ceb17acef7bf594405d"
 ],
 "5331": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/parent_q.py",
  "09cd6f4d1bc0804125740bf679606768929c5b8cd10cabf54c45eed061d85a30"
 ],
 "5359": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/join_live.py",
  "0d7983f5d63eef6ce9d90f4fd172fbe48f593d9ae239ea60bdcff66213ec8b6c"
 ],
 "5360": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/pack_live.py",
  "32710db2035612145ca5d454de78d5db93ea9e6de729521ac778833cf3d7f9f8"
 ],
 "5361": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/ordinary30a.json",
  "33ae51c3342e463395cd58f09188e155e08026135a3f29a9c1c7f3fe0a163672"
 ],
 "5377": [
  "cl_mainline_coord_resume_20261226/takeover/ND_AUTHORITY_30C.md",
  "380caf1345ecd04c93001aaacb7e079170003037f8ad429cb2a0bbf44f8f1a8d"
 ],
 "5378": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_AUTHORITY_30C.txt",
  "6f5ee70c13fc098841a3a96853b7975e86b82d2cc008f6f0a7e7cbab6d114dfa"
 ],
 "5387": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/REVIEW_C.md",
  "54d1700ee07a5f0edbd2704fc9e354f0056fd2b614a0895ab1bda006e09fe666"
 ],
 "5388": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/CLAIMS_REVIEW_C.txt",
  "ba3f63c2a9aedeae773cb8cd0f570f96caa02975373b2c6b6825cb0505da2a30"
 ],
 "7948": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/foreground6_r3.py",
  "bb5956f4d2e34c4aa948c7202cf991353a5afea8b7db98eff164d8f4c0f45c4e"
 ],
 "7980": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/HANDOFF_ND_29Q7.md",
  "52f887df9265c4e354f7a992dcb9114a9b34af2db5a2c03de2dec0150796d4b8"
 ],
 "7981": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/CLAIMS_HANDOFF_ND_29Q7.txt",
  "d653d8e1d7b47a8114774d4091ead09e3f72ba6605f6d57a0cecfa7a10fca9cf"
 ],
 "8141": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/HANDOFF_ND_29Q8.md",
  "6829c1511b5ecdd83a68c6af40590e6bbbf96e52af5a7e6e0002fd1a7daf372f"
 ],
 "8142": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/CLAIMS_HANDOFF_ND_29Q8.txt",
  "412825183e665dca99a233fd6e47f1dbc1ef36998aea9a763f230158296a1378"
 ],
 "8320": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/local8.json",
  "c468de6fa291bf8add492360de8878f6bc8b43fcb5cd522eae02994c5f6cabb8"
 ],
 "8414": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_issue_30a.py",
  "4a78ec0124c73617a598a951d1c4fcca99b006bfdfcea9f14fbb12616d95a6c7"
 ],
 "8866": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/PARENT_ONLY.tsv",
  "48d9d928ee00a8eb78f76ee7865bc8336fe7b6149a370ad0000cb0a9f5e9bea9"
 ],
 "8876": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/foreground_29n.py",
  "ac586a02ae007b992277673645a4faa110a360d4b79fffe7f7b2c09ac5fd3164"
 ],
 "8877": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/run_approved.py",
  "4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66"
 ],
 "9101": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/h07/records/zero07.txt",
  "bb84acdaad71ac2f78079ee9b4bb2a9c08be53f80e1d5be3d829fa2f1584b033"
 ],
 "9103": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/h07/records/edge07.txt",
  "2aa4bb2665bcbb4c8b3818402288b80b185a242fefc6ec15ad58f53b978d208a"
 ],
 "9105": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/h07/records/chain07.txt",
  "f59445d4535fa33e3ac1a6c59b7de1a4ef2001f40c583d79fa6386e43dfdcabc"
 ],
 "9106": [
  "cl1329_keyan11\\primary_29a\\p12_29h\\link_h\\29i\\29k\\29n\\next_n\\step_o\\repair_o\\joint_o\\ready2\\landing_o\\step_p\\step_p\\step_q\\step_q2\\deploy_q2.py",
  "f9a7216a09117e83c674f706e80a7a23afb2ecabbec402051b0e1d27cde3298b"
 ],
 "9108": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/live_q2.py",
  "17b5657b388918d3d9d094a124554562bd2e9b19ce89de11b9fd227d2b9a5d71"
 ],
 "9109": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/parent_inproc.py",
  "f40ee86a8363daf6f8d7d79afeba238dc5effb6869d71f5d520026fe7b41381d"
 ],
 "9110": [
  "cl_mainline_coord_resume_20261226/takeover/ND_AUTHORITY_30H.md",
  "9fa35504f01a4b782d90d84544bc7284000e9434d69e4f5d8f9805eee32af7ce"
 ],
 "9111": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_AUTHORITY_30H.txt",
  "2a0c756dc45e1a51f8bc91f61abff90757f79d902a3cf5ae6dc57e9fd02cfcc3"
 ],
 "9114": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/h07/records/link07.txt",
  "e691717113c468f77a960e09833f18d27800ab7041382de4df987a615f222f5c"
 ],
 "9115": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/h07/review7_07.py",
  "6091317fd7cf0ea82e16d261569e6fdf3ae4a3a33d3267ff207024b5af02d0f8"
 ],
 "9116": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/h07/BIND07.txt",
  "5d32a2b4fe6573bd97defd8065605d9a11831d87ee39f9efa0b27d5533549348"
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

import ast,difflib
newdoc=verified(9110,9111)
for k,n in [(8254,5377),(8255,5378),(8279,5387),(8280,5388),(8548,8876)]:
    name,h=cites(newdoc)[k]
    ck('original binding '+str(k),(T/name,h)==(T/ref[str(n)][0],ref[str(n)][1]),True)
old=raw(5265)
new=raw(9115)
b=(T/ref['5265'][0]).read_bytes()
v=(T/ref['9115'][0]).read_bytes()
ck('old title and constant alone', [n for n,l in enumerate(old,1) if '29Q06' in l],[1,13])
ck('only 06 to 07',v==b.replace(b'29Q06',b'29Q07'),True)
ck('old constant must not pass',v.replace(b'P12_ND_29Q07',b'P12_ND_29Q06')==b.replace(b'29Q06',b'29Q07'),False)
for l in difflib.unified_diff(old,new,fromfile='review7.py',tofile='review7_07.py',n=0,lineterm=''):
    print('diff',l)
def assign(lines,name):
    tree=ast.parse('\n'.join(lines))
    return ast.literal_eval(next(t.value for t in tree.body if isinstance(t,ast.Assign) and getattr(t.targets[0],'id',None)==name))
def func(lines,name):
    return next(t for t in ast.parse('\n'.join(lines)).body if isinstance(t,ast.FunctionDef) and t.name==name)
ck('attempt',assign(new,'ATTEMPT'),'P12_ND_29Q07')
ck('order',assign(new,'ORDER'),'ND_TWO_BYTES_29Q7')
for name in ('_lengths','source_sizes'):
    ck('exact '+name,ast.dump(func(new,name))==ast.dump(func(old,name)),True)
row=raw(9116)[3]
binding=ast.literal_eval(ast.parse(row.strip()).body[0].value.args[0])['review7']
ck('dependency path and hash',list(binding)==ref['9115'],True)
ck('old hash invalid',binding[1]==ref['5265'][1],False)
sample=raw(5359)
ck('old load at 239',sample[238].lstrip().startswith("V=module({'review7':"),True)
after=sample[:238]+[row]+sample[239:]
ck('body unchanged',ast.dump(func(after,'reviewer30'))==ast.dump(func(sample,'reviewer30')),True)
ck('new binding code compiles',compile('\n'.join(after),'<static, not for deployment>','exec') is not None,True)
ck('07 authorized by control',all(x in newdoc[5] for x in ('P12_ND_29Q07','P12_ND_29Q_AUDIT07','P12_ND_29Q07_E30H')),True)
ck('prior role source only','P12_ND_29Q06' in raw(7980)[0],True)
for i,a,b in [(7948,176,176),(5328,469,473),(9106,91,94),(9108,78,83),(9108,108,115),
              (9109,110,118),(8877,57,65),(8876,98,109),(8876,123,148),(8876,81,83),
              (5331,241,256),(5331,269,278),(5360,22,26)]:
    view(i,'',a,b)
bill=assign(raw(9109),'_BILL')
for i in (8876,8877):
    matching=[j for j,r in enumerate(bill) if ref[str(i)][1] in r]
    print('nested ordinary binding row',i,matching,'expected named software in original loader')
    for j in matching:
        print('loader name',i,Path(bill[j][0]).name)
print('No execution, claim, metering, real signature, private mapping, data or site use.')
print('RESULT: PASS')
