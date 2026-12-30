"""Only new PC attachments, the unissued 07 assembly and static guard order.
No keeper import. The post-admission and settlement paths are never run.
"""
import ast,copy,sys,types,json,hashlib,re
from pathlib import Path
D=Path(__file__).resolve().parent
R={
  "281": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py",
    "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
  ],
  "870": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/route_7.py",
    "98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4"
  ],
  "881": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/current_706.py",
    "144c75b3705f23aa94f960a1d9f5a47299d448487756dca6da0c63970ef27592"
  ],
  "890": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/current_707.py",
    "af6dbe67d3032b3c59bcd442b4d2a6e124ce1a0ded620d2509150ac46f65c868"
  ],
  "916": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py",
    "8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf"
  ],
  "952": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/STATIC1_12874.json",
    "7e02f3af317b8079e19d1fd02f57e90b43e37aa704347c4d291cf5c611e5bb0f"
  ],
  "995": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/link07_b.py",
    "f9e3f004b7e373c19a66f211841ed5d542ecd3d81819d35cb1d5bc5ddcfdad59"
  ],
  "997": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/WORKER_07B.in.json",
    "0b6d73f6aa153e849b092bcba46f5152f4c4698fbde089e26b6a06e9858c34bd"
  ],
  "1122": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/H5PY_F.in.json",
    "6d012b79fc6bb74c60c52881fc063f936092f3a5f5a2b51f9a6b68369f1b9700"
  ],
  "1173": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/PYTHON_30G.json",
    "8d1183d28bce486c1398ca959016365772be522c8c1fb213c641f0696c0bda1c"
  ],
  "1181": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/IMPORT_06_G.in.json",
    "35a1a875ec4f4c0d1f132a962cc99eeaafb924e7418b35487e6755056a10a9d2"
  ],
  "1182": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/DEPLOY_06_G.json",
    "77d34d9c2cc2cfdb3a743cb668ae68d94674f6d84582d0f589227908cf2a329b"
  ],
  "1183": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/IMPORT_07_G.in.json",
    "78dce10acc114e67b3f846ebefdfe07d1e0b223b290d5dd8ae50bb8042e046d8"
  ],
  "1184": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/DEPLOY_07_G.json",
    "14bc76040a55cd83ae63ddf3df9c07062ea2da4911bcb10c7378643cc31fe57a"
  ],
  "1185": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/F3_LINK_G.json",
    "962abe664cb34ac67309fb0cea3bae919eea0a050c6eaa36250930b8ebb5f897"
  ],
  "1210": [
    "cl_mainline_coord_resume_20261226/takeover/MTR_WF_ENGINEERING_30H.md",
    "629dc98d61007186545ef06d5578c46a0cc0514cdbb4d79e8d7f6a246dbc6b70"
  ],
  "1219": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper06.py",
    "a088c16e58e5163bcb9a829078e11fe24d9e8c7523e37f2153c3f8c095b6037a"
  ],
  "1235": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/ASK_06_H.json",
    "69818ad37c9a047e4833c2af8b6587f4a342c064abcdcdadae0111cbe80de0eb"
  ],
  "1254": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.request.in",
    "a9e0f0933108368306c5197780c576fe16181b2ec3ebc9e77a24e39c8e90291e"
  ],
  "1255": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.bindings.in",
    "37c8cf9c9659ef0cc67c5363af69e0f137b25fcf8b63c68b171218b55152c61a"
  ],
  "1256": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/03_s07_f3.in",
    "0a69d100a06f7504d8553b25d7f56efd70b15a2bf05fcff8a5ec0df7bb36e97f"
  ],
  "1257": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper07.py",
    "baf552a722de1118ae1c77bbbf51fa45c5b6c0b8c3e18b5d5d155f38c9b7a9c1"
  ],
  "1258": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/WORKER_07G.in.json",
    "281f955f256c446be8a1dda43d9d4e1f28e672ded8e4b896bd3ab16a02df338e"
  ],
  "1261": [
    "cl_mainline_coord_resume_20261226/takeover/P06_DEPLOYMENT_30I.md",
    "1f026bc80fb480efc33ac71ccdecf42b0efa76b49b2e8aacc1d2417335cf052f"
  ],
  "1262": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DEPLOYMENT_30I.txt",
    "a24195c7b00dfa30dbec0e169afca1fc039a14d4a831ec819ec5e7d1c9075bc2"
  ],
  "1263": [
    "cl_mainline_coord_resume_20261226/takeover/P06_IMPORTS_30I.md",
    "2d03761075f8a25df35f2a7e3b20476f7ecd069300b93b16a9f2258c9e786660"
  ],
  "1264": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_IMPORTS_30I.txt",
    "9469cc0347ee3a3470ccaaa384d39c7d23acb067db5e09b1275a2a620c03b6a0"
  ],
  "1278": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/review_30i.py",
    "e4e38027c25d123eb6c961b7ff3ebe9c8531a3bec55e68aeb24d3c2385e58154"
  ],
  "1279": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/worker07_i.py",
    "43ffc74df9224eff1994f8ad83f24e48c4f45e040ffe9d999805daaf1f4c539f"
  ],
  "1280": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/close06_i.py",
    "5d53bd106245d087bcea4fb540fb1370386e82d5f2c53e1b9c013b7903676c65"
  ],
  "3201": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
    "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
  ],
  "3205": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/outer.in",
    "bae22a45bbb98d663ac12b8987bdc7975ebf41b80c50f3c50ff8c6c62baac7e0"
  ],
  "3322": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json",
    "62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32"
  ],
  "3323": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json",
    "8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"
  ],
  "7937": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/PUBLICATION_6.json",
    "87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a"
  ]
}
def sha(buf):return hashlib.sha256(buf).hexdigest()
def ck(key,got,want):
    print(key,'observed=',got,'expected=',want,flush=True)
    if got!=want:raise SystemExit(1)
def enc(obj):
    return (json.dumps(obj,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(',',':'))+'\n').encode()
def guard():
    own,plan,receipt=sys.argv[1:]
    ck('checker',sha(Path(__file__).read_bytes()),own)
    md=(D/'PLAN_LINK_30I.md').read_bytes()
    rec=(D/'CLAIMS_PLAN_LINK_30I.txt').read_bytes()
    ck('plan',sha(md),plan)
    ck('plan receipt',sha(rec),receipt)
    lines=rec.decode('utf-8-sig').splitlines()
    ck('last',lines[-1],'RESULT: PASS')
    ck('bound',[l for l in lines if l.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+plan])
    ck('checker in plan',own in md.decode('utf-8-sig'),True)

guard()
B={}
for key,(name,pin) in R.items():
    buf=Path(name).read_bytes()
    ck('C'+key+' '+Path(name).name,sha(buf),pin)
    B[int(key)]=buf
data={name:B[int(k)] for k,(name,pin) in R.items()}
def j(idx):return json.loads(B[idx])

def module(i,name):
    m=types.ModuleType(name)
    exec(compile(B[i],name+'.py','exec',dont_inherit=True),vars(m))
    return m

def tree(i):
    return ast.parse(B[i])
def order(i,fn,labels):
    f=next(z for z in tree(i).body if isinstance(z,ast.FunctionDef) and z.name==fn)
    calls=sorted((z.lineno,ast.unparse(z.func)) for z in ast.walk(f) if isinstance(z,ast.Call))
    ck(fn+' static order',[v for _,v in calls if v in labels],labels)

review=module(1278,'review_30i')
seven=module(1279,'worker07_i')
get=data.__getitem__
patch,b6,d6=review.six_delta(get)
packet,m=seven.prepare(get)
draft7=m['reference_draft']
for num,did,bid,step,seed,raw,docs in [
        ('06',1181,1182,'01_s06_f3',20261006,b6,d6),
        ('07',1183,1184,'03_s07_f3',20261007,draft7,m['documents'])]:
    original=j(did)
    a=json.loads(raw)
    want=copy.deepcopy(original)
    want['documents'].update(deployment=sha(B[1261]),imports=sha(B[1263]))
    want['imports']['reviewed_before_entry']=True
    ck(num+' exact attachment delta',raw==enc(want),True)
    ck(num+' body bytes',[docs['deployment']==B[1261],docs['imports']==B[1263]],[True,True])
    ck(num+' scope',a['scope'],dict(seed=seed,step=step,purpose='minimum_usability_gate'))
    ck(num+' deployment',a['deployment'],sha(B[bid]))
    ck(num+' bundle',enc({k:a[k] for k in ('scope','runtime','alias','native')})==B[bid],True)
    ck(num+' imports',a['imports'],dict(binding=sha(B[bid]),reviewed_before_entry=True,scope='SOFTWARE_ONLY_NO_DATA'))
    ck(num+' peer remaining',[a['documents']['wayformer'],a['peer'],a['history']],
       [None,dict(host=None,versions=dict.fromkeys(['python','numpy','h5py'])),'UNVERIFIED'])
    ck(num+' doc roles',sorted(a['documents']),sorted('gate_source h5py numpy python deployment imports wayformer'.split()))
    ck(num+' modules/native',[len(a['runtime']['modules']),len(a['native'])],[21,21])
ck('distinct bindings',sha(B[1182])!=sha(B[1184]),True)
ck('06 unchanged base',patch['apply_to']['sha256'],sha(B[1235]))
ck('06 overlay',sorted(patch['software_delta']),['custody/deployment.doc','custody/imports.doc'])
ck('06 unresolved',sorted(k for k,v in dict(j(1235)['software'],**patch['software_delta']).items() if v is None),
   ['custody/site.json','custody/wayformer.doc'])
ck('07 application',[packet['status'],packet['authorization'],packet['only']],['PC_UNISSUED',False,'dev/f3'])
ck('07 scope',packet['scope'],j(1184)['scope'])
ck('07 predecessors',[packet['required_previous'],packet['required_receipts']],['02_s06_score',['01_s06_f3','02_s06_score']])
ck('07 pending admission',packet['custody_admission_fields'],
   dict(scope=j(1184)['scope'],keeper_pin=sha(B[1257]),**dict.fromkeys('prior station request issue_pin desk_pin owner_pin reference site'.split())))
ck('07 derived values',packet['pending'],dict.fromkeys('owner_reply authorized_at lease issue request_sha256 spec_sha256 worker_sha256 launch_sha256 binding_sha256 start_pin entry_pin observed_exit'.split()))
ck('07 six fields',packet['request_slots'],dict.fromkeys('a1.sha256 groups.sha256 destination backup log unlocks.minimum_usability_gate'.split()))
ck('07 open software',sorted(k for k,v in packet['software'].items() if v is None),['custody/site.json','custody/wayformer.doc'])
ck('07 keeper',packet['keeper_pin'],sha(B[1257]))
ck('07 order',m['worker_order']==B[1258],True)
ck('07 base text',j(1258)['worker_template']==j(997)['worker_template'].replace('@KEEPER_SHA@',sha(B[1257])),True)
ck('07 controller',[packet['software'][name]['sha256'] for name in ('link07_b.py','custody/WORKER_07B.in.json','keeper07.py')],[sha(B[i]) for i in (995,997,1257)])
ck('07 source links',[sha(m['request_template']),sha(m['deployment']),sha(m['probe'])],
   [sha(B[1254]),sha(B[1184]),j(3322)['sequence'][2]['probe_bytes_sha256']])
spec=j(1256)['spec_template']
spec['expected_runtime']=j(1184)['runtime']
ck('07 pending spec',m['spec_template']==enc(spec),True)
ck('07 runtime',packet['runtime_sha256'],sha(enc(j(1184)['runtime'])))
kw=m['freeze_kwargs']
ck('07 no issuance',[kw[k] for k in ('admission_bytes','admission_pin','request_sha256')],[None]*3)
ck('07 future keyword set',sorted(kw),sorted(['admission_bytes','admission_pin','request_sha256','reviewed_runtime','keeper07','keeper_pin']))
order(1279,'freeze',['_admission','load','_assembly'])
order(1279,'compare',['freeze'])
order(1280,'settle',['desk.reconcile','_publish'])
order(1280,'_publish',['os.open','os.fsync','os.link','os.open','os.fsync'])
pins={z.targets[0].id:ast.literal_eval(z.value) for z in tree(1280).body if isinstance(z,ast.Assign)
      and isinstance(z.targets[0],ast.Name) and z.targets[0].id in ('DESK','PREPARE','KEEPER')}
ck('06 close code pins',pins,dict(DESK=sha(B[916]),PREPARE=sha(B[281]),KEEPER=sha(B[1219])))
compile(B[1280],'close06_i.py','exec',dont_inherit=True)
ck('06 atomic publish flags',b'os.O_CREAT|os.O_EXCL' in B[1280] and b'os.link(stage,final)' in B[1280],True)
ck('06 old reconcile scope',b'desk.reconcile(0,ref,r)' in B[1280],True)
outputs={'ASK_07_I.json':enc(packet),'SPEC_07_I.in':m['spec_template'],
         'REFERENCE_06_I.in.json':b6,'REFERENCE_07_I.in.json':draft7,
         'ATTACH_06_I.json':enc(patch)}
guard()
for name in outputs:ck(name+' new',(D/name).exists(),False)
for name,raw in outputs.items():
    p=D/name
    with p.open('xb') as out:out.write(raw)
    ck('saved '+name,sha(p.read_bytes()),sha(raw))
for k in (1278,1279,1280,1235):
    ck('stable '+str(k),sha(Path(R[str(k)][0]).read_bytes()),sha(B[k]))
guard()
print('DONE: PC drafts only. No live operations, access, issue, prior receipts or trial.')
