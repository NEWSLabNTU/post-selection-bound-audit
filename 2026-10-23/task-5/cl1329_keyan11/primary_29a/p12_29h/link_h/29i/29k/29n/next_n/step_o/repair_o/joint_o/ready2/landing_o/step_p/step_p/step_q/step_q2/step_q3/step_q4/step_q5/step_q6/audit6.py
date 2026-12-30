from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[20]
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
 "709": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n2/pair_n2.py",
  "5ff22d480f47b4e401c5824cfb3da12a5e246adba3f615f4d7970f76bf1771c0"
 ],
 "710": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n2/load_n2.py",
  "fdd117e91071bbfc735b24e1cab6ecb16c506d70cc242fd9abc74d655bf4edd7"
 ],
 "1211": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/SOFTWARE.tsv",
  "8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790"
 ],
 "1214": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/software.py",
  "cf3cf1619907ab587661d555ebf78f4cf19caec0dd6967811415e30b8ae7bc82"
 ],
 "1249": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ISSUER_INTERFACE.json",
  "00f638888cf9d24f8876aa2fb6dcd7acf8b4a4170276ba65651eeaf82e3f5121"
 ],
 "1555": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/landing_o/first_use.py",
  "f48a49d26ff641c05a88c7fa40639ce6952bb8d57ac0283e82d6ecbaf848df93"
 ],
 "1575": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/kit_o.py",
  "d65a97df04196056bb3844cec3ce5f270d177ed36d3daed07adc717d1ded746b"
 ],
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
 "5110": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/PARENT_ONLY.tsv",
  "48d9d928ee00a8eb78f76ee7865bc8336fe7b6149a370ad0000cb0a9f5e9bea9"
 ],
 "5112": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/records/layout_live.txt",
  "9084bc366b01c92c89b4491eddfa1ddfd24c8cc5122611f9db5cda36ec445ace"
 ],
 "5114": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/deploy_q2.py",
  "f9a7216a09117e83c674f706e80a7a23afb2ecabbec402051b0e1d27cde3298b"
 ],
 "5127": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/HANDOFF_LIVE_Q2.md",
  "ca21d1bd6cb04147fe500f03ca8f5b20d944da75040fb66d42319dc28ab954e4"
 ],
 "5146": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/CALL_Q3.txt",
  "7e687af5fea688d03a67d8744b424336a56956ec39d94eb1801a052f977e6b03"
 ],
 "5152": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/package_q3.py",
  "9a4ef0a8fc5f9cca49808fc72f830fd292a1e753317b89d224cdbc47148db6bf"
 ],
 "5153": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/records/package_q3.txt",
  "348c8afa523d3a303eb6608bd2fd900ecb88ca36ef79ac050415a9c49a22a9b4"
 ],
 "5161": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/HANDOFF_Q3.md",
  "499fd6399e381d31a4ec3420a7549c5bf1655f8285af08632acdc1dd356046e7"
 ],
 "5195": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/version_q5.py",
  "170ca132399fa17070470474769980d69d6881f8ba8e01cf3873c82685a0fc16"
 ],
 "5196": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/records/version_q5.txt",
  "4833d2793bb99a67bba2b79cfa7ff323481d0d6e3285213c05554b5bb6a2866b"
 ],
 "5201": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/gate_q5.py",
  "03377065e97d1b3f21732a9e99849d1736b944f5a46c45879f342b83d2de821a"
 ],
 "5212": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/audit5.py",
  "ff00c0114a0b0fb94b612913449c9e6fe50226944aff6910f0a32d61f186cc39"
 ],
 "5215": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/HANDOFF_Q5.md",
  "bd02d3ceae7aa8eb85ca6a7af44c27f6b5ce4c3175b9efbb44d7338df4d81e37"
 ],
 "5216": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/CLAIMS_HANDOFF_Q5.txt",
  "f8a7d2167da300d8779d91787a05aefa4320f17e0fef5a44ef6a15bcf6176d6d"
 ],
 "5218": [
  "cl_mainline_coord_resume_20261226/takeover/P12_REAL_ADMISSION_29Q6.md",
  "679d4c2eff3d9b8758260ade3ddd281efc297514fe62a1ff7ef93f948017282b"
 ],
 "5219": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_REAL_ADMISSION_29Q6.txt",
  "d35677d98b5b404fc92fb9844c6811cbb16ed34843f1d6250897d21bdead84b1"
 ],
 "5220": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/zero_q6.py",
  "55a57297c52a42addc731ee01cd43c58c47e6ca2aca6f85772caf7f82e696178"
 ],
 "5221": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/records/zero_q6.txt",
  "61dede06f16e73a0e5950b143b29e999739b9ff491d27d7257f2569957a62e34"
 ],
 "5222": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/basis_q6.py",
  "ebc18a3877323946c477c286cb54aff7a8b9231102e59315cf4345e4c3ba9f98"
 ],
 "5223": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/records/basis_q6.txt",
  "ed60b6040ce51fab23e5c9c8001838d1319d0da3e75a401a04cc4450c605d9e9"
 ],
 "5224": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/contracts_q6.py",
  "713f7cf1ef448e3f9f8d3d7c8a0bb847664445e050f47e7c286486d66940503e"
 ],
 "5225": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/records/contracts_q6.txt",
  "e26a6ad94489153f6ac64e99147055217c287936cb2c0db011c38e4a20b1fe5f"
 ],
 "5226": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/inputs_q6.py",
  "b97acc09d0f72e74bfe5507e61efbd0b9aec933d2602e8eb630a327c474f4c3e"
 ],
 "5227": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/records/inputs_q6.txt",
  "5c6ac5465db98ca57a9afe76af6e21bcce6ce44f46d479e3c8239d46f5f6f5ec"
 ],
 "5228": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/schema_q6.py",
  "ddcff22faf82e746a7535b34970726d8388632f6e9abeba7d59932d443932037"
 ],
 "5229": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/records/schema_q6.txt",
  "162e8cb7d130482976f8aebc7f6649eae36d781af446467478f8485c9abf3480"
 ],
 "5230": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/joint_budget.py",
  "7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6"
 ],
 "5231": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/gate_q6.py",
  "29b31570ebfc47cb860e8368bf6553a2470bc85be059b6b0db181037f64bb022"
 ],
 "5232": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/verify_q6.py",
  "edf8d34de81824a7017703a6b74dd281963bb921a45494b5602ab5a0c8c89b76"
 ],
 "5233": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/PLAN_Q6.md",
  "6aa5fa11c3331e4f126045634b3417bdba75f21ee935a74b5d84263538ba90e6"
 ],
 "5234": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/CLAIMS_PLAN_Q6.txt",
  "e55be4ea368046d9aa4548643580fd8dd22805f4a1793f17003e9e10f53817d2"
 ],
 "5235": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/records/gate_plan_q6.txt",
  "39213c1e1540ad220ccdbb6950eb4c671a32c192537660cbb3dd0429a4f0fdcf"
 ],
 "5236": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/records/verify_q6.txt",
  "6576d2bc1c600b1541f6d02d4e7f274abed6fd58afdc68750ab14cfce7962eca"
 ],
 "5237": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/records/ordinary_q6.tsv",
  "1581c9a5015e3d4c0f38f6cecb8492b79c13ee42ae4854b4b397fdd93ece9b30"
 ],
 "5238": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/records/session6.json",
  "ef8c378284c77526d3ad78ad5f51f7c34a8aceb3aee937c1d79b428b6fd75ad7"
 ],
 "6281": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/foreground_29n.py",
  "ac586a02ae007b992277673645a4faa110a360d4b79fffe7f7b2c09ac5fd3164"
 ],
 "6282": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/run_approved.py",
  "4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66"
 ],
 "6283": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/owner_bridge.py",
  "737f3125ec8f109309ae7c8f16d1983f993b027c8af0d056ddaa6d50bfd93c9a"
 ],
 "6284": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/start_n.py",
  "f7dcd0694141700249d70029053f55b3f36d33ebdd396b84c6a71da4b7c325a0"
 ],
 "6714": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/join2.py",
  "4ae07b274eb1a494d1c9c63a1f58a02af0ccbad4f95d980d9fb23e3ebeae4a6b"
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
 "7268": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/client_q.py",
  "288dac210246e2b732e786e56125450aefe7d8423339b9d03e9585b0c11e6319"
 ],
 "7269": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/parent_q.py",
  "09cd6f4d1bc0804125740bf679606768929c5b8cd10cabf54c45eed061d85a30"
 ],
 "7307": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/keeper_n.py",
  "8bd766168178f5148efdc76f057d22480bb7311378e8b0251b480cf5c6f62e5a"
 ],
 "7308": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/assemble.py",
  "2e4282cff7add8cebe8dde02bbe8e0ffe4bd31c099d0c928a985e942773ad5f1"
 ],
 "7310": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/owner_q2.py",
  "ea9f60f072babc3b45e5dd961d42da99254e52adae4dcf90bed950833fab83b3"
 ],
 "7405": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/issuer_joint.py",
  "8069264860287563a34355ce77b5b9c7afd091ea74d4e4522416705e27ee5be6"
 ],
 "7406": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/control_joint.py",
  "c184e9dcff045a6000564af3f680a1ff106ac155ab1f28de978d308b0b01811e"
 ],
 "7411": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/outer.py",
  "1728793e5e766df2b39c1456cfca0354e596de6cfac8ac884e2735696f932f69"
 ],
 "7544": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/CALL_R2.txt",
  "2617a6fc4c0225db5944cca096322700cbd79941bde5c6d11bbd325869a92a11"
 ],
 "7619": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/service_q3.py",
  "01bedb289774f01412c04cf359d55c6e33e0ca0f85320ceb17acef7bf594405d"
 ],
 "7620": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/worker_q3.py",
  "dfcfdeefa75a2b8857c946cc8e95b09bfb4b12cfe7c4d18b20251034eeba0562"
 ],
 "7660": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/sw01_r2/RECEIPT_SUPPORT8_R2.md",
  "20c9f3f953f8ca0591b7b9f5cc9bd56eb923a2b09f97e18de0dfb1fade5837de"
 ],
 "7661": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/sw01_r2/CLAIMS_RECEIPT_SUPPORT8_R2.txt",
  "78a0a126df23fd780a37cc259fdae5fe78270667043945992be7c093dfb10e83"
 ],
 "7712": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/HANDOFF_ND_Q4.md",
  "b7e53f7dc26beaf278abb91629add016a30ea8d5aacff247f38f72795f7d0995"
 ],
 "7713": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/CLAIMS_HANDOFF_ND_Q4.txt",
  "3133608b1ad10634913777cff750715a250e01ca228a57ded5f49a7d826326b4"
 ],
 "7715": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/side_expected.json",
  "5040b42390b47d08f9a3c2918ca1d9a41c7f92acc9fa48be38a3077092b2cb7c"
 ],
 "7716": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/CALL4.txt",
  "55e9a374ff07549a43e6fa533566e462166bc8d072d433767ad3221297fef04e"
 ],
 "7717": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/owner4.py",
  "40b612bbbf2a9db0f8173d40d8b01abd9c72288f7780a64703d148f86cc3aaf7"
 ],
 "7749": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/HANDOFF_Q5.md",
  "bd02d3ceae7aa8eb85ca6a7af44c27f6b5ce4c3175b9efbb44d7338df4d81e37"
 ],
 "7750": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/CLAIMS_HANDOFF_Q5.txt",
  "f8a7d2167da300d8779d91787a05aefa4320f17e0fef5a44ef6a15bcf6176d6d"
 ],
 "7751": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/CALL_Q5.txt",
  "f6761839481eb9f4d87e71c12351f95b33791f9a15c6db47b7c2226eaf033b06"
 ],
 "7752": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/issue_q5.py",
  "36c249d946c1d5710e572c4040bfadf715681f2fd7836f434b11337853906c67"
 ],
 "7761": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/HANDOFF_P12_29Q5_r2.md",
  "58d01c3386593274cf0e7520c1daf9f08d413215b4aceef161e13abeec00cdc4"
 ],
 "7762": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/CLAIMS_HANDOFF_P12_29Q5_r2.txt",
  "1303182744ac3755f488395bcc750d31f720cb064051137151663f6003f813cd"
 ],
 "7786": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/port5.py",
  "66f57fd63db29b51bb6a69ab07a2469a66cced54eba1a1f4f712488f7a029252"
 ],
 "7787": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/PORT5.txt",
  "d86252cbd7c43123447b287eed9fd2fe4bf850a2d3b7a367fbc8f712f1412629"
 ],
 "7788": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/RECEIPT_ND_SIDE3_Q5.md",
  "f765720a5b572ff3997443d91a6871c174ce73f6d829624949291476c9608170"
 ],
 "7789": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/CLAIMS_RECEIPT_ND_SIDE3_Q5.txt",
  "30dcd05dc0f5bc0e01d44b5056bf013f64b48cdadbccaf63c5fee548de44a7a2"
 ],
 "7792": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_check_12866_first.txt",
  "3ab5d0ec370ba8c447d429c39c29fd95fcce1e8d84133eeb642a19f7bb1d1f47"
 ],
 "8005": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/side4.py",
  "dc8a082a9c0922644c4edc8015a4a992529720dff50248c3eb20aa4435e923c0"
 ],
 "8103": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/side_bind.py",
  "6a8c70e276bfe18ead2a28b1540955f3807f52100875f0de626003c8ff4b42ba"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import json,re
rec=json.loads('\n'.join(raw(5238)))
ck('self thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',rec['turns'],['01a2c267-500f-74f3-b501-b3535e4c4f28'])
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
ck('nonzero',rc,[])
ck('destructive or external matches',bad,[])
ck('other patch or unguarded output',other,[])
print('unmapped tokens',sorted(opened-{Path(x[0]).name for x in ref.values()}-{'SKILL.md'}))
print('not covered: V8 and program internals, nested processes, post-capture tail; see manual supplement. No other sessions.')
out=['id\trole\tsource\tpath\tsha_or_ref']
def put(k,role,origin,path,h):
    out.append('\t'.join((str(k),role,origin,str(path),str(h))))
ck('session events',len(items),33)
ck('first action','zero_q6.py' in items[0]['command'],True)
ck('last action','pages_j.js' in items[-1]['command'],True)
for k,(path,h) in ref.items():
    i=int(k)
    if i in (3295,3296,3479,5152,5195,5196,5201,5212,5220,5222,5224,5226,5228,5231):role='工具'
    elif i in (7012,7013,7014,7015,5218,5219,5221,5223,7749,7750,7788,7789,7761,7762,7792):role='前提 R1'
    elif i in (5238,):role='前提 R5'
    elif i in (5232,5233,5234,5235,5236):role='前提 R4'
    elif i in (5127,5146,5161,5215,5216,7660,7661,8103,1249):role='背景'
    elif i in (709,1555,1575,1606,6283,6714,7307,7308,7310,7405,7406,7544,7712,7713,7716,7717,7751,7786,7787,5225,5229):role='前提 R3'
    else:role='前提 R2'
    if i in (5112,5127,5146,5152,5161,5195,5196,5201,5212):how='prior retained template, pin or excerpt'
    elif i in (3295,3296):how='gate executable or dependency'
    elif i in (5221,5223,5225,5227,5229,5234,5235,5236,5237,5238):how='local output and readback'
    elif i in (5220,5222,5224,5226,5228,5231,5232,5233):how='local Add File and execution or gate'
    elif i in (8005,1575,6714,1606,1214,7786,7717,7406,7310,1555):how='ordinary library loaded by C5232'
    elif i==3479:how='Codex own turn collector, pre and post pin'
    else:how='bound administrative, code or gate input'
    put(k,role,how,path,h)
for line in raw(7013):
    if line.strip():
        name,h=line.split()
        if name in ('research-core','research-analysis'):
            put('07','前提 R1','C7013 and C5221','C:/Users/12254/.codex/skills/'+name+'/SKILL.md',h)
for i,j in ((5221,5220),(5223,5222),(5225,5224),(5227,5226),(5229,5228),(5235,5231),(5236,5232)):
    data=raw(i)
    ck('finished '+str(i),data[-2:],['after observed '+ref[str(j)][1]+' expected '+ref[str(j)][1],'exit observed 0 expected 0'])
    ck('original PASS '+str(i),'RESULT: PASS' in data,True)
ck('releases',sum(l.startswith('release ') and re.match(r'^release \d+ ',l) is not None for l in data),35)
ck('planned single changes',sum(l.startswith('refused ') for l in data),8)
ck('sections',[l[:3] for l in data if re.match(r'^R6\d ',l)],['R61','R62','R63','R64'])
pair(T/ref['5233'][0],ref['5233'][1],ref['5234'][1])
table=raw(5237)[1:]
ck('ordinary table lanes',[sum(l.startswith(lane+'\t') for l in table) for lane in ('side','parent-only','software-reference')],[3,3,22])
put('directory','工具','New-Item',R.relative_to(T),'new records only')
put('python','工具','ordinary PC and gate',r'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe','original PC python')
put('python','工具','C5196 and C5236',r'C:\Program Files\WindowsApps\OpenAI.CodexPrimaryRuntime.v26-1221-1159-0_26.1221.1159.0_x64__3k8sg7r9htsxt\dependencies\python\python.exe','isolated -IB')
print('Scope: current Codex turn zero_q6 through collector retrieval. C3479 collector and scanner derived from C5212. No station command, SSH span or fresh site observation. C7761, C7788 and C7792 are the specifically named administrative records only. No expected missing local files. Same-generation business inputs are not requested local files.')
print('Manual supplement: retained V8 excerpts and Add File drafts. C5231 uses C3295 C3296 on cited material and adjacent receipts. C5232 loaded local ordinary libraries only; C710 parsed as syntax. No technical reads of business or private originals, actual side_receipt, grant, records from other sessions, registry rebuild or issuance. Standard interpreter internals are not file premises. Q5 administrative aliases are identical.')
print('Tail after capture: collector post-hash, snapshot, audit, premises, handoff and gate including receipt. No other actions planned.')
for name,kind in [('audit6.py','工具'),('records/audit6.txt','前提 R5'),('records/premises6.tsv','前提 R5'),('HANDOFF_Q6.md','背景'),('CLAIMS_HANDOFF_Q6.txt','工具'),('records/gate_handoff_q6.txt','工具')]:
    put('tail',kind,'manual local tail after session snapshot',(D/name).relative_to(T),'see handoff or receipt')
q=R/'premises6.tsv'
with q.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(q.read_bytes()).hexdigest())
print('RESULT: PASS')
