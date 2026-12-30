"""30K / first decision offline issue preparation. Expanded Codex operations plus native input IDs; no shell execution."""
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
  "24": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py",
    "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
  ],
  "234": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md",
    "223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"
  ],
  "281": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py",
    "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
  ],
  "870": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/route_7.py",
    "98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4"
  ],
  "916": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py",
    "8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf"
  ],
  "994": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/link06_b.py",
    "3d0241b0696abca7ce1c7ecc5be0c897110ee964aff7e5a77f124ca9e574d37a"
  ],
  "1117": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/ticket_f.py",
    "a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b"
  ],
  "1182": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/DEPLOY_06_G.json",
    "77d34d9c2cc2cfdb3a743cb668ae68d94674f6d84582d0f589227908cf2a329b"
  ],
  "1192": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/worker06_g.py",
    "4f083baa80e8ffa8ee99e4a70f0e8e1ec0f805a64204b6d38a383e52644775ef"
  ],
  "1212": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/WORKER_06G.in.json",
    "be31eb351f1a48572c12ee2a490562c18ce510ec1eb304d1ba8c7444f5aa9722"
  ],
  "1216": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.bindings.in",
    "9428ffa0f59645f299cc146b47606a2af43c2dd33115606dcfa09811282184ff"
  ],
  "1219": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper06.py",
    "a088c16e58e5163bcb9a829078e11fe24d9e8c7523e37f2153c3f8c095b6037a"
  ],
  "1222": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/apply06_h.py",
    "e148d77003f99721b6ec28de2573aab6c7a300505a3fbbb9b8480040674bf0b9"
  ],
  "1248": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/RUNTIME_06H.json",
    "a62befca57997724f086bdc4f1b7a81b7371d72eb2bc83f32386b0050a054be5"
  ],
  "1249": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_FIRST_06H_r2.md",
    "cd3d9c8aeb01176872daa35d165f2289e9d16ebbeabacb462642d30851ed0af2"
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
  "1303": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/build_30i.py",
    "a6416c385eb15930d21d3ec8042028b389ec4df85528f6c26e910afb82f3c863"
  ],
  "1308": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/READY_06_I.json",
    "dd7876efcda30d2ce124f2cb8600397086e1f4a1d04db677099cad7d62c8c987"
  ],
  "1310": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/c06/custody/reference.json",
    "ac280e3f3b9cde2a53af9c9f12f552d374624203f3b4229d6bbdff2507265eef"
  ],
  "1312": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CALL_30I.txt",
    "262c570a0a9ebaea1726b3057d6c1caa62ba6135baaf687a82174c0260db7e1d"
  ],
  "1327": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_P06_30I.md",
    "be050744e24bc484e6cf6de0ba2483a2d18403aad256d376a326bc59ccc2e9ae"
  ],
  "1354": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/join_30j.py",
    "1c25925351b40ce7654ed2b0ca9d2036d4070cf5b0fa4c0b9c8abc96fe606b4c"
  ],
  "1397": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/enter_request06_j.py",
    "c39daa521e56ec60bbe9971de8a36648903873620bd66ecc8190868e0a8232a2"
  ],
  "1419": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CALL_GATE_ENTRY_J.txt",
    "2ec153bce20bf2f95cf3196830b77f27ec384fb36b3f7fc8c1e7e65cb1395b6d"
  ],
  "1430": [
    "cl_mainline_coord_resume_20261226/takeover/P06_ISSUE_PREP_30K.md",
    "3b9a5b75dfbc204d674a0447a0eb4564193a2858aad5cbf6fb7fa107541554d8"
  ],
  "1431": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_ISSUE_PREP_30K.txt",
    "3837e27c1085d0145363f4a4bf63adf753bfeeb9018631a5b9b10a23b216b05e"
  ],
  "1432": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/zero_30k.py",
    "105de7a885036db40bab4e0097210ac89dea350bef728580e06e93410cb079a4"
  ],
  "1433": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/zero_30k.txt",
    "e94abaf8bb5c1dfc156ef889c903ae180a9a81572fa47e98b78e948c50f1c12a"
  ],
  "1434": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/source_30k.py",
    "97e1c0170510b798005412c900fd4fe2af32f56dce03a6d358d907e663df6ed5"
  ],
  "1435": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/source_30k.txt",
    "9f08bcfe61b5373a07c2629d4003c257879262058dd2ba7306555563e04f9b52"
  ],
  "1436": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/roles_30k.py",
    "24822e6f2fd46956103f48a5d8c7cfa93cd2f656ba904eb72fbd6ecba8d29111"
  ],
  "1437": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/roles_30k.txt",
    "e4460d534dd71ea50aaf7016db308b56f4026ee437d9f6d3b690d36b61748d4a"
  ],
  "1438": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/issue06_k.py",
    "66449bd99a0a12778a555e87099a6d586ed44a7bff3f68e7fc2d84c36801fb22"
  ],
  "1439": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/check_issue_30k.py",
    "cfe7475538f20bbfea0bd75c4f6ad1182eee7e7ec832339b696cdf5282c798fd"
  ],
  "1440": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/PLAN_ISSUE_30K.md",
    "9a22860c253e0d6b926610944b45f271241be47454dc44197bc5e3a184be7af2"
  ],
  "1441": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_PLAN_ISSUE_30K.txt",
    "dfdfdefb9d629840e1516e46dc1a9bd601a9e747763e188668347754c43286d5"
  ],
  "1442": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/gate_plan_issue_30k.txt",
    "fe05475019c545e5afb926c54154ca50627afb31f81000cb0e764a73c37ea224"
  ],
  "1443": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/check_issue_30k.txt",
    "294cb4b65123c808a17342325a9eacc6b9b9bcc05284a3faec48e14fccaa8f15"
  ],
  "1444": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CALL_ISSUE_30K.txt",
    "a5efcd63b59aae27f7e8d1620cc3892a6531635f788db7da01eb6497173c3398"
  ],
  "1445": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/events_issue_30k.json",
    "b101bb13fb04ec94ebd2bfd5ed9545b04311a42f7ae5c0e70075979db12bfdc6"
  ],
  "3202": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/compose.py",
    "1c71848cf921e33b5b63efb1fa6a03e93fde367d9dc0b4b9ef2be76bf8706fbd"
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
  "3325": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/single_admin.py",
    "ce84925d284851857a1cfb3989962f11d7808e088c26735e35f9621874fbf199"
  ],
  "5010": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
    "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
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
  "8855": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P06_CONTROL_I.md",
    "dc000fe6b83ecfe66332234f0c457cbbc412149f95d6c36bc578bdeffd80a673"
  ],
  "8856": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P06_CONTROL_I.txt",
    "e55f727a7ec280f21da09766407d29094a7c2eb4d47a053aa99df402faae2b01"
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
  "8912": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py",
    "bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"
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
def sha(b):return hashlib.sha256(b).hexdigest()
def ck(label,a,b):
    print(label,'observed=',a,'expected=',b,flush=True)
    if a!=b:raise SystemExit(1)
def check():
    ck('scan',sha(Path(__file__).read_bytes()),sys.argv[1])
    ck('commands',sha((D/'records/events_issue_30k.json').read_bytes()),R['1445'][1])
check()
session=Path(r"C:\Users\12254\.codex\sessions\2026\12\14\rollout-2026-12-14T20-15-59-01a2747b-2e5c-7e52-aacc-9b289c34a491.jsonl")
print('SOURCE',session,'native commands and 30K first use, expanded operations 436..480')
verb=re.compile(r'(?im)(?:^|[\n;|])\s*(?:sudo|ssh|scp|rsync|rm|del|mv|move|cp|rmdir|taskkill|kill|bash|(?:start|stop)-process|(?:add|set|clear)-content|(?:move|remove|copy|new)-item|out-file|tee-object|invoke-command|git\s+push)(?=\s|$)')
ids=[]
import contextlib
print('Native local transcript available',session.is_file())
with (session.open(encoding='utf-8') if session.is_file() else contextlib.nullcontext(())) as f:
    for n,line in enumerate(f,1):
        if n<=51461 or 'call' not in line:continue
        payload=json.loads(line).get('payload')
        if type(payload)!=dict or payload.get('type') not in ('custom_tool_call','function_call'):continue
        code=payload.get('input') or payload.get('arguments','')
        if type(code)!=str:continue
        if not ids and 'zero_30k.py' not in code:continue
        if 'CUT-TRACE-ISSUE-K' in code:break

        ids.append(n)
        print('NATIVE',n,payload.get('name'),payload.get('call_id'),sha(code.encode()))
        for m in verb.finditer(code):print('NATIVE MATCH',n,repr(m[0]))
print('ID RANGE',ids[:1],ids[-1:],len(ids))
cmds=json.loads((D/'records/events_issue_30k.json').read_bytes())
ck('range',[c['seq'] for c in cmds],list(range(436,481)))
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
use('R438',[1431,1430])
use('R445',[9059,9061,9043,9044,9062,9063,8873,8874,8928,8929,6100,6101,9060,8984,8876,8867,7012,7013,1312,1397,1354,1302,1301,1192,1222,1280,9068,8864,8705,6123,6129,6110,6113,6732,5010,9045])
use('R455',[1308,1216,3322,3323,3206,3202,3325,281,916,1248,994,1192,8705,6110,1302,8855,8856,8912,24,1280,1222,1182,1212])
use('R473',[5,1117,1440,1280,1302,1308,1397,1430,1431,1432,1433,1434,1435,1436,1437,1438,1439,3322,6123,6129,6732,7012,7013,8864,8912,9043,9044,9059,9061,9062,9063])
use('X473',[5])
use('W473',[1441])
use('R475',[1438,1439,1440,1441])
use('X475 definitions',[1438])
use('W481,Rscan',[1445])
for k in [1433,1435,1437,1442,1443]:
    p,pin=R[str(k)]
    note(p,'Rscan')
    raw=Path(p).read_bytes()
    ck('preserved '+str(k),sha(raw),pin)
    rows=raw.decode('utf-16' if raw.startswith(b'\xff\xfe') else 'utf-8-sig').splitlines()
    print('COUNTS',k,'lines',len(rows),'pairs',sum('observed=' in l and 'expected=' in l for l in rows))
    if k==1443:
        for n,l in enumerate(rows,1):
            if l.startswith('FETCH '):
                i=int(l.split()[1])
                use('R475',[i])
                if R[str(i)][0].endswith('.py'):use('X475 definitions',[i])
            if 'observed=' in l:print('ENTRY',n,l.partition('observed=')[0].strip())
        print('OBS',k,len(rows),rows[-1])
    for n,l in enumerate(rows,1):
        if l.startswith(('gate exit','last observed=')):print('OBS',k,n,l)
print('ACTUAL FOLLOWUP EXITS',[(c['seq'],c['exit']) for c in cmds if c.get('exit')])
role={}
for k,(p,v) in R.items():
    i=int(k)
    if i in (5,1117,1432,1434,1436,1439,1445):role[key(p)]='工具'
    elif i in (1430,1431,1433,1435,1437,7012,7013,8867,8928,8929,9062,9063):role[key(p)]='前提 §0'
    elif i in (1438,1444,1397,1354,9060,9059,9061,8984,9043,9044,6731,6732,8864,8705,6123,6110,6129,6100,6101,3322,3323,1248,1182,8855,8856,870,1312):role[key(p)]='前提 §1'
    elif i in (24,281,916,1192,1301,1302,1308,1310,8873,8874,8876,9068,994,1216,3206,8912,1280,5010):role[key(p)]='前提 §2'
    elif i in (1440,1441,1442,1443):role[key(p)]='前提 §3'
    else:role[key(p)]='背景'
out=['class\taccess\tfile']
for p,events in sorted(paths.items()):out.append(role.get(p,'手补')+'\t'+','.join(events)+'\t'+p)
if session.is_file():out+=['工具\tRscan\t'+str(session)]
print('UNCLASSIFIED',sorted(set(paths)-set(role)))
print('PREMISES',len(out)-1)
with (D/'records/premises_issue_30k.tsv').open('xb') as f:f.write(('\n'.join(out)+'\n').encode())
print('Scope excludes interpreter libraries, gate internals and operations 481 onward (events list marked by hand). Tail supplied in handoff.')
check()
