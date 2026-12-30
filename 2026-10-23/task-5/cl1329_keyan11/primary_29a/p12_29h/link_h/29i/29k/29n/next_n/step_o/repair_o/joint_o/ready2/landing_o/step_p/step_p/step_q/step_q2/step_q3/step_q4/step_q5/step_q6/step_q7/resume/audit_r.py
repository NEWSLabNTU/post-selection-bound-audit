from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[22]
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
 "709": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n2/pair_n2.py",
  "5ff22d480f47b4e401c5824cfb3da12a5e246adba3f615f4d7970f76bf1771c0"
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
 "5245": [
  "cl_mainline_coord_resume_20261226/takeover/ND_SCOPE_29Q7.md",
  "b6fd7a19c62a1907dc66bf99680482bcb2526cedee9689249b05e88ddea778fe"
 ],
 "5246": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_SCOPE_29Q7.txt",
  "8530a4117b5500d4c098e38b74d740cef889477ea6c436649ef68e15eaeb90e6"
 ],
 "5249": [
  "cl_mainline_coord_resume_20261226/takeover/ND_BOOK_29Q7.md",
  "ce1508f4891cdc741e46d3f03c46a1dc489725e7f3782c6bfe372b2989bc1d6a"
 ],
 "5250": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_BOOK_29Q7.txt",
  "896be7444a970417dd073fc45a89e3b101b1e5f12c0f6d5b12c75aa8654415e6"
 ],
 "5254": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/records/provenance7.txt",
  "9f08f8ead22323d97cd341d6a2a9f41f0d058f2b9d48a7f17eef47e2f54f42ed"
 ],
 "5258": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/records/live_source7.txt",
  "519428d96639fc007ce569f24c40bb25ec0e57f2c8c5a3e3aee4d74de9281009"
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
 "5265": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/review7.py",
  "fde0a8997ae9929d591ce6bc34cec0d740f55698850b3a0c866d84d47f476649"
 ],
 "5266": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/gate_q7.py",
  "1dda7e98456da849c296736dc45c5dcdecd351412d22b78bbc4c79ca120912e9"
 ],
 "5276": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/audit7.py",
  "5eb661ae8ccc838ad4a9831bd4c61dbb765b977c384a514ef57cd077e0e1010a"
 ],
 "5278": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/records/premises7.tsv",
  "8f50b7ce89c81b48bd6976133e2756ad54e4c669a0d4f01ab5445d9acf820adc"
 ],
 "5279": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/HANDOFF_Q7.md",
  "fcf9ebc0e08a9b19d65a321ffa4c18bf1ef6bfd552ed62e7f4e641ed31acf6d0"
 ],
 "5280": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/CLAIMS_HANDOFF_Q7.txt",
  "804b9d08d9251b9d7d3f5a4c36a2b70a928ca20a69b9c1fa82d4b3e9fd24314f"
 ],
 "5281": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/zero_r.py",
  "b7792ab6f0067ddec7f0cfca694f800ea23c4857eb094d51ebdc63e37f620b67"
 ],
 "5282": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/records/zero_r.txt",
  "3f3d3c57d830487f8fd1b53a1b0ac3d5bdd238339e40f64d5be10b3d4509cb1c"
 ],
 "5283": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/index_r.py",
  "0380c8e4655eada0e4b0eb2b26d331af1eccfbc6e4958f7feca7a23c2e31aa51"
 ],
 "5284": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/records/index_r.txt",
  "4810a5645a298f54db10965a7616ca612c766aab191f315a43fe138aa34623d9"
 ],
 "5285": [
  "cl1329_keyan11/REPORT_TOTAL_KEYAN11_20261221.md",
  "90771f918118cf7be1aaa396a1963f2995a6ec4ea894ce9df1e5bad84ef39529"
 ],
 "5286": [
  "cl1329_keyan11/TAKEOVER_KEYAN11_20261218.md",
  "69743323c3251086b982fbc47141d38c36c0e10fa888fed0338f13a28e916c5c"
 ],
 "5287": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/pointers_r.py",
  "d8634393ed281a8bc8900d6d3f93bf7a1c566a8fedbb6838709f743039582495"
 ],
 "5288": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/records/pointers_r.txt",
  "234659ec13f3bbc415f9827c8a137b0d3ac950fac4760693852dd9de2e0c7394"
 ],
 "5289": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/names_r.js",
  "d0ce4b2cbd8acef4433824444749e0f636af293b431ff6781a23c900f415ef72"
 ],
 "5290": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/records/names_r.json",
  "d566a1407cc2ba81d8efa561d773c64a2a4ba66179cd06e9015a10f040700dd6"
 ],
 "5291": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/locate_r.py",
  "07f185fba3220a6f436cf823b6abc87ece2a918fdab819cb3316b7645d8d75f1"
 ],
 "5292": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/records/locate_r.txt",
  "b19b1493d2b285bd8c63ea1fe1cd694f1248638237330e8f7f7a4d148cdc6012"
 ],
 "5293": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/clue_r.py",
  "e239979ee11f2c62b55b48073fe451d647e603ed1ebcba4fe869b2565cfdde43"
 ],
 "5294": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/records/clue_r.txt",
  "ade46ea0a4f574828feabbabf6c227e3799439398799329f0af7f5eae1d897db"
 ],
 "5295": [
  "cl1329_keyan11/REPORT_TOTAL_KEYAN11_20261222_r8.md",
  "11f4b125cc98dac973dc0e5964c6dfce47fc1df676568ca3c9488abcaed36469"
 ],
 "5296": [
  "cl1329_keyan11/ndp_t1_prelaunch/RELEASE_NDP_T1_FINAL03_20261224.md",
  "2714a4112753e47b8cb43ab0582bbaf670ba1fb8d1e104a8903cbd6c9addfcb0"
 ],
 "5297": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/admin_r.py",
  "55d1c9990a895148de15195a0731198a0824a265ae35f352ff52dab615a124b4"
 ],
 "5298": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/records/admin_r.txt",
  "672aeb513ab7fb7c941a2202caa832ab28d5b7d4ad629f7e642c9033cf62bc64"
 ],
 "5299": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/trace_r.py",
  "62da0949d31d221a2e5db85940ddfdf4a6cae024d2f9410d3c78fd617c299c7d"
 ],
 "5300": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/records/trace_r.txt",
  "0ae558b799c6f38b796342174e395ee824bc047784b8259fecad09d2493151d8"
 ],
 "5301": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/binding_r.py",
  "b2986ae10143d0fde47f2aedd8b8cb1c5ca17d139da8082fd82f371aa5eb7e2d"
 ],
 "5302": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/landing_r.py",
  "2079f0396155fa18e1f731180d81be20d5a2e859af6656b071d795b1ddfb1898"
 ],
 "5303": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/records/landing_r.txt",
  "4c78d6cf7793957a46d3502deac67236d206b04f1dc15a84b13a540530dd3768"
 ],
 "5304": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/FILES.json",
  "4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952"
 ],
 "5305": [
  "cl1329_keyan11/ndp_s5_port/l241/build241.py",
  "b2b4948338e0e07d5a076a8097fe338601b7c4dcf6a8a2c71f8e3e561e931272"
 ],
 "5306": [
  "cl1329_keyan11/ndp_s5_port/l241/build_p01_run01.txt",
  "e8201f2325ebbb89a1e56f738406b75d8019a7da068a80138935453a5caa4417"
 ],
 "5307": [
  "cl1329_keyan11/ndp_s5_port/l241/p01_SHA256SUMS.txt",
  "f6cdd5a0548677d56e652eaf97fd1da0ceb2278e14b8d53302d2ecdca83ebbb9"
 ],
 "5308": [
  "cl1329_keyan11/ndp_s5_port/l241/run_p01.template.sh",
  "b2ca7d557d96c5af2b7490803a0bb90bc42bb1553f5236c61f62be030860e20d"
 ],
 "5309": [
  "cl1329_keyan11/ndp_s5_port/l241/p01_call01.txt",
  "0f309b09eec89045f183dc234eae0125d0d1a369e88ebb96193df1cb8ec4d76d"
 ],
 "5310": [
  "cl1329_keyan11/ndp_s5_port/l241/p01b_call01.txt",
  "ab0c23262fa2565ce6c08f8bbdb76d7036880801071d2f924abf90d1065e86ef"
 ],
 "5311": [
  "cl1329_keyan11/ndp_s5_port/l241/run_p01b.sh",
  "4e86e2ff17cf38f997b8ce7889876a4b8c349145005a1c8c3ad0e6eda4aead02"
 ],
 "5312": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/format_r.py",
  "82189c21d86bb6862cb99c16bfca72fb23d4d7fc1c53b34293158925628b5c4c"
 ],
 "5313": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/records/format_r.txt",
  "300e667e07e4979f652bb02344e2cc85690d36bf8250754d3626cf9a13d5b132"
 ],
 "5314": [
  "cl_mainline_coord_resume_20261226/takeover/NDP_REVIEW_AND_WITNESS_30A.md",
  "1c65704de559654f7e69106a2f6e2964c2a520ba0b543e247181cbf311e3c399"
 ],
 "5315": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_NDP_REVIEW_AND_WITNESS_30A.txt",
  "68975f3ad32abcea238ec35000b6b9fde6d34f4b8da058bfec7f18d6481f4b69"
 ],
 "5316": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/zero30.py",
  "67b78c531e62736137a5e36faa5e843e75c6cbb74ab0f9c6b7732842611141d4"
 ],
 "5317": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/records/zero30.txt",
  "6fc1ca30b11e6c06ddb99b6060c7c580ab279d10aa2ea6426425b0fd9381ae22"
 ],
 "5318": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/proof30.py",
  "b6534257c00eac744b5bf0f4123239e14012e409824512224614681dc8cd5f81"
 ],
 "5319": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/records/proof30.txt",
  "a6a5ae805a9366becd5ebf754a97853817a3351121d4b26716e16d92cbf1d5c3"
 ],
 "5320": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/join_r.py",
  "49538bf79e364cb930b3eb7e67b6289de7dd9a72a7b406fd2f4ed7492348aefd"
 ],
 "5321": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/records/join_r.txt",
  "1f1e3ee4935ff42e6f1680d118080c20c891f432c892782d5c5236ea04efcd67"
 ],
 "5322": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/roles30.py",
  "04444b5d0a5e400960d4b3a779ae6aa6c3466da9470147ede79d52b5c0b92cb6"
 ],
 "5323": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/records/roles30.txt",
  "bd0cec50e84371b4043b7007df20682a1f11b925b310bb34cca14fd1ab437532"
 ],
 "5324": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/ports30.py",
  "7c0a8fe73b443fcbe235f6e53ce9efe3e7c8916411ee6dce1efb1a55e3036549"
 ],
 "5325": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/records/ports30.txt",
  "0dd4509114f442e3a542d20dd2b92dbac16c25a2e04e062c0ae147e9a3315b7a"
 ],
 "5326": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/issuer_joint.py",
  "8069264860287563a34355ce77b5b9c7afd091ea74d4e4522416705e27ee5be6"
 ],
 "5327": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/join2.py",
  "4ae07b274eb1a494d1c9c63a1f58a02af0ccbad4f95d980d9fb23e3ebeae4a6b"
 ],
 "5328": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/service_q3.py",
  "01bedb289774f01412c04cf359d55c6e33e0ca0f85320ceb17acef7bf594405d"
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
 "5332": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/axis_list.py",
  "85c3d891300dbc0fd88317c99bd15515fd76ae560272067d183b47cc3cfc7b9e"
 ],
 "5333": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/records/axis_list.txt",
  "d075a5a4d741d5b590db0e028c244627e7e4a4a2e4791b6fd80e042620ea8e18"
 ],
 "5334": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/axis_edge.py",
  "8d5883ee798796609f18cd8bed0d0fa669b4273679b136e9e22193d91ae6e5d2"
 ],
 "5335": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/records/axis_edge.txt",
  "bf1a9ca400c72018a9abd7eaebc35ce1bc9b1a287bef168f34f1bec23c0f8d37"
 ],
 "5336": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/branch30.py",
  "51439179c97687f92d3b228a7e15a83d35c5a0d6feec6b35232d67ab023642c9"
 ],
 "5337": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/records/branch30.txt",
  "f9f2b31f1d082481590d541262d2106b7e0a7facdb7ebe1da69ef7ad816f873b"
 ],
 "5338": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/execution30.py",
  "d6e9e10dc73d4f0a4d769148fc3613275ce05e1f390cac6e649b14a7048b6065"
 ],
 "5339": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/records/execution30.txt",
  "4454117ad26597e13ca42b699ccbdae5b3dab8770f16f6ad74d2fa24ffc27998"
 ],
 "5340": [
  "cl_mainline_coord_resume_20261226/takeover/ND_BOOK_30A.md",
  "8cc50d0d82285f56b1b0104d8333835a892b6caebcffc78aa60ba42e7d3328ba"
 ],
 "5341": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_BOOK_30A.txt",
  "ec76e44bb500e034165bb99db4a852947382152f337c5811d1890c7de36ded61"
 ],
 "5342": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/book30.py",
  "2762a141cf5426a543d6f0071b329e4b1ba87d60bc1cfef7681a461094a3c804"
 ],
 "5343": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/records/book30.txt",
  "13628c466afcf865ae2a990e5eb6c2bd1e07fed99d91cd43af9511137450c786"
 ],
 "5344": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/ticket30.py",
  "9778994863bed0c3359fd759b0abb196756f6e1f07d251e4e016afa9a4c268a8"
 ],
 "5345": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/terms30.py",
  "52cc328edc03e9f022b7be9a1aa39e164a7367560a351e5259728d9854b79943"
 ],
 "5346": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/records/terms30.txt",
  "56eedf228064ce495c0e461215cfdd9dfe068e9cbe9b1b2790dff600b953d768"
 ],
 "5347": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/linkage30.py",
  "78263ca8b960c1ec82b67aa4103c61cd14bea2c62fd51018545a249eb8eefb5f"
 ],
 "5348": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/records/linkage30.txt",
  "92bcb632334a918ee90f6c2b2343ce01b261f6ae0dd473b5ac47193ee030ba0e"
 ],
 "5349": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/review30.py",
  "be1c24bb080b08091671cc1b0fcb2d8798d85e5811bd08496dd4b6a9ae212f9d"
 ],
 "5350": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/shape30.py",
  "580adb131032bae97a045c92a739a361ecd406489c9f4b0cf432f2b4b03e4aef"
 ],
 "5351": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/records/shape30.txt",
  "c885cf9b8627f0ba59b578a8f0a7f6d50ddf5bf78f0767087a79cb77e5266871"
 ],
 "5352": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/independent30.py",
  "d60c74978f5770355355ec7993531bc76225c0da9b0d4606d83e29901d01cfab"
 ],
 "5353": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/verify30.py",
  "a6e4592fd7cf82dc02df132af2f90f77873462a4bf36456b561047b8d76878e0"
 ],
 "5354": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/gate_r.py",
  "b8d7625727fbafcb88a9eace05d4059482e8ac204eba8701335532d9cd108e25"
 ],
 "5355": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/PLAN_R.md",
  "bb562198900500ec1c7250878f37629e472c9ca4477a0f8d05eb76dfaaddf3ca"
 ],
 "5356": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/live30.py",
  "3471ffac3442c785d6398e1c059bc2833c1c0cabc9bd91a507af612ecbd070df"
 ],
 "5357": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/records/live30.txt",
  "45be4b82cc55986cbb0f07e2847149e81b06691caa26f5659802b54e10c0ec72"
 ],
 "5358": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/CALL_LIVE.txt",
  "c2adcfc471010e297716c7ce323eff41ccb5b01464fa2f2d3097bc8c07ab2cfa"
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
 "5362": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/records/link.txt",
  "e11b30dd9bbf2bc264471e5e4959c72a0963039fd2d05d965c57f9adb1cc6440"
 ],
 "5363": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/check_live.py",
  "1d7e3e23f145380bc1cc278f948b5fd0af4f5312fd4f15ebd22fa112c3efa262"
 ],
 "5364": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/import_map.py",
  "9cb258c71133390b7c6c53b7fd883e9b5f7ab1d551ecb21bbf6e3d7d050bd1ea"
 ],
 "5365": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/records/import_map.txt",
  "b95936210782c2d7e8e1e8e9b97fdb6f96da75dd346d06fa741b8e9ae0d95727"
 ],
 "5366": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/PLAN_LIVE.md",
  "a8a81df5145f2a29ba542a8930377cc33fd028cbee4ca9c35a04d5e758cdfb04"
 ],
 "5367": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/CLAIMS_PLAN_LIVE.txt",
  "3689b79d442ad202e815bf64dca071e1ff6a2f0d7729403ad12269e4f77e5234"
 ],
 "5368": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/records/gate_plan_live.txt",
  "33789d5aa4c1b478cbb3ef19ab71e3b12107d077bd1eb21877b90800dbf531eb"
 ],
 "5369": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/records/check_live.txt",
  "d27d1b53f4c272e19317ba9cd4cf86ec1ff5a696ba925e5b7dc27c59d7757413"
 ],
 "5370": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/records/session_r.json",
  "199ef63a3045cb89f31640867ea133721155cc52984abbcf50b564d9e80a51f6"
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
 "5444": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/owner_bridge.py",
  "737f3125ec8f109309ae7c8f16d1983f993b027c8af0d056ddaa6d50bfd93c9a"
 ],
 "5445": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/start_n.py",
  "f7dcd0694141700249d70029053f55b3f36d33ebdd396b84c6a71da4b7c325a0"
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
 "7129": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/HANDOFF_ND_29P_r2.md",
  "6bc63ee065d4f099ac522ab651d87dc5407ff62bcd21ac8f2b5c243ddd5c1c8e"
 ],
 "7230": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/HANDOFF_ND_29Q.md",
  "33dd5a1260db44e7593dad41cb9939a62d90e312e58ea282270af4fd8e0e59b2"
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
 "7712": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/HANDOFF_ND_Q4.md",
  "b7e53f7dc26beaf278abb91629add016a30ea8d5aacff247f38f72795f7d0995"
 ],
 "7716": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/CALL4.txt",
  "55e9a374ff07549a43e6fa533566e462166bc8d072d433767ad3221297fef04e"
 ],
 "7717": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/owner4.py",
  "40b612bbbf2a9db0f8173d40d8b01abd9c72288f7780a64703d148f86cc3aaf7"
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
 "7795": [
  "cl_mainline_coord_resume_20261226/takeover/P12_REAL_ADMISSION_29Q6.md",
  "679d4c2eff3d9b8758260ade3ddd281efc297514fe62a1ff7ef93f948017282b"
 ],
 "7796": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_REAL_ADMISSION_29Q6.txt",
  "d35677d98b5b404fc92fb9844c6811cbb16ed34843f1d6250897d21bdead84b1"
 ],
 "7887": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/build_stream.py",
  "f04105c92e1f0969778e2111db50e30077b86103360e52d620610f460bb67af3"
 ],
 "7888": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/HANDOFF_NDP_NEXT_N.md",
  "eec37a7dc77b2c2bb06d3ed6e6a5281f248678c81f239090f573fa5d8c9bd450"
 ],
 "7889": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/CLAIMS_HANDOFF_NDP_NEXT_N.txt",
  "0ab8b4b780a63f10caf78b01afb3c68dee5ea6ff35d5bb7acf6b91d4701b72ed"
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
 "7893": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/predict_ledger_r4.py",
  "0142140e6022829f5380ae07eb05b68a8ed59d0b1685902bd6cab186d9c270b8"
 ],
 "7894": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/cl1118_inputs/verify.py",
  "4bad2bdfb7bde81aa5c5cf4f021ce43f91c3118de0a65de587eed94fde6b2e54"
 ],
 "7895": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/cl1169_export/run.py",
  "d2aed61ded65a3c049f61ce308f63765acb5240e6a1519f0c5286264280f273b"
 ],
 "7896": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/parent30.py",
  "25388e06669a5d84ef07cfba561617f8709fddd9a3a433f4f1178def9cb39da4"
 ],
 "7909": [
  "cl_mainline_coord_resume_20261226/takeover/ND_SCOPE_29Q7.md",
  "b6fd7a19c62a1907dc66bf99680482bcb2526cedee9689249b05e88ddea778fe"
 ],
 "7910": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_SCOPE_29Q7.txt",
  "8530a4117b5500d4c098e38b74d740cef889477ea6c436649ef68e15eaeb90e6"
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
 "7918": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_resource_29q06.py",
  "c93c8f061e5488e0473416001ff2848e360eb47bb1a7ac65217d630372e442cb"
 ],
 "7919": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_resource_29q06.json",
  "55685ed698f0c730d34e686b2babcd3aa4b21fdffa63633bc07dd4a0723e118b"
 ],
 "7923": [
  "cl_mainline_coord_resume_20261226/takeover/ND_BOOK_29Q7.md",
  "ce1508f4891cdc741e46d3f03c46a1dc489725e7f3782c6bfe372b2989bc1d6a"
 ],
 "7924": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_BOOK_29Q7.txt",
  "896be7444a970417dd073fc45a89e3b101b1e5f12c0f6d5b12c75aa8654415e6"
 ],
 "7925": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n2/load_n2.py",
  "fdd117e91071bbfc735b24e1cab6ecb16c506d70cc242fd9abc74d655bf4edd7"
 ],
 "7926": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/SOFTWARE.tsv",
  "8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790"
 ],
 "7946": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/admit7.py",
  "32a83bfc6fedf7198a71e77a79c92441828d600d32bd3bc65c16d01e3b66e412"
 ],
 "7948": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/foreground6_r3.py",
  "bb5956f4d2e34c4aa948c7202cf991353a5afea8b7db98eff164d8f4c0f45c4e"
 ],
 "7977": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/HANDOFF_Q7.md",
  "fcf9ebc0e08a9b19d65a321ffa4c18bf1ef6bfd552ed62e7f4e641ed31acf6d0"
 ],
 "7978": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/CLAIMS_HANDOFF_Q7.txt",
  "804b9d08d9251b9d7d3f5a4c36a2b70a928ca20a69b9c1fa82d4b3e9fd24314f"
 ],
 "7979": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/review7.py",
  "fde0a8997ae9929d591ce6bc34cec0d740f55698850b3a0c866d84d47f476649"
 ],
 "7980": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/HANDOFF_ND_29Q7.md",
  "52f887df9265c4e354f7a992dcb9114a9b34af2db5a2c03de2dec0150796d4b8"
 ],
 "7981": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/CLAIMS_HANDOFF_ND_29Q7.txt",
  "d653d8e1d7b47a8114774d4091ead09e3f72ba6605f6d57a0cecfa7a10fca9cf"
 ],
 "8005": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/side4.py",
  "dc8a082a9c0922644c4edc8015a4a992529720dff50248c3eb20aa4435e923c0"
 ],
 "8141": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/HANDOFF_ND_29Q8.md",
  "6829c1511b5ecdd83a68c6af40590e6bbbf96e52af5a7e6e0002fd1a7daf372f"
 ],
 "8142": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/CLAIMS_HANDOFF_ND_29Q8.txt",
  "412825183e665dca99a233fd6e47f1dbc1ef36998aea9a763f230158296a1378"
 ],
 "8143": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/join8.py",
  "d493fe9e1800f52447e87c3aa0746af1215ae84fb8b667f7e6682ca6949b7042"
 ],
 "8145": [
  "cl_mainline_coord_resume_20261226/takeover/ND_CUSTODY_JOIN_29Q8.md",
  "3d1b6a56b245371c0f6c8dec236070952357d4544e5208a12b2360a87d87d46a"
 ],
 "8146": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_CUSTODY_JOIN_29Q8.txt",
  "26f63dd6a2e0386fe9fb6eacd4ad0bd34592abe37e808e79751b7c7d38a81f3c"
 ],
 "8319": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/ordinary8.json",
  "f99c106f46464234b9a4a5c8115345a4ec4372dc0747d43b267c27efc3c6a5b1"
 ],
 "8320": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/local8.json",
  "c468de6fa291bf8add492360de8878f6bc8b43fcb5cd522eae02994c5f6cabb8"
 ],
 "8322": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/pack8.py",
  "a47bf2910699da8976d1deb3ec34bb13909f9f3388dc9db0500ecece049163a8"
 ],
 "8330": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/CALL8.txt",
  "3bdfafc90f01ef63b9150aaee41aba1903a812b6ce57dcf941ce77b7727ad399"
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
 "8418": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_resource_30a_r2.py",
  "2916eaf19ac2a93eb7f3e5f56347b8c1e8ad4b209ab06ffa518f3e6908e1e17b"
 ],
 "8419": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_resource_30a.json",
  "aa9cf31659ca3c19bc8b266d31353fde74d0a6979e4bb455d3002b79491d5ca7"
 ],
 "8420": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_delta_30a_result.txt",
  "5ef70ca6b01781844989f2e3db28f347512c2558ac43ebc3b92b99712aee1fd4"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])
import json,re
rec=json.loads('\n'.join(raw(5370)))
ck('self thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',rec['turns'],['01a2c4c5-260c-7912-ae67-8ccb3cc2e663'])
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
ck('session events',len(items),135)
ck('commands and adds',(cmds,edits),(100,35))
ck('first action','zero_r.py' in items[0]['command'],True)
ck('last action','pages_j.js' in items[-1]['command'],True)
roles={"R1":[5245,5246,5261,5262,5282,5314,5315,5317,5340,5341,5343,7012,7013,7014,7015],"R2":[5265,5304,5305,5306,5307,5308,5309,5310,5311,5319,5321,7896,7946,7980,7981,8141,8142,7925,7926],"R3":[5323,5325,5346,5348,5351,5357,5358,5359,5360,5361,5362,5365,5369,1575,1606,7308,7310,7406,7948,7786,8005,8143,8319,8320,8322,8412,8413,8414,8418,8419,5326,5327,5328,5329,5330,5331],"R4":[5333,5335,5337,5339,5422,5423,5424,5425,5426,5427,5428,5429,5430,5434,5437,5438,5439,5441,5443,5444,5445,5446,5447,5449,5454,5455,5456,5457],"R5":[5363,5366,5367,5368,5370]}
runs={"5282":5281,"5284":5283,"5288":5287,"5292":5291,"5294":5293,"5298":5297,"5300":5299,"5303":5302,"5313":5312,"5317":5316,"5319":5318,"5321":5320,"5323":5322,"5325":5324,"5333":5332,"5335":5334,"5337":5336,"5339":5338,"5343":5342,"5346":5345,"5348":5347,"5351":5350,"5357":5356,"5365":5364,"5368":5354,"5369":5363}
seen=set()
for k,j in runs.items():
    lines=raw(int(k))
    h=ref[str(j)][1]
    ck('entry '+k,lines[0]=='before observed '+h+' expected '+h,True)
    ck('preserved '+k,lines[-2:]==['after observed '+h+' expected '+h,'exit observed 0 expected 0'],True)
    for line in lines:
        m=re.match(r'^present (.*) observed True expected True$',line)
        if m:seen.add(m[1])
for k,(path,h) in ref.items():
    i=int(k)
    name=Path(path).name
    group=[key for key,ls in roles.items() if i in ls]
    role='前提 '+','.join(group) if group else '背景'
    if i in runs.values() or i in (3295,3296,3479,5289,5266,5276):role='工具'
    if i in (5301,5344,5349,5352,5353,5355):
        how='saved unexecuted engineering draft, not live review or evidence of authority'
    elif i in (5289,3479):how='same session administrative collector, original JS before and after'
    elif i in (3295,3296):how='gate tool or dependency'
    elif i in runs.values():how='new local script, executed'
    elif k in runs or i in (5290,5370,5367):how='original PC record or snapshot'
    elif i in (5309,5310):how='named original administrative text, only SUMS_OK markers L13 / L10 used'
    elif i in (5359,5360,8414,1575):how='ordinary loaded module, administrative portion only'
    elif i in (5358,5361,5362):how='submitted ordinary record'
    elif i==5366:how='plan pinned and gated'
    elif name in seen:how='named PC source or administrative premise (includes bound-inventory aliases)'
    else:how='prior pointer, gate input or administrative version reference'
    put(k,role,how,path,h)
for line in raw(7013):
    if line.strip():
        name,h=line.split()
        if name in ('research-core','research-analysis'):
            put('07','前提 R1','C7013 and C5282','C:/Users/12254/.codex/skills/'+name+'/SKILL.md',h)
verified(5366,5367)
print('Actual collection: own Codex command and change items only, no messages or output payloads. No station commands.')
print('No news from other sessions was read. No private grant or operational call. Gate hashes its own pinned dependencies.')
print('Manual supplement: original coordinator instructions on the same turn; ordinary only. JS tool orchestration, source drafting and formatting, original collectors and SHA checks.')
print('After snapshot: collector post-pin, new session snapshot, audit script and output, new handoff, gate and adjacent receipt. No external actions.')
put('instructions','前提 R1','coordinator on this turn, addendum to C5314','bind8 version and single reviewer only','no second release')
put('directory','工具','created local working folder',R.relative_to(T),'records only')
put('interpreter','工具','PC only','python -B -X utf8 and PowerShell','no external host')
for name,kind in [('audit_r.py','工具'),('records/audit_r.txt','前提 R5'),('records/premises_r.tsv','前提 R5'),('HANDOFF_LIVE.md','背景'),('CLAIMS_HANDOFF_LIVE.txt','工具'),('records/gate_handoff.txt','工具')]:
    put('tail',kind,'manual tail after collection',(D/name).relative_to(T),'see original receipt')
q=R/'premises_r.tsv'
with q.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(q.read_bytes()).hexdigest())
print('RESULT: PASS')
