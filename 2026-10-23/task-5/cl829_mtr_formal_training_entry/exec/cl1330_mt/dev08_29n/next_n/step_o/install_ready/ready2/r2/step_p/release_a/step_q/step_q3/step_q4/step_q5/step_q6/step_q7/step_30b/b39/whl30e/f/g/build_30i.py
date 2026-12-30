"""New P06 static software trees. No admission, journal interaction or business input."""
import ast,json,hashlib,types,sys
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
  "1024": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/official.whl",
    "8975273c2c5921c25700193b408e28d6bdd0111c37468b2d4e25dcec4cd1d84d"
  ],
  "1122": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/H5PY_F.in.json",
    "6d012b79fc6bb74c60c52881fc063f936092f3a5f5a2b51f9a6b68369f1b9700"
  ],
  "1173": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/PYTHON_30G.json",
    "8d1183d28bce486c1398ca959016365772be522c8c1fb213c641f0696c0bda1c"
  ],
  "1182": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/DEPLOY_06_G.json",
    "77d34d9c2cc2cfdb3a743cb668ae68d94674f6d84582d0f589227908cf2a329b"
  ],
  "1184": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/DEPLOY_07_G.json",
    "14bc76040a55cd83ae63ddf3df9c07062ea2da4911bcb10c7378643cc31fe57a"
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
  "1219": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper06.py",
    "a088c16e58e5163bcb9a829078e11fe24d9e8c7523e37f2153c3f8c095b6037a"
  ],
  "1235": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/ASK_06_H.json",
    "69818ad37c9a047e4833c2af8b6587f4a342c064abcdcdadae0111cbe80de0eb"
  ],
  "1257": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper07.py",
    "baf552a722de1118ae1c77bbbf51fa45c5b6c0b8c3e18b5d5d155f38c9b7a9c1"
  ],
  "1261": [
    "cl_mainline_coord_resume_20261226/takeover/P06_DEPLOYMENT_30I.md",
    "1f026bc80fb480efc33ac71ccdecf42b0efa76b49b2e8aacc1d2417335cf052f"
  ],
  "1263": [
    "cl_mainline_coord_resume_20261226/takeover/P06_IMPORTS_30I.md",
    "2d03761075f8a25df35f2a7e3b20476f7ecd069300b93b16a9f2258c9e786660"
  ],
  "1286": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/ASK_07_I.json",
    "f47cbd241676b5e9a3cbbdef75b3a90bbdc24f311e7d9bb03500bf9a66c125ec"
  ],
  "1287": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/SPEC_07_I.in",
    "0ade680cefa25edc8d3e29a60d32c2f6718bfe90bad9b2f74fb2884211d9acdf"
  ],
  "1288": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/REFERENCE_06_I.in.json",
    "6d3f1e3d7b539fbf63c7072e1cf80976786270cd6bbdec00dac07ba0d8c6ab20"
  ],
  "1289": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/REFERENCE_07_I.in.json",
    "0420d1860c87c45684682ebc44a7e5b3501a28b8ad8280f2bab89b5e37b94eb6"
  ],
  "1290": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/ATTACH_06_I.json",
    "eb01b7f01df8384f9d12db1e62c8b01cd47c4b454cbb2a0404a03b8f3769e12a"
  ],
  "1295": [
    "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/step_30d/step_30f/swf/g/h/REF_WF_241.md",
    "4a232a2943ce605068a7ddef2e53863a5a6807436af0a0bbf638da52dd6bf52e"
  ],
  "1296": [
    "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/step_30d/step_30f/swf/g/h/CLAIMS_REF_WF_241.txt",
    "60cb1190e0f15d6382125fdbed6d5adf2605da126f3ec1f31002fa521b8453b7"
  ],
  "1301": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/pack_30i.py",
    "1427f064b03ce303bc0ccfb1ce5714cc7d46be961ee5b793f286b33b6ada53c0"
  ],
  "1302": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/material_30i.py",
    "8105687ec553985f4f0fa8f90e0d39e8ec69d2bcad59e80607ddecdd82a3ac18"
  ],
  "3201": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
    "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
  ],
  "3205": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/outer.in",
    "bae22a45bbb98d663ac12b8987bdc7975ebf41b80c50f3c50ff8c6c62baac7e0"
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
def sha(buf):return hashlib.sha256(buf).hexdigest()
def ck(key,got,want):
    print(key,'observed=',got,'expected=',want,flush=True)
    if got!=want:raise SystemExit(1)
def enc(obj):
    return (json.dumps(obj,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(',',':'))+'\n').encode()
def guard():
    own,plan,receipt=sys.argv[1:]
    ck('checker',sha(Path(__file__).read_bytes()),own)
    md=(D/'PLAN_PEER_30I.md').read_bytes()
    rec=(D/'CLAIMS_PLAN_PEER_30I.txt').read_bytes()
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


def save(file,content):
    with file.open('xb') as f:
        n=f.write(content)
    ck('written '+str(file.relative_to(D)),[n,sha(file.read_bytes())],[len(content),sha(content)])
def software(seed):
    step='01_s06_f3' if seed=='06' else '03_s07_f3'
    ask,ref,dep,keeper,controller=(1235,1288,1182,1219,994) if seed=='06' else (1286,1289,1184,1257,995)
    pkg,inv=program.prepare(seed,data.__getitem__)
    name='c'+seed
    payload=pkg['custody/reference.json']
    orig=j(ref)
    orig['documents']['wayformer']=sha(B[1295])
    orig['peer']={'host':'newslab-server-241','versions':{'python':'3.10.22','numpy':'2.2.6','h5py':'3.16.0'}}
    ck(name+' peer exact delta',payload==enc(orig),True)
    ck(name+' reference',sha(payload),sha(enc(orig)))
    ck(name+' documents',[pkg['custody/'+k+'.doc']==B[i] for k,i in
       [('deployment',1261),('imports',1263),('wayformer',1295)]],[True,True,True])
    ck(name+' binding',inv['deployment'],sha(B[dep]))
    ck(name+' env',inv['env_pin'],j(ask)['env_pin'])
    ck(name+' scope',[inv['scope'],inv['authorization'],inv['observed_exit']],
       [dict(step=step,seed=int('202610'+seed),purpose='minimum_usability_gate'),False,None])
    ck(name+' direct',[sha(pkg['keeper'+seed+'.py']),sha(pkg['link'+seed+'_b.py'])],
       [sha(B[keeper]),sha(B[controller])])
    roles=set(j(ask)['software'])-{'custody/site.json'}|{'custody/reference.json'}
    ck(name+' software roles',sorted(pkg),sorted(roles))
    ck(name+' count',[len(pkg),len(inv['document_pins'])],[27,7])
    ck(name+' unissued',sorted(inv['unissued_control']),sorted([
        'custody/site.json','request.json','custody/admission.json','start.spec.json','worker.sh']))
    ck(name+' no contact',set(inv['unissued_control']).intersection(pkg),set())
    ck(name+' no launched artifacts',any(k.startswith('attempt/') for k in pkg),False)
    ck(name+' readback manifest',{k:sha(b) for k,b in pkg.items()}==inv['files'],True)
    return pkg,inv

program=module(1301,'pack_30i')
ck('peer doc',sha(B[1295]),R['1295'][1])
ck('peer claims',B[1296].decode('utf-8-sig').splitlines()[-1],'RESULT: PASS')
ck('peer claims bind',[s for s in B[1296].decode('utf-8-sig').splitlines() if s.startswith('draft sha256 after fill: ')],
   ['draft sha256 after fill: '+sha(B[1295])])
tree=ast.parse(B[1302])
compile(tree,'material_30i.py','exec',dont_inherit=True)
fn={s.name:s for s in tree.body if isinstance(s,ast.FunctionDef)}
def call_order(name,expected):
    calls=sorted((x.lineno,ast.unparse(x.func)) for x in ast.walk(fn[name]) if isinstance(x,ast.Call))
    ck(name+' static order',[v for _,v in calls if v in expected],expected)
call_order('materialize',['request','site','pack.prepare','worker.freeze'])
call_order('site',['route.site','route.check_site'])
ck('deferred exact admission',b'admission==encode(expected)' in B[1302],True)
ck('no process or writer',[ast.unparse(n.func) for n in ast.walk(tree) if isinstance(n,ast.Call)
    and ast.unparse(n.func).split('.')[-1] in ('open','write_bytes','write_text','run','Popen','system','connect','send')],[])
both={key:software(key) for key in ('06','07')}
ck('separate final references',both['06'][1]['reference']!=both['07'][1]['reference'],True)
for key in both:
    for f in (D/('c'+key),D/('READY_'+key+'_I.json')):
        ck('new '+f.name,f.exists(),False)
guard()
for key,(files,inv) in both.items():
    root=D/('c'+key)
    root.mkdir()
    (root/'custody').mkdir()
    for name,raw in sorted(files.items()):
        save(root/name,raw)
    save(D/('READY_'+key+'_I.json'),enc(inv))
for i in (1295,1296,1301,1302,1235,1286):
    ck('stable '+str(i),sha(Path(R[str(i)][0]).read_bytes()),sha(B[i]))
guard()
print('DONE: two local static trees only. No admission or access.')
