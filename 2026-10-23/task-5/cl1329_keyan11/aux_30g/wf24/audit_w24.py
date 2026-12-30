from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name+' bound',hashlib.sha256(b).hexdigest()==h,True)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "3295": [
  "cl958_reviewer_tools_v6/r3/commit_gate.py",
  "784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb"
 ],
 "3296": [
  "cl958_reviewer_tools_v6/r3/review_rules.py",
  "1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505"
 ],
 "3479": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/pages_j.js",
  "ce062d64553d196601fd1d8e482a0edc04ab4e174a18e28f71d366787d8c791d"
 ],
 "5117": [
  "cl1329_keyan11/aux_nd_28k_pass/HANDOFF_ONE_PASS_K.md",
  "174de5cf03d9abcbec5c83a5b077b5554be10ee0222b1678413ad44925d6f483"
 ],
 "5119": [
  "cl1329_keyan11/aux_nd_28k/HANDOFF_AUX_K.md",
  "bdee24b47dde9b3a257b2e7ed512529ae139b55e8fdceaacc21a0db0fb3744ec"
 ],
 "5390": [
  "cl_mainline_coord_resume_20261226/takeover/PARALLEL_PORTS_30D.md",
  "5ac34154d9ed0e189717122d6ef3ccf85102249b9043ca99eb94a915445249c4"
 ],
 "5391": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PARALLEL_PORTS_30D.txt",
  "3e3ee0cb95342d1a697f16ec08b93f393599748aedeafe167ed17fb991cc99bd"
 ],
 "5394": [
  "cl1329_keyan11/aux_30d/admin_d.py",
  "dc581ae04e3aee5bf857490df51819550652a85928333956a04479ff93ced11b"
 ],
 "5395": [
  "cl1329_keyan11/aux_30d/records/admin_d.txt",
  "75d3c227667f59d68927febc2776b257babc951f2d60ba5dde7c95f06fef90bc"
 ],
 "5403": [
  "cl1329_keyan11/aux_30d/forms_d.py",
  "0013138d06b450b2dd5654e8f4d0764f11655c892bfd2c855fb4f924ce21d788"
 ],
 "5404": [
  "cl1329_keyan11/aux_30d/records/forms_d.txt",
  "bb6c8d0a601ccc6272e6212dee1d7608172569ad5d05c2797cf9a7e37c20b046"
 ],
 "5405": [
  "cl1329_keyan11/aux_30d/map_d.py",
  "13815da6559c1b5d7f3f414f90e59c3aded3b73100593c67dd053fd20a611ddf"
 ],
 "5406": [
  "cl1329_keyan11/aux_30d/records/map_d.txt",
  "5cef55c4eebd886c09a74f9c60840438eba8daf22a3e32088c493ba70bd3373a"
 ],
 "5412": [
  "cl1329_keyan11/aux_30d/HANDOFF_D.md",
  "0f76c9ae0ae31433064b3e3567fb40553af45f771c70e8926b83f4e2ad15b48e"
 ],
 "5413": [
  "cl1329_keyan11/aux_30d/CLAIMS_HANDOFF_D.txt",
  "49586bcca1da87de2d74f9c04b0d48e202caf64fdfe26ae995391f53dd28c76a"
 ],
 "7012": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "7013": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "7706": [
  "cl_mainline_coord_resume_20261226/takeover/AUX_REAL_PORTS_29Q5.md",
  "3ea8123532f5cf9528d2010b80b9eefbd8d20db264bb5f6f20223a270d5370cf"
 ],
 "7707": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_AUX_REAL_PORTS_29Q5.txt",
  "25e936b5aa810aa01761ae56d266f2a6a748c5645c7022efad8402154c7b75fa"
 ],
 "7822": [
  "cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/HANDOFF_WF_Q5.md",
  "54662feae678def5e7a2fdf465eebceae7759a495eb97c227588482d37f1fead"
 ],
 "7823": [
  "cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/CLAIMS_HANDOFF_WF_Q5.txt",
  "6025d409997f06a9c678e0c8bfe4b1bcbb971d46f37b82a0c3ee656be23f91e1"
 ],
 "8275": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/HANDOFF_AB_Q7_r2.md",
  "bd51a318a296693c18ec722f212ca0d41aaa164be004626c0046837d16ce5936"
 ],
 "8276": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/CLAIMS_HANDOFF_AB_Q7_r2.txt",
  "e24bb25d19976c280aab9b014cb926caf2f9a958b47e4ab1ea40fc7f5d9b6002"
 ],
 "8281": [
  "cl_mainline_coord_resume_20261226/takeover/AUX_NEXT_29Q7.md",
  "9db761439fcf47f4a6c25e135e0c031294374426a0d6af38b0020c03a0c6ea41"
 ],
 "8282": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_AUX_NEXT_29Q7.txt",
  "cccb9a09dfe81d22c6432de0bebb1e795ddc8662a443af06ab4a6743c76aa658"
 ],
 "8283": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_A24_29M.md",
  "2215d352981dd56acc08794e5ec4203ce599861f6a221383a6ed15f87d016d27"
 ],
 "8284": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_A24_29M.txt",
  "48fbedf4fba0b85f6bf272e79822a31501813c034225a775cea36aa6e22ad7d4"
 ],
 "8285": [
  "cl_mainline_coord_resume_20261226/takeover/records/AUX_QUEUE_29Q8.tsv",
  "c25c3b6e7e03df20e8e85a5a2bde90356fa680f32f3c0c34a2f99ed071441d7d"
 ],
 "8618": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/run_ab_a24_29q.py",
  "acd36196dcbe4d69b2516a12ec582937820da3b0c5a66e76bdfa064591105e73"
 ],
 "8619": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/run_a24_joint_q5.py",
  "f4ad5ac80c72fbdf623309589c1412ed3d8ea795cb4940b584e59a6fbffb94e6"
 ],
 "8621": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/a24_custody_q7.py",
  "4bb6c35609f2acf1c7b155c207042e1dca0e78262b6412bfbf6d8187684bc33f"
 ],
 "8651": [
  "cl1329_keyan11/aux_29m_a24/HANDOFF_A24_M.md",
  "e9ed5cfb75d9502a4740c933949877f8c113f281cf3df546bf6155b579ff5cf3"
 ],
 "8652": [
  "cl1329_keyan11/aux_29m_a24/CLAIMS_HANDOFF_A24_M.txt",
  "01463685cfd687df74d4c5eba85b52d5ce6a5b1c6fa75e6a3b3c279ca4aa6a77"
 ],
 "8701": [
  "cl1329_keyan11/aux_29m_a24/a24_m.py",
  "ad0811a118e97030bc5a90d8bb6abd40abd9934eb6346adf2031dc7cf48e7702"
 ],
 "8702": [
  "cl1328_wf_origin/aux_29l_envelope/step_p/wf_a24_p.py",
  "59704c03cc865d0843e5198dd8de0dadf03585d3d6a6ecca47b62127ce8462c5"
 ],
 "8703": [
  "cl1328_wf_origin/aux_29l_envelope/step_p/step_q/join_wf_q.py",
  "db24cfe3cca1bb0c1e5f49a95d6988fe9b92150220e76a4601c446fe3486afe6"
 ],
 "8704": [
  "cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/wf_cells_q5.py",
  "9987e811c5689eacb412a8019cc63685cbf48626b85cabc1909611e78daf6f43"
 ],
 "8705": [
  "cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/LOCK_Q5.tsv",
  "6a1375b9db383c4c80842f787835dbf39859e7281547de04a8d019606dd80fc0"
 ],
 "8706": [
  "cl1329_keyan11/aux_29l_site/site_nd_v2.py",
  "2bd922c8dde0dc2af86d9ff6d24bfb37742456415c5a72a24eb477cfa74b4eb0"
 ],
 "8842": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/measured_wf_k.py",
  "42e76f7e2d332a869fcd42dccc12dea66d9589c89b4bcdd91c8185ddca308f78"
 ],
 "8843": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/worker_wf_k.py",
  "74247c4156e925360edb918fb63d37317b9647e2861e0a02447ad8def6a44577"
 ],
 "9000": [
  "cl_mainline_coord_resume_20261226/takeover/AUX_PRODUCE_30G.md",
  "5d172ca573dbc1c7c14170ffbf7a356df3fed799c2f9ec563368c926419157d2"
 ],
 "9001": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_AUX_PRODUCE_30G.txt",
  "2a5df3c665901e83827e9af412ed010c97eed5dc6beb7fed3c61b53d155bf008"
 ],
 "9018": [
  "cl1329_keyan11/aux_29l_site/records/HANDOFF_ND01.md",
  "1f8107ecc3b963399d1abdc319ce4eb4d8e6db0e67a46c28e186e357b443e96d"
 ],
 "9019": [
  "cl1329_keyan11/aux_29l_site/records/CLAIMS_HANDOFF_ND01.txt",
  "3392b579dd096a50c6cc60a591fbc7ac1ca4c38794a65e27835b6424d3fbec10"
 ],
 "9020": [
  "cl1329_keyan11/aux_29l_site/HANDOFF_AB01_29M.md",
  "73b64c5bfc107c5ea7b4e69a5152be2b12e1754aa21d749a6552b148e4ff19b8"
 ],
 "9021": [
  "cl1329_keyan11/aux_29l_site/CLAIMS_HANDOFF_AB01_29M.txt",
  "c84992ebdca9c3ce34e3809fa8ef857c5e7749089cb1830d1fedd38fda4f1006"
 ],
 "9022": [
  "cl1329_keyan11/aux_29l_site/HANDOFF_WF01_29M.md",
  "4f291f2b82116e410c31dcb8603f7c6b51c3d7038084a0eca961c329048e3ecd"
 ],
 "9023": [
  "cl1329_keyan11/aux_29l_site/CLAIMS_HANDOFF_WF01_29M.txt",
  "fdf62bf1ae13d2aa4e8d1a22bf479a2323c5d91c23a2e9bdc0e4ca7e63628955"
 ],
 "9028": [
  "cl1329_keyan11/four_tables_28g/job_g_wf.py",
  "7f1d2eb7a4dd5aad70de5739ae3b68f6d1e2d9ef2fcd4dce2b12a07ca7fbc97c"
 ],
 "9029": [
  "cl1329_keyan11/four_tables_28g/cells_g.py",
  "e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8"
 ],
 "9033": [
  "cl1329_keyan11/aux_30g/authority_g.py",
  "2bf166ff1ae99dfb739ff5bbc4ff11a85c1e1950782b924c810261212875a5e8"
 ],
 "9034": [
  "cl1329_keyan11/aux_30g/records/authority_g.txt",
  "1f2d7f45970be38416fd6388ba6b226c149bcf36b73b30c87ab7f62456359fa8"
 ],
 "9035": [
  "cl_mainline_coord_resume_20261226/takeover/EXECUTE_NDP_A25_A27_29L_r5.md",
  "3135757a1a085c55cac9e0648fe4323d72f668ca224db0af8980ee9cf70d7a51"
 ],
 "9036": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_EXECUTE_NDP_A25_A27_29L_r5.txt",
  "1677e628243dc046f7d04c97f75def9542f4e61f28f250e40a4ee6500fc7cbb6"
 ],
 "9037": [
  "cl_mainline_coord_resume_20261226/takeover/EXECUTE_AB_AUX_29M_r3.md",
  "690404ba7e54af3d63ca1e6a7b62c07944dab4c2e4e0fe87f59c344fed741232"
 ],
 "9038": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_EXECUTE_AB_AUX_29M_r3.txt",
  "16f27ffedaa39e6a0bf7b3f9127f2b6e333bffb995944c36171272f22a06b713"
 ],
 "9039": [
  "cl_mainline_coord_resume_20261226/takeover/EXECUTE_WF_AUX_29M.md",
  "9bc3b27d939df26a95d64a39c25e6908883661812c43549dbd9dfa40ebf9576e"
 ],
 "9040": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_EXECUTE_WF_AUX_29M.txt",
  "09f54f17445d4e225a55cc84a10d62f9af869a0914a5ec8e22d3b39071dffd9e"
 ],
 "9042": [
  "cl1328_wf_origin/aux_29l_envelope/site_wf01.py",
  "1de067d9a45b60fc680cc9f8c3720bbba7daa48ebabab7f7681f1812287f0303"
 ],
 "9043": [
  "cl1328_wf_origin/aux_29l/site_only/wf_site_l.py",
  "5ba2a6f2fe33ebab2c5c97909bfec1ff220b8709ab43d94fa259f96c66843008"
 ],
 "9047": [
  "cl1329_keyan11/aux_30g/edges_g.py",
  "3736fcd517b3f08ba21bff705a57c0928a5732833cc001ba73b62c243cd4883a"
 ],
 "9048": [
  "cl1329_keyan11/aux_30g/records/edges_g.txt",
  "fd3a5f0af8572d9dc2cdee748b04549614b3721b305614a482ac736a05185d7c"
 ],
 "9075": [
  "cl1329_keyan11/aux_30g/HANDOFF_30G.md",
  "9454234e40fac493d634f1a6d3c6d9744c4ea6758cd9dd11de0276d9412c3f77"
 ],
 "9076": [
  "cl1329_keyan11/aux_30g/CLAIMS_HANDOFF_30G.txt",
  "a9e86e0cffaeb74cd408a710540f9328cc5c40d9c58d8b227559493d3a057cba"
 ],
 "9200": [
  "cl1329_keyan11/aux_30g/wf24/zero_w24.py",
  "48a52d281ffd8999b7c27869fcb4aca1be2c057879514f10c8e08c5c39908f83"
 ],
 "9201": [
  "cl1329_keyan11/aux_30g/wf24/records/zero_w24.txt",
  "1c901242ac4e371d06f88508c67424d84a30f378e41d3d58f005f2c89e28323a"
 ],
 "9202": [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/wfledger/ledger.py",
  "8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a"
 ],
 "9203": [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/wfledger/history.py",
  "14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f"
 ],
 "9204": [
  "cl1328_wf_origin/aux_29l_envelope/step_p/HANDOFF_WF_A24_29P.md",
  "8763bfa11dcdb90f77cd5fa9c222a15196948e0f73118f28e01a57c3c3e8386f"
 ],
 "9205": [
  "cl1328_wf_origin/aux_29l_envelope/step_p/LIST_P.tsv",
  "5c4dc0062bd1d64307629d1e84ddd807293f78a88101f8b4922fc49710bfc9ff"
 ],
 "9206": [
  "cl1328_wf_origin/aux_29l_envelope/step_p/step_q/HANDOFF_WF_29Q.md",
  "0bf624b7fc7faa0ffae10cb0dbdeea969d7a90727d77e046fc17330f3fe4a147"
 ],
 "9207": [
  "cl_mainline_coord_resume_20261226/takeover/ORDER_SEPARATE_CELLS_29C.md",
  "017b2aa7378f5f0517b34a5918799eba59b5c274cbab0d2a78544041557340f0"
 ],
 "9208": [
  "cl1329_keyan11/aux_30g/wf24/origin_w24.py",
  "e23be25bb7170a2c9e1d7e21e32a1e012340d9e566d8f59314206d349452b7f8"
 ],
 "9209": [
  "cl1329_keyan11/aux_30g/wf24/records/origin_w24.txt",
  "f185dade5cd9c797ae8ad3d192159f74ce8075db0719627ff71a16c793686237"
 ],
 "9210": [
  "cl1328_wf_origin/aux_29l_envelope/step_p/CLAIMS_HANDOFF_WF_A24_29P.txt",
  "40faa54c2a599a55bc64d19a730423a64fe671ea0408e1737cc9c552b27a7e6c"
 ],
 "9211": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_SEPARATE_CELLS_29C.txt",
  "884d5953a5fa25b72305d58400f0291c3c33096e6f18b7e228dd5f6f7d66fc38"
 ],
 "9212": [
  "cl1328_wf_origin/aux_29l_envelope/step_p/step_q/CLAIMS_HANDOFF_WF_29Q.txt",
  "34060afa2c2774474a4b515ba32d3c7bea3337998f2cd7fe0c18b8c01f188136"
 ],
 "9213": [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/wfledger/storage.py",
  "3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65"
 ],
 "9214": [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/wfledger/adapter.py",
  "21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a"
 ],
 "9215": [
  "cl1328_wf_origin/p12_29h/anchor29h.py",
  "7e93391968e9fe3695081820ae207848de29f005e1b6dd8f4f76857b80c8eb4a"
 ],
 "9216": [
  "cl1328_wf_origin/p12_29h/wire29h.py",
  "b382422f40fe5c7412f467861f8bad19a5566bc87201fc6acc067c0a6fa8853d"
 ],
 "9217": [
  "cl1329_keyan11/deep_1225/deep_02.py",
  "72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"
 ],
 "9218": [
  "cl1328_wf_origin/aux_29l/site_only/HANDOFF_WF_SITE_29L.md",
  "35311f605011ff803f10e6a94e151e69e98a83d9b1b8113ffb13a9b89abca583"
 ],
 "9219": [
  "cl1328_wf_origin/aux_29l_envelope/HANDOFF_WF01_ENVELOPE.md",
  "0f86f6fdac5abb669838958e11adfbb13480d7b2516844067750c35f4c54a870"
 ],
 "9220": [
  "cl1329_keyan11/b2_1226/b2_item4b_01.py",
  "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
 ],
 "9221": [
  "cl1329_keyan11/four_tables_28g/cells_g.py",
  "e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8"
 ],
 "9222": [
  "cl1329_keyan11/b2_1226/null_core.py",
  "0cdba311b797362a43d70110a53c72cf0468a1aaecf999078e4c6a4380b3ebe6"
 ],
 "9223": [
  "cl1329_keyan11/aux_nd_28j/menu_j.py",
  "17f9857c05ecc3365e583967a4f02e6e919bfa9dcd122ca3079189fb4b6f9245"
 ],
 "9224": [
  "cl1329_keyan11/aux_30g/wf24/source_w24.py",
  "a30b3559bc4541f063eff5905a0c4e1aa65492615cf7e10e0e4c38a00708bd28"
 ],
 "9225": [
  "cl1329_keyan11/aux_30g/wf24/records/source_w24.txt",
  "89fadfe6b9cb2fb9b00739b6dba1eb37a90d5ae3a53904cedbacd52ed1dfe3bf"
 ],
 "9226": [
  "cl1329_keyan11/aux_30g/wf24/print_ids_w24.py",
  "1fabdaf8e09fd4c6f7babe09d73590b536051b058930f84256c97fb2aa386347"
 ],
 "9227": [
  "cl1329_keyan11/aux_30g/wf24/records/print_ids_w24.txt",
  "014dead82090907d9bbec05c76548f0e36d7f4b62a1c0b2b9036e1d566d87d94"
 ],
 "9228": [
  "cl1329_keyan11/aux_30g/wf24/ids_w24.diff",
  "17f2987c5ddbf1bf752f063a502ff9c35c4e2ceaf64ca9619381829a6ff54b21"
 ],
 "9229": [
  "cl1329_keyan11/aux_30g/wf24/ids_w24.py",
  "05e5810966fcf062891d1cb654849a87c2a035de80da01e0156ae17d77da5140"
 ],
 "9230": [
  "cl1329_keyan11/aux_30g/wf24/records/ids_w24.txt",
  "bacb0d7e635e77b5045c918083e39f8683aa0ef498dd8097ef1679124bafc981"
 ],
 "9231": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/custody_i.py",
  "771c4273f6e1fb41dbd95d15306e0f689e5b458aba846beb98b173926fbaa7d6"
 ],
 "9232": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/next/owner_next_r2.py",
  "c55c529788c4d52638dc1a7d188ab50b1a9f3b5943e4458e976c21778b650ba8"
 ],
 "9233": [
  "cl1328_wf_origin/aux_29l/site_only/CLAIMS_HANDOFF_WF_SITE_29L.txt",
  "91403f6297db2c73a24db568b84564b339c0c299cab93ec78b2bae313f158bf3"
 ],
 "9234": [
  "cl1328_wf_origin/aux_29l_envelope/CLAIMS_HANDOFF_WF01_ENVELOPE.txt",
  "9f754509990ced608c83b77823baca82f62b0921fc8cd2917a9f935f3bdcaa1f"
 ],
 "9235": [
  "cl1328_wf_origin/aux_29l/site_only/writer_l.py",
  "f5c06c964df9e08ca71344e54da950c06898182eb2ac83d286f8493ffd4bc11c"
 ],
 "9236": [
  "cl1328_wf_origin/aux_29l/site_only/trace_l.py",
  "0b595301dd5dc6257f796249f5d4ffc0f0e41741cfd98f63d701591f4f6198f7"
 ],
 "9237": [
  "cl1328_wf_origin/aux_29l/site_only/pointer_l.py",
  "d844e2f2640ebf190d5c9d633918e6a14dc8ab8f06431b9c37ca4026b416e0b2"
 ],
 "9238": [
  "cl1329_keyan11/aux_30g/wf24/loans_w24.py",
  "539ff2f59efa3bebad85b43e37e4ad99877e093fb2e76c104b1bef2b5f6a9389"
 ],
 "9239": [
  "cl1329_keyan11/aux_30g/wf24/loans_pre.diff",
  "bfd2f13c2abe4635b2036aa0b5e080fc0e00feda5900e3feb09ba2e494822eb9"
 ],
 "9240": [
  "cl1329_keyan11/aux_30g/wf24/loans_w24b.py",
  "dedf44b7bcb07f0c15961f2836fc1c54d1137b58fb7111244ae7c72d0f4ee3e2"
 ],
 "9241": [
  "cl1329_keyan11/aux_30g/wf24/records/loans_w24b.txt",
  "17049d9da1c05d24165266ba10020f277d4c9d32ad57ad8a6ad1e7e0013fd4c5"
 ],
 "9242": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/step_30g/a24_live/AUTHORITY_AB_A24_30G_FORMAT.md",
  "d7d86a416e83b30ee883f8a4df95947a9477dadd5460634fad142f70a49f70b4"
 ],
 "9243": [
  "cl1329_keyan11/aux_30g/wf24/axis_format24.py",
  "e26d76daa925f529295488d72eb9b6bde08ebdefe8800bd63daac82831b395b8"
 ],
 "9244": [
  "cl1329_keyan11/aux_30g/wf24/records/axis_format24.txt",
  "42618eb544c0089a2e6e1054b495c5b6a7f5aa4a42b9887fc08b195b11e0d666"
 ],
 "9245": [
  "cl1328_wf_origin/aux_29l/site_only/records/writer_l.txt",
  "e143bfa6eea79d4ec97e5ce238e1b930ebc7b367ee705a3d79b1a8e64f1014b7"
 ],
 "9246": [
  "cl1328_wf_origin/aux_29l/site_only/records/trace_l.txt",
  "39bd940436474024c08fde4a19bd7271783bef7a87ab29757a8affc4604c25a8"
 ],
 "9247": [
  "cl1328_wf_origin/aux_29l/site_only/records/pointer_l.txt",
  "94dfada86f4b3b3db264edfabf8fcf4e15ea52ad7ea8abb2c4d570ce35e24209"
 ],
 "9248": [
  "cl1329_keyan11/aux_30g/wf24/holders_w24.py",
  "cbe76d5fa8fa89ee004c4b6db6eea77c1b8bb39346b76da16f0d39558aa05157"
 ],
 "9249": [
  "cl1329_keyan11/aux_30g/wf24/records/holders_w24.txt",
  "f1585490e11a5e4fd48c91728fa5061d5d2f75157f5c5c155625aead99a83624"
 ],
 "9250": [
  "cl1329_keyan11/aux_30g/wf24/gate_w24.py",
  "1b84771941c55b53f08ba142e2917b3206a379d461bbad6bb67305ad1b5250ee"
 ],
 "9251": [
  "cl1329_keyan11/aux_30g/wf24/records/session_w24.json",
  "ffc983c7a91dab649f9745305315b20e3c471f483a58df6e4c4538c914ffa981"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])
import json,re
rec=json.loads('\n'.join(raw(9251)))
ck('self thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',rec['turns'],['01a2c512-5b82-7d80-a385-79dd5261c665'])
ck('collector',rec['collector'],dict(before=ref['3479'][1],after=ref['3479'][1]))
p=rec['pages']
ck('oldest',p[-1]['more'],None)
ck('joins',all(x['more']==y['q']['itemCursor'] for x,y in zip(p,p[1:])),True)
ck('turn binding',all(x['tid']==rec['turns'][0] for x in p),True)
items=[it for page in p[::-1] for it in page['items'] if it['type'] in ('commandExecution','fileChange')]
ck('unique events',len(set(x['id'] for x in items)),len(items))
ck('full event ordinal',len(items),185)
ck('prior tasks metadata only',all(set(it)=={'type','id'} for it in items[:139]),True)
items=items[139:]
ck('current task starts at directory creation','wf24/records' in items[0]['command'] and 'New-Item' in items[0]['command'],True)
ck('collector endpoint','pages_j.js' in items[-1]['command'],True)
print('source',rec['source'],'pages',len(p),'scope 140 to',139+len(items))
rx=r'(?i)(?<![\w.-])(?:rm|unlink|del|erase|rmdir|rd|mv|ren|kill|format|scp|sftp|ssh|netsh|ssh_log\.py|sudo|curl|wget|rsync|robocopy|taskkill|wsl|Start-Job|Copy-Item|Set-Acl|Set-Item|Stop-Job|Clear-Item|Remove-ItemProperty|Remove-Item|Rename-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|Start-Process|Invoke-WebRequest|Invoke-RestMethod|Invoke-Command|git\s+(?:clean|reset|push|checkout|restore))(?![\w.-])'
opened=set()
rc=[]; other=[]; bad=[]; edits=cmds=0
for i,it in enumerate(items,140):
    if it['type']=='fileChange':
        for change in it['changes']:
            edits+=1
            name=Path(change['path'])
            kind=change['kind']['type']
            if kind!='add' or it['status']!='completed' or not any(name==T/path for path,_ in ref.values()):other.append((i,kind))
            print('patch',i,it['id'],kind,it['status'],name.relative_to(T))
            opened.add(name.name)
        continue
    cmds+=1
    cmd=it['command'].split(' -Command ',1)[-1]
    matches=re.findall(rx,cmd)
    if matches:bad.append((i,matches))
    if it['exitCode']!=0 or it['status']!='completed':rc.append([i,it['exitCode']])
    if 'Out-File' in cmd and ('-NoClobber' not in cmd or 'records/' not in cmd):other.append((i,'output'))
    hits=sorted(set(re.findall(r'[\w./-]+\.(?:txt|py|md|js|json|sh|tsv|diff)\b',cmd)))
    opened.update(Path(z).name for z in hits)
    print('cmd',i,it['id'],it['exitCode'],hits,matches)
print('scanner totals',cmds,'commands',edits,'additions','expected local only')
print('nonzero indices',rc)
ck('A24 command errors',rc,[])
ck('destructive or external matches',bad,[])
ck('other patch or unguarded output',other,[])
print('unmapped tokens',sorted(opened-{Path(x[0]).name for x in ref.values()}-{'SKILL.md'}))
print('not covered: V8 and program internals, nested processes, post-capture tail; see manual supplement. No other sessions.')
out=['id\trole\tsource\tpath\tsha_or_ref']
def put(k,role,origin,path,h):
    out.append('\t'.join((str(k),role,origin,str(path),str(h))))


ck('this handover only',(len(p),len(items),cmds,edits),(4,46,34,12))
for i,j in [(9201,9200),(9209,9208),(9225,9224),(9227,9226),(9230,9229),(9241,9240),(9244,9243),(9249,9248)]:
    lines=raw(i)
    h=ref[str(j)][1]
    ck('before '+str(i),lines[0],'before observed '+h+' expected '+h)
    ck('after '+str(i),lines[-2],'after observed '+h+' expected '+h)
    ck('archive exit '+str(i),lines[-1],'exit observed 0 expected 0')
    ck('one invocation '+str(j),sum(('python -B -X utf8 '+Path(ref[str(j)][0]).name+' ') in it.get('command','') for it in items),1)
for k,(path,h) in ref.items():
    i=int(k)
    if i in (3479,3295,3296,9200,9208,9224,9226,9229,9238,9240,9243,9248,9250,5394,5403,5405,9033,9047):
        role='工具'
    elif i in (5390,5391,7012,7013,8281,8282,8283,8284,8285,9000,9001,9075,9076,9201,9207,9211):role='前提 R1'
    elif i in (5412,5413,5395,5404,5406,8275,8276,8618,8619,8621,8706,9018,9019,9020,9021,9034,9035,9036,9037,9038,9048,9242,9244):
        role='前提 R3'
    elif i in (9227,9228,9230,9239,9251):role='前提 R4'
    elif i in (7822,7823,8651,8652,8701,8702,8703,8704,8705,9022,9023,9028,9039,9040,9042,9043) or 9202<=i<=9249:
        role='前提 R2'
    else:role='背景'
    if i>=9200 and path.startswith('cl1329_keyan11/aux_30g/wf24/'):origin='current local item'
    elif i in (5394,5395,5403,5404,5405,5406,8275,8276,8618,8619,8621,8706,9018,9019,9020,9021,9033,9034,9035,9036,9037,9038,9047,9048):
        origin='already held references via earlier administrative notes only, no new AB lookup'
    else:origin='ordinary program, original handoff or named authority'
    put(k,role,origin,path,h)
for line in raw(9201):
    if line.startswith('version '):
        _,name,sha=line.split()
        put(name,'前提 R1','07 verified against release','skills/'+name+'/SKILL.md',sha)
for name,role in [('audit_w24.py','工具'),('records/audit_w24.txt','前提 R4'),('records/premises_w24.tsv','前提 R4'),('HANDOFF_W24.md','背景'),('CLAIMS_HANDOFF_W24.txt','工具'),('records/gate_w24.txt','工具')]:
    put('tail',role,'post-capture supplement',(D/name).relative_to(T),'see handoff or adjacent receipt')
put('order','前提 R1','current delegation','A24 WF software loan and AB administrative axis reference','no issuance or real input access')
put('runtime','工具','local','Python, PowerShell, JS, bound commit gate','no SSH')
q=R/'premises_w24.tsv'
with q.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(q.read_bytes()).hexdigest())
print('Supplement: post-hash of collector, local snapshot, audit, handoff and validation. No site action.')
print('RESULT: PASS')
