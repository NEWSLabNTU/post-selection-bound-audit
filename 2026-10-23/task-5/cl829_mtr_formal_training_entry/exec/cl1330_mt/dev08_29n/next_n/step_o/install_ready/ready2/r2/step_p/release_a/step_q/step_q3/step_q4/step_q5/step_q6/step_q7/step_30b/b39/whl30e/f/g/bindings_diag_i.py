"""30H / 3, PC-only validation of the dispatch and the named software handover."""
from pathlib import Path
from hashlib import sha256
import sys
PINS = {
  "870": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/route_7.py",
    "98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4"
  ],
  "883": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/software_706.py",
    "5af01dc83410c805c25ebc54333bf767d58846f9e80fb047d3b170a0a4ff4a65"
  ],
  "884": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/runtime_706.py",
    "62e4aa484b570c06c7690b5fd2133bb8d4083bb5074934393c5231f4121125e6"
  ],
  "890": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/current_707.py",
    "af6dbe67d3032b3c59bcd442b4d2a6e124ce1a0ded620d2509150ac46f65c868"
  ],
  "891": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/entry_707.py",
    "dd3db7681bfcb619a5fbdc51166e41f36b5d90c5b4cbd7f12d144dbdd6bea49a"
  ],
  "893": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/software_707.py",
    "b313afe56ca1de86c260ac236c5fc87d0e980d402b911023a4569d14395739e7"
  ],
  "894": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/runtime_707.py",
    "2361a32cf4832693532df50b02656260820a9df79ba9dd79defd768b96d3c10f"
  ],
  "997": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/WORKER_07B.in.json",
    "0b6d73f6aa153e849b092bcba46f5152f4c4698fbde089e26b6a06e9858c34bd"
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
  "1256": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/03_s07_f3.in",
    "0a69d100a06f7504d8553b25d7f56efd70b15a2bf05fcff8a5ec0df7bb36e97f"
  ],
  "1257": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper07.py",
    "baf552a722de1118ae1c77bbbf51fa45c5b6c0b8c3e18b5d5d155f38c9b7a9c1"
  ],
  "3034": [
    "cl_mainline_coord_resume_20261226/takeover/RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.md",
    "de2e90067bf43dc0d5e2a98608e608c39c4ec37ec8ec8c61d1986f57e4b4db40"
  ],
  "3052": [
    "cl_mainline_coord_resume_20261226/takeover/RECEIPT_NUPLAN_DEV_START_PC_20261226.md",
    "e47dc1730af4ae33fa6e06b2d0e0e48ce5e889dee47dc87c2808909fdfdd6cd2"
  ],
  "3201": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
    "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
  ],
  "3220": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/HANDOFF_START_RECORD_PC26.md",
    "1b2b1e991e227c6bb3abb4fca81cd1f946b6a20edf45c1843e49ad49ee8777e3"
  ],
  "3322": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json",
    "62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32"
  ],
  "3323": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json",
    "8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"
  ],
  "3734": [
    "cl_mainline_coord_resume_20261226/takeover/PREP_DEV0607_LAST_MILE_PC_20261228.md",
    "60bc493653d346bf954a473aff174759708fbbc5eb8bb0725b829d4ef9ce87c4"
  ],
  "4406": [
    "cl1332_mtr_nuplan_118/primary_29a/admin_29d/ADMIN06_29D.in.json",
    "0c41ca60f6986ca5ac20a2c48c64eb17913abc895096ce0a41030d09849f47a6"
  ],
  "4437": [
    "cl_mainline_coord_resume_20261226/takeover/bind_admin29i.py",
    "198900dddc8372a874fa39401ce412fc7a814904437997a73784365b34254d65"
  ],
  "5707": [
    "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/accept_outer.py",
    "48044d394e3a10b553402fa93fa5fb000c7bc2cca3834edd9c4320450e34c6e3"
  ],
  "5806": [
    "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/preflight_outer.py",
    "ba11d6697c95b953729b5a2ac6def52cbe2c807b63b566918b5c0f96cb189117"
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

import re,json
if __name__=='__main__':
    ck('script',h(Path(__file__).read_bytes()),sys.argv[1])
    B={int(i):read(int(i)) for i in PINS}
    def j(i):return json.loads(B[i])
    def subset(i,pattern):
        count=0
        for n,line in enumerate(B[i].decode('utf-8-sig').splitlines(),1):
            if re.match(r'^(?:C\d+ \||SUPERSEDED|READ |WRITE |RUN |CHECK )',line):continue
            if re.search(pattern,line,re.I):
                count+=1
                print(i,n,re.sub(r'[a-fA-F0-9]{64}','<digest>',line[:480]))
        print('format-only matches',i,count)

    for i in [4437,5707,5806,3734,3034,3052,3220,883,884,893,894,890,891,3201,870]:
        subset(i,r'\bA1\b|A1_|groups|issue_|peer|wayformer|import[s_]..|实字节|原子|核销|一并对账|锁号|共用日志|^def |^class |settle|reconcil|station|close[d_]|claim')
    def roles(i,p,x):
        if isinstance(x,dict):
            for k,v in x.items():roles(i,p+'.'+k,v)
        elif isinstance(x,list):
            for n,v in enumerate(x):roles(i,p+'['+str(n)+']',v)
        elif re.search('groups|[.]A1([._]|$)|[.]a1([._]|$)|[.]log([._]|$)',p):
            print(i,p,'empty' if x is None else ('digest' if re.fullmatch('[a-f0-9]{64}',str(x)) else 'other'))
    for i in [4406,3323]:roles(i,'root',j(i))
    q=j(1254)['UNISSUED_TEMPLATE']
    s=j(1256)['spec_template']
    print('07 spec',sorted(s),len(s['members']),sorted(q['receipts']),sorted(q['unlocks']),q['unlocks'])
    print('07 inventory',sorted(j(1256)),sorted(j(997)),sorted(q))
    u=j(1185)['slots']['03_s07_f3']
    for name in ['base','entry','worker','deployment_candidate','draft','required_previous','env_pin','reference','authorization','site','attempt','keeper']:
        print('07 ref',name,str(u[name])[:350])
    print('07 doc',sorted(j(1183)['documents']),sorted(j(1184)),list(u['control_files']))
    print('06 sw',list(j(1235)['software'].keys()))
    print('07 request',s['control']==q['run_root'],s['formal']==q['formal'],s['members'].get('S03_INPUTS.json')==q['f3_inputs']['sha256'])
    print('range',j(3323)['unassigned_sources'])
    ck('script',h(Path(__file__).read_bytes()),sys.argv[1])
