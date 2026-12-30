"""30J / item 2 and first decision. Expanded Codex operations plus native input IDs; no shell execution."""
import json,re,sys,hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
R={
  "5": [
    "cl958_reviewer_tools_v6/r3/gate_all.py",
    "9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"
  ],
  "22": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/f3_inputs.py",
    "8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064"
  ],
  "23": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py",
    "bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"
  ],
  "24": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py",
    "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
  ],
  "167": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/scoring.py",
    "0b5cd29df584a2491e69c55aa114da418c5a4c683398e1fcacc778013f9fd07e"
  ],
  "169": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/mtr_binding.py",
    "e0e3b3c5b0de9e2d69e91504cee377ddc81750a9dee47be38aaa5f7b43698bde"
  ],
  "234": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md",
    "223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"
  ],
  "279": [
    "cl1332_mtr_nuplan_118/exec/site241/remote/r03_full.sh",
    "454094fcc9cafbf7f07156af6782b6f3b051626fd56d116d173ee546d5a0f109"
  ],
  "280": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/rehearse_mtr.py",
    "f4a559317e3e59732cf4ac18c0ed19ec3465eb8ba7b25af4d459347845b52fb7"
  ],
  "281": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py",
    "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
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
  "1254": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.request.in",
    "a9e0f0933108368306c5197780c576fe16181b2ec3ebc9e77a24e39c8e90291e"
  ],
  "1255": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.bindings.in",
    "37c8cf9c9659ef0cc67c5363af69e0f137b25fcf8b63c68b171218b55152c61a"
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
  "1312": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CALL_30I.txt",
    "262c570a0a9ebaea1726b3057d6c1caa62ba6135baaf687a82174c0260db7e1d"
  ],
  "1327": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_P06_30I.md",
    "be050744e24bc484e6cf6de0ba2483a2d18403aad256d376a326bc59ccc2e9ae"
  ],
  "1328": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_HANDOFF_P06_30I.txt",
    "08e23b834cc9bd900c6596a6838a65e1a9aff48e8c1347e2c644347215c15877"
  ],
  "1330": [
    "cl_mainline_coord_resume_20261226/takeover/P06_JOIN_30J.md",
    "8ca2fd08a3466cd1346d7939754836e6d4f93ab0b8572b4205167e2c62fda3c5"
  ],
  "1331": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_JOIN_30J.txt",
    "3ca9ecdf04313c5d1b8e01d4521c10fd53ae6b88f9715fff0f445a39bad51bec"
  ],
  "1332": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/zero_30j.py",
    "fe3fecc67ae4c41ae5ef35c830735db0b733bec0e7d65a8fe7c7120ebf35177f"
  ],
  "1333": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/zero_30j.txt",
    "11851bbfc8e33bc346423f9eee07285f084b56a0a2751f0ea0cdc6088add415b"
  ],
  "1334": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/source_30j.py",
    "f0f3942cbf54efbe1f1fb1f1620c14a534c713c1d9dc368f018dbee48d86c0df"
  ],
  "1335": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/source_30j.txt",
    "10f26b6c3a4ff067e7485055df010952e271b5a86c61e0a27680f26287c897d5"
  ],
  "1336": [
    "cl_mainline_coord_resume_20261226/takeover/REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md",
    "048de991e8d033d5e460228bf35fa06b0622c6e71bd6592665260592452277b0"
  ],
  "1337": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.txt",
    "3b23e850b783b006c5d2518db0e2affba70eab80983f7eb0b392f1b4b5ede1ad"
  ],
  "1338": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/candidate_manifest.json",
    "06ba8b10a989ac8b6b627cfbfb9c5b4058e3d365dce281c426b276caac3596cc"
  ],
  "1339": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s07/candidate_01/candidate_manifest.json",
    "f18456724ebc63acce030785282a577a134416d0d43a15081afb0ca16c83956a"
  ],
  "1340": [
    "cl_mainline_coord_resume_20261226/takeover/link_dev0607_receipt26_r2.py",
    "77d87ce0b8a0a0fef5970c49e34afb124d7a30d05f668c142d0e24aeeddfb617"
  ],
  "1341": [
    "cl_mainline_coord_resume_20261226/takeover/records/link_dev0607_receipt26_r2_01.txt",
    "1e7e2bbad33828bd825afebf98b8f4e8209a7f208a576421a9397c63e12bc09b"
  ],
  "1342": [
    "cl_mainline_coord_resume_20261226/takeover/map_host_evidence26.py",
    "6fb1185b614c31b9a39425d589bdf1ea59c2de60ce2f8e9b9c2e5a7ec21a07c8"
  ],
  "1343": [
    "cl_mainline_coord_resume_20261226/takeover/records/map_host_evidence26_01.txt",
    "9eec5dc3d2c53f81e2526675e6f82ef4b1772b68d290fa23608d32d0653d9abe"
  ],
  "1344": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/admin_30j.py",
    "fc74e81941c450bb50c7b84363c67bcee2b93c597542d74d7393eb6cf4ae52ec"
  ],
  "1345": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/admin_30j.txt",
    "2ceabc9abc097abd44d25a7db401cd38015e4543fd47ea776b0cb51db8f6efa4"
  ],
  "1346": [
    "cl1332_mtr_nuplan_118/exec/dispositions/sign/check_signed.py",
    "241fd8bd2b08ce1d443f0ebf0435f134417591f92f4ba5e349e8063d84c2fc28"
  ],
  "1347": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/storage.py",
    "3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65"
  ],
  "1348": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/lineage_30j.py",
    "43d1ad0787a4b9a77a9c56ddf5a9bc2a3e36b08d3f3cdcaa3e7a8a2a8b08ed52"
  ],
  "1349": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/lineage_30j.txt",
    "78d3d043c8cf02f726f7b68efc1155386a46c4622460e5ef2beec34c922f6cd0"
  ],
  "1350": [
    "cl_mainline_coord_resume_20261226/takeover/P06_AUTH_30J.md",
    "f97d2c1c18461a7c672fbc786bad1cecd1ee7a14a048a2928ff9adf40d090672"
  ],
  "1351": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_AUTH_30J.txt",
    "2360c4e548130b2f3ee8922665f98eeb8981f4543449dc2b53f9dba0509fa41a"
  ],
  "1352": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/zero_auth_30j.py",
    "74b892efc8eb68759e2237e4645a5cd13ae4d5a22050211c4462fdfad31004bd"
  ],
  "1353": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/zero_auth_30j.txt",
    "97fe742aa479eeff2ba4502b82685410518af144472a74501592f3cbfcd4edd8"
  ],
  "1354": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/join_30j.py",
    "1c25925351b40ce7654ed2b0ca9d2036d4070cf5b0fa4c0b9c8abc96fe606b4c"
  ],
  "1355": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/check_join_30j.py",
    "1f9a895f7603ea8b7d6f758601ae76d705b9214ab459819d813558d614172e7d"
  ],
  "1356": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/PLAN_JOIN_30J.md",
    "c22c7ea530a2d832c7f90abae062f7b82d59e50fed54e59b335dc6374403756e"
  ],
  "1357": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_PLAN_JOIN_30J.txt",
    "1b7fe34c970ec7d2a2eca8ca4a6a1f8a20e8cf4516c4d984d482d16e5e98a957"
  ],
  "1358": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/gate_plan_30j.txt",
    "02825ea3d9c77c48166b024116697ed55b96c1a11ee93e2ccccd10e3da352747"
  ],
  "1359": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/check_join_30j.txt",
    "e3efab202069d4941b2ce3d05cd1e7624a647bf81d3728183efd05d9b3b8bcf5"
  ],
  "1360": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CALL_JOIN_30J.txt",
    "d7af335e913ec3761422e406c4c662fe85ac4566cd08948b31e34c146c9991c5"
  ],
  "1361": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/events_30j.json",
    "dfd46bd560db3d16a95570a1dbcf481a30037978c91804cfeea9b0e49e48ab9e"
  ],
  "3034": [
    "cl_mainline_coord_resume_20261226/takeover/RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.md",
    "de2e90067bf43dc0d5e2a98608e608c39c4ec37ec8ec8c61d1986f57e4b4db40"
  ],
  "3052": [
    "cl_mainline_coord_resume_20261226/takeover/RECEIPT_NUPLAN_DEV_START_PC_20261226.md",
    "e47dc1730af4ae33fa6e06b2d0e0e48ce5e889dee47dc87c2808909fdfdd6cd2"
  ],
  "3322": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json",
    "62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32"
  ],
  "3323": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json",
    "8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"
  ],
  "4617": [
    "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/HANDOFF_P06_OUTER_29I.md",
    "6c3be62c02e6a6b35e78032cf9af048dd11079d8763afe725b6e976fee9fc51d"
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
  "7697": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/THREE_4.txt",
    "1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0"
  ],
  "7936": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/cl149_gate.py",
    "04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14"
  ],
  "8855": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P06_CONTROL_I.md",
    "dc000fe6b83ecfe66332234f0c457cbbc412149f95d6c36bc578bdeffd80a673"
  ],
  "8856": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P06_CONTROL_I.txt",
    "e55f727a7ec280f21da09766407d29094a7c2eb4d47a053aa99df402faae2b01"
  ],
  "8876": [
    "cl_mainline_coord_resume_20261226/takeover/records/P06_pair_30i.txt",
    "e8fdc23c415069c8193872a8f71d7964a3d8ec8d1bf1ccc5481548adb03da2e6"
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
    ck('commands',sha((D/'records/events_30j.json').read_bytes()),R['1361'][1])
check()
session=Path(r"C:\Users\12254\.codex\sessions\2026\12\14\rollout-2026-12-14T20-15-59-01a2747b-2e5c-7e52-aacc-9b289c34a491.jsonl")
print('SOURCE',session,'native commands and 30J, expanded operations 305..350')
verb=re.compile(r'(?im)(?:^|[\n;|])\s*(?:sudo|ssh|scp|rsync|rm|del|mv|move|cp|rmdir|taskkill|kill|bash|(?:start|stop)-process|(?:add|set|clear)-content|(?:move|remove|copy|new)-item|out-file|tee-object|invoke-command|git\s+push)(?=\s|$)')
ids=[]
import contextlib
print('Native local transcript available',session.is_file())
with (session.open(encoding='utf-8') if session.is_file() else contextlib.nullcontext(())) as f:
    for n,line in enumerate(f,1):
        if n<=50428 or 'call' not in line:continue
        payload=json.loads(line).get('payload')
        if type(payload)!=dict or payload.get('type') not in ('custom_tool_call','function_call'):continue
        code=payload.get('input') or payload.get('arguments','')
        if type(code)!=str:continue
        if 'STOP-30J-TRACE' in code:break
        if not ids and 'zero_30j.py' not in code:continue
        ids.append(n)
        print('NATIVE',n,payload.get('name'),payload.get('call_id'),sha(code.encode()))
        for m in verb.finditer(code):print('NATIVE MATCH',n,repr(m[0]))
print('ID RANGE',ids[:1],ids[-1:],len(ids))
cmds=json.loads((D/'records/events_30j.json').read_bytes())
ck('range',[c['seq'] for c in cmds],list(range(305,351)))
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
    for k in ids:note(R[str(k)][0], mode)
use('R307',[1330,1331])
use('R312',[8876,279,280,24,22,169,167,1277,1276,234,3034,3052,3322])
use('R319',list(range(1336,1344)))
use('R327',[1346,1347,7936,1215,1254,1216,1255,1302,234])
use('R331',[1350,1351])
use('X345',[5])
use('R345',[22,23,24,234,280,281,1215,1216,1235,1254,1255,1302,1327,1328,1330,1331,1332,1333,1334,1335,1344,1345,1347,1348,1349,1350,1351,1352,1353,1354,1355,3323,7012,7013,7936,8876,8922,5,1117,1356])
use('W345',[1357])
use('R347',[1354,1355,1356,1357,8855,8856,8922,1235,1350,1351,1302,1215,1216,1254,1255])
use('X347',[1354])
use('W351,Rscan',[1361])
use('prior session excerpts',[1327,1312,1302])
for k in [1333,1335,1345,1349,1353,1358,1359]:
    p,pin=R[str(k)]
    note(p,'Rscan')
    raw=Path(p).read_bytes()
    ck('preserved '+str(k),sha(raw),pin)
    rows=raw.decode('utf-16' if raw.startswith(b'\xff\xfe') else 'utf-8-sig').splitlines()
    print('COUNTS',k,'lines',len(rows),'pairs',sum('observed=' in l and 'expected=' in l for l in rows))
    for n,l in enumerate(rows,1):
        if l.startswith(('SRC 280 34 ','SRC 280 52 ','SRC 280 55 ','SRC 280 58 ','SRC 280 70 ','SRC 280 151 ','SRC 280 175 ','SRC 280 181 ','SRC 280 183 ','MAN 1338 rehearse','MAN 1339 rehearse','DERIVED_ONLY','RULE','DONE:', 'one added byte','wrong gate source','one field ', 'PAIR 8876 3')):
            print('EVIDENCE',k,n,l[:115])
role={}
for k,(p,v) in R.items():
    i=int(k)
    if i in (5,1117,1332,1334,1344,1348,1352,1355,1361):role[key(p)]='工具'
    elif i in (1330,1331,1333,1350,1351,1353,7012,7013,7014,7015,8876,1327,1328):role[key(p)]='前提 §0'
    elif i in (22,24,234,279,280,281,7936,1276,1277,3034,3052,1335,1345,1346,1347,1349) or 1336<=i<=1343:role[key(p)]='前提 §1'
    elif i in (23,1215,1216,1254,1255,1235,916,5046,3323,8855,8856,8922,1302,1312,1354,1360,1219):role[key(p)]='前提 §2'
    elif i in (1356,1357,1358,1359):role[key(p)]='前提 §3'
    else:role[key(p)]='背景'
out=['class\taccess\tfile']
for p,events in sorted(paths.items()):out.append(role.get(p,'手补')+'\t'+','.join(events)+'\t'+p)
if session.is_file():out+=['工具\tRscan\t'+str(session)]
print('UNCLASSIFIED',sorted(set(paths)-set(role)))
print('PREMISES',len(out)-1)
with (D/'records/premises_30j.tsv').open('xb') as f:f.write(('\n'.join(out)+'\n').encode())
print('Scope excludes interpreter libraries, gate internals and operations 351 onward. Tail supplied in handoff.')
check()
