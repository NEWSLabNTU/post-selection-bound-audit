"""30H new interfaces only. No keeper import, dummy admission, request rendering or launch."""
import copy,sys,types,json,hashlib,re
from pathlib import Path
D=Path(__file__).resolve().parent
R={
  "916": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py",
    "8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf"
  ],
  "952": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/STATIC1_12874.json",
    "7e02f3af317b8079e19d1fd02f57e90b43e37aa704347c4d291cf5c611e5bb0f"
  ],
  "994": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/link06_b.py",
    "3d0241b0696abca7ce1c7ecc5be0c897110ee964aff7e5a77f124ca9e574d37a"
  ],
  "996": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/WORKER_06B.in.json",
    "f66ca5f03c84138ff855c23063949ed9564919ff7d17587fdd7963ab6be68f71"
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
  "1185": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/F3_LINK_G.json",
    "962abe664cb34ac67309fb0cea3bae919eea0a050c6eaa36250930b8ebb5f897"
  ],
  "1199": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/PROBE_06_G.in",
    "d09a3a305a915f6a93e9040b8333e1060e41e9351fb445932b3ba176e8082092"
  ],
  "1200": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/SPEC_06_G.in",
    "9a95eafd51d98b9dd156e01fad515bfc6f1a871835149fad3fdcec9351400b24"
  ],
  "1210": [
    "cl_mainline_coord_resume_20261226/takeover/MTR_WF_ENGINEERING_30H.md",
    "629dc98d61007186545ef06d5578c46a0cc0514cdbb4d79e8d7f6a246dbc6b70"
  ],
  "1214": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/zero_30h.txt",
    "a7787c5e500a3edea585d23698c9c1b99fa175c06a3ca6d092a0a77a8d23a989"
  ],
  "1215": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.request.in",
    "2d3b09431eb555fa7913a399ef9c75a2af81c65e58e16d128dc22d2c5d4fb3c6"
  ],
  "1216": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.bindings.in",
    "9428ffa0f59645f299cc146b47606a2af43c2dd33115606dcfa09811282184ff"
  ],
  "1218": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/inputs_h.txt",
    "f1aeb2475ad8be5ac8428927efeb62999a6bb504858d11fb7ee7078bae31f568"
  ],
  "1219": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper06.py",
    "a088c16e58e5163bcb9a829078e11fe24d9e8c7523e37f2153c3f8c095b6037a"
  ],
  "1221": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/origin30h.txt",
    "3f3ff61e2cdf50d14413e1cfc810d2df8bf0647f5df540287e852220239a0c65"
  ],
  "1222": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/apply06_h.py",
    "e148d77003f99721b6ec28de2573aab6c7a300505a3fbbb9b8480040674bf0b9"
  ],
  "3201": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
    "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
  ],
  "3205": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/outer.in",
    "bae22a45bbb98d663ac12b8987bdc7975ebf41b80c50f3c50ff8c6c62baac7e0"
  ],
  "3206": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
    "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
  ],
  "3322": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json",
    "62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32"
  ],
  "3323": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json",
    "8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"
  ],
  "7015": [
    "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
    "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
  ],
  "7937": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/PUBLICATION_6.json",
    "87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a"
  ],
  "8605": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/SOURCE_06_G.json",
    "e2c9146cfa14e9a525d88d05afad6a0918913aaf4c2f3194194859e3cb7fc7c8"
  ],
  "8627": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/WORKER_06G.in.json",
    "be31eb351f1a48572c12ee2a490562c18ce510ec1eb304d1ba8c7444f5aa9722"
  ],
  "8631": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/worker06_g.py",
    "4f083baa80e8ffa8ee99e4a70f0e8e1ec0f805a64204b6d38a383e52644775ef"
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
    md=(D/'PLAN_APPLY_06H.md').read_bytes()
    rec=(D/'CLAIMS_PLAN_APPLY_06H.txt').read_bytes()
    ck('plan',sha(md),plan)
    ck('plan receipt',sha(rec),receipt)
    lines=rec.decode('utf-8-sig').splitlines()
    ck('last',lines[-1],'RESULT: PASS')
    ck('bound',[l for l in lines if l.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+plan])
    ck('checker in plan',own in md.decode('utf-8-sig'),True)
def deny(label,reason,func,*args):
    observed='not rejected'
    try:func(*args)
    except ValueError as e:observed=str(e)
    ck('negative '+label,observed,reason)
guard()
B={}
for key,(name,pin) in R.items():
    buf=Path(name).read_bytes()
    ck('C'+key+' '+Path(name).name,sha(buf),pin)
    B[int(key)]=buf
data={name:B[int(k)] for k,(name,pin) in R.items()}
def j(idx):return json.loads(B[idx])
a=types.ModuleType('apply06_h')
exec(compile(B[1222],'apply06_h.py','exec',dont_inherit=True),vars(a))
packet,material=a.prepare(data.__getitem__)
o=j(996)
g=j(8627)
kw=material['freeze_kwargs']
dep=j(1182)
q=j(1215)['UNISSUED_TEMPLATE']
source=j(8605)
ck('C1 real keeper and pin',[sha(kw['keeper06']),kw['keeper_pin'],packet['keeper_pin']],[g['keeper_pin']]*3)
ck('C1 byte order',material['worker_order']==B[8627],True)
ck('C1 exact delta',g['worker_template'].replace(g['keeper_pin'],'@KEEPER_SHA@').encode()==o['worker_template'].encode(),True)
ck('C1 base SHA used by keeper',packet['software']['custody/WORKER_06B.in.json']['sha256'],sha(B[996]))
ck('C1 unchanged open fields',sorted(re.findall('@[A-Z_]+@',g['worker_template'])),sorted(['@ISSUE@']+['@REQUEST_SHA@']*3+['@SPEC_SHA@']*2))
deny('C1 keeper byte','keeper pin',a._software,B[1219]+b' ',o,g)
deny('C1 substituted line','worker delta',a._software,B[1219],o,dict(g,worker_template=g['worker_template']+' '))
ck('C2 assignment',[packet['scope'],packet['first_precondition']],[{'step':'01_s06_f3','seed':20261006,'purpose':'minimum_usability_gate'},'custodian_initial'])
ck('C2 original references',[sha(material[k]) for k in ('request_template','spec_template','deployment','reference_draft')],[sha(B[i]) for i in (1215,1200,1182,1181)])
ck('C2 approved runtime',sha(enc(kw['reviewed_runtime'])),source['runtime_sha256'])
ck('C2 keeper software versions',packet['projection_pins'],dict(python=sha(B[1173]),h5py=sha(B[1122]),publication=sha(B[7937])))
ck('C2 direct roles',sorted(k for k,v in packet['software'].items() if v and not k.startswith('custody/')),sorted(list(source['direct_control'])+['keeper06.py','start_probe.py']))
ck('C2 holder roles',sorted(k[8:] for k,v in packet['software'].items() if v and k.startswith('custody/')),sorted(['WORKER_06B.in.json','inner.json','admin_link.py','request_r2.sh','THREE_4.txt','host_q2.py','official.whl','cl149_gate.py','PYTHON_30G.json','H5PY_F.in.json','PUBLICATION_6.json']))
ck('C2 external reviews',sorted(k for k,v in packet['software'].items() if not v),['custody/deployment.doc','custody/imports.doc','custody/site.json','custody/wayformer.doc'])
deny('C2 other seed','first only',a._scope,dict(j(1200),seed=20261007),q,dep['runtime'],source,enc)
different=copy.deepcopy(dep['runtime'])
different['host']=''
deny('C2 host','runtime',a._scope,j(1200),q,different,source,enc)
ck('C3 slots',packet['request_slots'],dict.fromkeys(['a1.sha256','groups.sha256','backup','destination','log','unlocks.minimum_usability_gate']))
ck('C3 scoped application',a.validate_pending(packet),True)
ck('C3 absent issue and request',[kw['issue'],kw['request_sha256']],[None,None])
ck('C3 pending admission fields',packet['custody_admission_fields'],dict(scope=packet['scope'],keeper_pin=g['keeper_pin'],prior=[],**dict.fromkeys('issue_pin owner_pin desk_pin request reference site station'.split())))
ck('C3 no derived approvals',packet['pending'],dict.fromkeys('owner_reply authorized_at lease issue request_sha256 spec_sha256 worker_sha256 launch_sha256 binding_sha256 start_pin entry_pin observed_exit'.split()))
deny('C3 substituted purpose','request role',a._scope,j(1200),dict(q,unlocks={'scoring':'@GATE@'}),dep['runtime'],source,enc)
deny('C3 authorization','application scope',a.validate_pending,dict(packet,authorization=True))
deny('C3 station','no admission',a.validate_pending,dict(packet,custody_admission_fields=dict(packet['custody_admission_fields'],station=0)))
deny('C3 time','no issuance',a.validate_pending,dict(packet,pending=dict(packet['pending'],authorized_at='')))
slot=j(1185)['slots']['03_s07_f3']
ck('07 separate reference',[slot['seed'],slot['required_previous'],slot['authorization']],[20261007,'02_s06_score',False])
ck('07 excluded','03_s07_f3' in enc(packet).decode(),False)
guard()
ck('implementation',sha((D/'apply06_h.py').read_bytes()),sha(B[1222]))
p=D/'ASK_06_H.json'
ck('new',p.exists(),False)
raw=enc(packet)
with p.open('xb') as f:f.write(raw)
ck('saved',sha(p.read_bytes()),sha(raw))
print('DONE: ONLY UNISSUED APPLICATION')
