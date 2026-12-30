"""A23. Read the exact public office documents and parse Python source as text.
No imports from the task, no generated request, no discovery or live checks."""
import ast,json,hashlib,re
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[1]
FILES={"C1":["cl_mainline_coord_resume_20261226/takeover/WF_PC41_ENGINEERING_RECEIPT_NEXT_28.md","e25def3a53751ebc46db575b5b0734614cb265a13e1b70ee074901df384766f9"],
"C2":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_WF_PC41_ENGINEERING_RECEIPT_NEXT_28.txt","27b4e2f2220d264c5a0a929ef31b1a49bad6390edc98e978cf2a782eec367cdb"],
"C3":["cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],
"C4":["cl_mainline_coord_resume_20261226/takeover/records/owner_wfsummary28.json","765f2a1ecf5b89f8205ea831f60e6abdd94a7730c1b02e1bf9a25dbf27287292"],
"C5":["cl_mainline_coord_resume_20261226/takeover/ORDER_WF241_CUSTODY_PC41_AM28.md","c19e2d8614b68016a928aa4b2251f9d2c016cba8671f71370c19320b96694945"],
"C6":["cl1328_wf_origin/custody_pc41/HANDOFF_WF241_PC41_AM28_r2.md","eee77fd32509dac80cfd5e96c02a89165523c90c6d420a6ac3cf16ed387cfe6b"],
"C7":["cl1328_wf_origin/custody_pc41/CLAIMS_HANDOFF_WF241_PC41_AM28_r2.txt","aa9e8aa4e56eafc5c3aed345c15a7525e7a359284b47c6b4fbb7a53d80d1a987"],
"C8":["cl1328_wf_origin/custody_pc40/HANDOFF_WF241_PC40_AM28.md","1ce2016dee7ffc25bf6fbffe4f8d33732ebaf7d9782a2c32a4ff4935cca6728a"],
"C9":["cl_mainline_coord_resume_20261226/takeover/READ_WF241_EXISTING_SUMMARY_CONDITIONAL_20261228.md","84b01d5b141ff3ddd7228d8bf1c467a9b4da8276bcb042d45f74134dfb8535e4"],
"C10":["cl_mainline_coord_resume_20261226/takeover/WF241_CUSTODY_BUFFER_PC_20261228.md","5d7569bcf417b58e50d8c0489954a8c13f4247f7e93068ffd4d96e67862b3d73"],
"C11":["cl1328_wf_origin/custody_probe39/HANDOFF_WF241_LOCAL_CUSTODY_1228.md","661b4a74b9eded021b5f006cd2933b6564fbf9bd9b179f63d511b6dc14f0f06a"],
"C12":["cl1328_wf_origin/evidence_link_pc_1228/once28/HANDOFF_WF241_IDENTITY_AM28_r2.md","c10d19e711a6991cc620424ad839c605bf6c5f36f2f4e8b26258a418286c19f8"],
"C13":["cl1328_wf_origin/evidence_link_pc_1228/once28/DELIVERY_WF_RESTRICTED_SUMMARY_PC_1228.md","2a01778a102d1a930224c3210147fc9a66f3345a7d9d0ab43d3a8042dfbfa910"],
"C14":["cl1328_wf_origin/evidence_link_pc_1228/once28/custody38/HANDOFF_WF241_CUSTODY_PC_1228.md","2be3c68f45f27860752fb762da1396b565729a047d6879f2502cc630b39d4b7d"],
"C15":["cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],
"C16":["cl131_post_seed2_tools/phase_b/ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],
"C17":["cl1328_wf_origin/custody_probe39/handles39.py","83de860919f605cba382efde34023ad2701f870db68de5f3d6f1c6f621f2db8a"],
"C18":["cl1328_wf_origin/custody_pc41/WRAPPER41.diff.txt","c81ddc1ee2dda4bf55810ccd92d5618e5726a2c8be700abb9d5790aaeeb6c66b"],
"C19":["cl1328_wf_origin/custody_pc41/writer41.py","110596605aed98af645e90671f31422aae8b930ebf6654277a2cbd25a2e1b363"],
"C20":["cl1328_wf_origin/custody_pc41/supervisor41_final.py","990f687a81f9fbbb6d2c494005bf95a753b112c7f27f5d5e67e4b39e40249703"],
"C21":["cl1328_wf_origin/custody_pc41/parent41_final.py","57a26a0a966338d0f80cdfefe77e057d58d69f7bd0925c6936cde723490e1070"],
"C22":["cl1328_wf_origin/custody_pc41/sample41_final.py","901b248edda504a22969e97362f6f89fc2ad6e1e8bfd48988f6c35b33f2688b3"],
"C23":["cl1328_wf_origin/custody_pc41/audit41.py","34fdbf9342623ff5378caef875a963ed01e8550acdd905a1d3c34a3cdceb949c"],
"C24":["cl1328_wf_origin/custody_pc41/records/audit.txt","9540afb9aa5826f4115bde3c9dbe8c00ce7fa6efd12a5f18b06c38ae264f2b1d"],
"C25":["cl1328_wf_origin/evidence_link_pc_1228/once28/pc_receipt.py","0cf4a85196fafa0435d27a66555fb334903d9c78400192fc679fab6b017c8728"],
"C26":["cl1328_wf_origin/evidence_link_pc_1228/once28/identity_live_am28_r2.py","19c95cadfde84949af494adeada5e8c4bda61bbb2e9dca88bfe5847504faced3"],
"C27":["cl1328_wf_origin/evidence_link_pc_1228/once28/readiness37.py","c0dfbd611aafe5d3e29dea1ece7fa1713b98f389ac58c28480f964c873b5a702"],
"C28":["cl1328_wf_origin/evidence_link_pc_1228/once28/custody38/flow38.py","26003a729b45261aca6fe35d0ff8bdf56d1fae5dfe14635c61fb8f9dd3e0f607"],
"C29":["cl1328_wf_origin/evidence_link_pc_1228/once28/entry.py","332549dbaf37b5c603739a34c85753534f6e6e69429acf805b734aafab254efb"],
"C30":["cl1328_wf_origin/evidence_link_pc_1228/once28/build.py","b5d31ed4f08783ed26dc74943fe784a57e381a15853e571fea30fce92282d781"],
"C31":["cl1328_wf_origin/evidence_link_pc_1228/once28/summary.py","f3b575c9935726f164825f2dbbb5d96a674d6ff79a05ca377cd632fdcf30c2e7"],
"C32":["cl1328_wf_origin/evidence_link_pc_1228/once28/common_v2.py","a5c0c757b44ef31cb13b39e2328c746f808c9bb7db500eaa7a5a6d760cbb1ca4"],
"C33":["cl1328_wf_origin/grant28.py","78860cbb12665c2dd04b5a98c8534b1432338d62aa5200083d927d10b957b9cb"],
"C34":["cl1328_wf_origin/custody_pc41/check_order.py","906369493f86e97e337aec16e96ed6e9a33ac453a6ecaebe700f61699f2521ae"]}
def eq(label,expected,seen):
    print(label,'expected',expected,'observed',seen,file=out,flush=True)
    if type(seen)!=type(expected) or seen!=expected:raise SystemExit(2)
def field(code,i):
    return code.splitlines()[i-1]
def name(node):
    return node.id if isinstance(node,ast.Name) else node.attr if isinstance(node,ast.Attribute) else ''
with (D/'records/map.txt').open('x',encoding='utf8',newline='\n') as out:
    eq('scope',True,T.name=='task-5' and D==T/'cl1328_wf_origin/aux_parent_map28')
    text={}
    for k,(path,h) in FILES.items():
        b=(T/path).read_bytes()
        eq(k+' fixed public file',True,hashlib.sha256(b).hexdigest()==h)
        text[k]=b.decode('utf-8-sig')
    ack=text['C2'].splitlines()
    eq('receipt digest',True,ack[1]=='draft sha256 after fill: '+FILES['C1'][1])
    eq('receipt final','RESULT: PASS',ack[-1])
    rows=re.findall(r'^(C\d+) \| sha \| T5\\(.+?) \| ([a-f0-9]{64})\s*$',text['C1'],re.M)
    eq('all references by receipt text only',14,len(rows))
    eq('same rows',14,sum(ack.count(f'{k} sha {T/p} expected {h} | observed {h} | MATCH')==1 for k,p,h in rows))
    eq('owner third purpose','同意，仅补这些现成汇总',json.loads(text['C4'])['source']['answer'])
    eq('previous approval scope',True,'只解决已批第 3 项' in text['C5'])
    eq('PC41 r2 digest and receipt',True,text['C7'].splitlines()[1]=='draft sha256 after fill: '+FILES['C6'][1] and text['C7'].splitlines()[-1]=='RESULT: PASS')
    pins={k:h for k,p,h in re.findall(r'^(C\d+) \| (?:exec|sha) \| T5\\(.+?) \| ([a-f0-9]{64})\s*$',text['C9'],re.M)}
    decl={a.targets[0].id:a.value.value for a in ast.parse(text['C20']).body if isinstance(a,ast.Assign) and isinstance(a.value,ast.Constant) and isinstance(a.targets[0],ast.Name)}
    for key,ref in (('ORIGINAL','C16'),('WRITER','C19'),('READER','C25'),('NT','C17'),('PURPOSE','C4')):
        eq(key+' fixed reference',True,decl[key]==FILES[ref][1])
    for key,ref in (('ORIGINAL','C1925'),('READER','C3210'),('REQ','C3213'),('PURPOSE','C3081')):
        eq(key+' prior order only',True,decl[key]==pins[ref])
    eq('static composition identified, not activated',True,'static review composition (not built on disk, not authorized)' in field(text['C24'],58))
    focus={'verified_private_loan','binding','consume_once','record_once','from_original','supervise','inspect_once','close_once','spend','begin','validate','sender','conclude','source','send_once'}
    print('AST observation index, no execution or dynamic resolution',file=out)
    for k,(path,h) in FILES.items():
        if not path.endswith('.py'):continue
        tree=ast.parse(text[k])
        defs=[];calls=[];attrs=set()
        for n in ast.walk(tree):
            if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and n.name in focus:defs.append((n.lineno,n.name))
            if isinstance(n,ast.Call) and name(n.func) in focus:calls.append((n.lineno,ast.unparse(n.func)))
            if isinstance(n,ast.Attribute) and isinstance(n.value,ast.Name) and n.value.id in {'loan','parent'}:attrs.add(n.value.id+'.'+n.attr)
        print(k,'definition',sorted(defs),'call',sorted(calls),'attributes',sorted(attrs),file=out)
    print('END. No station, personal identity, production asset, order creation or fixture run.',file=out)
