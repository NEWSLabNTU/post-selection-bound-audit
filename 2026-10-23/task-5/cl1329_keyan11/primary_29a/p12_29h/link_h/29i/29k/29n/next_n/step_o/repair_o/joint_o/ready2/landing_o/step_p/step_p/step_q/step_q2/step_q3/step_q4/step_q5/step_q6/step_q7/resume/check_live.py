from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[22]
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
 "1606": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/owner_p.py",
  "09170a423a17b16e11e3c6c8c8cc8c81d3c489299069e99b96e8f6d32564c00a"
 ],
 "5245": [
  "cl_mainline_coord_resume_20261226/takeover/ND_SCOPE_29Q7.md",
  "b6fd7a19c62a1907dc66bf99680482bcb2526cedee9689249b05e88ddea778fe"
 ],
 "5265": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/review7.py",
  "fde0a8997ae9929d591ce6bc34cec0d740f55698850b3a0c866d84d47f476649"
 ],
 "5307": [
  "cl1329_keyan11/ndp_s5_port/l241/p01_SHA256SUMS.txt",
  "f6cdd5a0548677d56e652eaf97fd1da0ceb2278e14b8d53302d2ecdca83ebbb9"
 ],
 "5308": [
  "cl1329_keyan11/ndp_s5_port/l241/run_p01.template.sh",
  "b2ca7d557d96c5af2b7490803a0bb90bc42bb1553f5236c61f62be030860e20d"
 ],
 "5314": [
  "cl_mainline_coord_resume_20261226/takeover/NDP_REVIEW_AND_WITNESS_30A.md",
  "1c65704de559654f7e69106a2f6e2964c2a520ba0b543e247181cbf311e3c399"
 ],
 "5315": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_NDP_REVIEW_AND_WITNESS_30A.txt",
  "68975f3ad32abcea238ec35000b6b9fde6d34f4b8da058bfec7f18d6481f4b69"
 ],
 "5326": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/issuer_joint.py",
  "8069264860287563a34355ce77b5b9c7afd091ea74d4e4522416705e27ee5be6"
 ],
 "5327": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/join2.py",
  "4ae07b274eb1a494d1c9c63a1f58a02af0ccbad4f95d980d9fb23e3ebeae4a6b"
 ],
 "5328": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/service_q3.py",
  "01bedb289774f01412c04cf359d55c6e33e0ca0f85320ceb17acef7bf594405d"
 ],
 "5329": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/worker_q3.py",
  "dfcfdeefa75a2b8857c946cc8e95b09bfb4b12cfe7c4d18b20251034eeba0562"
 ],
 "5330": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/client_q.py",
  "288dac210246e2b732e786e56125450aefe7d8423339b9d03e9585b0c11e6319"
 ],
 "5331": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/parent_q.py",
  "09cd6f4d1bc0804125740bf679606768929c5b8cd10cabf54c45eed061d85a30"
 ],
 "5340": [
  "cl_mainline_coord_resume_20261226/takeover/ND_BOOK_30A.md",
  "8cc50d0d82285f56b1b0104d8333835a892b6caebcffc78aa60ba42e7d3328ba"
 ],
 "5341": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_BOOK_30A.txt",
  "ec76e44bb500e034165bb99db4a852947382152f337c5811d1890c7de36ded61"
 ],
 "5358": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/CALL_LIVE.txt",
  "c2adcfc471010e297716c7ce323eff41ccb5b01464fa2f2d3097bc8c07ab2cfa"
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
 "5362": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/records/link.txt",
  "e11b30dd9bbf2bc264471e5e4959c72a0963039fd2d05d965c57f9adb1cc6440"
 ],
 "7308": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/assemble.py",
  "2e4282cff7add8cebe8dde02bbe8e0ffe4bd31c099d0c928a985e942773ad5f1"
 ],
 "7310": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/owner_q2.py",
  "ea9f60f072babc3b45e5dd961d42da99254e52adae4dcf90bed950833fab83b3"
 ],
 "7406": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/control_joint.py",
  "c184e9dcff045a6000564af3f680a1ff106ac155ab1f28de978d308b0b01811e"
 ],
 "7896": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/parent30.py",
  "25388e06669a5d84ef07cfba561617f8709fddd9a3a433f4f1178def9cb39da4"
 ],
 "7925": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n2/load_n2.py",
  "fdd117e91071bbfc735b24e1cab6ecb16c506d70cc242fd9abc74d655bf4edd7"
 ],
 "7926": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/SOFTWARE.tsv",
  "8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790"
 ],
 "7946": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/admit7.py",
  "32a83bfc6fedf7198a71e77a79c92441828d600d32bd3bc65c16d01e3b66e412"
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
 "8005": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/side4.py",
  "dc8a082a9c0922644c4edc8015a4a992529720dff50248c3eb20aa4435e923c0"
 ],
 "8141": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/HANDOFF_ND_29Q8.md",
  "6829c1511b5ecdd83a68c6af40590e6bbbf96e52af5a7e6e0002fd1a7daf372f"
 ],
 "8142": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/CLAIMS_HANDOFF_ND_29Q8.txt",
  "412825183e665dca99a233fd6e47f1dbc1ef36998aea9a763f230158296a1378"
 ],
 "8143": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/join8.py",
  "d493fe9e1800f52447e87c3aa0746af1215ae84fb8b667f7e6682ca6949b7042"
 ],
 "8319": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/ordinary8.json",
  "f99c106f46464234b9a4a5c8115345a4ec4372dc0747d43b267c27efc3c6a5b1"
 ],
 "8320": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/local8.json",
  "c468de6fa291bf8add492360de8878f6bc8b43fcb5cd522eae02994c5f6cabb8"
 ],
 "8322": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/pack8.py",
  "a47bf2910699da8976d1deb3ec34bb13909f9f3388dc9db0500ecece049163a8"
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
 "8418": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_resource_30a_r2.py",
  "2916eaf19ac2a93eb7f3e5f56347b8c1e8ad4b209ab06ffa518f3e6908e1e17b"
 ],
 "8419": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_resource_30a.json",
  "aa9cf31659ca3c19bc8b266d31353fde74d0a6979e4bb455d3002b79491d5ca7"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])

import ast, json, re
from pathlib import PurePosixPath
from types import ModuleType
def pin(i):return ref[str(i)][1]
def path(i):return T/ref[str(i)][0]
def good(k,c):ck(k,bool(c),True)
def mod(i):
    b=path(i).read_bytes()
    good('module '+str(i),hashlib.sha256(b).hexdigest()==pin(i))
    m=ModuleType('approved'+str(i))
    m.__file__=str(path(i))
    exec(compile(b,m.__file__,'exec',dont_inherit=True),vars(m))
    return m
def definition(i,k):
    item,=[n for n in ast.parse('\n'.join(raw(i))).body if isinstance(n,ast.FunctionDef) and n.name==k]
    return item
def const(i,k):
    item,=[n.value for n in ast.parse('\n'.join(raw(i))).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)==k]
    return ast.literal_eval(item)
def calls(i,k):
    return [ast.unparse(a.func) for a in ast.walk(definition(i,k)) if isinstance(a,ast.Call)]
def exact(k,a,b):
    good(k,a==b)
def negative(k,a,b):
    ck(k,a==b,False)
doc=verified(5314,5315)
book=verified(5340,5341)
sig=verified(7980,7981)
verified(8141,8142)
for n in (5358,5359,5360,5361,5362):raw(n)
line,=raw(5362)
parts=line.split(' | ')
def matches(p):
    return (len(p)==13 and p[:8]==['NDP_CONTROL_ONCE','P12_ND_29Q06','P12_ND_29Q_AUDIT06','1','241','172800','1798598370','1798619400']
        and bool(re.fullmatch('[a-f0-9]{64}',p[8])) and p[9:]==[pin(i) for i in (5360,7948,5361,5359)])
ck('machine shape and four named program pins',matches(parts),True)
ck('one expired link',matches(parts[:7]+['1798561800']+parts[8:]),False)
print('dispatch entry pin syntax only; its file and all live identities remain with issuer.')
pack=mod(5360)
good('wrapper public bindings',pack.MAP==pin(5361) and pack.MAIN==pin(7948) and pack.JOIN==pin(5359))
j=pack.bridge()
good('path anchors',j.T==pack.T==T and j.D==pack.D==path(5359).parent.parent)
good('module map anchors',j.SOFT==pin(5361) and j.LOCAL==pin(8320))
inv=j.inventory()
before=json.loads('\n'.join(raw(8319)))
current=json.loads('\n'.join(raw(5361)))
ck('ordinary change only',sorted(k for k in set(before)|set(current) if before.get(k)!=current.get(k)),['issue'])
mapping={"M":7406,"P":1606,"U":7310,"bill":7926,"issue":8414,"issuer":5326,"loader":7925,"side":8005,"A":7308,"J":5327,"K":1575,"L":7946,"S":5328,"W":5329,"client_q.py":5330,"parent":7896,"parent_q.py":5331}
for tag,i in mapping.items():
    good('ordinary '+tag,inv[tag][1]==pin(i) and T/inv[tag][0]==path(i))
    raw(i)
Q=mod(8414)
exact('issue pins',tuple(Q.PINS[k] for k in ('B','S','M','A','U','P','K','J','worker','Z')),
      tuple(pin(i) for i in (8412,5328,7406,7308,7310,1606,1575,5327,5329))+(inv['Z'][1],))
exact('review ordinary side',const(8005,'PINS'),{k:inv[v][1] for k,v in
      [('service_q3.py','S'),('worker_q3.py','W'),('deploy_q2.py','Z')]})
for name,i in [('BASE',5326),('CLIENT',5330),('PARENT',5331),('ASM',7308)]:
    exact('controller '+name,const(7406,name),pin(i))
exact('frame book issue scope',(j.FRAME30,j.BOOK30,j.ISSUE30,j.EVIDENCE30),
      tuple(pin(i) for i in [8413,8412,8414,5245]))
q=j.registered30()
good('public reservation',Q.same(j.compare30(q),json.loads('\n'.join(raw(8419)),object_hook=lambda d:dict(d,row=tuple(d['row'])) if 'row' in d and 'admitted_ns' in d else d)))
ck('effective resource',(q['admitted_ns'],q['row'][4],q['row'][1],q['row'][2],q['cpu'],q['resources']['tasks']),
   (1798598370000000000,1798619400000000000,86400,32<<30,23,8))
auth=definition(5359,'source30')
lits=[n.value for n in ast.walk(auth) if isinstance(n,ast.Constant) and isinstance(n.value,str)]
exact('original authority is pinned',pin(5314) in lits,True)
v,=[l.split(' | ') for l in doc if l.startswith('C7979 | sha | ')]
good('original review7 binding',v[-1]==pin(5265) and T/v[2][3:]==path(5265))
good('attempt and source order',const(5265,'ATTEMPT')==j.ATTEMPT==parts[1] and const(5265,'ORDER')=='ND_TWO_BYTES_29Q7')
good('signed role',j.ATTEMPT in sig[0] and parts[2] in sig[3] and '序号 1，control-supervise' in sig[3])
m=re.findall(r'([a-z_]+\.py) 为 ([1-9]\d*) 字节',sig[6])
good('affirmative original', '两项均与独立发布锁相符' in sig[6])
attested={name:int(value) for name,value in m}
exact('two software statements',attested,{'reference_n.py':1078,'landing_pin.py':74})
K=mod(1575)
slots=K.slots(j.source(inv,'bill'))
pins=K.originals(j.source(inv,'loader'))
good('two locks and five different slot keys',set(pins)==set(attested) and set(slots)==set(attested)|K.THREE and len(set(slots.values()))==5)
negative('one missing original',set(pins)-{'landing_pin.py'},set(attested))
f=definition(5359,'reviewer30')
sig0=[a.arg for a in f.args.kwonlyargs]
ck('only administrative inputs',sig0,['trust','attestation','side_receipt','support_receipt'])
ck('no positional or dynamic arguments',(f.args.args,f.args.vararg,f.args.kwarg),([],None,None))
negative('one proposal field added',sig0+['proposed'],sig0)
cs=calls(5359,'reviewer30')
for key in ('source30','F.expect','Q.check','M.Bound','S.augment','U.independent'):
    ck('builder '+key,cs.count(key),1)
for key in ('U.prepare','P.approve_fields','K.compose','R.evidence','S.start','Q.handover','Q.choose','print','open'):
    ck('not in builder '+key,cs.count(key),0)
exact('original builder consumes independent sources',ast.unparse(f.body[-1].value),
      "U.independent(P, K, C, augmented, bill=source(inv, 'bill'), loader=source(inv, 'loader'), original_sizes=sizes, trust=trust)")
for i,k,m in [(7310,'independent','P.reviewer'),(1606,'reviewer','C.render'),(1606,'reviewer','assembler.build'),
              (5359,'reviewed30','P.approve_fields'),(5359,'assemble30','reviewed30'),(5359,'assemble30','control30'),
              (5360,'render','j.complete'),(5359,'complete','K.compose'),(5359,'complete','P.approve_fields'),
              (5359,'complete','K.pack'),(5359,'complete','maps'),(5359,'issued_fields','control30'),
              (8414,'compare','U.approve'),(8414,'compare','U.reserve'),(8414,'compare','validate')]:
    ck('reach '+str(i)+' '+k+' '+m,calls(i,k).count(m),1)
exact('three original sections',pack.SECTIONS,const(8322,'SECTIONS'))
ck('review fields',sorted(pack.SECTIONS['review']),sorted({'approved_fields','issuer_pin','trust','grant_cap','unit','rows','extra'}))
negative('one field removed',pack.SECTIONS['review']-{'trust'},pack.SECTIONS['review'])
address=definition(5359,'admin30')
expr,=[a.value for a in address.body if isinstance(a,ast.Assign) and getattr(a.targets[0],'id',None)=='ref']
expected=raw(5307)[44].split()[1]
good('C1268 relative binding',ast.unparse(expr.left)=='root' and ast.literal_eval(expr.right)=='/'+expected)
good('C1268 template pin',pin(5308) in [n.value for n in ast.walk(address) if isinstance(n,ast.Constant)])
good('C1268 anchor',raw(5308)[7].startswith('R=/') and raw(5307)[44].split()[0]==const(7896,'REF_SHA'))
negative('one basename change',str(PurePosixPath(expected).with_name('parent30.py')),expected)
for n,token in [(127,'I.admin('),(128,'I.admin('),(137,'R.evidence('),(156,'R.current('),(161,'K.pack('),(169,'outer.install(')]:
    good('foreground '+str(n),token in raw(7948)[n-1])
for i in (5358,5359,5360,5361,5362):raw(i)
print('No actual admission, identity, receipt, service, desk choice, signature, open of original software pair, station call or command generated.')
print('RESULT: PASS')
