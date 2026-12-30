from pathlib import Path
import ast,json,time,hashlib,secrets,sys
D=Path(__file__).resolve().parent
def pin(b):return hashlib.sha256(b).hexdigest()
def checked(f,h):
 b=Path(f).read_bytes()
 assert pin(b)==h
 return b
def constants(n,h):
 vals={}
 for a in ast.parse(checked(n,h)).body:
  if isinstance(a,ast.Assign) and isinstance(a.targets[0],ast.Name) and isinstance(a.value,ast.Constant): vals[a.targets[0].id]=a.value.value
 return vals
def wire(x):return json.dumps(x,sort_keys=True,ensure_ascii=True,allow_nan=False,separators=(',',':')).encode()
assert __debug__ and pin(Path(__file__).read_bytes())==sys.argv[1]
src={"ad":["cl_mainline_coord_resume_20261226/takeover/READ_WF241_EXISTING_SUMMARY_CONDITIONAL_20261228.md","84b01d5b141ff3ddd7228d8bf1c467a9b4da8276bcb042d45f74134dfb8535e4"],"adc":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_READ_WF241_EXISTING_SUMMARY_CONDITIONAL_20261228.txt","d512f438f9d4cade4bdfb6ae82aabdebc451bc40f28f6b506d1a99490ebf25b2"],"wadmin":["cl_mainline_coord_resume_20261226/takeover/records/a23_custody_30e.json","ef2b1eb12fef1e3bc64b8943b4d78c0f4caf270337da244febe2d8a5dfb36198"],"wmem":["cl_mainline_coord_resume_20261226/takeover/records/owner_wfsummary28.json","765f2a1ecf5b89f8205ea831f60e6abdd94a7730c1b02e1bf9a25dbf27287292"],"wsrc0":["cl1328_wf_origin/aux_28i_parent/parent28i.py","f14e30a18b0b802b7444525a081350b41d3133963be2790d50daafd01d9757d3"],"wsrc1":["cl1328_wf_origin/aux_parent_direct28/direct28_final.py","2f33162562674ff46400d0df35fc34b05b4550f24f6c1cfe5ce5b3eecfa4a273"],"wsrc2":["cl1328_wf_origin/custody_pc41/supervisor41_final.py","990f687a81f9fbbb6d2c494005bf95a753b112c7f27f5d5e67e4b39e40249703"],"wsrc3":["cl1328_wf_origin/custody_pc41/parent41_final.py","57a26a0a966338d0f80cdfefe77e057d58d69f7bd0925c6936cde723490e1070"],"wsrc4":["cl1328_wf_origin/aux_parent_direct28/custody28.py","affe56e774b1148f2c4cc1ef657bf7a9c04337a9f93318fe0ec15edc3ba9214c"],"wsrc5":["cl1328_wf_origin/custody_probe39/handles39.py","83de860919f605cba382efde34023ad2701f870db68de5f3d6f1c6f621f2db8a"],"wsrc6":["cl1328_wf_origin/aux_28i_parent/step_q/loader_q.py","e89276a9fb57a17f1ccb8914abb51626cf21e882a96ee3d7c0af747f37db5449"],"wsrc7":["cl1328_wf_origin/aux_28i_parent/step_q/step_q4/held_q4.py","a5056cdb467cb3419b58f86f7aba4bcfeab0c1b8f5e4ccb552a22e7d2cb2e8ff"],"wd28":["cl_mainline_coord_resume_20261226/takeover/AUX_PC_RECEIPT_AND_SOURCE_NEXT_28C.md","2173305f373f695e0f54a9685136ed38abace126abee1765c4664a7a9e3d861e"],"w28req":["cl1328_wf_origin/evidence_link_pc_1228/once28/summary_once.sh","914e950288653fcffca53d339e81da14183b7797ece54088eb64e53c4ca08cee"],"w28read":["cl1328_wf_origin/evidence_link_pc_1228/once28/pc_receipt.py","0cf4a85196fafa0435d27a66555fb334903d9c78400192fc679fab6b017c8728"],"womd30d0":["cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/step_q7/step_30b/step_30d/window30d.py","a77fe8d98ceaea20c263225ea8bbbc1ac6a022bd6ed1309a3aa5f7fb9e4c8ca1"],"womd30d2":["cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/step_q7/step_30b/step_30d/HANDOFF_WF_30D.md","300725cb7a06a4dd28e112db2cdbb77d7d3d2f6c917475f6e96a414aca6b4d2d"],"womd30d3":["cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/step_q7/step_30b/step_30d/CLAIMS_HANDOFF_WF_30D.txt","ea92ad5713c084369fac34096f684ee1d779cc7642fdb61ec3d445b90707a2a5"],"ml79":["cl131_post_seed2_tools/phase_b/ssh_log/12879_10.4.42.241/meta.json","5c509dcd9183ab945037d6cfb1c9cab172ff0d3b46edbdaba96c99ca44ab8825"],"ol79":["cl131_post_seed2_tools/phase_b/ssh_log/12879_10.4.42.241/stdout.txt","eb0776eb9e4aa0c7ee06d042e4d84d32862aa6c9664d8dafeddb078d5450e77b"],"zl79":["cl131_post_seed2_tools/phase_b/ssh_log/12879_10.4.42.241/stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],"ml80":["cl131_post_seed2_tools/phase_b/ssh_log/12880_10.4.42.241/meta.json","2a45869e6b034a203dce30030addd677512005f663768bb59895e8ef7d8425b1"],"ml81":["cl131_post_seed2_tools/phase_b/ssh_log/12881_10.4.42.241/meta.json","2182f4e1ddd8f01c23af9ab7a6ea5fab2a01b4a0d42112923b2b59fb2021a29c"]}
b={k:checked(*pair) for k,pair in src.items()}
for t,u in [('ad','adc'),('womd30d2','womd30d3')]:
 assert b[u].splitlines()[-1]==b'RESULT: PASS' and pin(b[t]).encode() in b[u]
assert not b['zl79'] and all(json.loads(b[k])['rc']==0 for k in ('ml79','ml80','ml81'))
r=constants(*src['wsrc2'])
c=constants(*src['wsrc1'])
m=json.loads(b['wadmin'])
assert (r['OP'],r['NS'],c['COORD'])==(m['holder'],m['entry'],m['coordinator'])
assert r['HOST']=='10.4.42.241' and r['CHAIN']=='WF-MAIN-CL1313-a01'
for k,t in [('REQ','w28req'),('READER','w28read'),('NT','wsrc5'),('PURPOSE','wmem')]:assert r[k]==pin(b[t])
for k,t in [('DIRECTIVE','wd28'),('ORDER','ad'),('SUPPORT','wsrc4'),('PARENT','wsrc3'),('SUPERVISOR','wsrc2')]:assert c[k]==pin(b[t])
runtime='07c96337729e3c4c986e8f5660a97cb475c4c04842606be2654b37892af57de9'
checked(r'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe',runtime)
start=time.time_ns()
fixed=dict(operator=r['OP'],account='thsxw',host=r['HOST'],job=r['CHAIN'],kind='SUMMARY',purpose=r['PURPOSE'],instance=r['NS'],n=1,once=secrets.token_hex(32),base=r['ORIGINAL'],reader=r['READER'],request=r['REQ'],image=c['IMAGE'])
decision=dict(issuer=c['COORD'],decision='ALLOW_ONCE',directive=c['DIRECTIVE'],original=c['ORDER'],fixed=fixed,path_ref='C3213',direct=pin(b['wsrc1']),support=c['SUPPORT'],supervisor=c['SUPERVISOR'],parent=c['PARENT'],writer=r['WRITER'],handles=r['NT'],timeout=120,interpreter_flags=['-IB','-X','utf8'],runtime=runtime,transport_receipt=pin(b['ml79']),exclusive=True,unused=True,no_inflight=True,unrevoked=True,downstream_release=False,protected_marks=['spent','closed'],not_before_ns=start,until_ns=start+7200*10**9)
public=(pin(wire(decision)),r['NS'],1,fixed['once'],pin(wire(fixed)),pin(b['wsrc0']),pin(b['wsrc6']),runtime)
for name,value in (('decision',decision),('submission',fixed),('public',public)):
 path=D/('a23_30e_'+name+'.json')
 out=wire(value)
 with path.open('xb') as fh:assert fh.write(out)==len(out)
 assert path.read_bytes()==out
 print(name,len(out),pin(out))
print(start,decision['until_ns'],'sole interval; pending final order and handover')
