"""30H / item 3 continuation, 30I. Expanded Codex operations plus native input IDs; no shell execution."""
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
  "26": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/preconditions.py",
    "f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"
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
  "280": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/rehearse_mtr.py",
    "f4a559317e3e59732cf4ac18c0ed19ec3465eb8ba7b25af4d459347845b52fb7"
  ],
  "281": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py",
    "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
  ],
  "870": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/route_7.py",
    "98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4"
  ],
  "881": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/current_706.py",
    "144c75b3705f23aa94f960a1d9f5a47299d448487756dca6da0c63970ef27592"
  ],
  "883": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/software_706.py",
    "5af01dc83410c805c25ebc54333bf767d58846f9e80fb047d3b170a0a4ff4a65"
  ],
  "884": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/runtime_706.py",
    "62e4aa484b570c06c7690b5fd2133bb8d4083bb5074934393c5231f4121125e6"
  ],
  "890": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/current_707.py",
    "af6dbe67d3032b3c59bcd442b4d2a6e124ce1a0ded620d2509150ac46f65c868"
  ],
  "891": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/entry_707.py",
    "dd3db7681bfcb619a5fbdc51166e41f36b5d90c5b4cbd7f12d144dbdd6bea49a"
  ],
  "893": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/software_707.py",
    "b313afe56ca1de86c260ac236c5fc87d0e980d402b911023a4569d14395739e7"
  ],
  "894": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/runtime_707.py",
    "2361a32cf4832693532df50b02656260820a9df79ba9dd79defd768b96d3c10f"
  ],
  "913": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/extract_schema.py",
    "02a8df1fd9bb14122d7f955892de1ceca578d9500cfa6325a517147b562cad75"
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
  "995": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/link07_b.py",
    "f9e3f004b7e373c19a66f211841ed5d542ecd3d81819d35cb1d5bc5ddcfdad59"
  ],
  "997": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/WORKER_07B.in.json",
    "0b6d73f6aa153e849b092bcba46f5152f4c4698fbde089e26b6a06e9858c34bd"
  ],
  "1007": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/HANDOFF_PREOPEN_30B.md",
    "feffcd9646887406f4253fd4bcbc767a1e5917967ea617e27780b14c5ddcfd3f"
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
  "1175": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/feed_g.py",
    "f51ce79d1de2e7d0e3500c1107566f30095c27cf2ff4e34c6466ee761846b9ee"
  ],
  "1181": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/IMPORT_06_G.in.json",
    "35a1a875ec4f4c0d1f132a962cc99eeaafb924e7418b35487e6755056a10a9d2"
  ],
  "1182": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/DEPLOY_06_G.json",
    "77d34d9c2cc2cfdb3a743cb668ae68d94674f6d84582d0f589227908cf2a329b"
  ],
  "1183": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/IMPORT_07_G.in.json",
    "78dce10acc114e67b3f846ebefdfe07d1e0b223b290d5dd8ae50bb8042e046d8"
  ],
  "1184": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/DEPLOY_07_G.json",
    "14bc76040a55cd83ae63ddf3df9c07062ea2da4911bcb10c7378643cc31fe57a"
  ],
  "1185": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/F3_LINK_G.json",
    "962abe664cb34ac67309fb0cea3bae919eea0a050c6eaa36250930b8ebb5f897"
  ],
  "1210": [
    "cl_mainline_coord_resume_20261226/takeover/MTR_WF_ENGINEERING_30H.md",
    "629dc98d61007186545ef06d5578c46a0cc0514cdbb4d79e8d7f6a246dbc6b70"
  ],
  "1211": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_MTR_WF_ENGINEERING_30H.txt",
    "a211d46bd91d72401f7b222b473ffeac7c25bca3e05c2219d3a1e4e3c072e9fc"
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
  "1249": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_FIRST_06H_r2.md",
    "cd3d9c8aeb01176872daa35d165f2289e9d16ebbeabacb462642d30851ed0af2"
  ],
  "1250": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_HANDOFF_FIRST_06H_r2.txt",
    "9267e9002fe2c74c818c8141e44f8980a47f8c5300f5951155cb4f13f813670e"
  ],
  "1252": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/zero_07h.py",
    "0c1dcfda476d9838af044bb56b053a1674d399b265f48cc1371862d566c294e5"
  ],
  "1253": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/zero_07h.txt",
    "11a0818d77e5b14b728e71b6704b177ce7a6da7460299f3e2e21343a7795664c"
  ],
  "1254": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.request.in",
    "a9e0f0933108368306c5197780c576fe16181b2ec3ebc9e77a24e39c8e90291e"
  ],
  "1255": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.bindings.in",
    "37c8cf9c9659ef0cc67c5363af69e0f137b25fcf8b63c68b171218b55152c61a"
  ],
  "1256": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/03_s07_f3.in",
    "0a69d100a06f7504d8553b25d7f56efd70b15a2bf05fcff8a5ec0df7bb36e97f"
  ],
  "1257": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper07.py",
    "baf552a722de1118ae1c77bbbf51fa45c5b6c0b8c3e18b5d5d155f38c9b7a9c1"
  ],
  "1258": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/WORKER_07G.in.json",
    "281f955f256c446be8a1dda43d9d4e1f28e672ded8e4b896bd3ab16a02df338e"
  ],
  "1259": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/origins_06_07h.py",
    "70a38787b649482e8f64e81a30ce61aafa4fbbbf63d7d6ae56181a0a8be0896f"
  ],
  "1260": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/origins_06_07h.txt",
    "b4792f94abe965ec2772d1aac4c33780bdceea56361043ff8123769d76a840db"
  ],
  "1261": [
    "cl_mainline_coord_resume_20261226/takeover/P06_DEPLOYMENT_30I.md",
    "1f026bc80fb480efc33ac71ccdecf42b0efa76b49b2e8aacc1d2417335cf052f"
  ],
  "1262": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DEPLOYMENT_30I.txt",
    "a24195c7b00dfa30dbec0e169afca1fc039a14d4a831ec819ec5e7d1c9075bc2"
  ],
  "1263": [
    "cl_mainline_coord_resume_20261226/takeover/P06_IMPORTS_30I.md",
    "2d03761075f8a25df35f2a7e3b20476f7ecd069300b93b16a9f2258c9e786660"
  ],
  "1264": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_IMPORTS_30I.txt",
    "9469cc0347ee3a3470ccaaa384d39c7d23acb067db5e09b1275a2a620c03b6a0"
  ],
  "1265": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/zero_30i.py",
    "a1c3c0952c8829af36f7a892bab658bef819d49864490aaeec8c9b1d181b8542"
  ],
  "1266": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/zero_30i.txt",
    "54e5529852420879669860fcc64322a8854231e9684b55320b90376b8bfe47e6"
  ],
  "1267": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/sources_30i.py",
    "ed2119f9fa92be6201486e69882560e78285b96bc9ff8951b89e21cd05c3a185"
  ],
  "1268": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/sources_30i.txt",
    "c1fb29b4a33640ae450dc24c862b4be630fcc80c85a04460366c315e285e9803"
  ],
  "1269": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/bindings_diag_i.py",
    "837578c7485d95e7acc92dfa278d98ed854a52cc3bd0bf1e45e0b1c6e2dc258f"
  ],
  "1270": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/bindings_diag_i.txt",
    "d1867c8babcc304fee82e393fb65fb404381a4a5268e4e8f1024f2f384b69cce"
  ],
  "1271": [
    "cl_mainline_coord_resume_20261226/takeover/DISPATCH_NUPLAN_DEV_FOUR_PREP_20261226.md",
    "271e53ab802b8b0c08aecdbfd489b15a8ec91bc758ab598982dbaee65320c5c7"
  ],
  "1273": [
    "cl_mainline_coord_resume_20261226/takeover/SUPP01_NUPLAN_DEV_PRECHECK_HISTORY_20261226_r3.md",
    "a31e0fe9f808aad9cd9340eb272d1c781f793ca5ac28fa6bee3d054ab8adf021"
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
  "1278": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/review_30i.py",
    "e4e38027c25d123eb6c961b7ff3ebe9c8531a3bec55e68aeb24d3c2385e58154"
  ],
  "1279": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/worker07_i.py",
    "43ffc74df9224eff1994f8ad83f24e48c4f45e040ffe9d999805daaf1f4c539f"
  ],
  "1280": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/close06_i.py",
    "5d53bd106245d087bcea4fb540fb1370386e82d5f2c53e1b9c013b7903676c65"
  ],
  "1281": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/check_30i.py",
    "6f52e9eb2698d789d75a0d4d492a503ba7ed3c1f722f980713157f0ef001818e"
  ],
  "1282": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/PLAN_LINK_30I.md",
    "ba567b52da95229891c9943b9f93d0b2730bb223191f01d7eb33a3e6b1dbb418"
  ],
  "1283": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_PLAN_LINK_30I.txt",
    "b24c0a744c3c751ebf1532e10108cbbf3d2c9ec54070cb6faaf9e495495cfdd9"
  ],
  "1284": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/gate_plan30i.txt",
    "1a829cac4e4650b32226d3787fa75224e357cad26f13d03bbe77ad9ccbc0f828"
  ],
  "1285": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/check_30i.txt",
    "eeb4e397cfafb5912aec9b8253f69d25d2425265523817818e672dd4408ecbbe"
  ],
  "1286": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/ASK_07_I.json",
    "f47cbd241676b5e9a3cbbdef75b3a90bbdc24f311e7d9bb03500bf9a66c125ec"
  ],
  "1287": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/SPEC_07_I.in",
    "0ade680cefa25edc8d3e29a60d32c2f6718bfe90bad9b2f74fb2884211d9acdf"
  ],
  "1288": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/REFERENCE_06_I.in.json",
    "6d3f1e3d7b539fbf63c7072e1cf80976786270cd6bbdec00dac07ba0d8c6ab20"
  ],
  "1289": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/REFERENCE_07_I.in.json",
    "0420d1860c87c45684682ebc44a7e5b3501a28b8ad8280f2bab89b5e37b94eb6"
  ],
  "1290": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/ATTACH_06_I.json",
    "eb01b7f01df8384f9d12db1e62c8b01cd47c4b454cbb2a0404a03b8f3769e12a"
  ],
  "1291": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/events_30i.json",
    "c38ed8acea0f8cd5a788689768fd8f1a740a37e2ee722a6eaed2389641211615"
  ],
  "3034": [
    "cl_mainline_coord_resume_20261226/takeover/RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.md",
    "de2e90067bf43dc0d5e2a98608e608c39c4ec37ec8ec8c61d1986f57e4b4db40"
  ],
  "3052": [
    "cl_mainline_coord_resume_20261226/takeover/RECEIPT_NUPLAN_DEV_START_PC_20261226.md",
    "e47dc1730af4ae33fa6e06b2d0e0e48ce5e889dee47dc87c2808909fdfdd6cd2"
  ],
  "3201": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
    "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
  ],
  "3205": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/outer.in",
    "bae22a45bbb98d663ac12b8987bdc7975ebf41b80c50f3c50ff8c6c62baac7e0"
  ],
  "3220": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/HANDOFF_START_RECORD_PC26.md",
    "1b2b1e991e227c6bb3abb4fca81cd1f946b6a20edf45c1843e49ad49ee8777e3"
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
  "3734": [
    "cl_mainline_coord_resume_20261226/takeover/PREP_DEV0607_LAST_MILE_PC_20261228.md",
    "60bc493653d346bf954a473aff174759708fbbc5eb8bb0725b829d4ef9ce87c4"
  ],
  "4110": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/HANDOFF_ADMIN28.md",
    "e3a4c3a4d44e72c4387a8ab37543b59dcb6086598f4eb5f80bf6a4123f0af1c0"
  ],
  "4406": [
    "cl1332_mtr_nuplan_118/primary_29a/admin_29d/ADMIN06_29D.in.json",
    "0c41ca60f6986ca5ac20a2c48c64eb17913abc895096ce0a41030d09849f47a6"
  ],
  "4437": [
    "cl_mainline_coord_resume_20261226/takeover/bind_admin29i.py",
    "198900dddc8372a874fa39401ce412fc7a814904437997a73784365b34254d65"
  ],
  "4617": [
    "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/HANDOFF_P06_OUTER_29I.md",
    "6c3be62c02e6a6b35e78032cf9af048dd11079d8763afe725b6e976fee9fc51d"
  ],
  "5046": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
    "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
  ],
  "5180": [
    "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_29K.md",
    "a6ba224f5f0dd807575491ef3ccd460403685819484554732d3ad5e3c6cefe36"
  ],
  "5597": [
    "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/HANDOFF_P06_DEPLOY_29L.md",
    "ab8b4210379643924121ef1a2f80d3d091f3c1d3d9030a8fdb6f4fc96d68877c"
  ],
  "5707": [
    "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/accept_outer.py",
    "48044d394e3a10b553402fa93fa5fb000c7bc2cca3834edd9c4320450e34c6e3"
  ],
  "5806": [
    "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/preflight_outer.py",
    "ba11d6697c95b953729b5a2ac6def52cbe2c807b63b566918b5c0f96cb189117"
  ],
  "6011": [
    "cl1332_mtr_nuplan_118/primary_29a/HANDOFF_P06_29A_r2.md",
    "35d4a3ff6d1cf6180cd3340abe6f0b7c9574217f5dcbb8abb93e1479a4896100"
  ],
  "6328": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/HANDOFF_P06_SOFT_N.md",
    "ae59dc5afc3c4878f59e8a9e9380883c8e6c628cdee64e0d7ec38a8f3d9e9920"
  ],
  "6402": [
    "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/HANDOFF_P06_29J.md",
    "ec926f50191aeb736cdf75e31973bfa66388add07952360fd0ebfca47bd2f020"
  ],
  "6513": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/HANDOFF_P06_CURRENT_O.md",
    "1dcb2c4179fa45a53b1272d05285b70f7b6f935891866165edf74023d1e86897"
  ],
  "6804": [
    "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_BASE_29L.md",
    "3a830f8a6880359975ff0459ae07ddf901bf71e1498945c596bd710ddb75b384"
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
  "7930": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/HANDOFF_P06_LINK_29Q6.md",
    "920703196b31b3fdbca270af817f06e065453ee87974dcef4f267a735229337a"
  ],
  "7936": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/cl149_gate.py",
    "04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14"
  ],
  "7937": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/PUBLICATION_6.json",
    "87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a"
  ],
  "8300": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/HANDOFF_ID7.md",
    "ddb43e1388aec08082a1bf4af3e59b2a6ea5b9ed4e22d030ec8475219cb42c65"
  ],
  "9050": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/HANDOFF_118_LINK_29OP.md",
    "73c10b5936ffacda3fa165a84355b9d677352d37a3f6c744f715b9f7bb043608"
  ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
def ck(label,a,b):
    print(label,'observed=',a,'expected=',b,flush=True)
    if a!=b:raise SystemExit(1)
def check():
    ck('scan',sha(Path(__file__).read_bytes()),sys.argv[1])
    ck('commands',sha((D/'records/events_30i.json').read_bytes()),R['1291'][1])
check()
session=Path(r"C:\Users\12254\.codex\sessions\2026\12\14\rollout-2026-12-14T20-15-59-01a2747b-2e5c-7e52-aacc-9b289c34a491.jsonl")
print('SOURCE',session,'native commands and 30H continuation and 30I expanded operations 193..245')
verb=re.compile(r'(?im)(?:^|[\n;|])\s*(?:sudo|ssh|scp|rsync|rm|del|mv|move|cp|rmdir|taskkill|kill|bash|(?:start|stop)-process|(?:add|set|clear)-content|(?:move|remove|copy|new)-item|out-file|tee-object|invoke-command|git\s+push)(?=\s|$)')
ids=[]
with session.open(encoding='utf-8') as f:
    for n,line in enumerate(f,1):
        if n<49433 or 'call' not in line:continue
        payload=json.loads(line).get('payload')
        if type(payload)!=dict or payload.get('type') not in ('custom_tool_call','function_call'):continue
        code=payload.get('input') or payload.get('arguments','')
        if type(code)!=str:continue
        if 'STOP-30I-TRACE-BEFORE-THIS' in code:break
        if not ids and 'zero_07h.py' not in code:continue
        ids.append(n)
        print('NATIVE',n,payload.get('name'),payload.get('call_id'),sha(code.encode()))
        for m in verb.finditer(code):print('NATIVE MATCH',n,repr(m[0]))
print('ID RANGE',ids[:1],ids[-1:],len(ids))
cmds=json.loads((D/'records/events_30i.json').read_bytes())
ck('range',[c['seq'] for c in cmds],list(range(193,246)))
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
for op,script in ((195,1252),(199,1259),(207,1265),(212,1267),(221,1269),(241,1281)):
    use('Rscan',[script])
    for p,v in table(script).values():note(p,'R'+str(op))
use('R195',[1257,1258])
use('X239',[5])
use('R239',[5,23,24,281,870,881,890,916,952,995,997,1117,1122,1173,1181,1182,1183,1184,1185,1210,1211,1219,1235,1249,1250,1252,1253,1254,1255,1256,1257,1258,1259,1260,1261,1262,1263,1264,1265,1266,1267,1268,1269,1270,1278,1279,1280,1281,3201,3205,3322,3323,5046,7012,7013,7014,7015,7937,1282])
use('W239',[1283]);use('R241',[1282,1283]);use('in-memory compile241',[1278,1279]);use('compile only241',[1280])
use('W241',[1286,1287,1288,1289,1290]);use('Rscan',[1291])
print('RC scope',len(cmds),'patches',sum('add' in c for c in cmds),'shell',sum('cmd' in c for c in cmds))
ck('shell exit other than zero',[c['seq'] for c in cmds if 'cmd' in c and c.get('exit')!=0],[])
for k in [1253,1260,1266,1268,1270,1284,1285]:
    p,pin=R[str(k)]
    note(p,'Rscan')
    raw=Path(p).read_bytes()
    ck('log '+str(k),sha(raw),pin)
    rows=raw.decode('utf-16' if raw.startswith(b'\xff\xfe') else 'utf-8-sig').splitlines()
    print('COUNTS',k,'lines',len(rows),'pairs',sum('observed=' in l and 'expected=' in l for l in rows))
    for n,l in enumerate(rows,1):
        if l.startswith(('06 exact','07 exact','07 predecessors','06 unresolved','07 open software','saved ','06 atomic','settle static','07 keeper','07 application','07 derived','07 no issuance','07 six fields','07 controller','07 base text','07 pending spec','07 scope','06 scope','06 imports','07 imports','06 modules/native','07 modules/native','07 runtime','DONE:','L 234 36 ','L 281 115 ','L 281 116 ','1276 24 ','1271 26 ')):
            print('OBS',k,n,l)
role={}
for i,(p,v) in R.items():
    i=int(i)
    if i in [5,1117,1252,1259,1265,1267,1269,1281,1291]:label='工具'
    elif i in [1210,1211,7012,7013,7014,7015,1249,1250,1253,1266]:label='前提 §0'
    elif i in [23,24,26,234,280,281,913,916,1215,1216,1271,1276,3323,4110,5046,6011,1260,1268]:label='前提 §1'
    elif i in [881,890,1181,1182,1183,1184,1235,1261,1262,1263,1264,1270,1278,1288,1289,1290]:label='前提 §2'
    elif i in [870,952,995,997,1122,1173,1185,1254,1255,1256,1257,1258,1279,1286,1287,3201,3205,3322,7937]:label='前提 §3'
    elif i in [1219,994,1280]:label='前提 §4'
    elif i in [1282,1283,1284,1285]:label='前提 §5'
    else:label='背景'
    role[key(p)]=label
out=['class\taccess\tfile']
for p,events in sorted(paths.items()):
    out.append(role.get(p,'手补')+'\t'+','.join(events)+'\t'+p)
out+=['工具\tRscan\t'+str(session)]
print('UNCLASSIFIED',sorted(set(paths)-set(role)))
print('PREMISES',len(out)-1)
with (D/'records/premises_30i.tsv').open('xb') as f:f.write(('\n'.join(out)+'\n').encode())
print('Scope excludes interpreter libraries, gate internals and operations 246 onward. Tail supplied in handoff.')
check()
