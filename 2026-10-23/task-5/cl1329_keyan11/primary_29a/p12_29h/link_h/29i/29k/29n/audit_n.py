from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[6]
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
 "119": [
  "cl1329_keyan11/deep_1225/deep_02.py",
  "72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"
 ],
 "1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "3223": [
  "cl1328_wf_origin/p12_29h/fit_h/choose_h.py",
  "e3fb02498a43adce10c34e4521acaf30537f11f8fbfc3f87a252839e924d7d28"
 ],
 "3231": [
  "cl1329_keyan11/primary_29a/p12_29h/meter_h.py",
  "d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce"
 ],
 "3232": [
  "cl1329_keyan11/primary_29a/p12_29h/paired_h.py",
  "27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b"
 ],
 "3233": [
  "cl1329_keyan11/primary_29a/block_29g/blocks_29g.py",
  "f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4"
 ],
 "3237": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/student28c.py",
  "e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca"
 ],
 "3242": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/autobot_fit_h.py",
  "b0d6405338eaa225d6f9c94584ba22aad86311fba32730674b5ea5daf90e1a49"
 ],
 "3243": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/original_math.py",
  "f1efcd2ee9fc85b5c9091179686e0a2f4e83ebb13fa5d6793b76116ea116e717"
 ],
 "3247": [
  "cl1329_keyan11/primary_29a/p12_bridge.py",
  "d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d"
 ],
 "3260": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/chain_i.py",
  "91026305205d4f1fe458332b9da1985035d5e1870948fba9b40511cdcdf76949"
 ],
 "3295": [
  "cl958_reviewer_tools_v6/r3/commit_gate.py",
  "784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb"
 ],
 "3296": [
  "cl958_reviewer_tools_v6/r3/review_rules.py",
  "1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505"
 ],
 "3308": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/autobot_actions_29i.py",
  "96b31e4d3e78b380c98e68c8386c9c937c91ac057f3bd6ab97263b5f962af2b0"
 ],
 "3312": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/port_i.py",
  "327040f12837c77ba4f56154c6d0945e01831bc08646522fe49332e8e27ed98c"
 ],
 "3313": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/original_selection.py",
  "cf165c9e143ced55fa2ecada535bcbb35ab85309ac196a5f772e645bb8556bb2"
 ],
 "3473": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/training_j.py",
  "ae5ff76960defea2eba8bfb6a6a80561ddc87badcd1b6dd3a59293960dee4dde"
 ],
 "3479": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/pages_j.js",
  "ce062d64553d196601fd1d8e482a0edc04ab4e174a18e28f71d366787d8c791d"
 ],
 "3483": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/packet_fields_j.py",
  "7f0c7291d1697621e5db6f1c19267ea63cd415e1cab0d0cf005021d637b54219"
 ],
 "3484": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/ledger_fields_j.py",
  "0ce46d6d774e7a65616c31216834ee89346104037bdd7a6e49219a560759aae1"
 ],
 "3840": [
  "cl1329_keyan11/primary_29a/P12_INPUTS_29A.md",
  "10e9c5bf9da9fc44602617bacb4438ef0e27c9276fb61aaf9a3cf5699a2e968e"
 ],
 "3867": [
  "cl1329_keyan11/primary_29a/HANDOFF_P12_29A.md",
  "8e20bffcaa61e99cefb92b6e4ea62f1dd64d2c3576cfd9cd702776eb0c59f5af"
 ],
 "4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "4100": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29N.md",
  "c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"
 ],
 "4101": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PRIMARY_29N.txt",
  "e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64"
 ],
 "4102": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/zero_primary_n.py",
  "d5c4e8fbc9a3ccbcea563012c3edd4700ce37cfee458f9c3d174d6cc9a5262f4"
 ],
 "4103": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/records/zero_primary_n.txt",
  "785e65e17c37a60f4fcf053c3e676eb33fae400534f7433a934f9b7ff612578e"
 ],
 "4104": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/basis_n.py",
  "fe2b5fc4f52e55269a2fd67b629023848b77670732a7fbe8bd5b3973aa996acd"
 ],
 "4105": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/records/basis_n.txt",
  "662f9efea36ef367e99bb5093faa04fae31b84b47262d8af9c0a5cf5c02dee35"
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
 "4111": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/verify_m.py",
  "4ec80b70583caee15058fa3de86ddbbde432e8c2e84e3525b022eda103569046"
 ],
 "4112": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/primitives.py",
  "dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb"
 ],
 "4113": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/r9_input.py",
  "421a4f0aa5c289ec986d30042499175318fc477be4772bec3e84834495271fdb"
 ],
 "4114": [
  "cl1329_keyan11/primary_29a/p12_29h/intake_h.py",
  "6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf"
 ],
 "4115": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/worlds_i.py",
  "86b142b20631eb9e070728ebeb2b745f18a0d0ab5f37436f371bbd373e89de2a"
 ],
 "4116": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/common_link.py",
  "78c7ab85c6584dd2a6d46350d4db0847595bd79c4e61b42a458f1fdd2b35c3ae"
 ],
 "4117": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/packet_j.py",
  "b4cfdab1e87efa9a0a2a5660a09a1fa90a948f59f5c613abe5d5fdab8222b118"
 ],
 "4118": [
  "cl1329_keyan11/primary_29a/p12_29h/r4/entry_h.py",
  "d8e7301d671fb131f8cf878c5a9b182fa3a6c7e97b9df6b7be8186618f24163c"
 ],
 "4119": [
  "cl1329_keyan11/primary_29a/shared/shared_target.py",
  "1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361"
 ],
 "4120": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py",
  "6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b"
 ],
 "4130": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/dense_m.py",
  "321e4e9f39f56277e6257879ef34fb59b58f156c53a6a0c1cef950ef67cbe422"
 ],
 "4131": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/fixture_m.py",
  "be411dfe9a2d8c46f4d638d6ce2d1a3bdb8ef557af214e5b060970d5118a64e6"
 ],
 "4132": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/verify_m.py",
  "c3279501f6535ffe65fdb4d6b1e4e7d0bfb2b0a612d15e70c8c519c2226ba4e3"
 ],
 "4140": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1084_g/candidate/reader_r2.py",
  "520f92d4f31bf653d0872ed0b2630c73815e634de444cbfebb7ae8f64d48ca5e"
 ],
 "4141": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl298_core.py",
  "a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6"
 ],
 "4142": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl240_core.py",
  "beca066fc2fb5d3f193d3e5d080d1c359fffa7c20d23f235f4ab51027a5ad138"
 ],
 "4143": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl243_core.py",
  "5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8"
 ],
 "4144": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl244_core.py",
  "97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c"
 ],
 "4145": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl245_core.py",
  "d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb"
 ],
 "4146": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl248_core.py",
  "2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de"
 ],
 "4147": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl253_core.py",
  "e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2"
 ],
 "4148": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl259_core.py",
  "1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68"
 ],
 "4149": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/analysis_core.py",
  "7f1d6e0349f81cf6af88cc50285bd141653e4ee1f1f3b572018a802ecba66267"
 ],
 "4150": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/link_n.py",
  "ef0749866de3ff83cbaedb4bce24f5d8e10c87f226d7a5d2fa2b9afd495c13cf"
 ],
 "4151": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl240_core.py",
  "00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40"
 ],
 "4152": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/fit_n.py",
  "b044b0fcd80ab35245d2a928392c119a5c7f58e4f9ebf831955b612dca362c58"
 ],
 "4153": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/pins_n.py",
  "748ef8d9c0b2fa443cdf86bcafbff2165f148cced3cdbb72e68ca2db8d22cf5a"
 ],
 "4154": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/gate_n.py",
  "2fe436de7dfc992158ec960021830ce28fcb53cc73cc80a092533d5ec27c5382"
 ],
 "4155": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/records/pins_n.txt",
  "85fe69b6698b35d724033c074b0cfddb1784bf8590da970d0a35af3d17f721a5"
 ],
 "4156": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/FIT_NOTE_N.md",
  "3c2b093f8884b8ee5955b51e6c7b190db8bc93ae782ff6121af163fb0b7de663"
 ],
 "4157": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/fit_n_final.py",
  "966450f9ad7fb272a13ad4eaf6d69b4081f7f83d6148c1c05d6ebe00f6172b30"
 ],
 "4158": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/toy_owner_n.py",
  "2e747fe6191f40af934ae4bb22c09663717f3c96dcf73f821bfcc3b23cd39972"
 ],
 "4159": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/toy_final_n.py",
  "3a271021e7bc4b72c9e6e30e18a3f8654874e3501fab4552a4e0b9d94a6c8460"
 ],
 "4160": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/verify_n.py",
  "5a1371fb50f6be907a447a1841b2c75b57e025c4ead41c3a62e6eefbf8278626"
 ],
 "4161": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/PLAN_N.md",
  "a970146ed82042988ef45e6b5b29d268b8ac76e1b8000cd21500c41029399990"
 ],
 "4162": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/CLAIMS_PLAN_N.txt",
  "627045bdca24e6c648ae6b07f230e8ecb4284ac9a385bfc9e2e1a646b2aea226"
 ],
 "4163": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/records/gate_plan_n.txt",
  "2a1e87c34def666d2253eedf6b26957264fcac6aba462df8133cc1222339dccf"
 ],
 "4164": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/records/verify_n.txt",
  "9cc4737979e4ba29987dfb82e6e7e2a47edd023b3d5799e9641cfada8a3e2072"
 ],
 "4165": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/diag_toy_n.py",
  "9c5b167784a9831bcad4fc1380969110a9c5ee067bc4e00542bd7ab4d9cecc62"
 ],
 "4166": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/records/diag_toy_n.txt",
  "f11e98811facd38a92f7b5385398ff42db1564fadc02eadfaa9b530ed8f34af7"
 ],
 "4167": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/records/repair_n.txt",
  "c028315a429562d8fe29e9f3508ba5d2f68f1dcf3674f0745ab371f1eff1d81c"
 ],
 "4168": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r2/toy_n_r2.py",
  "ae2fabfb99c1cabb240aa1515cd33d85a8ca73780f14478a816b8a316d4be7ce"
 ],
 "4169": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r2/verify_n_r2.py",
  "520b9f7892051d67dc0874a841a17b77efc98346c3c254c3755620f40954594a"
 ],
 "4170": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r2/records/changes.diff",
  "12b830ef4df34d0ff3eff579534def6e98a811dd7f2cca20fd37934d6454e062"
 ],
 "4171": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r2/records/verify_n_r2.txt",
  "8da5d99366e9dc1fe6cfbb9bc76a5c52c4fe5470a286e0fc0662fb7d098ae3ad"
 ],
 "4172": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r2/diag_grid_n.py",
  "58710db564a43690447e604639ae64cfde7e1703d2b237ce30fc783d633b5036"
 ],
 "4173": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r2/records/diag_grid_n.txt",
  "b9a84bc493f57cc0e4933858ca93bc2a81cc8198a74085ada692c2a6f2f4674c"
 ],
 "4174": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r2/records/repair_grid_n.txt",
  "e8e8ede45f42a2dca7e8e1c40bb616353333ba2ddd471001762cfd277c1024f3"
 ],
 "4175": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r3/fit_n_r3.py",
  "e7494f82a46ad9b74e974c3d9485aee62cf7fae867b0a8a9fad2f85d9e4e9f3a"
 ],
 "4176": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r3/verify_n_r3.py",
  "bfa08c9c076e727c9cbfce5cfdce87b6b141309a2b4312dbc15ac4d99525f3c0"
 ],
 "4177": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r3/records/grid.diff",
  "dd8d73a090df3d47d31f21e02d03d2c6643068da08c874c37772f1c2d9e45dba"
 ],
 "4178": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r3/records/verify_n_r3.txt",
  "2f9bb517990e8056c7372428a7c851333a7ab9d8aeb417f5420581ac13530110"
 ],
 "4179": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/records/session_29n.json",
  "6b05c4ac0d32088e3d5e7f3deda71819d449ea524db86a0dccdbf7458a909df0"
 ],
 "4180": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/records/display_n_first.txt",
  "c873c1be21d5b29eb29517db59c0fd4caa112d05324f57333f4920232d7f1fec"
 ],
 "4181": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/diag_display_n.js",
  "6d42dd2d7a864df4ba42225cd0e807544b5b66f63d0007165d70f04850e7b0b1"
 ],
 "4182": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/records/diag_display_n.txt",
  "aa296b8a2b8007be41c535cd1ba26a3d54e7bb8b488f5c8883df3f6310170df0"
 ],
 "4183": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/records/display_n_fix.diff",
  "11253eaea56f56c434a2b253daa33f5610a588912fd12c8c5124eb56e16cc59e"
 ],
 "4184": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/display_n_r2.js",
  "ee2b5ca9e24a9eef56d0207123e5ab3af6736fe5af110ec117085048c61f67d4"
 ],
 "4185": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/records/display_n_r2.txt",
  "8ec957c80496954ff01c1f101fb75d85543d602aa822aea6739b43614b533b5a"
 ],
 "4186": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/records/display_fit_n_first.txt",
  "52c8883f511929ea06f6c18fb64b79d0fed02e8eca44e25d05c4fae1896ceac3"
 ],
 "4187": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/diag_fit_n.js",
  "bfb843fc681952b3638657d4cdb137df715641e36bf93775fe17b1065da7d2de"
 ],
 "4188": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/records/diag_fit_n.txt",
  "fd383db15a87aa54ffb6e04fa80c7a234a78f23efc5af57e24447fee05ff53b5"
 ],
 "4189": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/records/display_fit_n.diff",
  "28d0b4ceead7506077fa7f476570f13092841e1da0249a2e9d05fc216b8056c5"
 ],
 "4190": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/display_fit_n_r2.js",
  "937b3597a3da97c45c0314f19e98c57ab4e466de9d2bddffadc5dc944d6f30d1"
 ],
 "4191": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/records/display_fit_n_r2.txt",
  "31467be23c7842b85f6317dc8c6bd3489ac75d3a56a3db60e8870bada6a36470"
 ],
 "4513": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py",
  "ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e"
 ],
 "5556": [
  "cl_mainline_coord_resume_20261226/takeover/P12_NDP_DENSE_ADAPTERS_29M.md",
  "dd9375130665e3c858ac7893c4f5f24e55c783c069008f5be079e30ced99457a"
 ],
 "5650": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/HANDOFF_NDP_P12_29M.md",
  "99aac36bb0cdda158c9417a7cfb7370dde9159b729ce1037f6b0a26726ca2498"
 ],
 "5651": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/CLAIMS_HANDOFF_NDP_P12_29M.txt",
  "ad3eff1faa6b59c363361512c77392790bcbb11d11deed8ad89486b470ad15c9"
 ],
 "5800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
 ],
 "5803": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/numpy_init_01/HANDOFF_DENSE_P12_29M_INIT.md",
  "12e82dcce581ed1dabc4575c3a107718de4c62292fbf3e32867c6249cec97403"
 ],
 "5804": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/numpy_init_01/CLAIMS_HANDOFF_DENSE_P12_29M_INIT.txt",
  "d46b08c9f35c096aa37089ff33f307c8a6eedd4936ec3b1046a82071a33aae2f"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import ast,json,re
rec=json.loads('\n'.join(raw(4179)))
ck('self thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',rec['turns'],['01a2c015-e40d-7282-b469-f53b7c7a4e0b'])
ck('collector',rec['collector'],dict(before=ref['3479'][1],after=ref['3479'][1]))
p=rec['pages']
ck('oldest',p[-1]['more'],None)
ck('joins',all(x['more']==y['q']['itemCursor'] for x,y in zip(p,p[1:])),True)
ck('turn binding',all(x['tid']==rec['turns'][0] for x in p),True)
all_items=[it for page in p[::-1] for it in page['items'] if it['type'] in ('commandExecution','fileChange')]
ck('unique events',len(set(x['id'] for x in all_items)),len(all_items))
ranges=[[177,0]]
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
ck('observed prior raw nonzero commands by index',rc,[[325,1],[343,1]])
ck('destructive or external matches',bad,[])
ck('other patch or unguarded output',other,[])
print('unmapped tokens',sorted(opened-{Path(x[0]).name for x in ref.values()}-{'SKILL.md'}))
print('not covered: V8 and program internals, nested processes, post-capture tail; see manual supplement. No other sessions.')
out=['id\trole\tsource\tpath\tsha_or_ref']
def put(k,role,origin,path,h):
    out.append('\t'.join((str(k),role,origin,str(path),str(h))))
for k,(path,h) in ref.items():
    i=int(k)
    if i in (13,27,1800,4038,4100,4101,4103,4105,5556,5650,5651,5800,5803,5804):role='前提 N1'
    elif i in (119,3840,3867,4132,3312,3313,3223,3242,4131,4142,4158):role='背景'
    elif i in (3295,3296,3479,4102,4104,4153,4154,4165,4172,4181,4184,4187,4190):role='工具'
    elif i>=4179:role='前提 N4'
    elif i>=4160:role='前提 N3'
    else:role='前提 N2 N3'
    put(k,role,'event or patch' if Path(path).name in opened else 'bound dependency or basis',path,h)
for line in raw(27):
    if line.strip():
        name,h=line.split()
        if name in ('research-core','research-analysis'):
            put('07','前提 N1','release','C:/Users/12254/.codex/skills/'+name+'/SKILL.md',h)
for i,key in [(4118,'SOURCES'),(4120,'COMMON'),(4130,'SOURCES')]:
    source=ast.parse('\n'.join(raw(i)))
    for node in source.body:
        if isinstance(node,ast.Assign) and getattr(node.targets[0],'id','')==key:
            for path,h in ast.literal_eval(node.value):
                put('C'+str(i),'前提 N2 N3','software binding including digest-only',path,h)
print('V8 raw failures C4180 and C4186, cache diagnostics and scopes C4181-C4191. Owner shells only local artificial samples; see C4176.')
for name,kind in [(Path(__file__).name,'工具'),('records/audit_n.txt','前提 N4'),('records/premises_audit_n.tsv','前提 N4'),('HANDOFF_N.md','背景'),('CLAIMS_HANDOFF_N.txt','工具'),('records/gate_audit_n.txt','工具')]:
    put('tail',kind,'local only after capture',(D/name).relative_to(T),'see handoff or receipt')
q=R/'premises_audit_n.tsv'
with q.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(q.read_bytes()).hexdigest())
print('RESULT: PASS')
