from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[7]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "13": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "116": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main.py",
  "267040b9982aa3a2ed48eb5225f96023666e97c41abd241f13a9a7b59d922d6e"
 ],
 "1611": [
  "cl1329_keyan11/b2_1226/b2_item4b_01.py",
  "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
 ],
 "1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "2062": [
  "cl1329_keyan11/b2_1226/pc_fields_four_1227/HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.md",
  "23da35626dcd41920df14ec2052b0f61e5c3b3fa3c02339c3fe3b5dffd61f358"
 ],
 "3234": [
  "cl1329_keyan11/primary_29a/p12_29h/CONTRACT_P12_29H.md",
  "9c3cc4afb200d7ad3a3cbc116c3542cc02dc19796b7bc67e122e2c0f8aa24b4c"
 ],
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
 "4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "4106": [
  "cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/f029.py",
  "1cbc510b4dafeef45146ddb0c8e95be69d228bb5d86a25155379e7acc17bb7b9"
 ],
 "4107": [
  "cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/r2/job29r2.py",
  "a89ac8a4119869e1bea592762c6433ada5a44c35d1f0972c490b504889e0d5e6"
 ],
 "4110": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/ndp_m.py",
  "16480e6dcec13cbf5f716c399af717bc849b70c280cc03f18335716bf67ee6d3"
 ],
 "4112": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/primitives.py",
  "dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb"
 ],
 "4113": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/r9_input.py",
  "421a4f0aa5c289ec986d30042499175318fc477be4772bec3e84834495271fdb"
 ],
 "4115": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/worlds_i.py",
  "86b142b20631eb9e070728ebeb2b745f18a0d0ab5f37436f371bbd373e89de2a"
 ],
 "4120": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py",
  "6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b"
 ],
 "4130": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/dense_m.py",
  "321e4e9f39f56277e6257879ef34fb59b58f156c53a6a0c1cef950ef67cbe422"
 ],
 "4140": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1084_g/candidate/reader_r2.py",
  "520f92d4f31bf653d0872ed0b2630c73815e634de444cbfebb7ae8f64d48ca5e"
 ],
 "4175": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r3/fit_n_r3.py",
  "e7494f82a46ad9b74e974c3d9485aee62cf7fae867b0a8a9fad2f85d9e4e9f3a"
 ],
 "4178": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r3/records/verify_n_r3.txt",
  "2f9bb517990e8056c7372428a7c851333a7ab9d8aeb417f5420581ac13530110"
 ],
 "4311": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/joint_budget.py",
  "7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6"
 ],
 "4317": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/records/verify_runtime.txt",
  "d80aa2ff1f60741790ea0e4bcb52ef1df1a4540eba52b8499caf6e5cd6670031"
 ],
 "4400": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_SIGN_AND_ENGINE_29N.md",
  "201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52"
 ],
 "4401": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt",
  "84b9e8ad8241c6cc71c7659f7a8e21b98cb55f9983bf3117d950b93b878a50a9"
 ],
 "4402": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/zero_engine.py",
  "17021ec46eb6847a871274396d6285dfcdeec6325834e28f54754a09b24f5218"
 ],
 "4403": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/records/zero_engine.txt",
  "d4a32ad41979d048f80a03cb1366135fcc56438fddfcda2883829a0d87dcaa24"
 ],
 "4404": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/basis_engine.py",
  "0f5554fea7fa3c4f9850cc1092f4f6a61187e4c71f6fe80584c80c6e8de21518"
 ],
 "4405": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/records/basis_engine.txt",
  "a452000dbe374ec8347b624ac95bd495f6ae5308ff268ece169aeff0ade72616"
 ],
 "4406": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/runtime_n/runtime_n.py",
  "b4fa356a10fa485c45f35e4a19b8a52cdb99016fcb97e746e981a0ce6151d664"
 ],
 "4407": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/joint_n/teacher_r3/single_r3.py",
  "cbeded58a8fdc023edbd29bb668af3f5d492fd665d5f2763a743091753b9ead9"
 ],
 "4408": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/joint_n/fit_r3/meter_r3.py",
  "9f49c6ef2a0ba92546cf4d243bcc2353ce09abd378fa532db34ddcf13613f4c8"
 ],
 "4409": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/axis_engine.py",
  "530c376f536deffcdc0e8338c2cf0afa1637293a4c0acea064ab86d44216ddfa"
 ],
 "4410": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/records/axis_engine.txt",
  "d9fcc866e596ca1080bbe3a61ecb39f174cb21082547c95fff5fabe3de624b30"
 ],
 "4411": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md",
  "e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd"
 ],
 "4412": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/ADDITION_SCOPE.txt",
  "6fcd24d5c7b64418e3d257494888c3ea8aa34aa2e6bec6257256ccb5dc91209a"
 ],
 "4413": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/contract_engine.py",
  "1870bc9c6060e4b0c6198cfdd74bc9ae139817992e981f306a75c82a35cc4151"
 ],
 "4414": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/records/contract_engine.txt",
  "b94b4bd179001e683a5d1f17e85b60fc83feabe290e0d9ae9fd382a73db624cd"
 ],
 "4415": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/OWNER_BOUNDARY.txt",
  "8fe76b20bd9ce1324542f6442bb4c9c1fb23285ab4183340ce3ee754c3ab4b11"
 ],
 "4416": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/foreground_n.py",
  "a8e4d379dee8c917ee2fa684c3c5a690344a0616f99153b336440d4d4b493ef4"
 ],
 "4417": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/RECEIPT_SCOPE.txt",
  "ffad8a9ad6ee12aafba6f894d4b9b48585e39f2386562ae336d2d0678b50770e"
 ],
 "4418": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/foreground_29n.py",
  "ac586a02ae007b992277673645a4faa110a360d4b79fffe7f7b2c09ac5fd3164"
 ],
 "4419": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/verify_engine.py",
  "c42b4993bfa4b8ce1eff16dcc0e92c4c86972e9be2e1487cd751ac0ffbeb2b08"
 ],
 "4420": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/gate_engine.py",
  "685c357b4bbab27dea73b905914e567a241593f8819c375c024e48f176043f61"
 ],
 "4421": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/PLAN_ENGINE.md",
  "7b1e926dd7e8b560cbc762ac544cbf63d058dec6f0f6f16173a00ec63b37cc8d"
 ],
 "4422": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/CLAIMS_PLAN_ENGINE.txt",
  "4928a8e3239588a9ecb1cd6d38505dbd613f928e045b4eb68fc58c3a3238d4e3"
 ],
 "4423": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/records/gate_plan_engine.txt",
  "61384e688090cb1099355f33beb5ef7aef7c08793170dda8409e3d8b65469057"
 ],
 "4424": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/records/verify_engine.txt",
  "687c9ab63d96e22595af4f43fecc592e172818d4b004e747dcc650da98333f31"
 ],
 "4426": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/records/session_engine.json",
  "bf00a2c7a69fc70b3ba5b59a648eae12a3c3c65a70f2b0539299f866272f32f6"
 ],
 "4430": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/diag_usage.py",
  "9d924cd016da1754cbddced339293e55bf67e0c992cfbea7be53d5c495d969c1"
 ],
 "4431": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/records/diag_usage.txt",
  "d63d12ad0235d4a339a46e35281d00d8540f2f7eb2885b5888aa6eac9c03391d"
 ],
 "4450": [
  "cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md",
  "60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945"
 ],
 "4451": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_BUDGET_29N.txt",
  "f0edb78049d8f814f3232a89759ac1cbbef25aff7ce50bf19d85ddb6622bd3c7"
 ],
 "4452": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/zero_budget_n.py",
  "43b10f951735d135c11428f9f1229873913a7e6d2ddfb6f63d8a458f2c93cb0d"
 ],
 "4453": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/records/zero_budget_n.txt",
  "dbfc39b6590b7e843545c9c9ef8bf36f08c71edd28ececc6778f951b418b7b76"
 ],
 "4454": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/basis_budget_n.py",
  "35edc9b3f36208e691ee9c94572bbf16d26b1d3a89520bf252abc6b15992d078"
 ],
 "4455": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/records/basis_budget_n.txt",
  "bc9d8b3bbc3e8a35f405258a6c67762376398d1e29f30edc08dccb4b10ff5487"
 ],
 "4456": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/ready_n/batch_n.py",
  "686ad7b9818ed743164454a471dcef7eeeb22c92c96e4da107fa88701edc7d36"
 ],
 "4457": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/BUDGET_INCREMENT.txt",
  "383bf4a0b68998966a450434590f609d251f70ab855909aa34ffc9fa04f4a476"
 ],
 "4458": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/run_approved.py",
  "4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66"
 ],
 "4459": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/verify_budget_entry.py",
  "31915aa0bc6914016f3b3ea78f39fbfc9f8cb5525bba669c779890dfd3971950"
 ],
 "4513": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py",
  "ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e"
 ],
 "4667": [
  "cl1329_keyan11/primary_29a/p12_29h/meter_h.py",
  "d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce"
 ],
 "4774": [
  "cl_mainline_coord_resume_20261226/takeover/abmeter29k/r5/foreground.sh",
  "c46ca527c2f4e19fafdaa1f68d92e289cdb75cf6cf4866e86f0b35aba9aab17b"
 ],
 "4835": [
  "cl_mainline_coord_resume_20261226/takeover/wfmeter29k/start.sh",
  "d76ad68ffa4339b36f46a7322e21da40f9a6716e5fe5a2ee7ba3174892b225ba"
 ],
 "5012": [
  "cl_mainline_coord_resume_20261226/takeover/P12_ACTIVE_29K_r2.md",
  "3e837531e82324b859b26488758fee0a42ba4e9cdfd7afb26a66ebf9637887af"
 ],
 "5650": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/HANDOFF_NDP_P12_29M.md",
  "99aac36bb0cdda158c9417a7cfb7370dde9159b729ce1037f6b0a26726ca2498"
 ],
 "5800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
 ],
 "5806": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29N.md",
  "c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"
 ],
 "5922": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/link_n.py",
  "ef0749866de3ff83cbaedb4bce24f5d8e10c87f226d7a5d2fa2b9afd495c13cf"
 ],
 "5978": [
  "cl_mainline_coord_resume_20261226/takeover/P12_FIT_AND_DEV08_ISSUER_29N.md",
  "2752c656cf4b00577b9e44a2e8f5bfe84d83b6382d2c2fe2c1bc5f8ac4edc853"
 ],
 "6044": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/joint_n/fit_r3/REQUEST_P12_DENSE_29N_R3.json",
  "d522a3933d77409869edd3532dff279e826abf901c5b14f224d5c2dbdf7f231c"
 ],
 "6045": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/fit_join/HANDOFF_FIT.md",
  "d691f179286ea36126153b45deb2762e5e49140736ea48f28345b57035595696"
 ],
 "6046": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/fit_join/CLAIMS_HANDOFF_FIT.txt",
  "d66b9073b191d7418172456db7f06fc89a9493efffc0008183659906e1437086"
 ],
 "6054": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/joint_n/teacher_r3/RUN_REQUEST.md",
  "7aaa6cd9256561af1c218f62b34accbe0b8de72fe39da4743e11374d05315659"
 ],
 "6071": [
  "cl_mainline_coord_resume_20261226/takeover/P12_JOINT_RUNTIME_29N.md",
  "d11f0eb5c638e27e96d554e89479dcf817c49edf630da1e8b2fd967041caeda9"
 ],
 "6086": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/joint_n/fit_r3/env02/records/accept.post",
  "a346f8a27829d4c894887b75daee1638e4d3ad2a97bb1290ef8104f7b7abe4cd"
 ],
 "6087": [
  "cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/HANDOFF_F029_29M.md",
  "dd92ad30a369040fe1030e9f5993740f61a0734b37698134d33784cb24faeffd"
 ],
 "6088": [
  "cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/CLAIMS_HANDOFF_F029_29M.txt",
  "0edd7bb814c20d0042f0840275de819d55a4e41421a4d05c3295aa220f6bddb8"
 ],
 "6137": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/HANDOFF_RUNTIME.md",
  "783912e2d5ac3926ae669cbcd544d015a16981f6af331976b061c116280513d9"
 ],
 "6138": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/CLAIMS_HANDOFF_RUNTIME.txt",
  "e662fb0130adfec5c2f4cabf70797c0c17b96bd88db8fb1c8abb5963806ca3d6"
 ],
 "6139": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/capacity_29n.sh",
  "1b524cce5f8703ef36f9a1a318ebb16c85717a8501a210a6cf2529172c40f4ad"
 ],
 "6140": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/runtime_n/HANDOFF_RUNTIME_N.md",
  "8bbf1826c9aa55429926132c484f8b7c7bb589d960f5d92810cdb2d3f36fb18a"
 ],
 "6141": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/runtime_n/CLAIMS_HANDOFF_RUNTIME_N.txt",
  "9e27405a405ea408f3c9a1d9fd199a3ca08c72f42f68153fc89fdfb43ba3e9cc"
 ],
 "6148": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_SIGN_AND_ENGINE_29N.md",
  "201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52"
 ],
 "6149": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt",
  "84b9e8ad8241c6cc71c7659f7a8e21b98cb55f9983bf3117d950b93b878a50a9"
 ],
 "6172": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md",
  "e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd"
 ],
 "6174": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/ready_n/REQUEST_DENSE_BATCH_29N.json",
  "3a54cabb2e8a8c0616353948cffd577854caede98294778f03fbe5039b871d4d"
 ],
 "6195": [
  "cl_mainline_coord_resume_20261226/takeover/records/resource_and_schedule_29n.txt",
  "e96545e48b8e71af56864087b8fb9b2918d55db2108bf510900a6d3b052f0379"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import ast,json,re
rec=json.loads('\n'.join(raw(4426)))
ck('self thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',rec['turns'],['01a2c04e-2753-7d23-93e5-d0a228a14ac4'])
ck('collector',rec['collector'],dict(before=ref['3479'][1],after=ref['3479'][1]))
p=rec['pages']
ck('oldest',p[-1]['more'],None)
ck('joins',all(x['more']==y['q']['itemCursor'] for x,y in zip(p,p[1:])),True)
ck('turn binding',all(x['tid']==rec['turns'][0] for x in p),True)
all_items=[it for page in p[::-1] for it in page['items'] if it['type'] in ('commandExecution','fileChange')]
ck('unique events',len(set(x['id'] for x in all_items)),len(all_items))
ranges=[[1,74]]
print('source',rec['source'],'pages',len(p),'scope (1-based inclusive)',ranges)
rx=r'(?i)(?<![\w.-])(?:rm|unlink|del|erase|rmdir|rd|mv|ren|kill|format|scp|sftp|ssh|netsh|ssh_log\.py|sudo|curl|wget|rsync|robocopy|taskkill|wsl|Start-Job|Copy-Item|Set-Acl|Set-Item|Stop-Job|Clear-Item|Remove-ItemProperty|Remove-Item|Rename-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|Start-Process|Invoke-WebRequest|Invoke-RestMethod|Invoke-Command|git\s+(?:clean|reset|push|checkout|restore))(?![\w.-])'
opened=set()
rc=[]; other=[]; bad=[]; edits=cmds=0
for i,it in enumerate(all_items,1):
    if not any(start<=i<=(stop or len(all_items)) for start,stop in ranges):continue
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
ck('observed prior raw nonzero commands by index',rc,[[69,1]])
ck('destructive or external matches',bad,[])
ck('other patch or unguarded output',other,[])
print('unmapped tokens',sorted(opened-{Path(x[0]).name for x in ref.values()}-{'SKILL.md'}))
print('not covered: V8 and program internals, nested processes, post-capture tail; see manual supplement. No other sessions.')
out=['id\trole\tsource\tpath\tsha_or_ref']
def put(k,role,origin,path,h):
    out.append('\t'.join((str(k),role,origin,str(path),str(h))))

ck('session events',len(all_items),74)
ck('nonzero identity','python -B -X utf8 verify_engine.py ' in all_items[68]['command'],True)
for k,(path,h) in ref.items():
    i=int(k)
    if i in (3295,3296,3479,4402,4404,4409,4413,4420,4430,4452,4454):role='工具'
    elif i in (13,27,1800,4038,5800,5806,5978,6071,4400,4401,4403,4405,4411,4414,4450,4451,4453,4455,6195):role='前提 R1'
    elif i in (6148,6149,6172,4416,4317,2062,3234,5650,4110,4112,4113,4140,4115,6044,4178,6086,6087,6088):role='背景'
    elif i==4426:role='前提 R4'
    elif i in (4412,4415,4417,4419,4421,4422,4423,4424,4431,4457,4459):role='前提 R3'
    else:role='前提 R2'
    put(k,role,'event or patch' if Path(path).name in opened else 'bound software or premise',path,h)
    if i in (3295,3296,3479) or 4400<=i<4460:raw(i)
pair(T/ref['4421'][0],ref['4421'][1],ref['4422'][1])
for line in raw(27):
    if line.strip():
        name,h=line.split()
        if name in ('research-core','research-analysis'):
            put('07','前提 R1','release','C:/Users/12254/.codex/skills/'+name+'/SKILL.md',h)
for k in ('reserved','began','hold'):
    p=R/'pc_NDPNet'/(k+'.json')
    line,=[s for s in raw(4431) if s.startswith('artificial '+p.name+' ')]
    h=line.split()[2]
    read(p,h)
    put(k,'前提 R3','artificial only',p.relative_to(T),h)
for line in raw(4410):
    if line.startswith('exact name only '):
        put('location','背景','exact file name only',line.split('only ')[1].split(' False')[0],'candidate path, actual contract at C4411')
for name,kind in [('audit_stop_engine.py','工具'),('records/audit_stop_engine.txt','前提 R4'),('records/premises_stop_engine.tsv','前提 R4'),('STOP_ENGINE.md','背景'),('CLAIMS_STOP_ENGINE.txt','工具'),('records/gate_stop_engine.txt','工具')]:
    put('tail',kind,'local only after capture',(D/name).relative_to(T),'see handoff or receipt')
q=R/'premises_stop_engine.tsv'
with q.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(q.read_bytes()).hexdigest())
print('RESULT: PASS')
