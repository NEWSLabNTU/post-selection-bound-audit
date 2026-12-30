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
 "5314": [
  "cl_mainline_coord_resume_20261226/takeover/NDP_REVIEW_AND_WITNESS_30A.md",
  "1c65704de559654f7e69106a2f6e2964c2a520ba0b543e247181cbf311e3c399"
 ],
 "5315": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_NDP_REVIEW_AND_WITNESS_30A.txt",
  "68975f3ad32abcea238ec35000b6b9fde6d34f4b8da058bfec7f18d6481f4b69"
 ],
 "5329": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/worker_q3.py",
  "dfcfdeefa75a2b8857c946cc8e95b09bfb4b12cfe7c4d18b20251034eeba0562"
 ],
 "5331": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/parent_q.py",
  "09cd6f4d1bc0804125740bf679606768929c5b8cd10cabf54c45eed061d85a30"
 ],
 "5359": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/join_live.py",
  "0d7983f5d63eef6ce9d90f4fd172fbe48f593d9ae239ea60bdcff66213ec8b6c"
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
 "7795": [
  "cl_mainline_coord_resume_20261226/takeover/P12_REAL_ADMISSION_29Q6.md",
  "679d4c2eff3d9b8758260ade3ddd281efc297514fe62a1ff7ef93f948017282b"
 ],
 "7796": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_REAL_ADMISSION_29Q6.txt",
  "d35677d98b5b404fc92fb9844c6811cbb16ed34843f1d6250897d21bdead84b1"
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
 "8279": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/REVIEW_C.md",
  "54d1700ee07a5f0edbd2704fc9e354f0056fd2b614a0895ab1bda006e09fe666"
 ],
 "8280": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/CLAIMS_REVIEW_C.txt",
  "ba3f63c2a9aedeae773cb8cd0f570f96caa02975373b2c6b6825cb0505da2a30"
 ],
 "8320": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/local8.json",
  "c468de6fa291bf8add492360de8878f6bc8b43fcb5cd522eae02994c5f6cabb8"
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
 "8876": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/foreground_29n.py",
  "ac586a02ae007b992277673645a4faa110a360d4b79fffe7f7b2c09ac5fd3164"
 ],
 "9110": [
  "cl_mainline_coord_resume_20261226/takeover/ND_AUTHORITY_30H.md",
  "9fa35504f01a4b782d90d84544bc7284000e9434d69e4f5d8f9805eee32af7ce"
 ],
 "9111": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_AUTHORITY_30H.txt",
  "2a0c756dc45e1a51f8bc91f61abff90757f79d902a3cf5ae6dc57e9fd02cfcc3"
 ],
 "9125": [
  "cl_mainline_coord_resume_20261226/takeover/records/P12_ND_29Q07_30H_register.json",
  "3b453a63b62bbda9f775022e67d6987249c17e01dea7246b9ae9b71196ab3344"
 ],
 "9130": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/HANDOFF_ND_COST_30C.md",
  "d4703201043136feca6f7d0eb432f2f6c69b53b7d2220cad08ec430d90b14acd"
 ],
 "9131": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/CLAIMS_HANDOFF_ND_COST_30C.txt",
  "ec05012a797143c84278919be30d8b4556bcef225294969e4abfb8f8398c81af"
 ],
 "9133": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/join07h.py",
  "1d9235a25cd5eafbe03de8a7eb0509073981c3613321c4c13b481c7e500d8ed8"
 ],
 "9146": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/h07/records/confirm07.txt",
  "99c25d9ce87c43b4a9fc7a9345e559eff9b28663f3cfe03066d8e6d370336dd3"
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

import ast,json
job='P12_ND_29Q08'
audit='P12_ND_29Q_AUDIT08'
epoch=job+'_E30I'
a=verified(9300,9301);d=cites(a)
ck('business and independent audit first',all(x in a[5] for x in (job,audit+' 第一笔',epoch)),True)
for k,i in [(8556,9110),(8557,9111),(8203,7795),(8304,9130),(8305,9131),(8279,8279),(8280,8280),(8610,5329),(8641,5331),(8548,8876)]:
    print('lineage',k,i,d[k][1]==ref[str(i)][1],Path(d[k][0]).name)
    if k in (8610,8641,8548) and d[k][1]!=ref[str(i)][1]:
        print('origin variation only',k)
for i,j in [(9110,9111),(5377,5378),(8279,8280),(7795,7796),(9130,9131),(5314,5315),(7980,7981),(8141,8142)]:
    doc=verified(i,j)
    if i==5377:desc(i,doc)
    if i in (9110,8279,5314,7980,8141):desc(i,doc,lambda l:any(k in l for k in ('同代','核签','受托','原署','版本','原岗','九项','版本','长度','五槽','普通软件','原源','1078')))
for k,i in [(8556,9110),(8557,9111),(8203,7795),(8304,9130),(8305,9131),(8279,8279),(8280,8280)]:
    ck('pinned prior '+str(k),d[k][1]==ref[str(i)][1],True)
b=json.loads('\n'.join(raw(9302))); prev=json.loads('\n'.join(raw(9125)))
print('08 changed public fields',sorted(k for k in set(b)|set(prev) if b.get(k)!=prev.get(k)))
ck('admission',b['admitted_ns'],1798605573803999200)
ck('deadline',b['row'][4],1798619400000000000)
ck('admitted before end',b['admitted_ns']<b['row'][4],True)
ck('registered shape',set(b)==set(prev),True)
ck('static frame placement and row',all(b[k]==prev[k] for k in ('cpu','placement','row','resources')),True)
ck('register path public',Path(ref['9302'][0]).name,job+'_30I_register.json')
for i in (5265,5359,5361,8320,8412,8413,8414,9133):raw(i)
ck('already verified 07 source lineage, no authority carry-over',raw(9146)[-1],'exit observed 0 expected 0')
for i,lo,hi,pat in [(5265,1,100,r'^\w+\s*=|^def |authenticated_attempt|original_sizes'),(9133,296,385,r'^def |EPOCH|original_sizes|authenticated|independent|receipt|augment|trust|reviewed'),(8414,1,240,r'^def |reviewed'),(8412,1,240,r'def _placement|12873|generation=|expires_ns|admitted_ns|reservation|def .*time')]:view(i,pat,lo,hi)
print('Only public software lineage and administrative fields. No holder, network, live time or debit.')
print('RESULT: PASS')
