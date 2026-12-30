"""30K / source, PC-only validation of the dispatch and the named software handover."""
from pathlib import Path
from hashlib import sha256
import sys
PINS = {
  "1192": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/worker06_g.py",
    "4f083baa80e8ffa8ee99e4a70f0e8e1ec0f805a64204b6d38a383e52644775ef"
  ],
  "1222": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/apply06_h.py",
    "e148d77003f99721b6ec28de2573aab6c7a300505a3fbbb9b8480040674bf0b9"
  ],
  "1280": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/close06_i.py",
    "5d53bd106245d087bcea4fb540fb1370386e82d5f2c53e1b9c013b7903676c65"
  ],
  "1301": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/pack_30i.py",
    "1427f064b03ce303bc0ccfb1ce5714cc7d46be961ee5b793f286b33b6ada53c0"
  ],
  "1302": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/material_30i.py",
    "8105687ec553985f4f0fa8f90e0d39e8ec69d2bcad59e80607ddecdd82a3ac18"
  ],
  "1312": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CALL_30I.txt",
    "262c570a0a9ebaea1726b3057d6c1caa62ba6135baaf687a82174c0260db7e1d"
  ],
  "1354": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/join_30j.py",
    "1c25925351b40ce7654ed2b0ca9d2036d4070cf5b0fa4c0b9c8abc96fe606b4c"
  ],
  "1397": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/enter_request06_j.py",
    "c39daa521e56ec60bbe9971de8a36648903873620bd66ecc8190868e0a8232a2"
  ],
  "5010": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
    "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
  ],
  "6100": [
    "cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md",
    "ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb"
  ],
  "6101": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_VOLUME_ORDER_29J.txt",
    "5c67993fa75a14c38ccf133d303d67e98d26d2c5697839b6c9e444b12a961263"
  ],
  "6110": [
    "cl_mainline_coord_resume_20261226/takeover/budget29j/desk29j.py",
    "c1267faba86d53bfd94a4329b47151b268800eb42712d506a2ba9304651a6bad"
  ],
  "6113": [
    "cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py",
    "69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6"
  ],
  "6123": [
    "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/volume29j.py",
    "aa061b41c2e0bdbabd03a4bf1869770c4d08f6a532f1febb38290bb403a1fa6f"
  ],
  "6129": [
    "cl1332_mtr_nuplan_118/primary_29a/entry29.py",
    "f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8"
  ],
  "6732": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/receive_join_j.py",
    "ca6199c03f8a3fbca8578bc888074235025036f31ef0683ae85b14978eac4c99"
  ],
  "7012": [
    "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
    "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
  ],
  "7013": [
    "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
    "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
  ],
  "8705": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
    "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
  ],
  "8864": [
    "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py",
    "6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"
  ],
  "8867": [
    "cl_mainline_coord_resume_20261226/takeover/P09_P06_APPOINTMENTS_29H.md",
    "11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35"
  ],
  "8873": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_P06_30I.md",
    "be050744e24bc484e6cf6de0ba2483a2d18403aad256d376a326bc59ccc2e9ae"
  ],
  "8874": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_HANDOFF_P06_30I.txt",
    "08e23b834cc9bd900c6596a6838a65e1a9aff48e8c1347e2c644347215c15877"
  ],
  "8876": [
    "cl_mainline_coord_resume_20261226/takeover/records/P06_pair_30i.txt",
    "e8fdc23c415069c8193872a8f71d7964a3d8ec8d1bf1ccc5481548adb03da2e6"
  ],
  "8928": [
    "cl_mainline_coord_resume_20261226/takeover/P06_AUTH_30J.md",
    "f97d2c1c18461a7c672fbc786bad1cecd1ee7a14a048a2928ff9adf40d090672"
  ],
  "8929": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_AUTH_30J.txt",
    "2360c4e548130b2f3ee8922665f98eeb8981f4543449dc2b53f9dba0509fa41a"
  ],
  "8984": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_JOIN_30J.md",
    "d6782bb96e6a0aeb64b1069f4af5b2a807df7e4e2acaa8f5760caf80ae7016d8"
  ],
  "9043": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P06_JOIN_30J.md",
    "9201c97146f986b70fcdd01644fc9fc9a3cef3f0db19ef49a798a25550ee2a82"
  ],
  "9044": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P06_JOIN_30J.txt",
    "1298e59d53d6b8051cd5f5b95ffb4bc743f9fd7535f886c5c9682dd23580fd3d"
  ],
  "9045": [
    "cl_mainline_coord_resume_20261226/takeover/records/custodian_initial_30k.py",
    "afd4fc3f74cc0fdc1675a4afc6d08b055c596f2d4de01c30fed94ac58466ae9a"
  ],
  "9059": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_GATE_30J.md",
    "a70255458f6eb6a0efadda422fe6c26c7de5f8ad7a559e25c186d7933884905e"
  ],
  "9060": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CALL_GATE_ENTRY_J.txt",
    "2ec153bce20bf2f95cf3196830b77f27ec384fb36b3f7fc8c1e7e65cb1395b6d"
  ],
  "9061": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_HANDOFF_GATE_30J.txt",
    "71d1ff55ee9a752ebdc30d00858ebf66bb8d71b0a0469f5f322b80a51b1e5966"
  ],
  "9062": [
    "cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/duty_30k/DUTY_MTR_06_30K.md",
    "65725e91e828f78e3d416b69fc40f76de6a1cbaf5e28ee9c48ccd265648f99a8"
  ],
  "9063": [
    "cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/duty_30k/CLAIMS_DUTY_MTR_06_30K.txt",
    "d1128be75ce569aca57544b63cee5678e406c5c92b831be8d662adeeb7386c64"
  ],
  "9068": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper06.py",
    "a088c16e58e5163bcb9a829078e11fe24d9e8c7523e37f2153c3f8c095b6037a"
  ]
}
def ck(what,got,want):
    print(what,'observed=',got,'expected=',want,flush=True)
    if got!=want:
        raise SystemExit(1)
def h(b):return sha256(b).hexdigest()
def read(i):
    name,pin=PINS[str(i)]
    p=Path(name)
    ck(str(i)+' '+name,p.is_file(),True)
    b=p.read_bytes()
    ck(str(i)+' sha256',h(b),pin)
    return b
def doc(i,j):
    b=read(j).decode('utf-8-sig').splitlines()
    ck(str(j)+' last',b[-1],'RESULT: PASS')
    line='draft sha256 after fill: '
    ck(str(j)+' binding',[x for x in b if x.startswith(line)],[line+PINS[str(i)][1]])
    read(i)

import ast
ck('self',h(Path(__file__).read_bytes()),sys.argv[1])
for i,j in [(9059,9061),(9043,9044),(9062,9063),(8873,8874),(8928,8929),(6100,6101)]:doc(i,j)
for i in (9060,8984,8876,8867,7012,7013,1312):read(i)
for i in [1397,1354,1302,1301,1192,1222,1280,9068,8864,8705,6123,6129,6110,6113,6732,5010,9045]:
    src=read(i).decode('utf-8-sig')
    t=ast.parse(src)
    print('INTERFACE',i,len(src.splitlines()),' '.join(n.name+'@'+str(n.lineno) for n in ast.walk(t) if isinstance(n,(ast.ClassDef,ast.FunctionDef))))
    if i in [1302,9068,8864,8705,6129,6123,6110,1192,1280,6732,5010]:
        for j,line in enumerate(src.splitlines(),1):
            if line.startswith(('def ','class ','    def ')): print('API',i,j,line)
ck('after',h(Path(__file__).read_bytes()),sys.argv[1])
