"""30J / first decision gate provenance stop. Expanded Codex operations plus native input IDs; no shell execution."""
import json,re,sys,hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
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
  "882": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/release_706.py",
    "f9ecadff44a2bc5adeb32c2df9ae2a663375ab9ee089f6332d3537bb0afbd52d"
  ],
  "916": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py",
    "8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf"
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
  "1336": [
    "cl_mainline_coord_resume_20261226/takeover/REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md",
    "048de991e8d033d5e460228bf35fa06b0622c6e71bd6592665260592452277b0"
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
  "1351": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_AUTH_30J.txt",
    "2360c4e548130b2f3ee8922665f98eeb8981f4543449dc2b53f9dba0509fa41a"
  ],
  "1354": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/join_30j.py",
    "1c25925351b40ce7654ed2b0ca9d2036d4070cf5b0fa4c0b9c8abc96fe606b4c"
  ],
  "1356": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/PLAN_JOIN_30J.md",
    "c22c7ea530a2d832c7f90abae062f7b82d59e50fed54e59b335dc6374403756e"
  ],
  "1360": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CALL_JOIN_30J.txt",
    "d7af335e913ec3761422e406c4c662fe85ac4566cd08948b31e34c146c9991c5"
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
  "1379": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/formal_gate_sources_j.py",
    "327ca6a15881db6edfaa4e83d0432649af484003b47ea6e20230ef3c42ad85a7"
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
  "1390": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/gate_producers_j.py",
    "d97a4b124e6cdac2be58056579c9b2c073bf33fe0faada2a868757b0f7286921"
  ],
  "1391": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/gate_producers_j.txt",
    "10709b55497ab59ecf9bceee68dd2fb19e730214dec2e62c53bec90509157a63"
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
  "1395": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/boundary_gate_j.py",
    "e1547103692bef41b76ccebe48588ef9d9a4514d2d9c4cb3c3bfb29c7a78ffe9"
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
  "3034": [
    "cl_mainline_coord_resume_20261226/takeover/RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.md",
    "de2e90067bf43dc0d5e2a98608e608c39c4ec37ec8ec8c61d1986f57e4b4db40"
  ],
  "3202": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/compose.py",
    "1c71848cf921e33b5b63efb1fa6a03e93fde367d9dc0b4b9ef2be76bf8706fbd"
  ],
  "3322": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json",
    "62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32"
  ],
  "3323": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json",
    "8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"
  ],
  "4110": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/HANDOFF_ADMIN28.md",
    "e3a4c3a4d44e72c4387a8ab37543b59dcb6086598f4eb5f80bf6a4123f0af1c0"
  ],
  "5047": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_KEEP_G.md",
    "b86897d4de40564b80b56dc8a5871d9455970d82935c2b0711806d84d5e5cb7f"
  ],
  "5048": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_KEEP_G.txt",
    "533bb5d8c071ca746e9f3ed576f99740e094fdd6608a04ae07a630ebb8cbb93a"
  ],
  "5822": [
    "cl131_post_seed2_tools/tools/cl131/common.py",
    "26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa"
  ],
  "5823": [
    "cl131_post_seed2_tools/tools/cl131/scoring.py",
    "3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231"
  ],
  "6011": [
    "cl1332_mtr_nuplan_118/primary_29a/HANDOFF_P06_29A_r2.md",
    "35d4a3ff6d1cf6180cd3340abe6f0b7c9574217f5dcbb8abb93e1479a4896100"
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
  "7073": [
    "cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/signatures_v2/CLAIMS_SIGNATURE_A_NUPLAN_2.txt",
    "bfd8acc3b4d236d53c9af7da1ea8e5d8dc493968e7c897537da11226d1f4500f"
  ],
  "7088": [
    "cl_mainline_coord_resume_20261226/takeover/records/contact_p01.txt",
    "2ef789efcc4b95fe37b22bf39aefd3289232de08441e2df81d718d3b03a5d118"
  ],
  "7143": [
    "cl131_post_seed2_tools/SHA256SUMS_CL131_A.txt",
    "ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"
  ],
  "7159": [
    "cl131_post_seed2_tools/SHA256SUMS_CL131_B.txt",
    "4a24c4bf8e427a78bc1ea89b47e1873968ffbc0637176d2f4e41b189ecda3007"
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
  "8631": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/worker06_g.py",
    "4f083baa80e8ffa8ee99e4a70f0e8e1ec0f805a64204b6d38a383e52644775ef"
  ],
  "8855": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P06_CONTROL_I.md",
    "dc000fe6b83ecfe66332234f0c457cbbc412149f95d6c36bc578bdeffd80a673"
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
def sha(b):return hashlib.sha256(b).hexdigest()
def ck(label,a,b):
    print(label,'observed=',a,'expected=',b,flush=True)
    if a!=b:raise SystemExit(1)
def check():
    ck('scan',sha(Path(__file__).read_bytes()),sys.argv[1])
    ck('commands',sha((D/'records/events_entry_j.json').read_bytes()),R['1404'][1])
check()
session=Path(r"C:\Users\12254\.codex\sessions\2026\12\14\rollout-2026-12-14T20-15-59-01a2747b-2e5c-7e52-aacc-9b289c34a491.jsonl")
print('SOURCE',session,'native commands and 30J gate provenance, expanded operations 361..408')
verb=re.compile(r'(?im)(?:^|[\n;|])\s*(?:sudo|ssh|scp|rsync|rm|del|mv|move|cp|rmdir|taskkill|kill|bash|(?:start|stop)-process|(?:add|set|clear)-content|(?:move|remove|copy|new)-item|out-file|tee-object|invoke-command|git\s+push)(?=\s|$)')
ids=[]
import contextlib
print('Native local transcript available',session.is_file())
with (session.open(encoding='utf-8') if session.is_file() else contextlib.nullcontext(())) as f:
    for n,line in enumerate(f,1):
        if n<=50887 or 'call' not in line:continue
        payload=json.loads(line).get('payload')
        if type(payload)!=dict or payload.get('type') not in ('custom_tool_call','function_call'):continue
        code=payload.get('input') or payload.get('arguments','')
        if type(code)!=str:continue
        if 'STOP-ENTRY-J-AUDIT' in code:break
        if not ids and 'origin_gate_j.py' not in code:continue
        ids.append(n)
        print('NATIVE',n,payload.get('name'),payload.get('call_id'),sha(code.encode()))
        for m in verb.finditer(code):print('NATIVE MATCH',n,repr(m[0]))
print('ID RANGE',ids[:1],ids[-1:],len(ids))
cmds=json.loads((D/'records/events_entry_j.json').read_bytes())
ck('range',[c['seq'] for c in cmds],list(range(361,409)))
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
        if name=='cl131.common':continue  # literal source search string, not a path
        use='R'
        if "python -B -X utf8 '"+name+"'" in text:use='X'
        if "Tee-Object -FilePath '"+name+"'" in text:use='W'
        note(name,use+str(i))
print('SHELL MATCHES',matches)
ck('remote command heads',remote,[])

def use(mode,ids):
    for k in ids:note(R[str(k)][0], mode)
use('R363',[1350,1351,8922,1235,1365,1366,1370,1371,7696,7697,9813,234,1271,1275,1276,1277,3034,169,281,23,7014])
use('R370',[158,169,281,23,24,5822,7143,7696,7697,1216,916,1374,1375,1376,1377,1378,540,7160,823,235,279,1271,234,7014,1338,1346,3323,8855,1350,1354,1302])
use('R375',[1381,1382])
use('R384',[1385,1386,1387,1388,1389,1346,1375,1377,6110,6129,6106,6107,6111,5047,5048,8855,1235,1219,1354,1302,3202,1215,1216,8631,23,916,7088,7073,158,1381,1382,7014,1350,1338,1271])
use('R394',[1392,1393,1394,5823,235,882,1215,1216,1302,1354,1360,281,7696,6110,6129,3323,1350,23,158,169,5822])
use('X406',[5])
use('R406',[23,158,169,234,281,1215,1216,1235,1302,1330,1331,1350,1351,1354,1365,1366,1370,1371,1372,1373,1381,1382,1383,1384,1397,1398,5822,7012,7013,7073,8922,5,1117,1399])
use('W406',[1400])
use('W409,Rscan',[1404])
use('prior session excerpts',[1360,1354,1350,1330])
for k in [1373,1380,1384,1391,1396,1401]:
    p,pin=R[str(k)]
    note(p,'Rscan')
    raw=Path(p).read_bytes()
    ck('preserved '+str(k),sha(raw),pin)
    rows=raw.decode('utf-16' if raw.startswith(b'\xff\xfe') else 'utf-8-sig').splitlines()
    print('COUNTS',k,'lines',len(rows),'pairs',sum('observed=' in l and 'expected=' in l for l in rows))
    for n,l in enumerate(rows,1):
        if k==1401 and l.startswith(('flags:', 'line 11:', 'RESULT:', 'gate exit','document PLAN','receipt CLAIMS')):
            print('ORIGINAL',k,n,l)
print('ACTUAL PRIOR EXITS',[(c['seq'],c['exit']) for c in cmds if c.get('exit')])
role={}
for k,(p,v) in R.items():
    i=int(k)
    if i in (5,1117,1372,1379,1383,1390,1395,1404):role[key(p)]='工具'
    elif i in (1330,1331,1350,1351,1365,1366,1370,1371,1373,7012,7013,7014,8922,1235):role[key(p)]='前提 §0'
    elif i in (23,24,158,169,234,281,5822,7143,7696,7697,1271,1338,1380,1381,1382,1384,1385,1386,1387,1391,1392,1396,1375,5823,6110,6129,3323,8855):role[key(p)]='前提 §1'
    elif i in (1215,1216,1302,1354,1360,1397):role[key(p)]='前提 §2'
    elif i in (1398,1399,1400,1401):role[key(p)]='前提 §3'
    else:role[key(p)]='背景'
out=['class\taccess\tfile']
for p,events in sorted(paths.items()):out.append(role.get(p,'手补')+'\t'+','.join(events)+'\t'+p)
if session.is_file():out+=['工具\tRscan\t'+str(session)]
print('UNCLASSIFIED',sorted(set(paths)-set(role)))
print('PREMISES',len(out)-1)
with (D/'records/premises_entry_j.tsv').open('xb') as f:f.write(('\n'.join(out)+'\n').encode())
print('Scope excludes interpreter libraries, gate internals and operations 409 onward. Tail supplied in stop report.')
check()
