from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[21]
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
 "4852": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n2/owner_n2.py",
  "6ac8c9676f912fcf08d5fc32078f57c3082d7e8d2271612f61a2edacd1ffab55"
 ],
 "5218": [
  "cl_mainline_coord_resume_20261226/takeover/P12_REAL_ADMISSION_29Q6.md",
  "679d4c2eff3d9b8758260ade3ddd281efc297514fe62a1ff7ef93f948017282b"
 ],
 "5219": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_REAL_ADMISSION_29Q6.txt",
  "d35677d98b5b404fc92fb9844c6811cbb16ed34843f1d6250897d21bdead84b1"
 ],
 "5221": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/records/zero_q6.txt",
  "61dede06f16e73a0e5950b143b29e999739b9ff491d27d7257f2569957a62e34"
 ],
 "5223": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/records/basis_q6.txt",
  "ed60b6040ce51fab23e5c9c8001838d1319d0da3e75a401a04cc4450c605d9e9"
 ],
 "5225": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/records/contracts_q6.txt",
  "e26a6ad94489153f6ac64e99147055217c287936cb2c0db011c38e4a20b1fe5f"
 ],
 "5227": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/records/inputs_q6.txt",
  "5c6ac5465db98ca57a9afe76af6e21bcce6ce44f46d479e3c8239d46f5f6f5ec"
 ],
 "5229": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/records/schema_q6.txt",
  "162e8cb7d130482976f8aebc7f6649eae36d781af446467478f8485c9abf3480"
 ],
 "5231": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/gate_q6.py",
  "29b31570ebfc47cb860e8368bf6553a2470bc85be059b6b0db181037f64bb022"
 ],
 "5232": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/verify_q6.py",
  "edf8d34de81824a7017703a6b74dd281963bb921a45494b5602ab5a0c8c89b76"
 ],
 "5236": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/records/verify_q6.txt",
  "6576d2bc1c600b1541f6d02d4e7f274abed6fd58afdc68750ab14cfce7962eca"
 ],
 "5239": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/audit6.py",
  "8c5c10e7c0cb3f11196e9145ddee46fff89eb37bcf6ae44814dac5637265ed17"
 ],
 "5242": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/HANDOFF_Q6.md",
  "bff0094201e1d3d85dc9676f21acb45458fb594133c4dcbc83f792afdfdb8346"
 ],
 "5243": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/CLAIMS_HANDOFF_Q6.txt",
  "909e08eb0f926599a85adb75af6a862565c69721c1b70c48da4ea20459fc919d"
 ],
 "5245": [
  "cl_mainline_coord_resume_20261226/takeover/ND_SCOPE_29Q7.md",
  "b6fd7a19c62a1907dc66bf99680482bcb2526cedee9689249b05e88ddea778fe"
 ],
 "5246": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_SCOPE_29Q7.txt",
  "8530a4117b5500d4c098e38b74d740cef889477ea6c436649ef68e15eaeb90e6"
 ],
 "5247": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/zero_q7.py",
  "ab9bcae05f8837ea980bf6bdf0c2207120cd7c5720b0f5d30af19c753d314590"
 ],
 "5248": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/records/zero_q7.txt",
  "20a0d9480bd5be6d52339e78578fce9d2bcae6fbd7ceea3f68a065fe96698d3c"
 ],
 "5249": [
  "cl_mainline_coord_resume_20261226/takeover/ND_BOOK_29Q7.md",
  "ce1508f4891cdc741e46d3f03c46a1dc489725e7f3782c6bfe372b2989bc1d6a"
 ],
 "5250": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_BOOK_29Q7.txt",
  "896be7444a970417dd073fc45a89e3b101b1e5f12c0f6d5b12c75aa8654415e6"
 ],
 "5251": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/bookzero7.py",
  "49cced734ded700763e282fa91c5fad4c23c51d339d152ba669d36af5d15a4b4"
 ],
 "5252": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/records/bookzero7.txt",
  "bebdac8e43718adaf1367e6c6aa7178b2ed2a2a352af7aa427c7c5e60b72a2d3"
 ],
 "5253": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/provenance7.py",
  "d4af2a63876b62534dba8c1b006a8b72c7d539f798228928e8a52486ca7c62f9"
 ],
 "5254": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/records/provenance7.txt",
  "9f08f8ead22323d97cd341d6a2a9f41f0d058f2b9d48a7f17eef47e2f54f42ed"
 ],
 "5255": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/public7.py",
  "2dbe719c485ead5ed23f3ca845985c8ade9ed2e4e5ef8b3ac3d10c3798c63fd2"
 ],
 "5256": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/records/public7.txt",
  "14a81e5502bab7011c13c32cebe81997a70aa2b7c6a619cb14bfec2ec249e095"
 ],
 "5257": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/live_source7.py",
  "8803dd327723121f6414ebb3257f0d88574855c26dd868a180e94b65ba24ef31"
 ],
 "5258": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/records/live_source7.txt",
  "519428d96639fc007ce569f24c40bb25ec0e57f2c8c5a3e3aee4d74de9281009"
 ],
 "5259": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/shape7.py",
  "3a54a2129130dc44eff0ec56134f27577f25fea7fc265827ceb37aea026c8c28"
 ],
 "5260": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/records/shape7.txt",
  "35e995993699394313d9b68a2058f0a09bf30c8c76f649dfd8d87a93d6c235b4"
 ],
 "5261": [
  "cl_mainline_coord_resume_20261226/takeover/ND_TWO_BYTES_29Q7.md",
  "70b613aa07fa3ff39f68102b1f68d9b0d23225ddef08d8e6929a04ec4ace2156"
 ],
 "5262": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_TWO_BYTES_29Q7.txt",
  "b42696868548f590e88d0c93a72e0ced583cda7561a59e19ec9fba7774edc274"
 ],
 "5263": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/pairzero7.py",
  "7b25de87ce072ae362ad66d0431090b3b7531bbd66d94958a05a62d91e1c199b"
 ],
 "5264": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/records/pairzero7.txt",
  "876b24a9e217f31ce66a2430c54b7c53fce4511b4ab7f3bdde382b34f228c47a"
 ],
 "5265": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/review7.py",
  "fde0a8997ae9929d591ce6bc34cec0d740f55698850b3a0c866d84d47f476649"
 ],
 "5266": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/gate_q7.py",
  "1dda7e98456da849c296736dc45c5dcdecd351412d22b78bbc4c79ca120912e9"
 ],
 "5267": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/notice7.js",
  "68ac6bf946694d9bf7c5e8b9c601feab2fdb8497434339ae3d9dfc2b1c1ec94d"
 ],
 "5268": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/records/notice7.json",
  "6e09d2c8bd3ee258506734975262881961f00b8335935e4f8db24cdad7eaa114"
 ],
 "5269": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/verify7.py",
  "94da87b8126c3d69069a8a47bfd3d789bcfac106fe89caa458d40afc49bc193f"
 ],
 "5270": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/PLAN_Q7.md",
  "f76954494063b9fbffd12beaf9426d8333a1e1b9c7735e8f047e0bcb8961c0c1"
 ],
 "5271": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/CLAIMS_PLAN_Q7.txt",
  "02064d0caebc5e47a985914cd3895a54f4f50dc3bfefe3d18b4e031be5994af5"
 ],
 "5272": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/records/gate_plan_q7.txt",
  "2c50a0c46baa456b08b87cb468570e67e93b566670975673ec5503efb53f4a2f"
 ],
 "5273": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/records/run7.txt",
  "2f6faeb1d406e7f84650cce0a845195883b1e431ef9700e4422b45fa85879e2c"
 ],
 "5274": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/records/verify7.txt",
  "b16e82d4150c7c68425cf9711705d5dee2b19b059d1bba867a3b098a44fc55aa"
 ],
 "5275": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/records/session7.json",
  "955c50fda0ed09d21f7305d7c045de08998d157b909451b44904636fb371212c"
 ],
 "7001": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/HANDOFF_ND_KIT_r2.md",
  "239aa6203827aa6709b194d3b9e0302fd83bec8257089781b9fe3994b63f4663"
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
 "7019": [
  "cl_mainline_coord_resume_20261226/takeover/P12_ND_ORIGINAL_KIT_29O.md",
  "f58e97f7b918c26d284e2c517f5d90d2197a2ae2678b2760c67f6f6ced2380b3"
 ],
 "7026": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/CLAIMS_HANDOFF_ND_KIT_r2.txt",
  "8e36a20e53d2f6efc8aa7563c21c0c1503b9319fda2870496384e8b5edf28f45"
 ],
 "7037": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_ND_ORIGINAL_KIT_29O.txt",
  "8cba639f3c6c489490ccc0d6640a0d4c99b38e4a9ab7b39a3086861944a6c483"
 ],
 "7129": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/HANDOFF_ND_29P_r2.md",
  "6bc63ee065d4f099ac522ab651d87dc5407ff62bcd21ac8f2b5c243ddd5c1c8e"
 ],
 "7130": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/CLAIMS_HANDOFF_ND_29P_r2.txt",
  "be0e07d38dca64a51a88a786a4df87ae060060dccaee49c9d136beefe1690e73"
 ],
 "7230": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/HANDOFF_ND_29Q.md",
  "33dd5a1260db44e7593dad41cb9939a62d90e312e58ea282270af4fd8e0e59b2"
 ],
 "7231": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/CLAIMS_HANDOFF_ND_29Q.txt",
  "73e1bd5e0be6df01344b6257381deedee1a1950b31120fca6fe6c9a052fa22e6"
 ],
 "7308": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/assemble.py",
  "2e4282cff7add8cebe8dde02bbe8e0ffe4bd31c099d0c928a985e942773ad5f1"
 ],
 "7310": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/owner_q2.py",
  "ea9f60f072babc3b45e5dd961d42da99254e52adae4dcf90bed950833fab83b3"
 ],
 "7406": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/control_joint.py",
  "c184e9dcff045a6000564af3f680a1ff106ac155ab1f28de978d308b0b01811e"
 ],
 "7542": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/HANDOFF_ND_JOINT_R2.md",
  "fab7ccba2516a2cf6439b954181b8c215a1a49dd97d2e4ebf76e956f54d47544"
 ],
 "7543": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/CLAIMS_HANDOFF_ND_JOINT_R2.txt",
  "05860b9a539ac03be1747a705a2b5ee85ece216bc6453aab0cccd027eeac081f"
 ],
 "7712": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/HANDOFF_ND_Q4.md",
  "b7e53f7dc26beaf278abb91629add016a30ea8d5aacff247f38f72795f7d0995"
 ],
 "7713": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/CLAIMS_HANDOFF_ND_Q4.txt",
  "3133608b1ad10634913777cff750715a250e01ca228a57ded5f49a7d826326b4"
 ],
 "7716": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/CALL4.txt",
  "55e9a374ff07549a43e6fa533566e462166bc8d072d433767ad3221297fef04e"
 ],
 "7717": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/owner4.py",
  "40b612bbbf2a9db0f8173d40d8b01abd9c72288f7780a64703d148f86cc3aaf7"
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
 "7795": [
  "cl_mainline_coord_resume_20261226/takeover/P12_REAL_ADMISSION_29Q6.md",
  "679d4c2eff3d9b8758260ade3ddd281efc297514fe62a1ff7ef93f948017282b"
 ],
 "7796": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_REAL_ADMISSION_29Q6.txt",
  "d35677d98b5b404fc92fb9844c6811cbb16ed34843f1d6250897d21bdead84b1"
 ],
 "7868": [
  "cl_mainline_coord_resume_20261226/takeover/records/dt_reservation_29q5.json",
  "f9c458aa8874decdadc0b01a0d69866926988e39813492b5970a9ed04ab617d1"
 ],
 "7890": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/HANDOFF_Q6.md",
  "bff0094201e1d3d85dc9676f21acb45458fb594133c4dcbc83f792afdfdb8346"
 ],
 "7891": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/CLAIMS_HANDOFF_Q6.txt",
  "909e08eb0f926599a85adb75af6a862565c69721c1b70c48da4ea20459fc919d"
 ],
 "7892": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/records/ordinary_q6.tsv",
  "1581c9a5015e3d4c0f38f6cecb8492b79c13ee42ae4854b4b397fdd93ece9b30"
 ],
 "7912": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_29q5_12866_live.py",
  "49a69a6997a6510f2b97de9d6b79e258b749fcc73b43cd7b689144a54b7d5181"
 ],
 "7913": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_frame_29q5_12866_live.py",
  "b042deb6b47693f6dc2bd57f9a9c117fb792d071099b62dcdd73f09dd4f5c858"
 ],
 "7914": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_issue_q5_12866_live.py",
  "fefc34f63562242858abf8cf6e98c805e47381b56e180b032759c2e1653b3aa2"
 ],
 "7915": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_rebind_12866_live_plan.txt",
  "50c98e7635fd088618c21079f733ce8924b0d35e4dcf2f24bb95c75aeebedcaf"
 ],
 "7918": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_resource_29q06.py",
  "c93c8f061e5488e0473416001ff2848e360eb47bb1a7ac65217d630372e442cb"
 ],
 "7919": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_resource_29q06.json",
  "55685ed698f0c730d34e686b2babcd3aa4b21fdffa63633bc07dd4a0723e118b"
 ],
 "7920": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_rebind_12866_live_result.txt",
  "bf038937adb7374e0a3a4192ca8f4e21fad1887bf8b8be8d2f66aa5444cdc16c"
 ],
 "7921": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_rebind_12866_live_test.py",
  "ed9a51ed3bec6d2988ad3c14d074e220cfe20722326d282f88f754ade825d855"
 ],
 "7925": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n2/load_n2.py",
  "fdd117e91071bbfc735b24e1cab6ecb16c506d70cc242fd9abc74d655bf4edd7"
 ],
 "7926": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/SOFTWARE.tsv",
  "8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790"
 ],
 "8005": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/side4.py",
  "dc8a082a9c0922644c4edc8015a4a992529720dff50248c3eb20aa4435e923c0"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import json,re
rec=json.loads('\n'.join(raw(5275)))
ck('self thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',rec['turns'],['01a2c276-ef22-70c3-b2a1-3db80f1161a1'])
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
ck('session events',len(items),53)
ck('commands and adds',(cmds,edits),(40,13))
ck('first action','zero_q7.py' in items[0]['command'],True)
ck('last action','pages_j.js' in items[-1]['command'],True)
for k,(path,h) in ref.items():
    i=int(k)
    if i in (5247,5251,5253,5255,5257,5259,5263,5266,5267,5239,5231,5232,3295,3296,3479):role='工具'
    elif i in (7868,7014,7015,5218,5219,5221,5223,5225,5227,5229,5242,5243,7019,7037,7915,7921):role='背景'
    elif i in (5245,5246,5248,5249,5250,5252,5261,5262,5264,7012,7013,7890,7891,7788,7789,7795,7796,7761,7762):role='前提 R1'
    elif i in (5254,709,710,1211,1249,1555,1575,1606,4852,7001,7026,7129,7130,7230,7231,7542,7543,7712,7713,7925,7926,5268):role='前提 R2'
    elif i in (5269,5270,5271,5272,5273,5274,5236):role='前提 R4'
    elif i==5275:role='前提 R5'
    else:role='前提 R3'
    if i in (7868,7014,7015):how='citation pointer only, no direct file read'
    elif i in (5218,5219,5221,5223,5225,5227,5229,5231,5232,5239,5242,5243):how='retained prior material or tool source, Q6 aliases in Q7'
    elif i in (3295,3296):how='gate executable or dependency'
    elif i in (5248,5252,5254,5256,5258,5260,5264,5268,5271,5272,5273,5274,5275):how='local output, snapshot or gate receipt'
    elif i in (5247,5251,5253,5255,5257,5259,5263,5266,5267,5269):how='new local script, executed'
    elif i in (5265,7914,7786,1575):how='ordinary library in C5269, protected functions not invoked'
    elif i==3479:how='original Codex command and file collector'
    elif i==5270:how='plan created, pinned and gated'
    else:how='named administrative, ordinary code or gate input'
    put(k,role,how,path,h)
for line in raw(7013):
    if line.strip():
        name,h=line.split()
        if name in ('research-core','research-analysis'):
            put('07','前提 R1','C7013 and C5248','C:/Users/12254/.codex/skills/'+name+'/SKILL.md',h)
for i,j in ((5248,5247),(5252,5251),(5254,5253),(5256,5255),(5258,5257),(5260,5259),(5264,5263),(5272,5266),(5273,5269)):
    data=raw(i)
    ck('finished '+str(i),data[-2:],['after observed '+ref[str(j)][1]+' expected '+ref[str(j)][1],'exit observed 0 expected 0'])
    if i!=5273:ck('original PASS '+str(i),'RESULT: PASS' in data,True)
data=raw(5274)
ck('end of local check',data[-1],'RESULT: PASS')
ck('releases',sum(re.match(r'^release \d+ ',l) is not None for l in data),23)
ck('planned negatives',sum(l.startswith('rejected ') for l in data),6)
ck('call signatures',sum(l.startswith('call parameters ') for l in data),5)
ck('sections',[l[:3] for l in data if re.match(r'^R7\d ',l)],['R71','R72','R73','R74'])
pair(T/ref['5270'][0],ref['5270'][1],ref['5271'][1])
n=json.loads('\n'.join(raw(5268)))
ck('own turn notice search',n['tid'],rec['turns'][0])
ck('notice collector',n['collector'],dict(before=ref['5267'][1],after=ref['5267'][1]))
print('Administrative notice source: direct coordinator delegation to this turn, ND_TWO_BYTES_29Q7 after notice of order. Retained event reader lacks full forwarded messages. No assertion of a separate signed copy or private authority.')
print('Manual supplement: memory-only input to C5269 via TTY, two authorized administrative software counts, in notice order. No private paths, pins, software or signatures collected by that input. C5273 C5274 include the actual run and local comparisons. C5268 contains collector metadata only.')
print('Commands from first zero_q7.py preparation to current-turn collector retrieval. No station commands, no SSH record spans, no fresh site measurements. No expected missing local files. Outstanding protected inputs are outside this inventory.')
print('Omitted internals: V8 retained text and draft creation; C5269 loads only C5265 C7914 C7786 C1575 as ordinary modules. C5266 invokes C3295 C3296 on cited materials. Standard interpreter internals are not file premises. No import of the live frame or book; no ledger selection. C5239 is the source of this local scanner.')
print('Tail after snapshot: collector post-hash, local session Add File, audit with premises, handoff and gate with adjacent receipt. No other tool actions needed.')
put('input','前提 R2','original holder via coordinator in this turn, two software lengths plus role and confirmation','ND_TWO_BYTES_29Q7','manual in-memory transfer, no retained signature')
put('directory','工具','New-Item',R.relative_to(T),'new records only')
put('python','工具','Windows PC Python and local gate',r'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe','PC Python')
for name,kind in [('audit7.py','工具'),('records/audit7.txt','前提 R5'),('records/premises7.tsv','前提 R5'),('HANDOFF_Q7.md','背景'),('CLAIMS_HANDOFF_Q7.txt','工具'),('records/gate_handoff_q7.txt','工具')]:
    put('tail',kind,'manual local tail after session snapshot',(D/name).relative_to(T),'see handoff or receipt')
q=R/'premises7.tsv'
with q.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(q.read_bytes()).hexdigest())
print('RESULT: PASS')
