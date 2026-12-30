"""30J / protocol coverage and callable request boundary; no access to protected domains."""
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
  "169": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/mtr_binding.py",
    "e0e3b3c5b0de9e2d69e91504cee377ddc81750a9dee47be38aaa5f7b43698bde"
  ],
  "235": [
    "cl1332_mtr_nuplan_118/exec/site241/remote/d03_scoring_r3.sh",
    "3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230"
  ],
  "281": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py",
    "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
  ],
  "882": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/release_706.py",
    "f9ecadff44a2bc5adeb32c2df9ae2a663375ab9ee089f6332d3537bb0afbd52d"
  ],
  "1215": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.request.in",
    "2d3b09431eb555fa7913a399ef9c75a2af81c65e58e16d128dc22d2c5d4fb3c6"
  ],
  "1216": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.bindings.in",
    "9428ffa0f59645f299cc146b47606a2af43c2dd33115606dcfa09811282184ff"
  ],
  "1302": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/material_30i.py",
    "8105687ec553985f4f0fa8f90e0d39e8ec69d2bcad59e80607ddecdd82a3ac18"
  ],
  "1350": [
    "cl_mainline_coord_resume_20261226/takeover/P06_AUTH_30J.md",
    "f97d2c1c18461a7c672fbc786bad1cecd1ee7a14a048a2928ff9adf40d090672"
  ],
  "1354": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/join_30j.py",
    "1c25925351b40ce7654ed2b0ca9d2036d4070cf5b0fa4c0b9c8abc96fe606b4c"
  ],
  "1360": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CALL_JOIN_30J.txt",
    "d7af335e913ec3761422e406c4c662fe85ac4566cd08948b31e34c146c9991c5"
  ],
  "1392": [
    "cl131_post_seed2_tools/PLAN_PHASE_B.md",
    "ab1848294c3d481d48d21c6228a96a7445c7f667b88b8e5a90cb420eb77c8058"
  ],
  "1393": [
    "cl131_post_seed2_tools/PROMPT_CL131_post_seed2_tools.md",
    "2282c1dfc5b14b625363b7741578110dc06ee6d26c6e738a0392fa96ad619975"
  ],
  "1394": [
    "cl1347_coordinator_20261226/HANDOVER_TO_CODEX_COORDINATOR_20261226.md",
    "07a108e8a30ffd4f92bd0712907a2e15696e4ec3fa5498996655a41254edeaa1"
  ],
  "3323": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json",
    "8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"
  ],
  "5822": [
    "cl131_post_seed2_tools/tools/cl131/common.py",
    "26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa"
  ],
  "5823": [
    "cl131_post_seed2_tools/tools/cl131/scoring.py",
    "3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231"
  ],
  "6110": [
    "cl_mainline_coord_resume_20261226/takeover/budget29j/desk29j.py",
    "c1267faba86d53bfd94a4329b47151b268800eb42712d506a2ba9304651a6bad"
  ],
  "6129": [
    "cl1332_mtr_nuplan_118/primary_29a/entry29.py",
    "f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8"
  ],
  "7696": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/RELEASE_4.json",
    "06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8"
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

import re,ast,json
ck('script',h(Path(__file__).read_bytes()),sys.argv[1])
for key in PINS:
    i=int(key)
    b=read(i)
    lines=b.decode('utf-8-sig').splitlines()
    print('FILE',i,len(lines))
    if i in (1215,1216,7696,3323):continue
    for n,l in enumerate(lines,1):
        if l.startswith('SUPERSEDED') or len(l)>1200:continue
        if i==1394 and not re.search(r'(?i)MTR|06、07|授权件|启封|签发|解锁|准读|四次读取',l):continue
        if i in (1392,1393,1394,235,5823,882) and re.search(r'解锁|许可|放行|负责人.*批|解盲|[Uu]nlock|[Uu]nblind|[Pp]ermit|[Aa]uthoriz|授权|[Rr]egistration|审批|[Mm][Tt][Rr].*(06|07)',l):
            print('RULE',i,n,re.sub(r'(?i)DEV-UNBLIND:\S+|[0-9a-f]{64}','<redacted>',l[:220]))
        if i in (1302,1354,6110,6129,23,281,5822) and (re.search(r'^def (?:request|owner06|pair|join06|_bytes|materialize|review|review_06|unlocks|check_split|pinned)\(|(?:gate_pin|owner_pin|current_pin|@GATE@)',l)):
            print('PORT',i,n,l[:155])
        if i==158 and n in (397,429): print('REG',n,l[:560])
ck('script',h(Path(__file__).read_bytes()),sys.argv[1])
