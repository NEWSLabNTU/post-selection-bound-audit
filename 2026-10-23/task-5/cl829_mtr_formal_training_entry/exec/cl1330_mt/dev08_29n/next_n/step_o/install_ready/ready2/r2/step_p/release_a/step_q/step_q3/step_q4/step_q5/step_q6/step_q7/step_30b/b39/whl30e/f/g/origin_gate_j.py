"""30J authority continuation. Confirm incoming pins and locate production administrators only."""
from pathlib import Path
from hashlib import sha256
import sys
PINS = {
  "23": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py",
    "bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"
  ],
  "169": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/mtr_binding.py",
    "e0e3b3c5b0de9e2d69e91504cee377ddc81750a9dee47be38aaa5f7b43698bde"
  ],
  "234": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md",
    "223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"
  ],
  "281": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py",
    "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
  ],
  "1235": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/ASK_06_H.json",
    "69818ad37c9a047e4833c2af8b6587f4a342c064abcdcdadae0111cbe80de0eb"
  ],
  "1271": [
    "cl_mainline_coord_resume_20261226/takeover/DISPATCH_NUPLAN_DEV_FOUR_PREP_20261226.md",
    "271e53ab802b8b0c08aecdbfd489b15a8ec91bc758ab598982dbaee65320c5c7"
  ],
  "1275": [
    "cl_mainline_mtr_nuplan_dev_20261226/GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.md",
    "c7a508bfb2102d0b1266a498b307ffac081aedd20feb4b35eb1c7eea1e80bfc8"
  ],
  "1276": [
    "cl1332_mtr_nuplan_118/exec/WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md",
    "bdfd614325522acca5300bdc8be1ea93abcac7d07d0c540bebce20d20dbf740e"
  ],
  "1277": [
    "cl1332_mtr_nuplan_118/exec/EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md",
    "10ea32c60c2455005ba1a52440c0550e9c0d087d931376eaa0dce82253a16bc2"
  ],
  "1350": [
    "cl_mainline_coord_resume_20261226/takeover/P06_AUTH_30J.md",
    "f97d2c1c18461a7c672fbc786bad1cecd1ee7a14a048a2928ff9adf40d090672"
  ],
  "1351": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_AUTH_30J.txt",
    "2360c4e548130b2f3ee8922665f98eeb8981f4543449dc2b53f9dba0509fa41a"
  ],
  "1365": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_JOIN_30J.md",
    "d6782bb96e6a0aeb64b1069f4af5b2a807df7e4e2acaa8f5760caf80ae7016d8"
  ],
  "1366": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_HANDOFF_JOIN_30J.txt",
    "b430f3b7571a692cac5b1a4d1fe4952cbe13680d8d6ec653805382b924cf26fb"
  ],
  "1370": [
    "cl_mainline_coord_resume_20261226/takeover/MTR_CL131_A_RELEASE_29P.md",
    "de0f4911799e67446ac6143d9c76421b49ca302d44b14e7ec6ae56d6fb00aa1e"
  ],
  "1371": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_MTR_CL131_A_RELEASE_29P.txt",
    "625485d96521c56289be37b3c9da9803e1c02f33dc2dde5bc73bc55d710d0313"
  ],
  "3034": [
    "cl_mainline_coord_resume_20261226/takeover/RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.md",
    "de2e90067bf43dc0d5e2a98608e608c39c4ec37ec8ec8c61d1986f57e4b4db40"
  ],
  "7014": [
    "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
    "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
  ],
  "7696": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/RELEASE_4.json",
    "06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8"
  ],
  "7697": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/THREE_4.txt",
    "1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0"
  ],
  "8922": [
    "cl_mainline_coord_resume_20261226/takeover/records/OWNER_06_F3_30J.json",
    "78570e0a5f3dcf912e959798b430d9b71e818fe648ae93f34f8946a5cfc77e67"
  ],
  "9813": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/release_q4.py",
    "ff43bf2180f1e689eb9a9492c06eae867554f38f6da75c49998e8ee948c0124c"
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

import json,re
ck('script',h(Path(__file__).read_bytes()),sys.argv[1])
doc(1350,1351)
doc(1365,1366)
doc(1370,1371)
for i in (8922,1235,7696,7697,9813,234,1271,1275,1276,1277,3034,169,281,23,7014):
    raw=read(i)
    if i in (8922,1235):continue
    for n,l in enumerate(raw.decode('utf-8-sig').splitlines(),1):
        if i==7696:
            if n==1: print('RELEASE',list(json.loads(raw)))
            continue
        if i==7697:continue
        if l.startswith('SUPERSEDED'):continue
        if re.match('^C[0-9]+ . sha ',l):
            src=l.split('|')[2].strip().replace('\\','/').rsplit('/',1)[-1]
            if re.search(r'(?i)unlock|auth|issued|signed|unblind|registr|official|mtr_replication|plan_|approve|permit|授权|登记|出具',src):
                print('NAME',i,n,l.split()[0],src)
        elif re.search(r'(?i)unlock|DEV-UNBLIND|registration|PLAN_SHA|check_split|^PLAN[ =]|common\.py|正式.*签|签发|登记原件|登记文件|原登记|授权原|原授权|解锁|授权人|本人逐笔|本人.*准|统筹.*权',l):
            print('ADMIN',i,n,re.sub('[0-9a-f]{64}','<pin>',l[:320]))
ck('script',h(Path(__file__).read_bytes()),sys.argv[1])
