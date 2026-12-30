from pathlib import Path
from hashlib import sha256
import json,sys,re
S={
  "994": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/link06_b.py",
    "3d0241b0696abca7ce1c7ecc5be0c897110ee964aff7e5a77f124ca9e574d37a"
  ],
  "996": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/WORKER_06B.in.json",
    "f66ca5f03c84138ff855c23063949ed9564919ff7d17587fdd7963ab6be68f71"
  ],
  "1182": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/DEPLOY_06_G.json",
    "77d34d9c2cc2cfdb3a743cb668ae68d94674f6d84582d0f589227908cf2a329b"
  ],
  "1185": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/F3_LINK_G.json",
    "962abe664cb34ac67309fb0cea3bae919eea0a050c6eaa36250930b8ebb5f897"
  ],
  "3201": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
    "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
  ],
  "3206": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
    "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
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
def ck(label,x,y):
    print(label,'observed=',x,'expected=',y,flush=True)
    if x!=y:raise SystemExit(1)
def h(b):return sha256(b).hexdigest()
ck('start',h(Path(__file__).read_bytes()),sys.argv[1])
B={}
for k,(path,pin) in S.items():
    path=Path(path)
    ck(k+' file',path.is_file(),True)
    data=B[int(k)]=path.read_bytes()
    ck(k+' sha',h(data),pin)
    if k=='9051':
        lines=data.decode('utf-8-sig').splitlines()
        ck('last',lines[-1],'RESULT: PASS')
        ck('filled',[s for s in lines if s.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+S['9050'][1]])
t=json.loads(B[996])
origin=json.loads(B[3206])
ck('original spec source',h(B[3206]),t['base_sha256'])
w=t['worker_template']
print('NAME COUNTS',[(s,w.count(s)) for s in sorted(set(re.findall(r'@[A-Z_]+@',w)))])
print('original flags',origin['status'],origin['worker_sha_rule'])
print('SPEC KEYS',list(origin['spec_template']))
print('input path from named startup component and adjacent original control source')
p=Path(S['3206'][0]).with_name('start_probe.py')
print('PROBE LOCATION',p,p.is_file())
if p.is_file():
    actual=p.read_bytes()
    pin,=re.findall('[a-f0-9]{64}',w.splitlines()[5])
    ck('original probe bytes',h(actual),pin)
    print('probe role',len(actual),list(enumerate([s for s in actual.decode('utf-8-sig').splitlines() if 'witness' in s or 'before_entry' in s])))
print('runtime inputs',len(json.loads(B[1182])['runtime']['modules']),len(json.loads(B[1182])['native']))
ck('end',h(Path(__file__).read_bytes()),sys.argv[1])
