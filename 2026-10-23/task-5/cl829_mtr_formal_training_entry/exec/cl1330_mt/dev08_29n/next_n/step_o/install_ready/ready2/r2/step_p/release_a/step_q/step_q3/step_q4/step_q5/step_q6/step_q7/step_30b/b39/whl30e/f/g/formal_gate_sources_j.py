"""30J / existing split guard. Inspect release and authorization lineage only. Never evaluate an unlock."""
from pathlib import Path
from hashlib import sha256
import sys
PINS = {
  "23": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py",
    "bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"
  ],
  "24": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py",
    "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
  ],
  "158": [
    "cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md",
    "291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"
  ],
  "169": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/mtr_binding.py",
    "e0e3b3c5b0de9e2d69e91504cee377ddc81750a9dee47be38aaa5f7b43698bde"
  ],
  "234": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md",
    "223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"
  ],
  "235": [
    "cl1332_mtr_nuplan_118/exec/site241/remote/d03_scoring_r3.sh",
    "3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230"
  ],
  "279": [
    "cl1332_mtr_nuplan_118/exec/site241/remote/r03_full.sh",
    "454094fcc9cafbf7f07156af6782b6f3b051626fd56d116d173ee546d5a0f109"
  ],
  "281": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py",
    "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
  ],
  "540": [
    "cl131_post_seed2_tools/REPORT_CL131_A.md",
    "5b368db303f6a3fc924ad686d847139c6dad8c2a6bfe45aba3db78cf2704d8e8"
  ],
  "823": [
    "cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md",
    "9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd"
  ],
  "916": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py",
    "8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf"
  ],
  "1216": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.bindings.in",
    "9428ffa0f59645f299cc146b47606a2af43c2dd33115606dcfa09811282184ff"
  ],
  "1271": [
    "cl_mainline_coord_resume_20261226/takeover/DISPATCH_NUPLAN_DEV_FOUR_PREP_20261226.md",
    "271e53ab802b8b0c08aecdbfd489b15a8ec91bc758ab598982dbaee65320c5c7"
  ],
  "1302": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/material_30i.py",
    "8105687ec553985f4f0fa8f90e0d39e8ec69d2bcad59e80607ddecdd82a3ac18"
  ],
  "1338": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/candidate_manifest.json",
    "06ba8b10a989ac8b6b627cfbfb9c5b4058e3d365dce281c426b276caac3596cc"
  ],
  "1346": [
    "cl1332_mtr_nuplan_118/exec/dispositions/sign/check_signed.py",
    "241fd8bd2b08ce1d443f0ebf0435f134417591f92f4ba5e349e8063d84c2fc28"
  ],
  "1350": [
    "cl_mainline_coord_resume_20261226/takeover/P06_AUTH_30J.md",
    "f97d2c1c18461a7c672fbc786bad1cecd1ee7a14a048a2928ff9adf40d090672"
  ],
  "1354": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/join_30j.py",
    "1c25925351b40ce7654ed2b0ca9d2036d4070cf5b0fa4c0b9c8abc96fe606b4c"
  ],
  "1374": [
    "cl1332_mtr_nuplan_118/exec/REPORT_MTR_NUPLAN_DEV_PREP_20261225.md",
    "29b6448e70a2f15e63d5b03917f9922bb6342a7e0ead32ac74fb9d10ea43b1b3"
  ],
  "1375": [
    "cl_mainline_mtr_nuplan_sign_20261226/SIGNATURE_TWO_SENTENCES_MTR_NUPLAN_0607_20261226.md",
    "3b88f802f785bb6cf7144222ccbca9efd1f50b5551a7c5f5f4372e3eb6650775"
  ],
  "1376": [
    "cl_mainline_mtr_nuplan_dev_20261225/JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md",
    "a3f7a695a34d7e2170cdf2e3c840de60fd312fef8a38ccffd5ee7ebd82a7cb8d"
  ],
  "1377": [
    "cl1332_mtr_nuplan_118/exec/dispositions/sign/ACCEPTANCE_PLAN_SIGN_REAL.md",
    "de13e464e68985d304cbbc7d63686baa1053e9065098ee9932094e0f49afeeb9"
  ],
  "1378": [
    "cl_mainline_coord_resume_20261226/takeover/audit_nuplan_gate_06_07_26.py",
    "9d8280e8da00e68d9a21d58904178f9318c848b5fe7ab3328432e52b24615705"
  ],
  "3323": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json",
    "8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"
  ],
  "5822": [
    "cl131_post_seed2_tools/tools/cl131/common.py",
    "26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa"
  ],
  "7014": [
    "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
    "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
  ],
  "7143": [
    "cl131_post_seed2_tools/SHA256SUMS_CL131_A.txt",
    "ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"
  ],
  "7160": [
    "cl131_post_seed2_tools/REPORT_CL131_B.md",
    "6d360c30cc83ca3164f84c89330e1735f4bc5cd3f71c564a0ac4d2ef06e5986b"
  ],
  "7696": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/RELEASE_4.json",
    "06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8"
  ],
  "7697": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/THREE_4.txt",
    "1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0"
  ],
  "8855": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P06_CONTROL_I.md",
    "dc000fe6b83ecfe66332234f0c457cbbc412149f95d6c36bc578bdeffd80a673"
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

import json,re,ast
ck('script',h(Path(__file__).read_bytes()),sys.argv[1])
B={int(i):read(i) for i in PINS}
L={k:b.decode('utf-8-sig').splitlines() for k,b in B.items()}
def const(i,key):
    return next(ast.literal_eval(a.value) for a in ast.parse(B[i]).body if isinstance(a,ast.Assign)
                and len(a.targets)==1 and getattr(a.targets[0],'id',None)==key)
v=h(B[5822])
ck('release A common',[l.split()[0] for l in L[7143] if l.endswith('/cl131/common.py')],[v])
ck('eight software release',json.loads(B[7696])['members']['common.py'],[len(B[5822]),v])
ck('common role',json.loads(B[7697].split(b' ',1)[1])['cl131.common']['sha256'],v)
ck('actual approved seed',const(169,'SEED'),20261006)
ck('bundle binding',json.loads(B[1338])['mtr_binding.py'],h(B[169]))
ck('bundle consumption',json.loads(B[1338])['access_io.py'],h(B[23]))
ck('plan vs seed binding',h(B[158]),const(169,'PLAN_SHA'))
ck('plan vs original composer',h(B[158]),const(281,'PLAN'))
ck('plan vs step binding',h(B[158]),json.loads(B[1216])['fixed']['plan'])
for i in (158,169,281,23,24,5822,916,1374,1375,1376,1377,1378,540,7160,823,235,279,1271,234,7014,1346,3323,8855,1350,1354,1302):
    print('SCOPE',i,len(L[i]))
    for n,l in enumerate(L[i],1):
        if l.startswith('SUPERSEDED'):continue
        if l.startswith('C') and '| sha |' in l:
            name=l.split('|')[2].strip().replace('\\','/').rsplit('/',1)[-1]
            if re.search(r'(?i)unlock|unblind|authoriz|signed|issu|seal|register|registration|release|approv|signature|amend|owner|permission|受托|授权|登记|签发',name):
                print('REF',i,n,l.split('|')[0].strip(),name)
            continue
        special=(i==5822 and (56<=n<=77 or 94<=n<=102)) or (i==23 and 42<=n<=54)
        if special or re.search(r'(?i)GATE@|unlock|unblind|registration_path|\\?registration_sha256|^PLAN|plan_sha|owner_pin|current_pin|gate_pin|放行件|批准件|授权件|签发|解锁|解盲|放行人|签字|签署|用途|批准人|原样|唯一.*签|本人.*批|本人.*权|正式登记|冻结|启封|逐项授权',l):
            l=re.sub(r'(?i)DEV-UNBLIND:[^ \t]+','<protected-pattern>',l)
            print('SOURCE',i,n,re.sub(r'[0-9a-f]{64}','<pin>',l[:365]))
ck('script',h(Path(__file__).read_bytes()),sys.argv[1])
