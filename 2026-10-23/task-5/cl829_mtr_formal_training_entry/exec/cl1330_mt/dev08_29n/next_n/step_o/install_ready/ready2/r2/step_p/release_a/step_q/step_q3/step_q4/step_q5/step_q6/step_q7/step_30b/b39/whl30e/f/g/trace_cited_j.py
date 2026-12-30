"""30J / first decision citation follow-up. Expanded Codex operations plus native input IDs; no shell execution."""
import json,re,sys,hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
import os
R={
  "5": [
    "cl958_reviewer_tools_v6/r3/gate_all.py",
    "9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"
  ],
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
  "234": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md",
    "223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"
  ],
  "281": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py",
    "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
  ],
  "1117": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/ticket_f.py",
    "a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b"
  ],
  "1215": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.request.in",
    "2d3b09431eb555fa7913a399ef9c75a2af81c65e58e16d128dc22d2c5d4fb3c6"
  ],
  "1216": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.bindings.in",
    "9428ffa0f59645f299cc146b47606a2af43c2dd33115606dcfa09811282184ff"
  ],
  "1235": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/ASK_06_H.json",
    "69818ad37c9a047e4833c2af8b6587f4a342c064abcdcdadae0111cbe80de0eb"
  ],
  "1302": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/material_30i.py",
    "8105687ec553985f4f0fa8f90e0d39e8ec69d2bcad59e80607ddecdd82a3ac18"
  ],
  "1330": [
    "cl_mainline_coord_resume_20261226/takeover/P06_JOIN_30J.md",
    "8ca2fd08a3466cd1346d7939754836e6d4f93ab0b8572b4205167e2c62fda3c5"
  ],
  "1331": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_JOIN_30J.txt",
    "3ca9ecdf04313c5d1b8e01d4521c10fd53ae6b88f9715fff0f445a39bad51bec"
  ],
  "1350": [
    "cl_mainline_coord_resume_20261226/takeover/P06_AUTH_30J.md",
    "f97d2c1c18461a7c672fbc786bad1cecd1ee7a14a048a2928ff9adf40d090672"
  ],
  "1351": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_AUTH_30J.txt",
    "2360c4e548130b2f3ee8922665f98eeb8981f4543449dc2b53f9dba0509fa41a"
  ],
  "1354": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/join_30j.py",
    "1c25925351b40ce7654ed2b0ca9d2036d4070cf5b0fa4c0b9c8abc96fe606b4c"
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
  "1372": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/origin_gate_j.py",
    "79d15c37e8a25a998f2075c5cb3268f900f2c5c94399ba903a526e177ebf6521"
  ],
  "1373": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/origin_gate_j.txt",
    "59049fefcafc333fc1e9ff1853a8249b47cb7d42538cdffd2371b8ae5bfd4293"
  ],
  "1380": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/formal_gate_sources_j.txt",
    "3a5688e60d8787878ead423b813666d9c89fba2fb5b487bb3d78594b909bc11f"
  ],
  "1381": [
    "cl_mainline_coord_resume_20261226/takeover/MTR_NUPLAN_EXISTING_A_29P.md",
    "bc5d60dfa90d4457d85efb4e853c85ccad29d19dbdcb633bd6e454b348f0afb0"
  ],
  "1382": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_MTR_NUPLAN_EXISTING_A_29P.txt",
    "f5924e2157363952b2d8d7532379c6e13bb9c0bba1fb47d76f360145de7b0e8d"
  ],
  "1383": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/a_source_gate_j.py",
    "7ef358407b656ab3b4ddafa03f2713c5f1d1907e4e4f7aec098a9dafbe2d2553"
  ],
  "1384": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/a_source_gate_j.txt",
    "671beab66486818bbecdbc5c1e0d7b252660f0f0ce562d9c286fc9ff6f68e720"
  ],
  "1391": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/gate_producers_j.txt",
    "10709b55497ab59ecf9bceee68dd2fb19e730214dec2e62c53bec90509157a63"
  ],
  "1396": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/boundary_gate_j.txt",
    "7f6da5139bb255c497491abd592d4f91715d0d4ce7672955f5e18dbd60b1742b"
  ],
  "1397": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/enter_request06_j.py",
    "c39daa521e56ec60bbe9971de8a36648903873620bd66ecc8190868e0a8232a2"
  ],
  "1398": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/check_entry06_j.py",
    "6a43c9438e9780428c4a2ce7ba2331099ca053bf42515c957e3aad16c3282397"
  ],
  "1399": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/PLAN_GATE_ENTRY_J.md",
    "dc0e46f9c3779f63193ab726954fefed23063f806c472ad0c79917052f64077c"
  ],
  "1400": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_PLAN_GATE_ENTRY_J.txt",
    "eaf254c11a39b0ad13ce976b26f6333425388f0ac378368daef380e669f3680b"
  ],
  "1401": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/gate_plan_entry_j.txt",
    "8db567c46a230e3f45a7a6b161492033b009b589d71b43b0a87d5606883016ad"
  ],
  "1404": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/events_entry_j.json",
    "1a9d882d5cb427c81bddfc27b9c2eb8445a7444b9691de34c213f8070506fac9"
  ],
  "1405": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/trace_entry_j.py",
    "4114c6cb2bf44500d97548b98f305d58442541e61a414f5515866d3cbb6a5c8d"
  ],
  "1406": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/trace_entry_j.txt",
    "0cc453d30fa29eb817f55aaa3746ec48137fdcd9cfbc787162f1bc7fa0bea7f5"
  ],
  "1407": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/premises_entry_j.tsv",
    "3b5f54f80a335bde24787064f2267a74165ebd1e0cb4caba9c67e64d3cbab5d5"
  ],
  "1408": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/reason_header_j.txt",
    "96e99f739813271ea96c97c5cab16ef1712683a7379d4f1e1ccc679adf85d7bb"
  ],
  "1409": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/cite_header_j.py",
    "b6142a5fa9e355fc68e29532b5cb19e114b08d0610d116604cb88ba277ea978d"
  ],
  "1410": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/cite_header_j.txt",
    "d43869d405b5894d9a4438e268c7aba7ba25a83b4ec89a07488bf8ccb61cd48f"
  ],
  "1411": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/header_entry_j.diff",
    "ed6dc56a169912dfa05ef20f84bf4475b81ba7acb0169e0c164be454bdbfe7ef"
  ],
  "1412": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/cj/ticket_f.py",
    "a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b"
  ],
  "1413": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/cj/enter_request06_j.py",
    "c39daa521e56ec60bbe9971de8a36648903873620bd66ecc8190868e0a8232a2"
  ],
  "1414": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/cj/check_entry06_j.py",
    "6a43c9438e9780428c4a2ce7ba2331099ca053bf42515c957e3aad16c3282397"
  ],
  "1415": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/cj/PLAN_GATE_ENTRY_J.md",
    "ab47244551e06238e1f6b0c0f304f1efcfa356b24ed02ca696e665e01a8eebf7"
  ],
  "1416": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/cj/CLAIMS_PLAN_GATE_ENTRY_J.txt",
    "259d6e351ff2e63b64901fc458f8d2e823fa4e7a64894ce456aade2de2121fdf"
  ],
  "1417": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/gate_plan_cj.txt",
    "b4d6a662005c1c663c8f276ae8bbdabd0a0d6e06e9ccd295466b39a5623b6e9b"
  ],
  "1418": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/cj/records/check_entry06_j.txt",
    "3212e73418579237f56051942d53abd91fdac7244046ecd72a1f73a65f40f5eb"
  ],
  "1419": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CALL_GATE_ENTRY_J.txt",
    "2ec153bce20bf2f95cf3196830b77f27ec384fb36b3f7fc8c1e7e65cb1395b6d"
  ],
  "1420": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/events_cited_j.json",
    "990e2eafbb3fe971657a77eb593a2949c1c5c74f6f12588f8d7bfc0de192bb43"
  ],
  "5822": [
    "cl131_post_seed2_tools/tools/cl131/common.py",
    "26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa"
  ],
  "7012": [
    "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
    "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
  ],
  "7013": [
    "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
    "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
  ],
  "7073": [
    "cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/signatures_v2/CLAIMS_SIGNATURE_A_NUPLAN_2.txt",
    "bfd8acc3b4d236d53c9af7da1ea8e5d8dc493968e7c897537da11226d1f4500f"
  ],
  "8922": [
    "cl_mainline_coord_resume_20261226/takeover/records/OWNER_06_F3_30J.json",
    "78570e0a5f3dcf912e959798b430d9b71e818fe648ae93f34f8946a5cfc77e67"
  ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
def ck(label,a,b):
    print(label,'observed=',a,'expected=',b,flush=True)
    if a!=b:raise SystemExit(1)
def check():
    ck('scan',sha(Path(__file__).read_bytes()),sys.argv[1])
    ck('commands',sha((D/'records/events_cited_j.json').read_bytes()),R['1420'][1])
check()
session=Path(r"C:\Users\12254\.codex\sessions\2026\12\14\rollout-2026-12-14T20-15-59-01a2747b-2e5c-7e52-aacc-9b289c34a491.jsonl")
print('SOURCE',session,'native commands and 30J citation added, expanded operations 409..425')
verb=re.compile(r'(?im)(?:^|[\n;|])\s*(?:sudo|ssh|scp|rsync|rm|del|mv|move|cp|rmdir|taskkill|kill|bash|(?:start|stop)-process|(?:add|set|clear)-content|(?:move|remove|copy|new)-item|out-file|tee-object|invoke-command|git\s+push)(?=\s|$)')
ids=[]
import contextlib
print('Native local transcript available',session.is_file())
with (session.open(encoding='utf-8') if session.is_file() else contextlib.nullcontext(())) as f:
    for n,line in enumerate(f,1):
        if n<=51336 or 'call' not in line:continue
        payload=json.loads(line).get('payload')
        if type(payload)!=dict or payload.get('type') not in ('custom_tool_call','function_call'):continue
        code=payload.get('input') or payload.get('arguments','')
        if type(code)!=str:continue
        if 'CUT-TRACE-CITED-J' in code:break

        ids.append(n)
        print('NATIVE',n,payload.get('name'),payload.get('call_id'),sha(code.encode()))
        for m in verb.finditer(code):print('NATIVE MATCH',n,repr(m[0]))
print('ID RANGE',ids[:1],ids[-1:],len(ids))
cmds=json.loads((D/'records/events_cited_j.json').read_bytes())
ck('range',[c['seq'] for c in cmds],list(range(409,426)))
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
use('R413',[1373,1380,1384,1391,1396,1401,1404])
use('W413',[1407])
use('R418',[1350,1351,1397,1398,1399,1400,1401,1117,5,7012,7013])
use('W418',[1411,1412,1413,1414,1415])
use('R420',[23,158,169,234,281,1215,1216,1235,1302,1330,1331,1350,1351,1354,1365,1366,1370,1371,1372,1373,1381,1382,1383,1384,1397,1398,5822,7012,7013,7073,8922,1412,1415,5])
use('X420',[5])
use('W420',[1416])
use('R422',[1414,1415,1416,1397,1381,1354,1413])
use('X422 definitions and prefetch refusal',[1397,1354])
use('R-prior-excerpts',[1354,1350,1330,1391,1396,1380])
use('W426,Rscan',[1420])
for k in [1410,1417,1418]:
    p,pin=R[str(k)]
    note(p,'Rscan')
    raw=Path(p).read_bytes()
    ck('preserved '+str(k),sha(raw),pin)
    rows=raw.decode('utf-16' if raw.startswith(b'\xff\xfe') else 'utf-8-sig').splitlines()
    print('COUNTS',k,'lines',len(rows),'pairs',sum('observed=' in l and 'expected=' in l for l in rows))
    for n,l in enumerate(rows,1):
        if k==1418 and 'observed=' in l:print('ENTRY',n,l.partition('observed=')[0].strip())
        if l.startswith(('changed rows','inverse byte','unchanged ','gate exit','DONE local','last observed=')):print('OBS',k,n,l)
print('ACTUAL FOLLOWUP EXITS',[(c['seq'],c['exit']) for c in cmds if c.get('exit')])
role={}
for k,(p,v) in R.items():
    i=int(k)
    if i in (5,1117,1372,1383,1398,1404,1405,1409,1412,1414,1420):role[key(p)]='工具'
    elif i in (1330,1331,1350,1351,1365,1366,1370,1371,1373,7012,7013,7014,8922,1235):role[key(p)]='前提 §0'
    elif i in (23,158,169,234,281,5822,1380,1381,1382,1384,1391,1396,7073):role[key(p)]='前提 §1'
    elif i in (1215,1216,1302,1354,1397,1413,1419):role[key(p)]='前提 §2'
    elif i in (1399,1400,1401,1408,1410,1411,1415,1416,1417,1418):role[key(p)]='前提 §3'
    elif i in (1406,1407):role[key(p)]='前提 §4'
    else:role[key(p)]='背景'
out=['class\taccess\tfile']
for p,events in sorted(paths.items()):out.append(role.get(p,'手补')+'\t'+','.join(events)+'\t'+p)
if session.is_file():out+=['工具\tRscan\t'+str(session)]
print('UNCLASSIFIED',sorted(set(paths)-set(role)))
print('PREMISES',len(out)-1)
with (D/'records/premises_cited_j.tsv').open('xb') as f:f.write(('\n'.join(out)+'\n').encode())
print('Scope excludes interpreter libraries, gate internals and operations 426 onward. Tail supplied in handoff.')
check()
