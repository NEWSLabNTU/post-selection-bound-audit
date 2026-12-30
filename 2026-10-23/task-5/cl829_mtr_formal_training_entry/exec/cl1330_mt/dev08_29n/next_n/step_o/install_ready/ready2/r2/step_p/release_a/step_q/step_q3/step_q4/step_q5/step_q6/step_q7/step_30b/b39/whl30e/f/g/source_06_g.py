"""Frozen source-to-inlet checks only. Do not run a probe, process an issue or load an executable."""
import ast,types,sys,json,hashlib,re
from pathlib import Path
D=Path(__file__).resolve().parent
R={
  "234": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md",
    "223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"
  ],
  "281": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py",
    "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
  ],
  "860": [
    "cl_mainline_coord_resume_20261226/takeover/P06_CLOSURE_29Q7.md",
    "889e2c960834cd95bb0f383e08ab9b23cc0d1e27f14bc1367b07a571e8fa8abf"
  ],
  "861": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CLOSURE_29Q7.txt",
    "3051fcae3fe53e1f4c8bb995310487a88debe97505f87c093aef0f2be7b3df9d"
  ],
  "870": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/route_7.py",
    "98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4"
  ],
  "881": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/current_706.py",
    "144c75b3705f23aa94f960a1d9f5a47299d448487756dca6da0c63970ef27592"
  ],
  "882": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/release_706.py",
    "f9ecadff44a2bc5adeb32c2df9ae2a663375ab9ee089f6332d3537bb0afbd52d"
  ],
  "883": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/software_706.py",
    "5af01dc83410c805c25ebc54333bf767d58846f9e80fb047d3b170a0a4ff4a65"
  ],
  "884": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/runtime_706.py",
    "62e4aa484b570c06c7690b5fd2133bb8d4083bb5074934393c5231f4121125e6"
  ],
  "916": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py",
    "8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf"
  ],
  "952": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/STATIC1_12874.json",
    "7e02f3af317b8079e19d1fd02f57e90b43e37aa704347c4d291cf5c611e5bb0f"
  ],
  "992": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/before_06_b.py",
    "a43f198f6fb943b4b63835aba60ee5d0fc677cd4504c61f1c75ba93372e7232a"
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
  "1169": [
    "cl_mainline_coord_resume_20261226/takeover/records/live_30g.txt",
    "94604dc68ddba02f959f3ffe3b326a01b9590652c21cd80189ac3031b60a23ce"
  ],
  "1170": [
    "cl_mainline_coord_resume_20261226/takeover/records/live_30g.py",
    "99274f9f4bd8eabaa900095ad9d4cae72a09cd00f9d593746dd4cfd43a017b32"
  ],
  "1173": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/PYTHON_30G.json",
    "8d1183d28bce486c1398ca959016365772be522c8c1fb213c641f0696c0bda1c"
  ],
  "1175": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/feed_g.py",
    "f51ce79d1de2e7d0e3500c1107566f30095c27cf2ff4e34c6466ee761846b9ee"
  ],
  "1176": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/bind_f3_g.py",
    "a842cd81b36fe0290ee2a4dc47a5fb2da6849016ea436106e03269eb496ea1d0"
  ],
  "1180": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/bind_f3_g.txt",
    "d98f59da4b3198ec70f945790000350ae2d0d06a260a35c8b8f78b54a904c496"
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
  "1187": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/worker_basis.txt",
    "63f6286d9d054442e493068bb4d9809f90901d9dbf747d86ba65c540f1692083"
  ],
  "1189": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/slot06_g.txt",
    "4085753365e555bcf3ee65a7b6999c597d9a490a937a8925cba1958343e209d6"
  ],
  "1192": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/worker06_g.py",
    "4f083baa80e8ffa8ee99e4a70f0e8e1ec0f805a64204b6d38a383e52644775ef"
  ],
  "3201": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
    "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
  ],
  "3202": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/compose.py",
    "1c71848cf921e33b5b63efb1fa6a03e93fde367d9dc0b4b9ef2be76bf8706fbd"
  ],
  "3205": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/outer.in",
    "bae22a45bbb98d663ac12b8987bdc7975ebf41b80c50f3c50ff8c6c62baac7e0"
  ],
  "3206": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
    "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
  ],
  "3220": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/HANDOFF_START_RECORD_PC26.md",
    "1b2b1e991e227c6bb3abb4fca81cd1f946b6a20edf45c1843e49ad49ee8777e3"
  ],
  "3221": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/CLAIMS_HANDOFF_START_RECORD_PC26.txt",
    "e3633deaee11300427cc4242d811f757d0d0b61db82a9e9b13c9bac4673ed2b1"
  ],
  "3322": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json",
    "62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32"
  ],
  "3323": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json",
    "8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"
  ],
  "5046": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
    "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
  ],
  "5180": [
    "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_29K.md",
    "a6ba224f5f0dd807575491ef3ccd460403685819484554732d3ad5e3c6cefe36"
  ],
  "6011": [
    "cl1332_mtr_nuplan_118/primary_29a/HANDOFF_P06_29A_r2.md",
    "35d4a3ff6d1cf6180cd3340abe6f0b7c9574217f5dcbb8abb93e1479a4896100"
  ],
  "6328": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/HANDOFF_P06_SOFT_N.md",
    "ae59dc5afc3c4878f59e8a9e9380883c8e6c628cdee64e0d7ec38a8f3d9e9920"
  ],
  "6402": [
    "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/HANDOFF_P06_29J.md",
    "ec926f50191aeb736cdf75e31973bfa66388add07952360fd0ebfca47bd2f020"
  ],
  "6513": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/HANDOFF_P06_CURRENT_O.md",
    "1dcb2c4179fa45a53b1272d05285b70f7b6f935891866165edf74023d1e86897"
  ],
  "7696": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/RELEASE_4.json",
    "06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8"
  ],
  "7930": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/HANDOFF_P06_LINK_29Q6.md",
    "920703196b31b3fdbca270af817f06e065453ee87974dcef4f267a735229337a"
  ],
  "7937": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/PUBLICATION_6.json",
    "87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a"
  ],
  "9050": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/HANDOFF_118_LINK_29OP.md",
    "73c10b5936ffacda3fa165a84355b9d677352d37a3f6c744f715b9f7bb043608"
  ],
  "9051": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/CLAIMS_HANDOFF_118_LINK_29OP.txt",
    "cc63cf8262ea5ffb9b7000aebb5b15d347ba01f69df7e1981c9237950c643614"
  ]
}
def ck(k,g,w):
    print(k,'observed=',g,'expected=',w,flush=True)
    if g!=w:raise SystemExit(1)
def h(b):return hashlib.sha256(b).hexdigest()
def enc(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def lines(b):return b.decode('utf-16' if b.startswith((b'\xff\xfe',b'\xfe\xff')) else 'utf-8-sig').splitlines()
def plan():
    ck('script',h(Path(__file__).read_bytes()),sys.argv[1])
    p=D/'PLAN_SOURCE_06G.md'
    c=D/'CLAIMS_PLAN_SOURCE_06G.txt'
    ck('plan',h(p.read_bytes()),sys.argv[2])
    ck('receipt',h(c.read_bytes()),sys.argv[3])
    l=lines(c.read_bytes())
    ck('last',l[-1],'RESULT: PASS')
    ck('bound',[s for s in l if s.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+sys.argv[2]])
plan()
B={}
for k,(n,pin) in R.items():
    raw=B[int(k)]=Path(n).read_bytes()
    ck('C'+k+' '+Path(n).name,h(raw),pin)
def ref(i):return dict(file=R[str(i)][0],sha256=h(B[i]))
for i in [860,9050,3220]:
    l=lines(B[i+1])
    ck(str(i)+' last',l[-1],'RESULT: PASS')
    ck(str(i)+' filled',[x for x in l if x.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+h(B[i])])
def j(i):return json.loads(B[i])
q=j(1185)['slots']['01_s06_f3']
s=j(3206)['spec_template']
t=j(996)['worker_template']
row=j(3322)['sequence'][0]
out=j(3205)
w=types.ModuleType('worker06_g')
exec(compile(B[1192],'worker06_g.py','exec',dont_inherit=True),vars(w))
data={n:B[int(i)] for i,(n,_) in R.items()}
actual=w.sources(data.__getitem__)
src=ast.parse(B[3202])
# Exact expression from compose.main for the embedded, unissued adapter.
a,=[node.value for node in ast.walk(src) if isinstance(node,ast.Assign) and
    any(isinstance(k,ast.Name) and k.id=='adapter' for k in node.targets)]
ck('composition node',type(a).__name__,'BinOp')
ck('embedded source input',ast.unparse(a.left),r"src.rstrip(b'\r\n')")
outer=B[3201].rstrip(b'\r\n')+ast.literal_eval(a.right)
ck('adapter bytes',out['UNISSUED_ADAPTER'].encode()==outer,True)
ck('adapter sha',h(outer),row['probe_bytes_sha256'])
ck('probe input',actual['probe_sha256'],h(outer))
ck('worker template raw',actual['worker_template_sha256'],h(t.encode()))
ck('markers by line',[(i,re.findall(r'@[A-Z_]+@',v)) for i,v in enumerate(t.splitlines(),1) if '@' in v],
   [(5,['@REQUEST_SHA@']),(6,['@SPEC_SHA@']),(7,['@SPEC_SHA@','@ISSUE@','@REQUEST_SHA@']),(12,['@KEEPER_SHA@']),(16,['@REQUEST_SHA@'])])
ck('byte ending',t.endswith('\n') and '\r' not in t,True)
ck('actual source lock',q['entry'],ref(994))
ck('precondition',q['required_previous'],'initial reconciliation')
ck('original three undecided',[actual[k] for k in ['keeper_pin','worker_sha256','authorization']],[None,None,False])
x=j(1181)
ck('runtime lock',actual['runtime_sha256'],h(enc(x['runtime'])))
ck('env lock',q['env_pin'],h(enc({k:x[k] for k in ['origin','runtime','scope']})))
ck('deployment',h(B[1182]),x['deployment'])
ck('no score',s['mode'],'f3')
ck('members pinned',len(s['members']),24)
ck('entry pin',s['members']['scoring_entries.py'],x['runtime']['modules']['scoring_entries']['sha256'])
for k,v in x['runtime']['modules'].items():
    if k in ('numpy','h5py','cl149_gate','cl131','cl131.common','cl131.scoring'):continue
    n='wfledger/__init__.py' if k=='wfledger' else k.replace('.','/')+'.py'
    ck(k+' source',[v['path'],v['real'],v['sha256']],[s['bundle']+'/'+n,s['bundle']+'/'+n,s['members'][n]])
s['expected_runtime']=x['runtime']
ck('pending spec digest',actual['spec_pending_sha256'],h(enc(s)))
ck('two remaining spec fields',sorted(re.findall(r'@[A-Z_]+@',enc(s).decode())),['@ISSUE@','@REQUEST_SHA@'])
for k in ('python','h5py'):
    ck(k+' role',q['proof'][k+'_pin'],h(B[1173 if k=='python' else 1122]))
ck('same step marker',q['control'],s['control'])
ck('entry command',('./link06_b.py "$seen" "$$" '+chr(39)+'@KEEPER_SHA@'+chr(39)) in t.splitlines()[11],True)
ck('software lock count',len(q['control_files']),10)
print('runtime modules',len(x['runtime']['modules']),'native',len(x['native']))
print('template and expected runtime, no final fields',actual['worker_template_sha256'],actual['runtime_sha256'])
print('ORIGINAL',q['entry']['sha256'],q['env_pin'],row['probe_bytes_sha256'])
for k in [1180,1187,1189,1169]:
    ll=lines(B[k])
    print('RECORD',k,'lines',len(ll),'observations',sum('observed=' in ln and 'expected=' in ln for ln in ll))
    for pos,ln in enumerate(ll,1):
        if ln.startswith(('READY ','P06 independent current software pins','TWO SOFTWARE','12887 ','NAME COUNTS','PROBE LOCATION')):print(k,pos,ln)
basis={k:v for k,v in actual.items() if k!='expected_runtime'}
basis.update(step='01_s06_f3',scope=x['scope'],control=q['control'],env_pin=q['env_pin'],
             template=ref(996),composer=ref(1192),extension=ref(3206),outer=ref(3205),probe_key='UNISSUED_ADAPTER',
             direct_control=q['control_files'],runtime_source=ref(1182),runtime_field='runtime',
             full_link=ref(1185),keeper_source='keeper06.py',entry=q['entry'],observed_entry=None,
             request_sha256=None,issue=None,spec_sha256=None,history='UNVERIFIED',
             status='PC_UNISSUED',expected_manifest=s['manifest'])
paths={'SOURCE_06_G.json':enc(basis),'PROBE_06_G.in':outer,'SPEC_06_G.in':enc(s)}
plan()
for n in paths:ck('new '+n,(D/n).exists(),False)
for n,raw in paths.items():
    with (D/n).open('xb') as f:f.write(raw)
    ck('saved '+n,h((D/n).read_bytes()),h(raw))
plan()
ck('composer unchanged',h((D/'worker06_g.py').read_bytes()),h(B[1192]))
print('PC SOURCE ONLY')
