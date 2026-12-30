"""30J / issue path. Pinned public source and administrative receipts only. No launch or signature or reading former permits."""
from pathlib import Path
from hashlib import sha256
import sys
PINS = {
  "23": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py",
    "bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"
  ],
  "158": [
    "cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md",
    "291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"
  ],
  "916": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py",
    "8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf"
  ],
  "1215": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.request.in",
    "2d3b09431eb555fa7913a399ef9c75a2af81c65e58e16d128dc22d2c5d4fb3c6"
  ],
  "1216": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.bindings.in",
    "9428ffa0f59645f299cc146b47606a2af43c2dd33115606dcfa09811282184ff"
  ],
  "1219": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper06.py",
    "a088c16e58e5163bcb9a829078e11fe24d9e8c7523e37f2153c3f8c095b6037a"
  ],
  "1235": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/ASK_06_H.json",
    "69818ad37c9a047e4833c2af8b6587f4a342c064abcdcdadae0111cbe80de0eb"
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
  "1375": [
    "cl_mainline_mtr_nuplan_sign_20261226/SIGNATURE_TWO_SENTENCES_MTR_NUPLAN_0607_20261226.md",
    "3b88f802f785bb6cf7144222ccbca9efd1f50b5551a7c5f5f4372e3eb6650775"
  ],
  "1377": [
    "cl1332_mtr_nuplan_118/exec/dispositions/sign/ACCEPTANCE_PLAN_SIGN_REAL.md",
    "de13e464e68985d304cbbc7d63686baa1053e9065098ee9932094e0f49afeeb9"
  ],
  "1381": [
    "cl_mainline_coord_resume_20261226/takeover/MTR_NUPLAN_EXISTING_A_29P.md",
    "bc5d60dfa90d4457d85efb4e853c85ccad29d19dbdcb633bd6e454b348f0afb0"
  ],
  "1382": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_MTR_NUPLAN_EXISTING_A_29P.txt",
    "f5924e2157363952b2d8d7532379c6e13bb9c0bba1fb47d76f360145de7b0e8d"
  ],
  "1385": [
    "cl1332_mtr_nuplan_118/exec/site241/remote/d13_sign_real.sh",
    "0cd8cefedce1c9765436c7dbfdfae28fd2e1fb28e89b7d062bbd25c82eaab940"
  ],
  "1386": [
    "cl1332_mtr_nuplan_118/exec/dispositions/sign/fill_signatures.py",
    "4b7fa869250958343acc70f6176a6745ecea713a4752555b8eb7a6bd1e136327"
  ],
  "1387": [
    "cl_mainline_coord_resume_20261226/takeover/check_receipts_r2.py",
    "8940a66901ae02893ba7ce79bbf25bf008d992012a53095dbb9dadaefcc35876"
  ],
  "1388": [
    "cl1332_mtr_nuplan_118/exec/site241/remote/r06_disp.sh",
    "a27301703345f0029594f85670b4393e889f3a2c0e189f8eaa0189050fc5fee7"
  ],
  "1389": [
    "cl1332_mtr_nuplan_118/exec/site241/remote/d05_disp.sh",
    "af93c6f5a7c8a899b0682401879b536d5c49c207802ff725860b641527b1e53b"
  ],
  "3202": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/compose.py",
    "1c71848cf921e33b5b63efb1fa6a03e93fde367d9dc0b4b9ef2be76bf8706fbd"
  ],
  "5047": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_KEEP_G.md",
    "b86897d4de40564b80b56dc8a5871d9455970d82935c2b0711806d84d5e5cb7f"
  ],
  "5048": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_KEEP_G.txt",
    "533bb5d8c071ca746e9f3ed576f99740e094fdd6608a04ae07a630ebb8cbb93a"
  ],
  "6106": [
    "cl1332_mtr_nuplan_118/primary_29a/admin_29d/HANDOFF_P06_29D.md",
    "5620de81c765cc74caf3a6b9c0c3a959c4e35e73385ee9c5e478234064b7ab75"
  ],
  "6107": [
    "cl1332_mtr_nuplan_118/primary_29a/admin_29d/CLAIMS_HANDOFF_P06_29D.txt",
    "55a96cc90dccd92442526eff11742531458ba50a65be46534f7e4dc21c745668"
  ],
  "6110": [
    "cl_mainline_coord_resume_20261226/takeover/budget29j/desk29j.py",
    "c1267faba86d53bfd94a4329b47151b268800eb42712d506a2ba9304651a6bad"
  ],
  "6111": [
    "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py",
    "6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"
  ],
  "6129": [
    "cl1332_mtr_nuplan_118/primary_29a/entry29.py",
    "f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8"
  ],
  "7014": [
    "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
    "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
  ],
  "7073": [
    "cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/signatures_v2/CLAIMS_SIGNATURE_A_NUPLAN_2.txt",
    "bfd8acc3b4d236d53c9af7da1ea8e5d8dc493968e7c897537da11226d1f4500f"
  ],
  "7088": [
    "cl_mainline_coord_resume_20261226/takeover/records/contact_p01.txt",
    "2ef789efcc4b95fe37b22bf39aefd3289232de08441e2df81d718d3b03a5d118"
  ],
  "8631": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/worker06_g.py",
    "4f083baa80e8ffa8ee99e4a70f0e8e1ec0f805a64204b6d38a383e52644775ef"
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

import json,ast,re
ck('script',h(Path(__file__).read_bytes()),sys.argv[1])
doc(6106,6107)
doc(5047,5048)
a=read(7073).decode('utf-8-sig').splitlines()
reg=read(1381).decode('utf-8-sig').splitlines()
signed=next(x.split(' | ')[-1] for x in reg if x.startswith('C7072 | sha | '))
ck('Signature A second receipt',a[-1],'RESULT: PASS')
ck('receipt binds signed text',[x for x in a if x.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+signed])
ck('registration identified by 29P',next(x.split(' | ')[-1] for x in reg if x.startswith('C7061 | sha | ')),PINS['158'][1])
for tag in PINS:
    i=int(tag)
    if i in (6107,5048,7073,1381,1382,158):continue
    b=read(i)
    if i==1215:
        print('UNLOCK-SLOT',json.loads(b)['UNISSUED_TEMPLATE']['unlocks'])
        continue
    if i==1216:
        j=json.loads(b)
        print('SUBSTITUTION', j['substitution'].get('@GATE@') if isinstance(j['substitution'],dict) else type(j['substitution']))
        print('FIXED ROLES',sorted(j['fixed']))
        continue
    if i in (1235,1338):
        print('TOP KEYS', i,sorted(json.loads(b)))
        continue
    body=b.decode('utf-8-sig').splitlines()
    print('EXTENT',i,len(body))
    if PINS[tag][0].endswith('.py'):
        print('FUNCTIONS',i,[(x.name,x.lineno) for x in ast.parse(b).body if isinstance(x,ast.FunctionDef)])
    for n,l in enumerate(body,1):
        if l.startswith(('SUPERSEDED','C0','C1','C2','C3','C4','C5','C6','C7','C8','C9')):continue
        if (i==7088 and ('SIGNATURE_A_NUPLAN' not in l and '291d9d0d' not in l)) or len(l)>1200:continue
        if re.search(r'(?i)DEV-UNBLIND|unlock|registration_path|registration_sha256|签发|签字|填签|授权件|放行件|出具|owner_scope|current_pin|gate_pin|minimum_usability_gate|RULING|ORDER_OWNER|PACKING_OWNER|@GATE@|check_split|\.sign|签署人|owner_pin|request_bytes|原负责|另批|原批|真值读取|签署记录|授权方|原名单|签名',l) or (i==7088 and 'SIGNATURE_A_NUPLAN' in l):
            l=re.sub(r'(?i)DEV-UNBLIND:\S+','<protected-pattern>',l)
            print('TEXT',i,n,re.sub(r'[0-9a-f]{64}','<pin>',l[:250]))
ck('script',h(Path(__file__).read_bytes()),sys.argv[1])
