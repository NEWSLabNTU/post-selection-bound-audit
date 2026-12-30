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
 "5265": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/review7.py",
  "fde0a8997ae9929d591ce6bc34cec0d740f55698850b3a0c866d84d47f476649"
 ],
 "5279": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/HANDOFF_Q7.md",
  "fcf9ebc0e08a9b19d65a321ffa4c18bf1ef6bfd552ed62e7f4e641ed31acf6d0"
 ],
 "5280": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/CLAIMS_HANDOFF_Q7.txt",
  "804b9d08d9251b9d7d3f5a4c36a2b70a928ca20a69b9c1fa82d4b3e9fd24314f"
 ],
 "5304": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/FILES.json",
  "4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952"
 ],
 "5305": [
  "cl1329_keyan11/ndp_s5_port/l241/build241.py",
  "b2b4948338e0e07d5a076a8097fe338601b7c4dcf6a8a2c71f8e3e561e931272"
 ],
 "5306": [
  "cl1329_keyan11/ndp_s5_port/l241/build_p01_run01.txt",
  "e8201f2325ebbb89a1e56f738406b75d8019a7da068a80138935453a5caa4417"
 ],
 "5307": [
  "cl1329_keyan11/ndp_s5_port/l241/p01_SHA256SUMS.txt",
  "f6cdd5a0548677d56e652eaf97fd1da0ceb2278e14b8d53302d2ecdca83ebbb9"
 ],
 "5308": [
  "cl1329_keyan11/ndp_s5_port/l241/run_p01.template.sh",
  "b2ca7d557d96c5af2b7490803a0bb90bc42bb1553f5236c61f62be030860e20d"
 ],
 "5309": [
  "cl1329_keyan11/ndp_s5_port/l241/p01_call01.txt",
  "0f309b09eec89045f183dc234eae0125d0d1a369e88ebb96193df1cb8ec4d76d"
 ],
 "5310": [
  "cl1329_keyan11/ndp_s5_port/l241/p01b_call01.txt",
  "ab0c23262fa2565ce6c08f8bbdb76d7036880801071d2f924abf90d1065e86ef"
 ],
 "5311": [
  "cl1329_keyan11/ndp_s5_port/l241/run_p01b.sh",
  "4e86e2ff17cf38f997b8ce7889876a4b8c349145005a1c8c3ad0e6eda4aead02"
 ],
 "5314": [
  "cl_mainline_coord_resume_20261226/takeover/NDP_REVIEW_AND_WITNESS_30A.md",
  "1c65704de559654f7e69106a2f6e2964c2a520ba0b543e247181cbf311e3c399"
 ],
 "5315": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_NDP_REVIEW_AND_WITNESS_30A.txt",
  "68975f3ad32abcea238ec35000b6b9fde6d34f4b8da058bfec7f18d6481f4b69"
 ],
 "7888": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/HANDOFF_NDP_NEXT_N.md",
  "eec37a7dc77b2c2bb06d3ed6e6a5281f248678c81f239090f573fa5d8c9bd450"
 ],
 "7896": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/parent30.py",
  "25388e06669a5d84ef07cfba561617f8709fddd9a3a433f4f1178def9cb39da4"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])

import json,ast,re
doc=verified(5314,5315)
links={}
for l in doc:
    if ' | sha | ' not in l:continue
    k,_,p,h=l.split(' | ')
    i=int(k[1:])
    links[i]=(p[3:].replace(chr(92),'/'),h)
    if i in (7980,7981,8141,8142,8143,8145,8146,7946,7977,7978,7979):
        print('local ref',k,links[i][0],h)
for i,j in [(7977,5279),(7978,5280),(7979,5265),(8133,5304),(8134,5305),(8135,5307),(8136,5306),(8137,5308),(8138,5311),(8139,5309),(8140,5310)]:
    ck('bound '+str(i),links[i]==tuple(ref[str(j)]),True)
li={i:raw(i) for i in range(5304,5312)}
manifest=json.loads('\n'.join(li[5304]))
built=json.loads('\n'.join(li[5306]))
def constant(lines,name):
    return ast.literal_eval(next(n for n in ast.parse('\n'.join(lines)).body if isinstance(n,ast.Assign) and n.targets[0].id==name).value)
def field(i,k):return next(s.split('=',1)[1].strip().strip('"').strip("'") for s in li[i] if s.startswith(k+'='))
def h(i):return ref[str(i)][1]
ck('build source',constant(li[5305],'PKG')==h(5304),True)
ck('manifest count',len(manifest),102)
ck('p01 build',(built['which'],built['files'],built['code_files']),('p01',104,103))
ck('p01 sums and template pins',(built['sums_sha256']==h(5307),built['template_sha256']==h(5308)),(True,True))
ck('sums manifest row',li[5307][0].split()==[h(5304),'code/FILES.json'],True)
parent=raw(7896)
parent_pin=constant(parent,'REF_SHA')
ck('CL1268 direct source','Path(__file__).with_name("ledger_refs.json").read_bytes()' in parent[10],True)
ck('current ordinary handoff',raw(7888)[106].split(' | ')[-1]==h(7896),True)
relative=ref['7896'][0].split('/nl04/code/',1)[1]
for ln,leaf,expected in [(45,'ledger_refs.json',parent_pin),(52,'parent30.py',h(7896))]:
    k=Path(relative).with_name(leaf).as_posix()
    ck('FILES '+leaf,manifest[k]==expected,True)
    ck('installed key and identity '+str(ln),li[5307][ln-1].split()==[expected,'code/'+k],True)
    ck('unique key '+str(ln),sum(s.split()[-1]=='code/'+k for s in li[5307]),1)
ck('assigned installation roots identical',field(5308,'R')==field(5311,'R'),True)
ck('unpack root','-C "$R"' in li[5308][38],True)
for i,n,j,m in [(5308,44,5309,13),(5311,31,5310,10)]:
    ck('same manifest '+str(i),field(i,'PKG')==h(5304),True)
    ck('same cwd '+str(i),any(l.startswith('cd "$R"') for l in li[i][:n]),True)
    ck('check and mark '+str(i),'sha256sum -c --quiet launch/SHA256SUMS && echo "SUMS_OK"' in li[i][n-1],True)
    ck('record exact SUMS_OK '+str(j),[q for q,s in enumerate(li[j],1) if s.strip()=='SUMS_OK'],[m])
print('First check marker proves only the installation check. Subsequent same-root marker is not a new business allowance. No object read.')
print('RESULT: PASS')
