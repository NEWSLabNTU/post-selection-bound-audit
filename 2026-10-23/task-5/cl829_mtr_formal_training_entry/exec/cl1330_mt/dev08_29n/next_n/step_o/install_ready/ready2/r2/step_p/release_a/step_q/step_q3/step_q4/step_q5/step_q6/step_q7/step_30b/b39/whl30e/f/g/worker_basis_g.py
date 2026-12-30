from pathlib import Path
from hashlib import sha256
import sys
files={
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
  "916": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py",
    "8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf"
  ],
  "994": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/link06_b.py",
    "3d0241b0696abca7ce1c7ecc5be0c897110ee964aff7e5a77f124ca9e574d37a"
  ],
  "996": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/WORKER_06B.in.json",
    "f66ca5f03c84138ff855c23063949ed9564919ff7d17587fdd7963ab6be68f71"
  ],
  "1134": [
    "cl_mainline_coord_resume_20261226/takeover/P06_LOAD_30G.md",
    "21f52463aa31090648cdbca35117aef094c2037437c631aa9472d7d623c85126"
  ],
  "1135": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_LOAD_30G.txt",
    "a7c6bca541e2d315f7a237dc0a3fc675b8d07d2e63dbb8a481b3daac67f085a9"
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
  "7930": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/HANDOFF_P06_LINK_29Q6.md",
    "920703196b31b3fdbca270af817f06e065453ee87974dcef4f267a735229337a"
  ]
}
def ck(k,a,b):
    print(k,"observed=",a,"expected=",b,flush=True)
    if a!=b:raise SystemExit(1)
def sha(b):return sha256(b).hexdigest()
ck('start',sha(Path(__file__).read_bytes()),sys.argv[1])
for n,(p,pin) in files.items():
    path=Path(p)
    ck(n+' present',path.is_file(),True)
    data=path.read_bytes()
    ck(n+' sha',sha(data),pin)
    if n in ('861','1135'):
        lines=data.decode('utf-8-sig').splitlines()
        ck(n+' last',lines[-1],'RESULT: PASS')
        ck(n+' filled',[s for s in lines if s.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+files[str(int(n)-1)][1]])
ck('end',sha(Path(__file__).read_bytes()),sys.argv[1])
