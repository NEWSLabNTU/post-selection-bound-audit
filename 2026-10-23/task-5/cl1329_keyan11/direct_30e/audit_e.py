from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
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
 "1606": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/owner_p.py",
  "09170a423a17b16e11e3c6c8c8cc8c81d3c489299069e99b96e8f6d32564c00a"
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
 "5329": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/worker_q3.py",
  "dfcfdeefa75a2b8857c946cc8e95b09bfb4b12cfe7c4d18b20251034eeba0562"
 ],
 "5330": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/client_q.py",
  "288dac210246e2b732e786e56125450aefe7d8423339b9d03e9585b0c11e6319"
 ],
 "5331": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/parent_q.py",
  "09cd6f4d1bc0804125740bf679606768929c5b8cd10cabf54c45eed061d85a30"
 ],
 "5340": [
  "cl_mainline_coord_resume_20261226/takeover/ND_BOOK_30A.md",
  "8cc50d0d82285f56b1b0104d8333835a892b6caebcffc78aa60ba42e7d3328ba"
 ],
 "5341": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_BOOK_30A.txt",
  "ec76e44bb500e034165bb99db4a852947382152f337c5811d1890c7de36ded61"
 ],
 "5359": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/join_live.py",
  "0d7983f5d63eef6ce9d90f4fd172fbe48f593d9ae239ea60bdcff66213ec8b6c"
 ],
 "5360": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/pack_live.py",
  "32710db2035612145ca5d454de78d5db93ea9e6de729521ac778833cf3d7f9f8"
 ],
 "5361": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/ordinary30a.json",
  "33ae51c3342e463395cd58f09188e155e08026135a3f29a9c1c7f3fe0a163672"
 ],
 "5390": [
  "cl_mainline_coord_resume_20261226/takeover/PARALLEL_PORTS_30D.md",
  "5ac34154d9ed0e189717122d6ef3ccf85102249b9043ca99eb94a915445249c4"
 ],
 "5391": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PARALLEL_PORTS_30D.txt",
  "3e3ee0cb95342d1a697f16ec08b93f393599748aedeafe167ed17fb991cc99bd"
 ],
 "5392": [
  "cl1329_keyan11/aux_30d/zero_d.py",
  "99e4230e685593d0412063e20536d1938a0b025a12bfd08b5727385a974a4e8b"
 ],
 "5393": [
  "cl1329_keyan11/aux_30d/records/zero_d.txt",
  "b14e06acf4d62cb38f4346b0fbb53e4ba6564f7d30d0bdd5fad96778ebd3642f"
 ],
 "5394": [
  "cl1329_keyan11/aux_30d/admin_d.py",
  "dc581ae04e3aee5bf857490df51819550652a85928333956a04479ff93ced11b"
 ],
 "5395": [
  "cl1329_keyan11/aux_30d/records/admin_d.txt",
  "75d3c227667f59d68927febc2776b257babc951f2d60ba5dde7c95f06fef90bc"
 ],
 "5396": [
  "cl1329_keyan11/aux_30d/ports_d.py",
  "7f91576e4ea43bcd2d9a9ee12e701feb7471c342bc9fb46edb8ce1bb7b3ecd44"
 ],
 "5397": [
  "cl1329_keyan11/aux_30d/records/ports_d.txt",
  "d9e21b93b4be3d5290cbdaf05ca3426baaed8d04cebdef5cc0b9bb9bcb54858e"
 ],
 "5398": [
  "cl1329_keyan11/aux_30d/raw_d.py",
  "e14f71bf8cfc035912e2e50bcf149b6342be6a866483d4f5a4e0eff2066f3242"
 ],
 "5399": [
  "cl1329_keyan11/aux_30d/records/raw_d.txt",
  "167dac8221530f7e3f1e4442ea82b52d7da5904765f4b0f53d1f44848e96748b"
 ],
 "5400": [
  "cl1329_keyan11/aux_30d/records/reason_d.txt",
  "e3787130140f0da71613d90a0d93bd67d0170dda3ee0f68c84a9875fc9911cd9"
 ],
 "5401": [
  "cl1329_keyan11/aux_30d/ports_d2.py",
  "206dd8977fe8d8ca42502bb93af98c446e9eefa3c87a4ac415aa5073f22855c4"
 ],
 "5402": [
  "cl1329_keyan11/aux_30d/records/ports_d2.txt",
  "461c27a304144572a634d8fe9ddb3d1f3c0d2a1c601b41dc3eaf79ef0300d244"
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
 "5407": [
  "cl1329_keyan11/aux_30d/gate_r.py",
  "1518e0ca00807c1f7ada975240041ebece076de09ee8f80085eeb05cec7f5a89"
 ],
 "5408": [
  "cl1329_keyan11/aux_30d/records/session_d.json",
  "a0fc9369b0856116f665189fdfcc1e345a3a584c545f06b79c788684d28ac68c"
 ],
 "5409": [
  "cl1329_keyan11/aux_30d/audit_d.py",
  "76f571a57304907cb5f6c9ee6941e242909fa4b2cc2383625bef9a2d100012e5"
 ],
 "5410": [
  "cl1329_keyan11/aux_30d/records/audit_d.txt",
  "564bef49a2a0c69915b35f748f5a87e7ee090116f9552e9787f26ed61b947995"
 ],
 "5411": [
  "cl1329_keyan11/aux_30d/records/premises_d.tsv",
  "bcb5a4dd5155ba295c7d129ce9e520d2abdb088a124ac808a4a840ee7dae2f19"
 ],
 "5412": [
  "cl1329_keyan11/aux_30d/HANDOFF_D.md",
  "0f76c9ae0ae31433064b3e3567fb40553af45f771c70e8926b83f4e2ad15b48e"
 ],
 "5413": [
  "cl1329_keyan11/aux_30d/CLAIMS_HANDOFF_D.txt",
  "49586bcca1da87de2d74f9c04b0d48e202caf64fdfe26ae995391f53dd28c76a"
 ],
 "5414": [
  "cl1329_keyan11/aux_30d/records/gate_d.txt",
  "10506df838324e5061deaed62aac99481e75c6c124233121c696f7493a980cec"
 ],
 "5422": [
  "cl1329_keyan11/primary_29a/p12_29h/intake_h.py",
  "6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf"
 ],
 "5423": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/ledger_fields_j.py",
  "0ce46d6d774e7a65616c31216834ee89346104037bdd7a6e49219a560759aae1"
 ],
 "5424": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/packet_fields_j.py",
  "7f0c7291d1697621e5db6f1c19267ea63cd415e1cab0d0cf005021d637b54219"
 ],
 "5425": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/packet_j.py",
  "b4cfdab1e87efa9a0a2a5660a09a1fa90a948f59f5c613abe5d5fdab8222b118"
 ],
 "5426": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/training_j.py",
  "ae5ff76960defea2eba8bfb6a6a80561ddc87badcd1b6dd3a59293960dee4dde"
 ],
 "5427": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/link_n.py",
  "ef0749866de3ff83cbaedb4bce24f5d8e10c87f226d7a5d2fa2b9afd495c13cf"
 ],
 "5428": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r3/fit_n_r3.py",
  "e7494f82a46ad9b74e974c3d9485aee62cf7fae867b0a8a9fad2f85d9e4e9f3a"
 ],
 "5429": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/chain_i.py",
  "91026305205d4f1fe458332b9da1985035d5e1870948fba9b40511cdcdf76949"
 ],
 "5430": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py",
  "6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b"
 ],
 "5434": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/common_link.py",
  "78c7ab85c6584dd2a6d46350d4db0847595bd79c4e61b42a458f1fdd2b35c3ae"
 ],
 "5437": [
  "cl1329_keyan11/primary_29a/p12_29h/r4/entry_h.py",
  "d8e7301d671fb131f8cf878c5a9b182fa3a6c7e97b9df6b7be8186618f24163c"
 ],
 "5438": [
  "cl1329_keyan11/primary_29a/p12_29h/r4/reduced_h.py",
  "6904fd4f76ad5d0f93dd4dd6e10ae1624941a16e573771655640bc69ea492b3d"
 ],
 "5439": [
  "cl1329_keyan11/primary_29a/p12_bridge.py",
  "d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d"
 ],
 "5441": [
  "cl1329_keyan11/primary_29a/shared/shared_target.py",
  "1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361"
 ],
 "5443": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/engine.py",
  "dc3759e46cf301b7911aee379f04781e815710eaf932ea0ab01b337fd17a6810"
 ],
 "5446": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/preflight_n.py",
  "7f3c7cf34e13693d77ea02b1e5a8dbbf8a4890d40d754df883221fa505fe514b"
 ],
 "5447": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/reader_n.py",
  "79a546750d92ca081096cdb171e6a7f03903b8b6bc911ce9a7b7347ef6799cdc"
 ],
 "5449": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/runtime_n/runtime_n.py",
  "b4fa356a10fa485c45f35e4a19b8a52cdb99016fcb97e746e981a0ce6151d664"
 ],
 "5454": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/joint_n/teacher_r3/single_r3.py",
  "cbeded58a8fdc023edbd29bb668af3f5d492fd665d5f2763a743091753b9ead9"
 ],
 "5455": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/ndp_m.py",
  "16480e6dcec13cbf5f716c399af717bc849b70c280cc03f18335716bf67ee6d3"
 ],
 "5456": [
  "cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/f029.py",
  "1cbc510b4dafeef45146ddb0c8e95be69d228bb5d86a25155379e7acc17bb7b9"
 ],
 "5457": [
  "cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/r2/job29r2.py",
  "a89ac8a4119869e1bea592762c6433ada5a44c35d1f0972c490b504889e0d5e6"
 ],
 "7012": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "7013": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "7310": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/owner_q2.py",
  "ea9f60f072babc3b45e5dd961d42da99254e52adae4dcf90bed950833fab83b3"
 ],
 "7406": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/control_joint.py",
  "c184e9dcff045a6000564af3f680a1ff106ac155ab1f28de978d308b0b01811e"
 ],
 "7717": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/owner4.py",
  "40b612bbbf2a9db0f8173d40d8b01abd9c72288f7780a64703d148f86cc3aaf7"
 ],
 "7888": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/HANDOFF_NDP_NEXT_N.md",
  "eec37a7dc77b2c2bb06d3ed6e6a5281f248678c81f239090f573fa5d8c9bd450"
 ],
 "7889": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/CLAIMS_HANDOFF_NDP_NEXT_N.txt",
  "0ab8b4b780a63f10caf78b01afb3c68dee5ea6ff35d5bb7acf6b91d4701b72ed"
 ],
 "7896": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/parent30.py",
  "25388e06669a5d84ef07cfba561617f8709fddd9a3a433f4f1178def9cb39da4"
 ],
 "7948": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/foreground6_r3.py",
  "bb5956f4d2e34c4aa948c7202cf991353a5afea8b7db98eff164d8f4c0f45c4e"
 ],
 "8143": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/join8.py",
  "d493fe9e1800f52447e87c3aa0746af1215ae84fb8b667f7e6682ca6949b7042"
 ],
 "8412": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_30a.py",
  "ccb10f5ca53fec7345b070935053a89600dcab5fdcaa7b345bd4789e5b65eb0e"
 ],
 "8413": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_frame_30a.py",
  "6fa97e6e44591fa37b17b44c7eb2dcc46f3b0e88683bdd298de0e421960f7e63"
 ],
 "8414": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_issue_30a.py",
  "4a78ec0124c73617a598a951d1c4fcca99b006bfdfcea9f14fbb12616d95a6c7"
 ],
 "8419": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_resource_30a.json",
  "aa9cf31659ca3c19bc8b266d31353fde74d0a6979e4bb455d3002b79491d5ca7"
 ],
 "8420": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_delta_30a_result.txt",
  "5ef70ca6b01781844989f2e3db28f347512c2558ac43ebc3b92b99712aee1fd4"
 ],
 "8800": [
  "cl_mainline_coord_resume_20261226/takeover/DIRECT_30E.md",
  "a415a6b12185db8654400037a41f81ffb4ffa8f4156789db13d2a52539c837e7"
 ],
 "8801": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DIRECT_30E.txt",
  "40ed21ff83331029930239dc0fcc46350023296ca5c917cc0f22347200a2850d"
 ],
 "8802": [
  "cl1329_keyan11/direct_30e/zero_e.py",
  "5e507e8e72d1c7d56b0f0ce3e53fb1a2ca94974e7c615535f4bd5768065ad00a"
 ],
 "8803": [
  "cl1329_keyan11/direct_30e/records/zero_e.txt",
  "fb178222cf8caf3e91637d987e94c72d6b9260c246864a6cb3d4d5619f7f68bc"
 ],
 "8804": [
  "cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md",
  "60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945"
 ],
 "8805": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_BUDGET_29N.txt",
  "f0edb78049d8f814f3232a89759ac1cbbef25aff7ce50bf19d85ddb6622bd3c7"
 ],
 "8806": [
  "cl1329_keyan11/direct_30e/book_e.py",
  "1918f978c76edaaa9ddbd25d17c26bc5b3a20decf3766948669607eb003fb763"
 ],
 "8807": [
  "cl1329_keyan11/direct_30e/records/book_e.txt",
  "90ab9f7e5db6edf9a833d5f911c5c3b901c739ef571adeb34d89e6b1ccfd715e"
 ],
 "8808": [
  "cl1329_keyan11/direct_30e/stages_e.py",
  "f5194df097541a6cf27d743a960a55f7327b2d2b5ebd08770f4d9608e2859ac7"
 ],
 "8809": [
  "cl1329_keyan11/direct_30e/records/stages_e.txt",
  "eda25624e47afa0201ec94c5ba35e23c0035b8b7f4e3547c098d3e62d8d6f251"
 ],
 "8810": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12879_10.4.42.241/stdout.txt",
  "eb0776eb9e4aa0c7ee06d042e4d84d32862aa6c9664d8dafeddb078d5450e77b"
 ],
 "8811": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12879_10.4.42.241/meta.json",
  "5c509dcd9183ab945037d6cfb1c9cab172ff0d3b46edbdaba96c99ca44ab8825"
 ],
 "8812": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12880_10.4.42.241/stdout.txt",
  "bad6ebaf573d3152d89eb5fc1db15acd8c1b002871ab9d437b11d9fe661ce904"
 ],
 "8813": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12880_10.4.42.241/meta.json",
  "2a45869e6b034a203dce30030addd677512005f663768bb59895e8ef7d8425b1"
 ],
 "8814": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12881_10.4.42.241/stdout.txt",
  "d515f70cf7d950fe3c1bcfe56046de2ead50b7a5397f6af736c534c7b09c909d"
 ],
 "8815": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12881_10.4.42.241/meta.json",
  "2182f4e1ddd8f01c23af9ab7a6ea5fab2a01b4a0d42112923b2b59fb2021a29c"
 ],
 "8816": [
  "cl1329_keyan11/direct_30e/diagnose_e.py",
  "1a8c7d79d12c866068c8c40b61d3ac4db3ea4b6fb1bf4d3e86bb5bf58c289b96"
 ],
 "8817": [
  "cl1329_keyan11/direct_30e/records/diagnose_e.txt",
  "11316346b942c3079512bd737c888f2f614582ce24251e0c7596406c6db9de91"
 ],
 "8818": [
  "cl1329_keyan11/direct_30e/records/fix_e.txt",
  "beef4400e7673647b4f6c7e276209c59a960fd6914e03568b08a9bdab333bbe0"
 ],
 "8819": [
  "cl1329_keyan11/direct_30e/stages_e2.py",
  "332c10783d58b7c2592cec4e22d0e3e59ef7877bc303707fabb198353ddf79e4"
 ],
 "8820": [
  "cl_mainline_coord_resume_20261226/takeover/P12_ACTIVE_29K_r2.md",
  "3e837531e82324b859b26488758fee0a42ba4e9cdfd7afb26a66ebf9637887af"
 ],
 "8821": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/joint_n/teacher_r3/RUN_REQUEST.md",
  "7aaa6cd9256561af1c218f62b34accbe0b8de72fe39da4743e11374d05315659"
 ],
 "8822": [
  "cl_mainline_coord_resume_20261226/takeover/P12_JOINT_RUNTIME_29N.md",
  "d11f0eb5c638e27e96d554e89479dcf817c49edf630da1e8b2fd967041caeda9"
 ],
 "8823": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/HANDOFF_RUNTIME.md",
  "783912e2d5ac3926ae669cbcd544d015a16981f6af331976b061c116280513d9"
 ],
 "8824": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/runtime_n/HANDOFF_RUNTIME_N.md",
  "8bbf1826c9aa55429926132c484f8b7c7bb589d960f5d92810cdb2d3f36fb18a"
 ],
 "8825": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_SIGN_AND_ENGINE_29N.md",
  "201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52"
 ],
 "8826": [
  "cl1329_keyan11/direct_30e/records/stages_e2.txt",
  "8dc003498ef8edc7aca616183ddafe198d544f082bc48c882aa7729e12146c3e"
 ],
 "8827": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "8828": [
  "cl1329_keyan11/primary_29a/p12_29h/paired_h.py",
  "27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b"
 ],
 "8829": [
  "cl1329_keyan11/primary_29a/block_29g/reduce_29g.py",
  "596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa"
 ],
 "8830": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/demand.py",
  "36ba268e2640ee0b9441e2674dd864c0489c0e3ce14852a6abc0ae03b036d421"
 ],
 "8831": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/run_budget.py",
  "77098e407ea46ec1783fa5a4a1031fce0495dc97bb017f9cf33d8a4e32d8454b"
 ],
 "8832": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/r9_input.py",
  "421a4f0aa5c289ec986d30042499175318fc477be4772bec3e84834495271fdb"
 ],
 "8833": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n2/owner_n2.py",
  "6ac8c9676f912fcf08d5fc32078f57c3082d7e8d2271612f61a2edacd1ffab55"
 ],
 "8834": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n2/load_n2.py",
  "fdd117e91071bbfc735b24e1cab6ecb16c506d70cc242fd9abc74d655bf4edd7"
 ],
 "8835": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n2/pair_n2.py",
  "5ff22d480f47b4e401c5824cfb3da12a5e246adba3f615f4d7970f76bf1771c0"
 ],
 "8836": [
  "cl_mainline_coord_resume_20261226/takeover/P12_AB_FOREGROUND_29K_r2.md",
  "5fa2be8cbdb7d1be5ceb06d35461991fbd645aea168e5a3c1c20b87e476ee6bf"
 ],
 "8837": [
  "cl_mainline_coord_resume_20261226/takeover/P12_WF_FRONT_29K.md",
  "935da7a47a94a11cd19c473d7aa769a662a84acefe8d0183302622c10bbefa19"
 ],
 "8838": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/launch_ab_29k.sh",
  "b71639f37ea9a65fe81e020a7c1f6f1616a041bb63259198ea6bfe8ba1fdd89b"
 ],
 "8839": [
  "cl_mainline_coord_resume_20261226/takeover/wfmeter29k/start.sh",
  "d76ad68ffa4339b36f46a7322e21da40f9a6716e5fe5a2ee7ba3174892b225ba"
 ],
 "8840": [
  "cl_mainline_coord_resume_20261226/takeover/abmeter29k/r5/foreground.sh",
  "c46ca527c2f4e19fafdaa1f68d92e289cdb75cf6cf4866e86f0b35aba9aab17b"
 ],
 "8841": [
  "cl1329_keyan11/primary_29a/p12_29h/meter_h.py",
  "d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce"
 ],
 "8842": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/measured_wf_k.py",
  "42e76f7e2d332a869fcd42dccc12dea66d9589c89b4bcdd91c8185ddca308f78"
 ],
 "8843": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/worker_wf_k.py",
  "74247c4156e925360edb918fb63d37317b9647e2861e0a02447ad8def6a44577"
 ],
 "8844": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py",
  "ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e"
 ],
 "8845": [
  "cl1329_keyan11/direct_30e/memory_e.py",
  "edc7ce1837b8a21b77041d577445f5d5cb43df6e7b4ea808e315a3eef82d957c"
 ],
 "8846": [
  "cl1329_keyan11/direct_30e/records/memory_e.txt",
  "816ce4e6d0522e178b8f693ea199d49c73fa44095fba2c27156cfe14252049bc"
 ],
 "8847": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/worker_ab_29k.py",
  "513545139d439a27785d9e62c109e9c4c700d6c68fd09c0d467a220d65438b1a"
 ],
 "8848": [
  "cl1329_keyan11/direct_30e/life_e.py",
  "5762188d29283f27a05d87924d73a79746cfdf7c2175dec2763cf58574eeb34d"
 ],
 "8849": [
  "cl1329_keyan11/direct_30e/records/life_e.txt",
  "252604db5871d3a73aa450b8fdf9b44b598a9213c78eebcde97e54e0ecdce4f9"
 ],
 "8850": [
  "cl1329_keyan11/direct_30e/shape_e.py",
  "523696449a51c347b003ddc6d7280db75143edd538e198a6c1f561225092e41b"
 ],
 "8851": [
  "cl1329_keyan11/direct_30e/records/shape_e.txt",
  "9c5d6bad2c668bb0c91292d1cdd9974e4011756c2c7dbd89377856a1eb2ed123"
 ],
 "8852": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o\\ready2\\issuance_o\\step_p\\step_q\\step_q2\\control_joint.py",
  "c184e9dcff045a6000564af3f680a1ff106ac155ab1f28de978d308b0b01811e"
 ],
 "8853": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o\\ready2\\issuance_o\\step_p\\owner_p.py",
  "09170a423a17b16e11e3c6c8c8cc8c81d3c489299069e99b96e8f6d32564c00a"
 ],
 "8854": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o\\ready2\\issuance_o\\step_p\\step_q\\owner_q2.py",
  "ea9f60f072babc3b45e5dd961d42da99254e52adae4dcf90bed950833fab83b3"
 ],
 "8856": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o\\ready2\\landing_o\\first_use.py",
  "f48a49d26ff641c05a88c7fa40639ce6952bb8d57ac0283e82d6ecbaf848df93"
 ],
 "8857": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\nd_issue_30a.py",
  "4a78ec0124c73617a598a951d1c4fcca99b006bfdfcea9f14fbb12616d95a6c7"
 ],
 "8858": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o\\ready2\\issuance_o\\step_p\\step_q\\step_q2\\issuer_joint.py",
  "8069264860287563a34355ce77b5b9c7afd091ea74d4e4522416705e27ee5be6"
 ],
 "8859": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n2\\load_n2.py",
  "fdd117e91071bbfc735b24e1cab6ecb16c506d70cc242fd9abc74d655bf4edd7"
 ],
 "8860": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o\\ready2\\issuance_o\\step_p\\step_q\\step_q2\\r2\\step_q3\\step_q4\\owner4.py",
  "40b612bbbf2a9db0f8173d40d8b01abd9c72288f7780a64703d148f86cc3aaf7"
 ],
 "8861": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n2\\pair_n2.py",
  "5ff22d480f47b4e401c5824cfb3da12a5e246adba3f615f4d7970f76bf1771c0"
 ],
 "8862": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o\\ready2\\issuance_o\\step_p\\step_q\\step_q2\\r2\\step_q3\\phase.py",
  "df542e45da8c18898dfd314c7f72ed2c6fe30e4d7dc5731a5a56aaa9ce79775b"
 ],
 "8863": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o\\ready2\\issuance_o\\step_p\\step_q\\step_q2\\r2\\step_q3\\step_q4\\step_q5\\port5.py",
  "66f57fd63db29b51bb6a69ab07a2469a66cced54eba1a1f4f712488f7a029252"
 ],
 "8864": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o\\ready2\\issuance_o\\step_p\\step_q\\step_q2\\r2\\step_q3\\step_q4\\side4.py",
  "dc8a082a9c0922644c4edc8015a4a992529720dff50248c3eb20aa4435e923c0"
 ],
 "8866": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/PARENT_ONLY.tsv",
  "48d9d928ee00a8eb78f76ee7865bc8336fe7b6149a370ad0000cb0a9f5e9bea9"
 ],
 "8867": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/HANDOFF_JOINT_O.md",
  "9a0735ca5418f250c501c47f8fb8660a6cbe20101b14b1adf940aaddb56292e0"
 ],
 "8868": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/CLAIMS_HANDOFF_JOINT_O.txt",
  "bbe0f2f2a7e522bce361a5e16a8b5ac6d5091f4a4478a912b621286faa9bd641"
 ],
 "8869": [
  "cl1329_keyan11/direct_30e/detail_e.py",
  "4721e44547786f73f26058a773fbcb645eff2b050bdfe41e9c1191d71a98336a"
 ],
 "8870": [
  "cl1329_keyan11/direct_30e/records/detail_e.txt",
  "c0285ad5aadf4a73b751fc1121b39d3d9de7a95a44fe52160a60cec6f4dc0259"
 ],
 "8871": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/ready_n/batch_n.py",
  "686ad7b9818ed743164454a471dcef7eeeb22c92c96e4da107fa88701edc7d36"
 ],
 "8872": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/preflight_o.py",
  "83fff191b12f7a9469a583c91cedccdd7fe1c4b707f7684504a06f2b408cd7b8"
 ],
 "8873": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/engine.py",
  "dc3759e46cf301b7911aee379f04781e815710eaf932ea0ab01b337fd17a6810"
 ],
 "8874": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/SOFTWARE.tsv",
  "8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790"
 ],
 "8875": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/desk_o.py",
  "89097db33764166efb9648ac8e0fbd0890200ff98859b2247aaea7a6bc4dd926"
 ],
 "8876": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/foreground_29n.py",
  "ac586a02ae007b992277673645a4faa110a360d4b79fffe7f7b2c09ac5fd3164"
 ],
 "8877": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/run_approved.py",
  "4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66"
 ],
 "8878": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/joint_budget.py",
  "7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6"
 ],
 "8879": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py",
  "14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40"
 ],
 "8880": [
  "cl1329_keyan11/direct_30e/terms_e.py",
  "af10ae6407bad313c081497b67b47f1469a967a5cc3a09aa2aa5f4f1f70ad8ff"
 ],
 "8881": [
  "cl1329_keyan11/direct_30e/records/terms_note_e.txt",
  "690b64494691d7e2387dbf5e84987b174a4db92f1f27bddbe2c5bb08f933236a"
 ],
 "8882": [
  "cl1329_keyan11/direct_30e/terms_e2.py",
  "9b6e7aec53cbefe5a063fbdc7fb8feaffafcca9176a76466c4490a967ba8e6d6"
 ],
 "8883": [
  "cl1329_keyan11/direct_30e/records/terms_e2.txt",
  "d4758656f18dfead182bb09144c2e8fde81e349be61fab5fadeaaf02ad2596f1"
 ],
 "8884": [
  "cl1329_keyan11/direct_30e/limits_e.py",
  "876142bbe8df03b16565be24a2da869144db0706e560cf3221048474ac109259"
 ],
 "8885": [
  "cl1329_keyan11/direct_30e/records/limits_e.txt",
  "a6950ad956343c7d53fb5530d773e11cfac97bc47ab6bf5af298a6dc6cdeed45"
 ],
 "8886": [
  "cl1329_keyan11/direct_30e/held_e.py",
  "9d798727f4dc16c6501fefd85cec9998055a49a13b01d4a230713ec80d8c0b47"
 ],
 "8887": [
  "cl1329_keyan11/direct_30e/records/held_e.txt",
  "6f2ce1e015777e47531ed4e10809455971a063a873babededf09c64dd5830f01"
 ],
 "8888": [
  "cl1329_keyan11/direct_30e/records/a04_held_e.tsv",
  "b971cc7bb6c31a5b624cf103d04a63e6d5e0ee39003ed06aab9d4521f9c2f5ca"
 ],
 "8889": [
  "cl1329_keyan11/direct_30e/calc_e.py",
  "ad9d61f662468408e1a6f6f2d3ae57bfc4f1a466d281eba061d379ff55fbd3b6"
 ],
 "8890": [
  "cl1329_keyan11/direct_30e/gate_r.py",
  "1518e0ca00807c1f7ada975240041ebece076de09ee8f80085eeb05cec7f5a89"
 ],
 "8891": [
  "cl1329_keyan11/direct_30e/records/session_e.json",
  "b2ad001d6db261e28ee3c08bcb0560c8205e38f9bcf69b5958bfe933d9e6ef3a"
 ],
 "8892": [
  "cl1329_keyan11/direct_30e/records/calc_e.txt",
  "a6a0cf1896f7b196a03f8ab68b04a15f5ce668097b8f05d2228d1a960c8d277d"
 ],
 "8903": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl243_core.py",
  "5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8"
 ],
 "8904": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl244_core.py",
  "97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c"
 ],
 "8905": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl245_core.py",
  "d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb"
 ],
 "8907": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl253_core.py",
  "e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2"
 ],
 "8908": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl259_core.py",
  "1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68"
 ],
 "8909": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/analysis_core.py",
  "7f1d6e0349f81cf6af88cc50285bd141653e4ee1f1f3b572018a802ecba66267"
 ],
 "8911": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl240_core.py",
  "00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40"
 ],
 "8922": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/student28c.py",
  "e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca"
 ],
 "8923": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/sample28c.py",
  "19e13011b500fe07774a45f125cb255634926594034ce9306aad220d5c6f2365"
 ],
 "8927": [
  "cl1329_keyan11/primary_29a/block_29g/blocks_29g.py",
  "f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4"
 ],
 "8928": [
  "cl1329_keyan11/primary_29a/block_29g/reduce_29g.py",
  "596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa"
 ],
 "8931": [
  "cl1329_keyan11/primary_29a/p12_29h/paired_h.py",
  "27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])
import json,re
rec=json.loads('\n'.join(raw(8891)))
ck('self thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',rec['turns'],['01a2c4e8-4890-7662-82c4-b7fe2c20c5b0'])
ck('collector',rec['collector'],dict(before=ref['3479'][1],after=ref['3479'][1]))
p=rec['pages']
ck('oldest',p[-1]['more'],None)
ck('joins',all(x['more']==y['q']['itemCursor'] for x,y in zip(p,p[1:])),True)
ck('turn binding',all(x['tid']==rec['turns'][0] for x in p),True)
items=[it for page in p[::-1] for it in page['items'] if it['type'] in ('commandExecution','fileChange')]
ck('unique events',len(set(x['id'] for x in items)),len(items))
print('source',rec['source'],'pages',len(p),'scope 1 to',len(items))
rx=r'(?i)(?<![\w.-])(?:rm|unlink|del|erase|rmdir|rd|mv|ren|kill|format|scp|sftp|ssh|netsh|ssh_log\.py|sudo|curl|wget|rsync|robocopy|taskkill|wsl|Start-Job|Copy-Item|Set-Acl|Set-Item|Stop-Job|Clear-Item|Remove-ItemProperty|Remove-Item|Rename-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|Start-Process|Invoke-WebRequest|Invoke-RestMethod|Invoke-Command|git\s+(?:clean|reset|push|checkout|restore))(?![\w.-])'
opened=set()
rc=[]; other=[]; bad=[]; edits=cmds=0
for i,it in enumerate(items,1):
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
ck('prior 30D and 30E documented first errors',rc,[[13,1],[61,1]])
ck('destructive or external matches',bad,[])
ck('other patch or unguarded output',other,[])
print('unmapped tokens',sorted(opened-{Path(x[0]).name for x in ref.values()}-{'SKILL.md'}))
print('not covered: V8 and program internals, nested processes, post-capture tail; see manual supplement. No other sessions.')
out=['id\trole\tsource\tpath\tsha_or_ref']
def put(k,role,origin,path,h):
    out.append('\t'.join((str(k),role,origin,str(path),str(h))))


ck('whole same turn capture through page read',(len(items),cmds,edits),(114,85,29))
ck('30E start', 'direct_30e' in items[48]['command'],True)
ck('within 30E interval',(len(items[48:]),sum(x['type']=='commandExecution' for x in items[48:]),sum(x['type']=='fileChange' for x in items[48:])),(66,49,17))
ck('sole 30E error','records/stages_e.txt' in items[60]['command'] and 'stages_e.py' in items[60]['command'],True)
ck('v4 unrun terms draft',sum('python -B -X utf8 terms_e.py' in t.get('command','') for t in items),0)
ck('v4 single corrective invocation',sum('python -B -X utf8 stages_e2.py' in t.get('command','') for t in items),1)
for j,k in [(8800,8801),(5340,5341),(8804,8805),(5412,5413)]:
    verified(j,k)
for i,j in [(8803,8802),(8807,8806),(8809,8808),(8817,8816),(8826,8819),(8846,8845),(8849,8848),(8851,8850),(8870,8869),(8883,8882),(8885,8884),(8887,8886),(8892,8889)]:
    lines=raw(i)
    h=ref[str(j)][1]
    code=1 if i==8809 else 0
    ck('before '+str(i),lines[0],'before observed '+h+' expected '+h)
    ck('after '+str(i),lines[-2],'after observed '+h+' expected '+h)
    ck('archive exit '+str(i),lines[-1],'exit observed '+str(code)+' expected 0')
    if code==1:ck('first error recorded','TypeError:' in lines[-3] and "'slice' and 'int'" in lines[-3], True)
for a,b,c in ((8808,8819,8818),(8880,8882,8881)):
    old,new,diff=raw(a),raw(b),raw(c)
    ck('same count',len(old),len(new))
    ck('difference from predeclared removal '+str(a),[x for x,y in zip(old,new) if x!=y],[s[1:] for s in diff if s.startswith('-') and not s.startswith('---')])
    ck('difference from predeclared replacement '+str(b),[y for x,y in zip(old,new) if x!=y],[s[1:] for s in diff if s.startswith('+') and not s.startswith('+++')])
ck('A04 administrative rows',len(raw(8888))-1,8)
for k,(path,h) in ref.items():
    i=int(k)
    origin='named ordinary source or administrative record'
    if i in (3295,3296,3479,8802,8806,8808,8816,8819,8845,8848,8850,8869,8880,8882,8884,8886,8889,8890): role='工具'
    elif i in (7012,7013,8800,8801,8803,8804,8805,8807,5340,5341,7888,7889,8412,8872,8875,8877,8878,8857,8810,8811):role='前提 R1'
    elif i in (5330,5331,5423,5424,5428,5429,5441,5443,5447,5454,5455,5456,5457,8828,8829,8830,8831,8832,8833,8846,8849,8851,8870,8874,8883,8885,8892,8903,8905,8907,8908,8909,8911,8922,8927):role='前提 R1 R2'
    elif i in (8812,8813,8814,8815,8820,8827,8836,8837,8839,8840,8843,8844,8847):role='前提 R3'
    elif i in (5390,5391,5395,5402,5404,5412,5413,8887,8888):role='前提 R4'
    elif i in (8809,8817,8818,8826,8881,8891):role='前提 R5'
    else:role='背景'
    if 5390<=i<=5414:origin='same-turn 30D evidence reused or prior scan mapping only'
    if 8810<=i<=8815:
        origin='previous authorized admin only, '+('stdout L1' if i%2==0 else 'wrapper metadata: start, end, rc')+' Taipei 2026-12-30 '+('11:14:02-03','11:14:39-40','11:15:09-10')[(i-8810)//2]
        path='DIRECT_30E.md C'+str([8319,8320,8323,8324,8327,8328][i-8810])
        h='same as named administrative claim'
    elif i in (3295,3296,8890):origin='original gate and bound rules, after cutoff'
    elif role=='背景' and not (5390<=i<=5414):origin='background, duplicate or pointer only; no assertion of fresh access'
    elif path.startswith('cl1329_keyan11/direct_30e/'):origin='same turn local evidence'
    put(k,role,origin,path,h)
for l in raw(8803):
    if l.startswith('version '):
        _,name,sha=l.split()
        put(name,'前提 R1','07 verified against release','skills/'+name+'/SKILL.md',sha)
for name,role in [('audit_e.py','工具'),('records/audit_e.txt','前提 R5'),('records/premises_e.tsv','前提 R5'),('HANDOFF_E.md','背景'),('CLAIMS_HANDOFF_E.txt','工具'),('records/gate_e.txt','工具')]:
    put('tail',role,'manual supplement after cutoff',(D/name).relative_to(T),'see receipt')
put('order','前提 R1 R4','current delegation','DIRECT_30E item 2 and A04 in item 3','no new input')
put('interpreter','工具','local','Python, PowerShell, JS, bound gate','no SSH')
put('scan','工具','own session only','1-48 prior 30D. 49-114 current 30E. Collector post-hash, capture, audit, document, gate and receipt readback after cutoff.','bound tools read their dependencies as designed')
put('listing','背景','local adjacent names only','named 29K, 29N, step_o, repair_o, joint_o, fit script parent, as recorded in book_e and stages_e2','no missing-file assertion')
q=R/'premises_e.tsv'
with q.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(q.read_bytes()).hexdigest())
print('Prior 30D reused, no new site commands or business operations. 30E local only.')
print('RESULT: PASS')
