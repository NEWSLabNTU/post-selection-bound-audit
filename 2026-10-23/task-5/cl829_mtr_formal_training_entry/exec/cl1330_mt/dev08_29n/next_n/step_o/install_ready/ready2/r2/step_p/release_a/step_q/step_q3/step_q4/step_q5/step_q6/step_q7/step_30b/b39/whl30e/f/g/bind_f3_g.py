"""One offline delta, original references only. Worker/keeper/live script never run."""
import json, hashlib, sys, types, ast
from pathlib import Path
D=Path(__file__).resolve().parent
R={
  "870": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/route_7.py",
    "98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4"
  ],
  "879": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/BASE_706.in.json",
    "4912f624582dc9d7037807b8a1127c8a2f48a5e4cf51ae9f793c7705b735dfb6"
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
  "887": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/INNER_707.json",
    "ea2a4bb922b40af397fbeb5d5233057a33c0cc2a891c857f88d6bc9413721bf7"
  ],
  "888": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/BASE_707.in.json",
    "13cad2ebf588f1e7f56a5d2b74a9661a4be2d3843a76561bb7c2c2ef3327ae73"
  ],
  "890": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/current_707.py",
    "af6dbe67d3032b3c59bcd442b4d2a6e124ce1a0ded620d2509150ac46f65c868"
  ],
  "892": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/release_707.py",
    "9711e8c553841c0c369c7e6ef01526cb924da776d4616f09b3356d889697832f"
  ],
  "893": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/software_707.py",
    "b313afe56ca1de86c260ac236c5fc87d0e980d402b911023a4569d14395739e7"
  ],
  "894": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/runtime_707.py",
    "2361a32cf4832693532df50b02656260820a9df79ba9dd79defd768b96d3c10f"
  ],
  "952": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/STATIC1_12874.json",
    "7e02f3af317b8079e19d1fd02f57e90b43e37aa704347c4d291cf5c611e5bb0f"
  ],
  "992": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/before_06_b.py",
    "a43f198f6fb943b4b63835aba60ee5d0fc677cd4504c61f1c75ba93372e7232a"
  ],
  "993": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/before_07_b.py",
    "96617badb8055d4f02940f646e013ac8cc630a665cd4a051a821ebec3b6ffa2a"
  ],
  "994": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/link06_b.py",
    "3d0241b0696abca7ce1c7ecc5be0c897110ee964aff7e5a77f124ca9e574d37a"
  ],
  "995": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/link07_b.py",
    "f9e3f004b7e373c19a66f211841ed5d542ecd3d81819d35cb1d5bc5ddcfdad59"
  ],
  "996": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/WORKER_06B.in.json",
    "f66ca5f03c84138ff855c23063949ed9564919ff7d17587fdd7963ab6be68f71"
  ],
  "997": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/WORKER_07B.in.json",
    "0b6d73f6aa153e849b092bcba46f5152f4c4698fbde089e26b6a06e9858c34bd"
  ],
  "998": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/CONTACT_B.json",
    "4f7212251b8ea0c18805f2b624d40938949c6e95e4325b331c31f127e9d26fce"
  ],
  "1024": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/official.whl",
    "8975273c2c5921c25700193b408e28d6bdd0111c37468b2d4e25dcec4cd1d84d"
  ],
  "1122": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/H5PY_F.in.json",
    "6d012b79fc6bb74c60c52881fc063f936092f3a5f5a2b51f9a6b68369f1b9700"
  ],
  "1134": [
    "cl_mainline_coord_resume_20261226/takeover/P06_LOAD_30G.md",
    "21f52463aa31090648cdbca35117aef094c2037437c631aa9472d7d623c85126"
  ],
  "1135": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_LOAD_30G.txt",
    "a7c6bca541e2d315f7a237dc0a3fc675b8d07d2e63dbb8a481b3daac67f085a9"
  ],
  "1154": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/IMPORT_706_H5.in.json",
    "7099e8c150634201eb4639d82cb2797ea3f9403b53b4474d03cf5a4f15dfed09"
  ],
  "1155": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/IMPORT_707_H5.in.json",
    "d3e4a286738c74bd3cf7b5330ae14962c84593da81b94e16554760a601c0fa22"
  ],
  "1156": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/ROLE_LINK_30G.json",
    "1323fdacc740210b531b13ee6a22fd39933caa7035d826c911854c531ed7d698"
  ],
  "1166": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_ROLE_30G.md",
    "732ca5fd0d5cd8cac9bbc8f196abe22c5ae89927cacb469122c0e61a9cd3dbf2"
  ],
  "1167": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_HANDOFF_ROLE_30G.txt",
    "9dc2dfe0112ea18b762013c8cf460605bdacd2e009f684c10679022070a3114b"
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
  "1174": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/CONTACT_30G.json",
    "d5df7d19671b44f2ba5396dc3a14f39bf08a05023d57c99b7745569bc9a5b7f3"
  ],
  "1175": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/feed_g.py",
    "f51ce79d1de2e7d0e3500c1107566f30095c27cf2ff4e34c6466ee761846b9ee"
  ],
  "3201": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
    "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
  ],
  "4063": [
    "cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json",
    "a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"
  ],
  "4416": [
    "cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh",
    "e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5"
  ],
  "5046": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
    "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
  ],
  "7696": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/RELEASE_4.json",
    "06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8"
  ],
  "7697": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/THREE_4.txt",
    "1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0"
  ],
  "7936": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/cl149_gate.py",
    "04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14"
  ],
  "7937": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/PUBLICATION_6.json",
    "87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a"
  ],
  "8476": [
    "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/host_q2.py",
    "490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7"
  ]
}
def ck(k,a,b):
    print(k,"observed=",a,"expected=",b,flush=True)
    if a!=b: raise SystemExit(1)
def h(b): return hashlib.sha256(b).hexdigest()
def canon(x):
    return (json.dumps(x,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n').encode()
def log(b):return b.decode('utf-16' if b[:2] in (b'\xff\xfe',b'\xfe\xff') else 'utf-8-sig').splitlines()
def lock():
    ck('check script',h(Path(__file__).read_bytes()),sys.argv[1])
    p=(D/'PLAN_F3_G.md').read_bytes()
    lines=log((D/'CLAIMS_PLAN_F3_G.txt').read_bytes())
    ck('plan',h(p),sys.argv[2])
    ck('receipt',h((D/'CLAIMS_PLAN_F3_G.txt').read_bytes()),sys.argv[3])
    ck('last',lines[-1],'RESULT: PASS')
    ck('filled',[s for s in lines if s.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+h(p)])
lock()
B={}
for k,(name,pin) in R.items():
    B[int(k)]=Path(name).read_bytes()
    ck('C'+k+' '+Path(name).name,h(B[int(k)]),pin)
def ref(k):return dict(file=R[str(k)][0],sha256=h(B[k]))
def module(k):
    name=Path(R[str(k)][0]).name
    m=types.ModuleType(name[:-3])
    exec(compile(B[k],name,'exec',dont_inherit=True),vars(m))
    return m
def j(k):return json.loads(B[k])
idx=j(1156)
q=j(998)
p=j(1174)
ck('source type',p['source'],'APPROVED_SAME_BUILD_LOCK')
ck('issuer',p['original']['sha256'],h(B[8476]))
ck('python pin',p['projection']['sha256_for_review'],h(B[1173]))
ck('h5py pin',idx['proof']['h5py_pin'],h(B[1122]))
e=log(B[1169])
ck('independent pins',[l for l in e if l.startswith('P06 independent current software pins,')],
    ['P06 independent current software pins, no data authority '+h(B[1173])+' '+h(B[1122])])
ck('coordinator checker',e[1].split()[-1],h(B[1170]))
ck('coordinator receipt for load',[(x.split()[0],x.split()[-2:]) for x in e if x.startswith('12887 ')],[('12887',['rc','0'])])
ck('original review exit','rc=0' in e,True)
feed=module(1175)
sources={v[0]:B[int(k)] for k,v in R.items()}
ready=dict(scope='SOFTWARE_ONLY_NO_DATA',authorization=False,history='UNVERIFIED',
           baseline=ref(1169),source=ref(1170),feed=ref(1175),previous=ref(1156),
           python_source=p['source'],slots={})
out={}
def put(n,b):
    out[n]=b
    return {'file':n,'sha256':h(b)}
for tag,step,cur,origin,sw,rt,guard,entry,worker,prior,inner,old,pre in [
    ('06','01_s06_f3',881,882,883,884,992,994,996,879,4063,1154,'initial reconciliation'),
    ('07','03_s07_f3',890,892,893,894,993,995,997,888,887,1155,'02_s06_score')]:
    def test(key,actual,expected):ck(step+' '+key,actual,expected)
    slot=q['slots'][step]
    part=feed.parts(step,sources.__getitem__)
    current=module(cur)
    release=module(origin)
    x=json.loads(part['draft'])
    test('prior',h(part['prior']),release.PRIOR)
    test('fixed inputs',{k:h(v) for k,v in part['inputs'].items()},current.FIXED)
    admin,anchor=current.fixed(part['inputs'])
    test('scope',x['scope'],current.SCOPE)
    test('step',x['scope']['step'],step)
    test('original input',h(part['inputs']['inner']),slot['inner'])
    test('previous',slot['required_previous'],pre)
    test('software release',h(part['release']),release.RELEASE)
    test('static gate',h(part['installation']),q['static1_only']['sha256'])
    proof=part['proof']
    docs=part['documents']
    test('projection set',sorted(proof),sorted([a+b for a in ('python','h5py','publication') for b in ('','_pin')]))
    for role,k in [('python',1173),('h5py',1122),('publication',7937)]:
        test(role+' independent pair',[h(proof[role]),proof[role+'_pin']],[h(B[k])]*2)
    test('fixed documents',{k:h(b) for k,b in docs.items()},{k:x['documents'][k] for k in ('python','h5py','numpy','gate_source')})
    py=release.build('python',proof['python'],proof['python_pin'],docs['python'],part['prior'])
    test('python accepted by original build',py,p['value'])
    runtime=x['runtime']
    test('runtime entry',[runtime['python'],x['alias'],runtime['versions']['python']],[py['file'],py['alias'],py['version']])
    test('python independent anchor',[runtime['python']['path'],runtime['python']['sha256'],x['alias']],[anchor['python'],anchor['exe'],anchor['alias']])
    test('numpy pair',[runtime['modules']['numpy']['sha256'],x['native'][current.NP]['sha256']],[anchor['numpy'],anchor['native']])
    test('roster',sorted(runtime['modules']),sorted(admin.MODULES))
    test('inner and 3',h(canon({k:v for k,v in runtime['modules'].items() if k not in ('numpy','h5py','cl149_gate')})),h(canon(anchor['modules'])))
    dep=current.encode({k:x[k] for k in ('scope','runtime','alias','native')})
    test('deployment bytes',h(part['deployment_bytes']),h(dep))
    test('two fixed links',[x['deployment'],x['imports']['binding']],[h(dep)]*2)
    env={k:x[k] for k in ('scope','origin','runtime')}
    test('expected_runtime',part['env_pin'],admin.pin(env))
    test('remaining original documents',sorted(current.ROLES-set(docs)),['deployment','imports','wayformer'])
    test('unissued review',[x['imports']['reviewed_before_entry'],x['peer']['host'],*x['peer']['versions'].values(),x['documents']['deployment'],x['documents']['imports'],x['documents']['wayformer']],[None]*8)
    back=json.loads(part['draft'])
    back['deployment']=back['imports']['binding']=back['documents']['python']=back['runtime']['versions']['python']=None
    test('original h5 unchanged',h(canon(back)),h(B[old]))
    test('entry',h(B[entry]),slot['entry_pin'])
    test('worker',h(B[worker]),slot['template_pin'])
    test('worker to entry',h(B[entry]) in j(worker)['worker_template'] and './'+slot['entry'] in j(worker)['worker_template'],True)
    control={Path(R[str(k)][0]).name:ref(k) for k in (cur,guard,3201,origin,sw,rt,870)}
    locks={n:v['sha256'] for n,v in control.items()}
    tree=ast.parse(B[entry])
    declared,=[ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='LOCKS' for t in n.targets)]
    test('control in both locks',[h(canon(locks)),h(canon(slot['pins']))],[h(canon(declared))]*2)
    control.update({Path(R[str(k)][0]).name:ref(k) for k in (prior,7696,entry)})
    candidate=put('IMPORT_'+tag+'_G.in.json',part['draft'])
    deployment=put('DEPLOY_'+tag+'_G.json',dep)
    ready['slots'][step]=dict(seed=slot['seed'],required_previous=pre,entry=ref(entry),worker=ref(worker),
        control_files=control,manifest=slot['manifest'],base=ref(prior),control=slot['control'],
        inputs=dict(inner=ref(inner),historic=ref(4416),admin=ref(5046),three=ref(7697)),
        documents=dict(python=ref(8476),numpy=ref(4416),gate_source=ref(7936),h5py=ref(1024)),
        proof={key:ref(k) if key[-4:]!='_pin' else h(B[k]) for role,k in [('python',1173),('h5py',1122),('publication',7937)] for key in (role,role+'_pin')},
        deployment_candidate=deployment,draft=candidate,env_pin=part['env_pin'],installation=ref(952),
        original_review=None,site=None,attempt=None,keeper=None,reference=None,authorization=False)
    print('READY',step,slot['entry'],candidate['sha256'],deployment['sha256'],part['env_pin'])
a,b=ready['slots'].values()
for k in ('manifest','control','base','env_pin','deployment_candidate','entry','worker','draft'):
    ck('distinct '+k,a[k]!=b[k],True)
out['F3_LINK_G.json']=canon(ready)
lock()
for name in out:ck('fresh '+name,(D/name).exists(),False)
for name,data in out.items():
    with (D/name).open('xb') as f:f.write(data)
    ck('saved '+name,h((D/name).read_bytes()),h(data))
ck('feed unchanged',h((D/'feed_g.py').read_bytes()),h(B[1175]))
lock()
print('TWO SOFTWARE INPUTS ONLY')
