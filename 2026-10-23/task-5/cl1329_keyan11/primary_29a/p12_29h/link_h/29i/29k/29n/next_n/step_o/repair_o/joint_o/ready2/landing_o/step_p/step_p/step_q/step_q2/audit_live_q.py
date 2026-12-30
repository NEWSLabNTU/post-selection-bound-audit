from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[16]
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
 "810": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/runtime_n/runtime_n.py",
  "b4fa356a10fa485c45f35e4a19b8a52cdb99016fcb97e746e981a0ce6151d664"
 ],
 "1211": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/SOFTWARE.tsv",
  "8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790"
 ],
 "1227": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/issuer_candidate.py",
  "4b219499e111cf62e043918208f0f68441683cef0d4bf4a33d503b6a8e2f1d23"
 ],
 "1249": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ISSUER_INTERFACE.json",
  "00f638888cf9d24f8876aa2fb6dcd7acf8b4a4170276ba65651eeaf82e3f5121"
 ],
 "1321": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/install_ready/observer.py",
  "68a366336a44d47c74c0bed6ad95b591e508f6bee6ff93488256895945655d7b"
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
 "4708": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/events_p.py",
  "bed6d2311e55574d3f479ee60d3db606ed2e9c782f031791e8dbbed1701b4a46"
 ],
 "4730": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/bridge_p.py",
  "97c952ffd1d303495207507ab034809926de0112a5cd6a5f0f73bdf21ff91052"
 ],
 "4731": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/gate_bridge.py",
  "dbb70863c77a5971c9fb2b330b26f344bed1640a05f45a1878202d6040842d69"
 ],
 "4732": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/check_bridge.py",
  "248673306a219d0474906fab892215933c84c116c8b5bb15fd45b7576ee3cdb2"
 ],
 "4733": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/PLAN_BRIDGE.md",
  "15452e84abfb8e83a3915a94502962fb0c70ab14d978463b0f3a10e90c05df8e"
 ],
 "4744": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/BRIDGE_PORT.txt",
  "1034254870b6c812c19a88f536ea0bb9e39b5663002d2cef41d80c9978f09841"
 ],
 "4746": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/audit_bridge.py",
  "4961d8717a02b059a1b617c886fc4c22c36d486d881ebfdc8906e238d2e88e98"
 ],
 "4755": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/records/trace_placement.txt",
  "511c657e54dfac5569e8384a93921e21a6ca9758fbfebb41804cd136141cb35f"
 ],
 "4757": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/records/trace_worker.txt",
  "de4df14076e188f480a806f13ebb4bbaf1efb43de732525c45b6570d4f62498e"
 ],
 "4759": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/records/trace_consumers.txt",
  "2627a79faa551c239e4fbc6da264fc27e793f1678acd8552b8b495b33fb1f7a8"
 ],
 "4761": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/records/trace_supervision.txt",
  "0f86c0623f1488f5b9a0d546ae56e16a75600da0756fda8c478a4bbeed2db188"
 ],
 "4763": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/audit_placement.py",
  "e16586d0239560307123ef5cfaaa2ae898a16187df8691d51a4c0c099037e60d"
 ],
 "4766": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/PLACEMENT_29P.md",
  "48049b3b5b3060841a88f98fc88a474b31da77df03a309617cbeb5f99eb1ec89"
 ],
 "4767": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/CLAIMS_PLACEMENT_29P.txt",
  "9eff910fa975c442da178549155ea569f60742e1dfce277d836b3943683aff8a"
 ],
 "4769": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_RUNWAY_29Q.md",
  "7e0f470dab5cf8f650baf1829bf4bd6364895674c373cc97d9c4704a24ce6d9e"
 ],
 "4770": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_RUNWAY_29Q.txt",
  "96e711b694768cd025d1895420c877f20d60fa5aec6fdb26a7c39988247b0f84"
 ],
 "4771": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/zero_runway.py",
  "8be0c96c0e4495fc679bec667a9e0333d63edd8700df180e16f76f53baccfbdf"
 ],
 "4772": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/records/zero_runway.txt",
  "00d023159336f69afd4b70f038bf1596cfdc021e3878ed0b3147c36bc6e2cf8c"
 ],
 "4773": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/basis_q.py",
  "30b0ea3b71d970681b9545feb6bf6aa133b83e79bd216b3083dd58927d66b48c"
 ],
 "4774": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/records/basis_q.txt",
  "ce37d055a5df2170112e4aa352a2be3e6e2a429d6f6879bc902e51a72720efff"
 ],
 "4775": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/seams_q.py",
  "5db04edd14aa7c9643a96af04bd83439bd548c9bdf41222c84ada7c79be54b3b"
 ],
 "4776": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/records/seams_q.txt",
  "02d171384e81bc962f6c92396aeac33613f82d2c5a3008b96a95df58859f245c"
 ],
 "4777": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/prior_q.py",
  "c789f622e24c0be46f0dd833c581722a481e7a20c02b057a91ed1b788dae3ca2"
 ],
 "4778": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/records/prior_q.txt",
  "78a5cc3e5f8a69e7e4f7ddc70e5032b65277220ac05f73362ba65cb5a095ebed"
 ],
 "4779": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/ab_q.py",
  "8ff1ff21884399db35653663c883126fdeeda31d0fa5ad4bdcb52e71fda24647"
 ],
 "4780": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/records/ab_q.txt",
  "f26749c180ced026ac66a0d60be806ef0a5fa769d924d9331e5359b85cc453d4"
 ],
 "4781": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/client_q.py",
  "288dac210246e2b732e786e56125450aefe7d8423339b9d03e9585b0c11e6319"
 ],
 "4782": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/PORT_Q.txt",
  "ef2dbfc1630343da059b64b6bf01731b2a7856d6088e4d9f1bfc3310ab42eb38"
 ],
 "4783": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/gate_q.py",
  "e25d8ec47557512863a9a2d8d50fce2ae59b103f8e7af255835cb3ed4affb23a"
 ],
 "4784": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/parent_q.py",
  "09cd6f4d1bc0804125740bf679606768929c5b8cd10cabf54c45eed061d85a30"
 ],
 "4785": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/signatures_q.py",
  "e6e4ee7be5ffac7ed09e7017b2a371e4e527c63333a3dcf43b970d33fff588f9"
 ],
 "4786": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/records/signatures_q.txt",
  "399e79f3c777d813fe85b8b749136d9a4e27a3d103ded7c213c20ab4c67db23e"
 ],
 "4787": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/verify_q.py",
  "4b838033d3b825ae5bae5f69417d300c453cabf3a7bb001896e4e67af0a1d7e8"
 ],
 "4788": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/PLAN_Q.md",
  "713fe319836c8b19800fabea8898bdfc77e06ae6c57e987d44c2e17fa12bd4c4"
 ],
 "4789": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/CLAIMS_PLAN_Q.txt",
  "570fc3e551ec8d90fcd4687f4c2f46e3a6318c142ccd8ac572fd14dfc1151921"
 ],
 "4790": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/records/gate_plan_q.txt",
  "efe6d831a3cff80babdd4eab7f4115aa9b060c6fc4523eda2452083224f2ce03"
 ],
 "4791": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/records/verify_q.txt",
  "41443b0fa4a98b958d40be1896e7cea4fda27a99b104a1c1d5fd37e55998b581"
 ],
 "4792": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/WIRING_Q.txt",
  "aa268107422476af6883799d987d6b3d751ccea19886ffbd57ffb114948132cc"
 ],
 "4793": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/records/session_q.json",
  "fd9ba04aace6d4ae7614ac99f6f2cbf661a4eda38e842ee24324a10dc4d72bdb"
 ],
 "4794": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/audit_q.py",
  "2943ed15ff4b48fdfb7c169f04e3e30950ea78ef43659435658d0ddc006f5585"
 ],
 "4795": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/records/audit_q.txt",
  "50a09d101529de2315072dd7efcdcb4cac8081b77f1081d62dd7a2c22c09db7e"
 ],
 "4796": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/records/premises_q.tsv",
  "943744cddc1316b9fcc2f575bf4bdd42d7e096401e96e45fa7cad8ef73a8850a"
 ],
 "4797": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/HANDOFF_Q.md",
  "2676f715343cb922cd88b03b96dcfb35d7cfdd84c3103bdde16aee3c5c47d7db"
 ],
 "4798": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/CLAIMS_HANDOFF_Q.txt",
  "44b009baf9d2554d04805d00b4ba5c91ddfadd75a752f0e7b8eac3f29c2b2e00"
 ],
 "4799": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/records/gate_handoff_q.txt",
  "16893482eef0f55800ceb46363e1f163ce21d331b25d4fcde3ef3c88432f2ab4"
 ],
 "4827": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/link_n.py",
  "ef0749866de3ff83cbaedb4bce24f5d8e10c87f226d7a5d2fa2b9afd495c13cf"
 ],
 "4831": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py",
  "ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e"
 ],
 "4854": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/joint_n/teacher_r3/single_r3.py",
  "cbeded58a8fdc023edbd29bb668af3f5d492fd665d5f2763a743091753b9ead9"
 ],
 "4870": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/HANDOFF_AB_FIXED_29J.md",
  "36ed61218e2ae4b8881c80e39a3a42c8aa2c65b9afea10ad2230e21ea6409c64"
 ],
 "4871": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/AB_29J_STAGE.tsv",
  "3b2d530a3a4b5de812673d130f4851c4314c541a7681bf33423e7c2ccc84d776"
 ],
 "4872": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/next/owner_next_r2.py",
  "c55c529788c4d52638dc1a7d188ab50b1a9f3b5943e4458e976c21778b650ba8"
 ],
 "4900": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/worker_wf_k.py",
  "74247c4156e925360edb918fb63d37317b9647e2861e0a02447ad8def6a44577"
 ],
 "4901": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/measured_wf_k.py",
  "42e76f7e2d332a869fcd42dccc12dea66d9589c89b4bcdd91c8185ddca308f78"
 ],
 "4902": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/HANDOFF_AB_DOMAIN_29K.md",
  "743aaf77a47fe24e0393b1ee5e5a341b906817520b452dc3e8a4a15c92403973"
 ],
 "4903": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/HANDOFF_WF_29K_r2.md",
  "83a039cfb483a8ff2039c2308360a48daf49b79734f2e35058a7cb6dc69c2329"
 ],
 "4904": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/source_ab_29k.py",
  "1f5e2de3f049f1781804e69cd0e39f7c33d375b4b65d05dfb76d3ee8dccf55cf"
 ],
 "4905": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/worker_ab_29k.py",
  "513545139d439a27785d9e62c109e9c4c700d6c68fd09c0d467a220d65438b1a"
 ],
 "5012": [
  "cl_mainline_coord_resume_20261226/takeover/P12_ACTIVE_29K_r2.md",
  "3e837531e82324b859b26488758fee0a42ba4e9cdfd7afb26a66ebf9637887af"
 ],
 "5100": [
  "cl_mainline_coord_resume_20261226/takeover/JOINT_LIVE_SOURCES_29Q.md",
  "2e20834dc08c465aca24c6e27d41f02a0069e8e487cd42c1c3ce0bdf0ebb8d0a"
 ],
 "5101": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_JOINT_LIVE_SOURCES_29Q.txt",
  "5d4bdfad336777bc3bd0b7358338c99504296f9bc6f690327721d8748d7f3f22"
 ],
 "5102": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/zero_live_q.py",
  "c99e5975c8bb5cab9fcceb57463bef9c98533b79abd0811bf972ea76a050b978"
 ],
 "5103": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/records/zero_live_q.txt",
  "b95e94df3327d38b3c7916cecd75ac7ada8326ea79ee1604c2af0d525e7545fa"
 ],
 "5104": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/bind_live_q.py",
  "4efaa5e3babda8d9fedfce55d69a59a4cb4380186be1659dc75638d664d6224b"
 ],
 "5105": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/records/bind_live_q.txt",
  "1625cb640c80ac2c3e27a349d09edc1166cbd3f861fc4ac7ea9b239675628436"
 ],
 "5106": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/pins_live.py",
  "aad60187ed9525d22dd0692005a6cac50993f62749ea56ed02841bc475aea0ec"
 ],
 "5107": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/records/pins_live.txt",
  "f16c52565097154ac8aaaf0a003b5701747bf3d29d01b6ba4274ef37effe5d97"
 ],
 "5108": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/call_sites.py",
  "912a0b884f9d9f2c75b708c1596e9b7f8e3f3971c8889daf5b215dad16edb592"
 ],
 "5109": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/records/call_sites.txt",
  "84e1c2066cc2b35a6d888c326d5ac1da323991aae17476111574521124dcf533"
 ],
 "5110": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/PARENT_ONLY.tsv",
  "48d9d928ee00a8eb78f76ee7865bc8336fe7b6149a370ad0000cb0a9f5e9bea9"
 ],
 "5111": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/layout_live.py",
  "5f03d7b41e9ae2daa4695047c4297b0d069e334b530dd3a243f5071c454c2d64"
 ],
 "5112": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/records/layout_live.txt",
  "9084bc366b01c92c89b4491eddfa1ddfd24c8cc5122611f9db5cda36ec445ace"
 ],
 "5113": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/live_q2.py",
  "17b5657b388918d3d9d094a124554562bd2e9b19ce89de11b9fd227d2b9a5d71"
 ],
 "5114": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/deploy_q2.py",
  "f9a7216a09117e83c674f706e80a7a23afb2ecabbec402051b0e1d27cde3298b"
 ],
 "5115": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/verify_live.py",
  "d369d18f845dd7deb665b862291af34d232adc2d459bcbf8a6393882f6a170bf"
 ],
 "5116": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/gate_live.py",
  "94ebdda2a112d3119d499ccd47dc94189bcf0266f3a24232a1b52fc0eb29ac8a"
 ],
 "5117": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/CALL_LIVE_Q2.txt",
  "7018cd9df943d73d28cb7a8c0bf1b724cb5822e1430f05d299511d3eb6aa2a80"
 ],
 "5118": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/PLAN_LIVE_Q2.md",
  "e55e27daae7045ab9b5f590f69733cf9af22c40e3d9e6e0f9693d41869cc4784"
 ],
 "5119": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/CLAIMS_PLAN_LIVE_Q2.txt",
  "0f4a89ad53504b4826f0be17b3c585b5a93d26d851b84b0544a88c5c4e2e7ac4"
 ],
 "5120": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/records/gate_plan_live.txt",
  "0718fca769bd462ec5009751e3f84e8f0bbb288897b32dfc3e4982c677f05feb"
 ],
 "5121": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/records/verify_live.txt",
  "37a5882de702dc936d5ebe39915ed9f756fa6b07539d63c02c2ec58307550a45"
 ],
 "5122": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/PARENT_Q2.tsv",
  "abacdb54fb3ff0a92258cdd66b4b8a15d7e74a82a4d87eee0f7c9d3b34ca65cc"
 ],
 "5123": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/records/session_live_q.json",
  "ea2587c3a136ff41b6372e2d27bc7e460e17d6646bd8839b42fdb372ca33a266"
 ],
 "6281": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/foreground_29n.py",
  "ac586a02ae007b992277673645a4faa110a360d4b79fffe7f7b2c09ac5fd3164"
 ],
 "6283": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/owner_bridge.py",
  "737f3125ec8f109309ae7c8f16d1983f993b027c8af0d056ddaa6d50bfd93c9a"
 ],
 "6363": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/keeper_n.py",
  "a6db6c096278135490d5f0cc44ba473e92680b0c5163aa355442c65d0d79b626"
 ],
 "6429": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/WIRE.txt",
  "c91c6b46e02d1958c8a5b73a25426dddbcf7e2c4f54b34bde9c54d886aaaf380"
 ],
 "6676": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/parent_inproc.py",
  "f40ee86a8363daf6f8d7d79afeba238dc5effb6869d71f5d520026fe7b41381d"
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
 "7096": [
  "cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md",
  "60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945"
 ],
 "7097": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_BUDGET_29N.txt",
  "f0edb78049d8f814f3232a89759ac1cbbef25aff7ce50bf19d85ddb6622bd3c7"
 ],
 "7104": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/OBSERVER_PORT_P.txt",
  "6863a6f68fcd58e937277eee7f51d65d626a14c99d216d2f729a0e77fa573c89"
 ],
 "7117": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/HANDOFF_P.md",
  "35c3ba7633f03666add5d7914e476570b5b3d9c5f9df0e3acdfb7e255d79574e"
 ],
 "7118": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/CLAIMS_HANDOFF_P.txt",
  "e91060a749da5c0b4e447584743b41e762edf649e780a9d92803eb80b838be9f"
 ],
 "7129": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/HANDOFF_ND_29P_r2.md",
  "6bc63ee065d4f099ac522ab651d87dc5407ff62bcd21ac8f2b5c243ddd5c1c8e"
 ],
 "7130": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/CLAIMS_HANDOFF_ND_29P_r2.txt",
  "be0e07d38dca64a51a88a786a4df87ae060060dccaee49c9d136beefe1690e73"
 ],
 "7173": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/PLACEMENT_29P.md",
  "48049b3b5b3060841a88f98fc88a474b31da77df03a309617cbeb5f99eb1ec89"
 ],
 "7174": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/CLAIMS_PLACEMENT_29P.txt",
  "9eff910fa975c442da178549155ea569f60742e1dfce277d836b3943683aff8a"
 ],
 "7186": [
  "cl_mainline_coord_resume_20261226/takeover/P12_WOMD_29A_EVIDENCE.md",
  "7934849f84ef09d9559d1dd019a184446aac8ed7f40762765597c0f86d8ccf2e"
 ],
 "7187": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_WOMD_29A_EVIDENCE.txt",
  "df9adb94178c96ca24080acb6abd5222da74cea67f4459ddbc0a5b560d37f791"
 ],
 "7188": [
  "cl_mainline_coord_resume_20261226/takeover/records/initial_29q.txt",
  "3212c66eff54739c3f8d5e7a60ead6c38e58f5c7674bb4e5c8e26ac270beba24"
 ],
 "7193": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_RUNWAY_29Q.md",
  "7e0f470dab5cf8f650baf1829bf4bd6364895674c373cc97d9c4704a24ce6d9e"
 ],
 "7194": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_RUNWAY_29Q.txt",
  "96e711b694768cd025d1895420c877f20d60fa5aec6fdb26a7c39988247b0f84"
 ],
 "7230": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/HANDOFF_ND_29Q.md",
  "33dd5a1260db44e7593dad41cb9939a62d90e312e58ea282270af4fd8e0e59b2"
 ],
 "7231": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/CLAIMS_HANDOFF_ND_29Q.txt",
  "73e1bd5e0be6df01344b6257381deedee1a1950b31120fca6fe6c9a052fa22e6"
 ],
 "7261": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/CALL_Q2.txt",
  "61add995ce8d302a3cf10a6ed602576fe3fbcd3104a5702a9c52d09963bdfe23"
 ],
 "7262": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/PORT_Q2.txt",
  "7d0d5537a8482cde9302b39c1d2f9d08e1790e042a11a63c1fe107dca74f626f"
 ],
 "7268": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/client_q.py",
  "288dac210246e2b732e786e56125450aefe7d8423339b9d03e9585b0c11e6319"
 ],
 "7269": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/parent_q.py",
  "09cd6f4d1bc0804125740bf679606768929c5b8cd10cabf54c45eed061d85a30"
 ],
 "7270": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/PORT_Q.txt",
  "ef2dbfc1630343da059b64b6bf01731b2a7856d6088e4d9f1bfc3310ab42eb38"
 ],
 "7271": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/PLAN_Q.md",
  "713fe319836c8b19800fabea8898bdfc77e06ae6c57e987d44c2e17fa12bd4c4"
 ],
 "7272": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/CLAIMS_PLAN_Q.txt",
  "570fc3e551ec8d90fcd4687f4c2f46e3a6318c142ccd8ac572fd14dfc1151921"
 ],
 "7306": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/issuer_q2.py",
  "352bd70ac54012129c383c59c02ef4422126de098c50cd16f7119e5af96ddef8"
 ],
 "7307": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/keeper_n.py",
  "8bd766168178f5148efdc76f057d22480bb7311378e8b0251b480cf5c6f62e5a"
 ],
 "7309": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/control_q2.py",
  "2a2cc2c465fe7665f6ec92e96f8c069835bd7990944785043f30eea0029160ef"
 ],
 "7310": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/owner_q2.py",
  "ea9f60f072babc3b45e5dd961d42da99254e52adae4dcf90bed950833fab83b3"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import json,re
rec=json.loads('\n'.join(raw(5123)))
ck('self thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',rec['turns'],['01a2c22a-f1b4-7ce1-8b69-febb6ae45f5a'])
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
ck('events',len(items),106)
ck('first action','zero_runway.py' in items[0]['command'],True)
ck('last action','pages_j.js' in items[-1]['command'],True)
ck('new order','zero_live_q.py' in items[61]['command'],True)
for k,(path,h) in ref.items():
    i=int(k)
    if i in (3295,3296,3479,4731,4732,4746,4763,4771,4773,4775,4777,4779,4783,4785,4787,4794,5102,5104,5106,5108,5111,5116):role='工具'
    elif i in (7012,7013,7014,7015,5100,5101,5103,5105,4797,4798,4799,7193,7194,7230,7231,7271,7272,7173,7174):role='前提 R1'
    elif i in (5123,4796):role='前提 R5'
    elif i in (5115,5118,5119,5120,5121):role='前提 R4'
    elif i in (7261,7262,7268,7269,7270,4708,810,6676,6281,6714,4827,4831,4854,6429,5109,5110,5112,5113,5114,5117,5122,7306,7307,7309,7310,1211,1575,1606,4792,5107,7096,7097,7186,7187):role='前提 R2 R3'
    else:role='背景'
    put(k,role,'command or patch' if Path(path).name in opened else 'bound file or prior excerpt',path,h)
for line in raw(7013):
    if line.strip():
        name,h=line.split()
        if name in ('research-core','research-analysis'):
            put('07','前提 R1','C5103','C:/Users/12254/.codex/skills/'+name+'/SKILL.md',h)
for i,j in [(5103,5102),(5105,5104),(5107,5106),(5109,5108),(5112,5111),(5121,5115)]:
    lines=raw(i)
    ck('finished '+str(i),lines[-3:],['RESULT: PASS','after observed '+ref[str(j)][1]+' expected '+ref[str(j)][1],'exit observed 0 expected 0'])
pair(T/ref['5118'][0],ref['5118'][1],ref['5119'][1])
for i in range(9):
    put('fixture'+str(i),'背景','prior C4787',(D.parent/'records'/('local_q%d.dat'%i)).relative_to(T),'C4796')
rows=raw(5122)
ck('sheet lines',len(rows),10)
ck('sheet location classes',[z.split('\t')[0] for z in rows[1:]],['flat_parent_only']*8+['holder_in_memory'])
for k,row in zip((6676,7269,7268,4708,6714,7309,1575,5113,5114),rows[1:]):
    place,name,n,h,path=row.split('\t')
    ck('pinned inventory '+name,(path,h,name),(*ref[str(k)],Path(ref[str(k)][0]).name))
    src=T/path
    ck('length '+name,src.stat().st_size,int(n))
    if place=='flat_parent_only':
        p=R/'flat'/name
        ck('local flat '+name,hashlib.sha256(p.read_bytes()).hexdigest(),h)
        put('flat','前提 R4','C5115 local test only',p.relative_to(T),h)
for p in (D.parent/'records',R,R/'flat'):
    put('dir','工具','output tree',p.relative_to(T),'new local only')
print('Supplement: this single thread through the second collector read inclusive. Includes the previous tail. C4796 lists original prerequisites. V8 template editing and saved excerpts, C3479 collector, C5115 flat copies and P._load three embedded source members are included manually, no extra files for in-memory execution. Standard interpreter imports omitted.')
print('C4783 and C5116 run the pinned v6 gate on their cited ordinary files. After snapshot: collector post-hash, snapshot write, scan, handoff, gate and hashes. No site requests, station readings, SSH lines, real input, credentials or expected missing PC files. Deployment and counters intentionally not sought.')
for name,kind in [('audit_live_q.py','工具'),('records/audit_live_q.txt','前提 R5'),('records/premises_live_q.tsv','前提 R5'),('HANDOFF_LIVE_Q2.md','背景'),('CLAIMS_HANDOFF_LIVE_Q2.txt','工具'),('records/gate_handoff_live.txt','工具')]:
    put('tail',kind,'after cutoff',(D/name).relative_to(T),'see handoff or receipt')
q=R/'premises_live_q.tsv'
with q.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(q.read_bytes()).hexdigest())
print('RESULT: PASS')
