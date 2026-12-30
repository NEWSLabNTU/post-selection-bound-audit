"""30H / item 3. Expanded Codex operations plus native input IDs; no shell execution."""
import json,re,sys,hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
R={
  "5": [
    "cl958_reviewer_tools_v6/r3/gate_all.py",
    "9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"
  ],
  "281": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py",
    "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
  ],
  "916": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py",
    "8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf"
  ],
  "952": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/STATIC1_12874.json",
    "7e02f3af317b8079e19d1fd02f57e90b43e37aa704347c4d291cf5c611e5bb0f"
  ],
  "994": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/link06_b.py",
    "3d0241b0696abca7ce1c7ecc5be0c897110ee964aff7e5a77f124ca9e574d37a"
  ],
  "996": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/WORKER_06B.in.json",
    "f66ca5f03c84138ff855c23063949ed9564919ff7d17587fdd7963ab6be68f71"
  ],
  "1117": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/ticket_f.py",
    "a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b"
  ],
  "1122": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/H5PY_F.in.json",
    "6d012b79fc6bb74c60c52881fc063f936092f3a5f5a2b51f9a6b68369f1b9700"
  ],
  "1173": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/PYTHON_30G.json",
    "8d1183d28bce486c1398ca959016365772be522c8c1fb213c641f0696c0bda1c"
  ],
  "1176": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/bind_f3_g.py",
    "a842cd81b36fe0290ee2a4dc47a5fb2da6849016ea436106e03269eb496ea1d0"
  ],
  "1181": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/IMPORT_06_G.in.json",
    "35a1a875ec4f4c0d1f132a962cc99eeaafb924e7418b35487e6755056a10a9d2"
  ],
  "1182": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/DEPLOY_06_G.json",
    "77d34d9c2cc2cfdb3a743cb668ae68d94674f6d84582d0f589227908cf2a329b"
  ],
  "1185": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/F3_LINK_G.json",
    "962abe664cb34ac67309fb0cea3bae919eea0a050c6eaa36250930b8ebb5f897"
  ],
  "1193": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/source_06_g.py",
    "8d2c21cf34717fbd7063e300b01b94db7fc857f21d7a24b8f38e636c36f0f325"
  ],
  "1194": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/PLAN_SOURCE_06G.md",
    "06c5d37dc3129e3e3466350ee4f2878ae4c073e1144a90de88ce281b80b5b5e8"
  ],
  "1199": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/PROBE_06_G.in",
    "d09a3a305a915f6a93e9040b8333e1060e41e9351fb445932b3ba176e8082092"
  ],
  "1200": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/SPEC_06_G.in",
    "9a95eafd51d98b9dd156e01fad515bfc6f1a871835149fad3fdcec9351400b24"
  ],
  "1205": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/ids_fg.py",
    "d720311a2ba496e919dd3b3fd774d58c85f85b8be04906db895a9beed2df284d"
  ],
  "1207": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_F3_30G.md",
    "1e1f8c8d575f5f32c6dd45a51932d3b8dcff2756ab2065ee4e2d0c74ed00c8fa"
  ],
  "1208": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_HANDOFF_F3_30G.txt",
    "d10b951944817dea87d580731455f71f04990c97becf9114dcc5a8f4e89e82d1"
  ],
  "1210": [
    "cl_mainline_coord_resume_20261226/takeover/MTR_WF_ENGINEERING_30H.md",
    "629dc98d61007186545ef06d5578c46a0cc0514cdbb4d79e8d7f6a246dbc6b70"
  ],
  "1211": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_MTR_WF_ENGINEERING_30H.txt",
    "a211d46bd91d72401f7b222b473ffeac7c25bca3e05c2219d3a1e4e3c072e9fc"
  ],
  "1212": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/WORKER_06G.in.json",
    "be31eb351f1a48572c12ee2a490562c18ce510ec1eb304d1ba8c7444f5aa9722"
  ],
  "1213": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/zero_30h.py",
    "c05c0d909973a5fd74222d38bb22e661d1213cc3f5d623fc8a614dd9a53ef8d8"
  ],
  "1214": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/zero_30h.txt",
    "a7787c5e500a3edea585d23698c9c1b99fa175c06a3ca6d092a0a77a8d23a989"
  ],
  "1215": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.request.in",
    "2d3b09431eb555fa7913a399ef9c75a2af81c65e58e16d128dc22d2c5d4fb3c6"
  ],
  "1216": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.bindings.in",
    "9428ffa0f59645f299cc146b47606a2af43c2dd33115606dcfa09811282184ff"
  ],
  "1217": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/inputs_30h.py",
    "820a78dff84e9bc1bc4bdfb5fece22ca6dc6ad1ab9b850b1f08d87223fec7ea6"
  ],
  "1218": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/inputs_h.txt",
    "f1aeb2475ad8be5ac8428927efeb62999a6bb504858d11fb7ee7078bae31f568"
  ],
  "1219": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper06.py",
    "a088c16e58e5163bcb9a829078e11fe24d9e8c7523e37f2153c3f8c095b6037a"
  ],
  "1220": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/origin30h.py",
    "6bb020f7ef0f11451fe4ce6df2eb9ba80319e67941fafaabdab90d400f9034c9"
  ],
  "1221": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/origin30h.txt",
    "3f3ff61e2cdf50d14413e1cfc810d2df8bf0647f5df540287e852220239a0c65"
  ],
  "1222": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/apply06_h.py",
    "e148d77003f99721b6ec28de2573aab6c7a300505a3fbbb9b8480040674bf0b9"
  ],
  "1230": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/check06_h.py",
    "0d2be4389ca19e2b86026ebd5119bf0a62d42313aca54a64c009dcf232d39d03"
  ],
  "1231": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/PLAN_APPLY_06H.md",
    "9c8d30f250379ed29dbf25cc2b87bdebe55936545c340c4c8e1a53326bfb4ff8"
  ],
  "1232": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_PLAN_APPLY_06H.txt",
    "c3f6d190f11de69825e61dbd7cb7eaf006f22c7698ccc532e807c88e88787b12"
  ],
  "1233": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/plan_ax_h.txt",
    "9fb413f0a775d13166fbce7b7eec7bfa1d9d056edd60973f3cd4c0713df2e6a5"
  ],
  "1234": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/apply06_h.txt",
    "9825b9045cdf74dc900e5c22d9337e15025a868a5024024786e121aec3073d1d"
  ],
  "1235": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/ASK_06_H.json",
    "69818ad37c9a047e4833c2af8b6587f4a342c064abcdcdadae0111cbe80de0eb"
  ],
  "1236": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/calls_06h.json",
    "3b737fad97bc724d1350815c5e50db1a8d2eafd75e195b84ec1d03c4ca6ff4b9"
  ],
  "3201": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
    "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
  ],
  "3205": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/outer.in",
    "bae22a45bbb98d663ac12b8987bdc7975ebf41b80c50f3c50ff8c6c62baac7e0"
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
  "7012": [
    "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
    "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
  ],
  "7013": [
    "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
    "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
  ],
  "7014": [
    "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
    "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
  ],
  "7015": [
    "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
    "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
  ],
  "7937": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/PUBLICATION_6.json",
    "87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a"
  ],
  "8480": [
    "cl_mainline_coord_resume_20261226/takeover/P06_P09_SOFTWARE_30G.md",
    "d6cd1cd4cd10039b32c92e86746c0728280ef9183c5a45af555eb582f398ca16"
  ],
  "8481": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_P09_SOFTWARE_30G.txt",
    "dba921a302bcca24c3f8da2cbb1d982d3ea7f5a3b8e970664085bc59acc5bb5e"
  ],
  "8497": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_P06_LOAD_30F.md",
    "ff286ff87018df6005e4b1da6bab40e7151bd555533aefb75a296f78f85f7080"
  ],
  "8498": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_HANDOFF_P06_LOAD_30F.txt",
    "f0c56e65c69710f0d811607f244406c55b36d64c2b3b6ddd66f7ba2b103de853"
  ],
  "8546": [
    "cl_mainline_coord_resume_20261226/takeover/records/live_30g.txt",
    "94604dc68ddba02f959f3ffe3b326a01b9590652c21cd80189ac3031b60a23ce"
  ],
  "8605": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/SOURCE_06_G.json",
    "e2c9146cfa14e9a525d88d05afad6a0918913aaf4c2f3194194859e3cb7fc7c8"
  ],
  "8627": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/WORKER_06G.in.json",
    "be31eb351f1a48572c12ee2a490562c18ce510ec1eb304d1ba8c7444f5aa9722"
  ],
  "8631": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/worker06_g.py",
    "4f083baa80e8ffa8ee99e4a70f0e8e1ec0f805a64204b6d38a383e52644775ef"
  ],
  "8632": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_F3_30G.md",
    "1e1f8c8d575f5f32c6dd45a51932d3b8dcff2756ab2065ee4e2d0c74ed00c8fa"
  ],
  "8633": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_HANDOFF_F3_30G.txt",
    "d10b951944817dea87d580731455f71f04990c97becf9114dcc5a8f4e89e82d1"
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
def sha(b):return hashlib.sha256(b).hexdigest()
def ck(label,a,b):
    print(label,'observed=',a,'expected=',b,flush=True)
    if a!=b:raise SystemExit(1)
def check():
    ck('scan',sha(Path(__file__).read_bytes()),sys.argv[1])
    ck('commands',sha((D/'records/calls_06h.json').read_bytes()),R['1236'][1])
check()
session=Path(r"C:\Users\12254\.codex\sessions\2026\12\14\rollout-2026-12-14T20-15-59-01a2747b-2e5c-7e52-aacc-9b289c34a491.jsonl")
print('SOURCE',session,'native commands and 30H expanded operations 140..167')
verb=re.compile(r'(?im)(?:^|[\n;|])\s*(?:sudo|ssh|scp|rsync|rm|del|mv|move|cp|rmdir|taskkill|kill|bash|(?:start|stop)-process|(?:add|set|clear)-content|(?:move|remove|copy|new)-item|out-file|tee-object|invoke-command|git\s+push)(?=\s|$)')
ids=[]
with session.open(encoding='utf-8') as f:
    for n,line in enumerate(f,1):
        if n<49433 or 'call' not in line:continue
        payload=json.loads(line).get('payload')
        if type(payload)!=dict or payload.get('type') not in ('custom_tool_call','function_call'):continue
        code=payload.get('input') or payload.get('arguments','')
        if type(code)!=str:continue
        if 'END-OF-H-SCAN-INPUT' in code:break
        if not ids and 'zero_30h.py' not in code:continue
        ids.append(n)
        print('NATIVE',n,payload.get('name'),payload.get('call_id'),sha(code.encode()))
        for m in verb.finditer(code):print('NATIVE MATCH',n,repr(m[0]))
print('ID RANGE',ids[:1],ids[-1:],len(ids))
cmds=json.loads((D/'records/calls_06h.json').read_bytes())
ck('range',[c['seq'] for c in cmds],list(range(140,168)))
matches=[]; remote=[]; paths={}
def key(path):return path.replace('/','\\')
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
        use='R'
        if "python -B -X utf8 '"+name+"'" in text:use='X'
        if "Tee-Object -FilePath '"+name+"'" in text:use='W'
        note(name,use+str(i))
print('SHELL MATCHES',matches)
ck('remote command heads',remote,[])
def use(mode,ids):
    for k in ids:note(R[str(k)][0],mode)
def table(script):
    import ast
    raw=Path(R[str(script)][0]).read_bytes()
    data=ast.parse(raw)
    return next(ast.literal_eval(e.value) for e in data.body if isinstance(e,ast.Assign)
                and isinstance(e.targets[0],ast.Name) and e.targets[0].id in ('PINS','R'))
for op,script in ((142,1213),(149,1217),(153,1220),(166,1230)):
    for p,v in table(script).values():note(p,'R'+str(op))
use('X164',[5]);use('R164',[5,281,916,952,994,996,1117,1122,1173,1181,1182,1185,1199,1200,1210,1211,1213,1214,1215,1216,1217,1218,1219,1220,1221,1222,1230,3206,3322,3323,7012,7013,7014,7015,7937,8546,8605,8627,8631,8632,8633,1231])
use('W164',[1232]);use('R166',[1231,1232]);use('memory compile166',[1222,8631]);use('W166',[1235])
use('Rscan',[1236])
for k in [1214,1218,1221,1233,1234]:
    p,pin=R[str(k)]
    note(p,'Rscan')
    raw=Path(p).read_bytes()
    ck('log '+str(k),sha(raw),pin)
    rows=raw.decode('utf-16' if raw.startswith(b'\xff\xfe') else 'utf-8-sig').splitlines()
    print('COUNTS',k,'lines',len(rows),'pairs',sum('observed=' in l and 'expected=' in l for l in rows),
           'negatives',sum(l.startswith('negative ') for l in rows))
    for lineno,l in enumerate(rows,1):
        if l.startswith(('negative ','C1 real','C2 approved','C3 pending','C3 no derived','saved ','LITERAL','1219 sha','07 excluded')):print('OBS',k,lineno,l)
role={}
for i,(p,v) in R.items():
    i=int(i)
    if i in [5,1117,1213,1217,1220,1230,1236]:label='工具'
    elif i in [1193,1194,1176,1205,8497,8498,8480,8481,9050,9051]:label='背景'
    elif i in [1210,1211,1214,7012,7013,7014,7015,8632,8633,1207,1208,8546]:label='前提 §0'
    elif i in [1231,1232,1233,1234]:label='前提 §3'
    elif i in [281,916,3323,5046,1215,1216,3322,3206,994]:label='前提 §2'
    else:label='前提 §1'
    role[key(p)]=label
out=['class\taccess\tfile']
for p,events in sorted(paths.items()):
    out.append(role.get(p,'手补')+'\t'+','.join(events)+'\t'+p)
out+=['工具\tRscan\t'+str(session),'背景\tpresence-only149 False\t'+key(R['8627'][0]).rsplit('\\',1)[0]+'\\keeper06.py']
print('UNCLASSIFIED',sorted(set(paths)-set(role)))
print('PREMISES',len(out)-1)
with (D/'records/premises_06h.tsv').open('xb') as f:f.write(('\n'.join(out)+'\n').encode())
print('Scope excludes system libraries, internal gate parsing and operations 168 onward. Tail supplied in the handoff.')
check()
