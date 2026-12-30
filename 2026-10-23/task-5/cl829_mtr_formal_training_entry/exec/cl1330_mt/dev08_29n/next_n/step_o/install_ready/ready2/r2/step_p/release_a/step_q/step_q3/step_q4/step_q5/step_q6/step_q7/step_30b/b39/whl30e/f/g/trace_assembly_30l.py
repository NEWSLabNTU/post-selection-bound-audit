"""30L / single PC assembly. Expanded Codex operations plus native input IDs; no shell execution."""
import json,re,sys,hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
import os
R={
  "5": [
    "cl958_reviewer_tools_v6/r3/gate_all.py",
    "9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"
  ],
  "281": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py",
    "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
  ],
  "870": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/route_7.py",
    "98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4"
  ],
  "1117": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/ticket_f.py",
    "a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b"
  ],
  "1182": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/DEPLOY_06_G.json",
    "77d34d9c2cc2cfdb3a743cb668ae68d94674f6d84582d0f589227908cf2a329b"
  ],
  "1216": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.bindings.in",
    "9428ffa0f59645f299cc146b47606a2af43c2dd33115606dcfa09811282184ff"
  ],
  "1248": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/RUNTIME_06H.json",
    "a62befca57997724f086bdc4f1b7a81b7371d72eb2bc83f32386b0050a054be5"
  ],
  "1302": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/material_30i.py",
    "8105687ec553985f4f0fa8f90e0d39e8ec69d2bcad59e80607ddecdd82a3ac18"
  ],
  "1308": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/READY_06_I.json",
    "dd7876efcda30d2ce124f2cb8600397086e1f4a1d04db677099cad7d62c8c987"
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
  "1452": [
    "cl_mainline_coord_resume_20261226/takeover/FLOW_30L.md",
    "4f68d808712822068083207e943212fd908748fa18666577cc453619020dac99"
  ],
  "1453": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_FLOW_30L.txt",
    "551033bbd03dc977788f211898d04825860edbea4e8346c5f9c07fd00dd2ad47"
  ],
  "1454": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/zero_30l.py",
    "04ca54ba7681d456c60cf36173761671b01507769fecbc320caf6e4417a9119f"
  ],
  "1455": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/zero_30l.txt",
    "28e9e3e076a287d21289e86920ec5e8d62680eb2bf2c1aad8d31d5c9cbbab580"
  ],
  "1456": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/sources_30l.py",
    "e20e40b4905ac2e74a56c11cab24229a9047fcaffa3801ad95d6efcab4b481ab"
  ],
  "1457": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/sources_30l.txt",
    "b44914eb9ea94119c8fa46e2f9e378eb80918d16f7834032ed3077db730b94ec"
  ],
  "1458": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/schema_30l.py",
    "841900d1a4487af28e480f318c859acc840e9b7e03675a4908c94eb003b3d128"
  ],
  "1459": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/schema_30l.txt",
    "386fc7df2159fca5ab98d0f4cf32ae00ee37d0bd39f78cf78437a25252dbfd1a"
  ],
  "1460": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/assemble06_l.py",
    "773c069cce16c5bf933a12c81d44f888c10b63241d162461bb65324ab812192d"
  ],
  "1461": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/check_assembly_30l.py",
    "90141c3c74b2e756fb09014d4cd86186014de21644f38c5cf997d9de42d91203"
  ],
  "1462": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/PLAN_ASSEMBLY_30L.md",
    "a82c0681ab04ca10308126ae50770685c6b1beaa7df290f4794d7721ddd3662f"
  ],
  "1463": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_PLAN_ASSEMBLY_30L.txt",
    "a438b5a8426e5545eff5edcbd0900ee8cdade723f8642dd0901783970e179553"
  ],
  "1464": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/gate_plan_assembly_30l.txt",
    "4884c0f516ec39509e9b200434a1bd3f77bba01c702a57844688e0f034aeb1a6"
  ],
  "1465": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/check_assembly_30l.txt",
    "4fbf3348cb3a656b572e470e23f1da90f66238458164c9a3c032b4afe4f6b03f"
  ],
  "1466": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CALL_ONCE_30L.txt",
    "7c6c43f940e2d0464e6925804768925e967dd17d67d4234dedcfd343d3455f8b"
  ],
  "1467": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/events_assembly_30l.json",
    "abd594e9be302711f52ea25646e2cf27bdfb4ae8e4f5b100371bf94dbc3e0bac"
  ],
  "3206": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
    "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
  ],
  "3322": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json",
    "62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32"
  ],
  "3323": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json",
    "8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"
  ],
  "5046": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
    "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
  ],
  "6100": [
    "cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md",
    "ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb"
  ],
  "6101": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_VOLUME_ORDER_29J.txt",
    "5c67993fa75a14c38ccf133d303d67e98d26d2c5697839b6c9e444b12a961263"
  ],
  "6106": [
    "cl1332_mtr_nuplan_118/primary_29a/admin_29d/HANDOFF_P06_29D.md",
    "5620de81c765cc74caf3a6b9c0c3a959c4e35e73385ee9c5e478234064b7ab75"
  ],
  "6110": [
    "cl_mainline_coord_resume_20261226/takeover/budget29j/desk29j.py",
    "c1267faba86d53bfd94a4329b47151b268800eb42712d506a2ba9304651a6bad"
  ],
  "6111": [
    "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py",
    "6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"
  ],
  "6123": [
    "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/volume29j.py",
    "aa061b41c2e0bdbabd03a4bf1869770c4d08f6a532f1febb38290bb403a1fa6f"
  ],
  "6129": [
    "cl1332_mtr_nuplan_118/primary_29a/entry29.py",
    "f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8"
  ],
  "6731": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/pack_join_j.py",
    "18a78166cee2dc9224acb6900d4d7a31b46b9a89263ad9c4e597159ceada439e"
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
  "8912": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py",
    "bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"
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
  "9068": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper06.py",
    "a088c16e58e5163bcb9a829078e11fe24d9e8c7523e37f2153c3f8c095b6037a"
  ],
  "9072": [
    "cl_mainline_coord_resume_20261226/takeover/P06_ISSUE_PREP_30K.md",
    "3b9a5b75dfbc204d674a0447a0eb4564193a2858aad5cbf6fb7fa107541554d8"
  ],
  "9073": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_ISSUE_PREP_30K.txt",
    "3837e27c1085d0145363f4a4bf63adf753bfeeb9018631a5b9b10a23b216b05e"
  ],
  "9148": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/issue06_k.py",
    "66449bd99a0a12778a555e87099a6d586ed44a7bff3f68e7fc2d84c36801fb22"
  ],
  "9149": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CALL_ISSUE_30K.txt",
    "a5efcd63b59aae27f7e8d1620cc3892a6531635f788db7da01eb6497173c3398"
  ],
  "9150": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_ISSUE_30K.md",
    "0e8afbcf9788042f38b5a5c3bebebf21cd2adec37cf35910e41fdcf20e7ff12b"
  ],
  "9151": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_HANDOFF_ISSUE_30K.txt",
    "986bb5fdb66c31b84c67276fd33c5ca2b8239191816f3df893152330431f73dc"
  ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
def ck(label,a,b):
    print(label,'observed=',a,'expected=',b,flush=True)
    if a!=b:raise SystemExit(1)
def check():
    ck('scan',sha(Path(__file__).read_bytes()),sys.argv[1])
    ck('commands',sha((D/'records/events_assembly_30l.json').read_bytes()),R['1467'][1])
check()
session=Path(r"C:\Users\12254\.codex\sessions\2026\12\14\rollout-2026-12-14T20-15-59-01a2747b-2e5c-7e52-aacc-9b289c34a491.jsonl")
print('SOURCE',session,'native commands and 30L first use, expanded operations 491..518')
verb=re.compile(r'(?im)(?:^|[\n;|])\s*(?:sudo|ssh|scp|rsync|rm|del|mv|move|cp|rmdir|taskkill|kill|bash|(?:start|stop)-process|(?:add|set|clear)-content|(?:move|remove|copy|new)-item|out-file|tee-object|invoke-command|git\s+push)(?=\s|$)')
ids=[]
import contextlib
print('Native local transcript available',session.is_file())
with (session.open(encoding='utf-8') if session.is_file() else contextlib.nullcontext(())) as f:
    for n,line in enumerate(f,1):
        if n<=51967 or 'call' not in line:continue
        payload=json.loads(line).get('payload')
        if type(payload)!=dict or payload.get('type') not in ('custom_tool_call','function_call'):continue
        code=payload.get('input') or payload.get('arguments','')
        if type(code)!=str:continue
        if not ids and 'zero_30l.py' not in code:continue
        if 'CUT-TRACE-ASSEMBLY-L' in code:break

        ids.append(n)
        print('NATIVE',n,payload.get('name'),payload.get('call_id'),sha(code.encode()))
        for m in verb.finditer(code):print('NATIVE MATCH',n,repr(m[0]))
print('ID RANGE',ids[:1],ids[-1:],len(ids))
cmds=json.loads((D/'records/events_assembly_30l.json').read_bytes())
ck('range',[c['seq'] for c in cmds],list(range(491,519)))
matches=[]; remote=[]; paths={}
def key(path):return os.path.normpath(path).replace('/','\\')
def note(path,mode):
    item=paths.setdefault(key(path),[])
    if mode not in item:item.append(mode)
for c in cmds:
    i=c['seq']
    if 'add' in c:
        for p in c['add']:
            print('ADD',i,p)
            note(str((D/p).relative_to(Path.cwd())),'W'+str(i))
        continue
    text=c['cmd']
    print('PC',i,'RC',c.get('exit'),text)
    for m in verb.finditer(text):
        atom=m[0].strip('|; \t\r\n')
        matches.append((i,atom))
        if atom.lower() in ('ssh','scp','rsync','invoke-command'):remote.append(i)
    for name in re.findall(r"'(cl[^']+)'",text):
        if name=='cl131.common':continue  # literal source search string, not a path
        use='R'
        if "python -B -X utf8 '"+name+"'" in text:use='X'
        if "Tee-Object -FilePath '"+name+"'" in text:use='W'
        note(name,use+str(i))
print('SHELL MATCHES',matches)
ck('remote command heads',remote,[])

def use(mode,ids):
    for k in ids:note(R[str(k)][0], mode)
use('R493',[1452,1453])
use('R501',[9148,9149,9150,9151,9043,9044,9072,9073,7012,7013,6100,6101,9045,6110,6123,6129,6732,6731,8705,8864,3323,3322,1248,1308,1397,1302,8912,9068,870,1354,1312])
use('R505',[1216,3322,3323,6732,6100,6110,9045,8912,9148])
use('R513',[5,1117,1462,1216,1397,1452,1453,1454,1455,1456,1457,1458,1459,1460,1461,3322,6100,6101,6110,6123,6129,6732,7012,7013,8705,8864,8912,9043,9044,9045,9072,9073,9148,9149,9150,9151])
use('X513',[5])
use('W513',[1463])
use('R515',[1460,1461,1462,1463,9148])
use('X515 definitions',[1460,9148])
use('W519,Rscan',[1467])
for k in [1455,1457,1459,1464,1465]:
    p,pin=R[str(k)]
    note(p,'Rscan')
    raw=Path(p).read_bytes()
    ck('preserved '+str(k),sha(raw),pin)
    rows=raw.decode('utf-16' if raw.startswith(b'\xff\xfe') else 'utf-8-sig').splitlines()
    print('COUNTS',k,'lines',len(rows),'pairs',sum('observed=' in l and 'expected=' in l for l in rows))
    if k==1465:
        for n,l in enumerate(rows,1):
            if l.startswith('FETCH '):
                i=int(l.split()[1])
                use('R515',[i])
                if R[str(i)][0].endswith('.py'):use('X515 definitions',[i])
            if 'observed=' in l:print('ENTRY',n,l.partition('observed=')[0].strip())
        print('OBS',k,len(rows),rows[-1])
    for n,l in enumerate(rows,1):
        if l.startswith(('gate exit','last observed=')):print('OBS',k,n,l)
print('ACTUAL FOLLOWUP EXITS',[(c['seq'],c['exit']) for c in cmds if c.get('exit')])
role={}
for k,(p,v) in R.items():
    i=int(k)
    if i in (5,1117,1454,1456,1458,1461,1467):role[key(p)]='工具'
    elif i in (1452,1453,1455,1457,7012,7013,9072,9073,9150,9151):role[key(p)]='前提 §0'
    elif i in (1459,1460,1466,9148,9149,9043,9044,9045,8912,6100,6101,6110,6123,6732,8864,1248):role[key(p)]='前提 §1'
    elif i in (870,1216,1302,1308,1312,1354,1397,3322,3323,6129,8705,9068):role[key(p)]='前提 §2'
    elif i in (1462,1463,1464,1465):role[key(p)]='前提 §3'
    else:role[key(p)]='背景'
out=['class\taccess\tfile']
for p,events in sorted(paths.items()):out.append(role.get(p,'手补')+'\t'+','.join(events)+'\t'+p)
if session.is_file():out+=['工具\tRscan\t'+str(session)]
print('UNCLASSIFIED',sorted(set(paths)-set(role)))
print('PREMISES',len(out)-1)
with (D/'records/premises_assembly_30l.tsv').open('xb') as f:f.write(('\n'.join(out)+'\n').encode())
print('Scope excludes interpreter libraries, gate internals and operations 519 onward (events list marked by hand). Tail supplied in handoff.')
check()
