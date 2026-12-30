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
 "5265": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/review7.py",
  "fde0a8997ae9929d591ce6bc34cec0d740f55698850b3a0c866d84d47f476649"
 ],
 "5314": [
  "cl_mainline_coord_resume_20261226/takeover/NDP_REVIEW_AND_WITNESS_30A.md",
  "1c65704de559654f7e69106a2f6e2964c2a520ba0b543e247181cbf311e3c399"
 ],
 "5315": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_NDP_REVIEW_AND_WITNESS_30A.txt",
  "68975f3ad32abcea238ec35000b6b9fde6d34f4b8da058bfec7f18d6481f4b69"
 ],
 "5328": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/service_q3.py",
  "01bedb289774f01412c04cf359d55c6e33e0ca0f85320ceb17acef7bf594405d"
 ],
 "5329": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/worker_q3.py",
  "dfcfdeefa75a2b8857c946cc8e95b09bfb4b12cfe7c4d18b20251034eeba0562"
 ],
 "5361": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/ordinary30a.json",
  "33ae51c3342e463395cd58f09188e155e08026135a3f29a9c1c7f3fe0a163672"
 ],
 "5377": [
  "cl_mainline_coord_resume_20261226/takeover/ND_AUTHORITY_30C.md",
  "380caf1345ecd04c93001aaacb7e079170003037f8ad429cb2a0bbf44f8f1a8d"
 ],
 "5378": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_AUTHORITY_30C.txt",
  "6f5ee70c13fc098841a3a96853b7975e86b82d2cc008f6f0a7e7cbab6d114dfa"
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
 "8279": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/REVIEW_C.md",
  "54d1700ee07a5f0edbd2704fc9e354f0056fd2b614a0895ab1bda006e09fe666"
 ],
 "8280": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/CLAIMS_REVIEW_C.txt",
  "ba3f63c2a9aedeae773cb8cd0f570f96caa02975373b2c6b6825cb0505da2a30"
 ],
 "8412": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_30a.py",
  "ccb10f5ca53fec7345b070935053a89600dcab5fdcaa7b345bd4789e5b65eb0e"
 ],
 "8413": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_frame_30a.py",
  "6fa97e6e44591fa37b17b44c7eb2dcc46f3b0e88683bdd298de0e421960f7e63"
 ],
 "8521": [
  "cl1329_keyan11/range_a04_28d_distance/history_d1.py",
  "7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281"
 ],
 "8914": [
  "cl_mainline_coord_resume_20261226/takeover/SOURCE_DUTY_30J.md",
  "a950685b98fda44b12f6eef6aa21142e1f5f363fe80179ab92120f2956e82820"
 ],
 "8915": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_SOURCE_DUTY_30J.txt",
  "0ebc16090fc188e880a33549e467c3245fbca7435a89cb8983a05d1a17564692"
 ],
 "8971": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/step_30d/step_30f/swf/g/h/i/j/DUTY_30J.md",
  "62f6cad82a25dd20a23e3a23b609d2622593a31ba782581fe3ea6f7dab2bdd89"
 ],
 "8972": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/step_30d/step_30f/swf/g/h/i/j/CLAIMS_DUTY_30J.txt",
  "9017a0e20ab2c04e779e07bdb1ea360665aa086970f2d8f9daa0edc619bfd2e2"
 ],
 "8978": [
  "wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/cuda_review/PRELAUNCH_CL1330.md",
  "7c33b79c56e4b3b6e6f1a55db73fb61aa1d702534e2aaa59e0e3ba57d317ada6"
 ],
 "8979": [
  "cl1330_keyan10/wf/REQUEST_WF241_CUDA.md",
  "d600edf6d2dd982cb63eb822cce3d0d5c0c6ceb0a1ecc98f081076390ccc8d93"
 ],
 "8980": [
  "cl1330_keyan10/wf/OWNER_WF241.md",
  "a618fb05ebbfd3ddcc91190e61e715b435510eb06c00ce48e2e3dc0e6f8c5d22"
 ],
 "9018": [
  "cl1329_keyan11/aux_29l_site/records/HANDOFF_ND01.md",
  "1f8107ecc3b963399d1abdc319ce4eb4d8e6db0e67a46c28e186e357b443e96d"
 ],
 "9053": [
  "cl1329_keyan11/aux_30g/request_ab_g.py",
  "fadd6c13ecf0049648b611ef490108b6e20ad789514f22bbd6a7fbe83fd0be84"
 ],
 "9054": [
  "cl1329_keyan11/aux_30g/request_nd_g.py",
  "00174cb57b77100dde3c7ae078a802110b43f0e370a5152506207c45e8ae2149"
 ],
 "9065": [
  "cl1329_keyan11/aux_30g/READ_30G.tsv",
  "27e94954c99abe2b6dec62f7c5a516e5e4657e94dcadb24062d5a35bf7a86dad"
 ],
 "9075": [
  "cl1329_keyan11/aux_30g/HANDOFF_30G.md",
  "9454234e40fac493d634f1a6d3c6d9744c4ea6758cd9dd11de0276d9412c3f77"
 ],
 "9076": [
  "cl1329_keyan11/aux_30g/CLAIMS_HANDOFF_30G.txt",
  "a9e86e0cffaeb74cd408a710540f9328cc5c40d9c58d8b227559493d3a057cba"
 ],
 "9110": [
  "cl_mainline_coord_resume_20261226/takeover/ND_AUTHORITY_30H.md",
  "9fa35504f01a4b782d90d84544bc7284000e9434d69e4f5d8f9805eee32af7ce"
 ],
 "9111": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_AUTHORITY_30H.txt",
  "2a0c756dc45e1a51f8bc91f61abff90757f79d902a3cf5ae6dc57e9fd02cfcc3"
 ],
 "9300": [
  "cl_mainline_coord_resume_20261226/takeover/ND_AUTHORITY_30I.md",
  "447881f1dd767bb298a995515c642c9f3f3d4e50272307022b53295f9c8f9bdf"
 ],
 "9301": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_AUTHORITY_30I.txt",
  "3d2265c2149c08dd3f86b9cc654bb67de869b6a33d451941921986b8f804513e"
 ],
 "9302": [
  "cl_mainline_coord_resume_20261226/takeover/records/P12_ND_29Q08_30I_register.json",
  "eb476cceaef3e07bef3e3fa29eda1f454899d83b0859f3800db949c15d036db7"
 ],
 "9306": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/i08/records/line08.txt",
  "e47be7890bcca4e435fd8c2336c73de6e9858f56bd5f2d26d90acb541e66b717"
 ],
 "9308": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/i08/records/proof08.txt",
  "7e3cdc298b99e37db4f56c44ce64386655bcebd575458ca1639179303df82222"
 ],
 "9314": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/i08/REVIEW_I.md",
  "051097366681fecf93a6db91831bd019a839c8bdad019b30aff2b754d1ba0c2a"
 ],
 "9315": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/i08/CLAIMS_REVIEW_I.txt",
  "4b4dcf0981e7aba018a76b40485a198edd2d2693821d402e6fca9777cc0c347c"
 ],
 "9352": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/public08i.txt",
  "c0cb5cba39fc1cb5cfd0f07c8d91a445674f8ef397e0cff7fd238468435d0a30"
 ],
 "9353": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/nd_issue_30i.py",
  "223f2123a5596ace830610ccf940777128703b76dbff296252603d7a86e1582e"
 ],
 "9356": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/dispatch08i.ps1",
  "79460a3e7b69f47234ea3aa1777517ce7142bceffa35eb1d17c8816459e722b1"
 ],
 "9357": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/pack08i.py",
  "0dd0026ce2ac8bb4830605956cbf29813d5a835c33887e0b469af7a4173bb295"
 ],
 "9358": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/foreground08i.py",
  "aad8cd5ecced526d6f610e38f28064673427a5c258afb6bd64384d956e5da932"
 ],
 "9359": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/image08i.json",
  "79e58379c97428b028609c24c1b28b3b351dfd8e03f9f941ccec99be3b3bd171"
 ],
 "9360": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/join08i.py",
  "14fce1e8ce55bbf9e51a1e8b168b498b69822987b9ac26b1894d3501a9cfddc1"
 ],
 "9361": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/side4.py",
  "3ed30856d83421b52b19c3aec598c57725b3d51dd5aadd54513459c2bc7250aa"
 ],
 "9362": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/side/service_q3.py",
  "ccdb8079f9bac741e2407be4f7f1e72f92a52a21e602cdfd4a6ca3c5f4f085b0"
 ],
 "9363": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/side/worker_q3.py",
  "dfcfdeefa75a2b8857c946cc8e95b09bfb4b12cfe7c4d18b20251034eeba0562"
 ],
 "9364": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/side/deploy_q2.py",
  "bd183011bf2d60ede35fc5276d9da9e59ca095deda778644ec61053257be8af8"
 ],
 "9367": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/local08.json",
  "a0d587f374af60a803c8d53ba547737ee771fb49722849a3232e6963e436cfb2"
 ],
 "9368": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/ordinary08.json",
  "eff2ff48593d45b0747c320c633d2a05a4a613a60c795328600d1b372cda42ec"
 ],
 "9389": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/release/phase.py",
  "39be392091c4a6c0f01fa7a74b4e6cd0bd273327463d056962cad713ff5139c4"
 ],
 "9411": [
  "cl_mainline_coord_resume_20261226/takeover/ND_RUN_30I.md",
  "e24b7bd8c66f10de0bd0894f9c21e6ff8acfc459dc051b5d9117cabd88a6e49f"
 ],
 "9412": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_RUN_30I.txt",
  "b83811c92c56992eefcfe92eaf4dc9e88924c4e3baeca2f10a3f9896eda58cbe"
 ],
 "9416": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/i08/records/confirm08.txt",
  "2e7086358ae2e1ebc299479eb62fc557baf49ea444fcc22b3f7bebacde8629b9"
 ],
 "9421": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/i08/CONFIRM_I.md",
  "6576a1d16f581cf5c8f5e0528f178ec89dedd6727a9c57a5e17b1e523930001d"
 ],
 "9422": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/i08/CLAIMS_CONFIRM_I.txt",
  "9fa786c3663f4f045c1b7f5b0cd60ebff1695abc99374657af96df71760e4757"
 ],
 "9500": [
  "cl_mainline_coord_resume_20261226/takeover/ND_AUTHORITY_30J.md",
  "07303e4b77534dfd5a95673fdd59a47b0b8987d0f991552262552934bfb8f317"
 ],
 "9501": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_AUTHORITY_30J.txt",
  "640e2aa7cfbe64263f2df8edc6849897c61ac2e5b33e5bfe4b3b614fd49fb41b"
 ],
 "9502": [
  "cl_mainline_coord_resume_20261226/takeover/records/P12_ND_29Q09_30J_register.json",
  "dad093104bd8de833fb6ca8fcb8019697b17320be3f9ac7516551f28ae4e7c4d"
 ],
 "9503": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/zero09.py",
  "45957ec0b4645d007c4d14aa7cc99963d7dc157ccaca4d526ef42011cb4bfbc8"
 ],
 "9504": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/records/zero09.txt",
  "bfebe6214453cc8e887ed30c007d2b89f91e08f046560dd0fbde4ad6aa40ae5e"
 ],
 "9505": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/proof09.py",
  "7f3cccdde52741493814ad5f838a5083e21db37fcfb68490c548ac3c896c6686"
 ],
 "9506": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/records/proof09.txt",
  "c976c8b1d0e2a0111ce42b03a6d1d6c1cc1304184892a46000c22bbb74b9745a"
 ],
 "9507": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/gate09.py",
  "61863dbf9dc4922389989cf1c07e3a95ce30c3d5003938cee611da7bed4f69b0"
 ],
 "9508": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/records/session09.json",
  "22a3b301c1350098294ceba04bc752da449d0c844e7afee5cd44374dbf69e436"
 ],
 "9509": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/audit09.py",
  "11d3a538485ac64772ccfcb8287b6ab16492bf4e55966d28bf7ae35851f9f63f"
 ],
 "9510": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/manifest.txt",
  "4cb5153e43edd84e46f50bac19ae6ad2df83e0852e90cea704d3be14beda1030"
 ],
 "9511": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/dispatch09.ps1",
  "4d225d795302bbb32fa48c3663b5c58c4c8ce9e11f231a952cb053869429765f"
 ],
 "9512": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/pack09.py",
  "37640ee3da9f3c4b34a7e8176f1574f0f7011882769b425d461919bec9f5b936"
 ],
 "9513": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/foreground09.py",
  "7aba9759f721d0f8561d0dd10040db6e3a5be2c83b1035204d4f35bd4dcca8df"
 ],
 "9514": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/image09.json",
  "fe60dfe6225779f201ffd5b141af7ac3deaed369d84ee8cf58fee585b3c1d0cb"
 ],
 "9515": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/join09.py",
  "63356c8dd39e22cd383430c3aada922950fbf3543553b5638c10565756f94eaa"
 ],
 "9516": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/delta09.py",
  "d4149128a480b3c322bedef024a732e15c6b513dbc489a08302dbab287a5415f"
 ],
 "9517": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/records/delta09.txt",
  "0c7c3ba8f100379afe7237c792ee5053b62f1920b0a91da3b719d2718f369761"
 ],
 "9518": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/ordinary09.json",
  "b4f34a29c98af5eee15eb6ec04ed623fe79e903ebc7624b5f2be309be9af3aae"
 ],
 "9519": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/side4.py",
  "8e6467fae9e401381710938c1106e9376f9a81e0385e3b33ad82200c8adfd356"
 ],
 "9520": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/q09/candidate_30J/phase.py",
  "ee5188afe54e7ef6982c80ae625a5ed2a4e1b9a758cfee58da8f564b0dbc3ee0"
 ],
 "9521": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/check09.py",
  "4a71d772ef38659b45c36e037564e8540268485e05e18646b2f4763a3431ed70"
 ],
 "9522": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/records/check09.txt",
  "7f07a950ed3dc6fe48c2b717242cac9f9595d3b555b2ee9782843ab467c38aa0"
 ],
 "9523": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/records/session_j.json",
  "7d0ea19dee06d9094d3c048b943a14090203c882e70d88fbe4d35d126de7127c"
 ],
 "9524": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/audit_final09.py",
  "00088cf5129aec15f2ce2832163a874f0085f12b0733b9849e0da83c3b21e302"
 ],
 "9525": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/records/audit_final09.txt",
  "d9d0794a5967d13d95b52f4455a13f71d52317713894dcb66df88c0ca0f4eaea"
 ],
 "9526": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/records/audit_final09.tsv",
  "94e503a125cd5267f3df4bd85a0f8f7b8ecc44ba56cbd04fe00ce4128aaea1af"
 ],
 "9527": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/CONFIRM_J.md",
  "76127508fc0c0856d340b851087c8d78809261caa6a2124c3f6b82ad3c54af7a"
 ],
 "9528": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/CLAIMS_CONFIRM_J.txt",
  "de9a6ad8e5c1e3899f24c5aebba6ac212e33c9dacae544632beebf6310d121b0"
 ],
 "9529": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/records/gate09.txt",
  "5ae994ba8436486013e615789ec011e83f9bd5ca7546ced13a8f9c4a40c7a632"
 ],
 "9600": [
  "cl_mainline_coord_resume_20261226/takeover/P09_ATTACH_30J.md",
  "3164032fd3a14633d8c5cec22d68f1a6b771cf01a5b0cbed16328506e37ac499"
 ],
 "9601": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_ATTACH_30J.txt",
  "485a0308c85fb4e9e73b23847756602b4b0dbbd5c4c1b9a8a7d1fb67b6b8a272"
 ],
 "9602": [
  "cl1329_keyan11/p09_admin_30j/admin_j.py",
  "c7fa183dc1adcccd4e55582fd68840c384ad718e45a592dbcc648c2c4901e1e2"
 ],
 "9603": [
  "cl1329_keyan11/p09_admin_30j/records/admin_j.txt",
  "8f825c507b19a6e8d21504113542ff75a74f8baa0672fdffebcc4adc576010e3"
 ],
 "9604": [
  "cl1329_keyan11/p09_admin_30j/roles_j.py",
  "0728b5a6fa4eba573db164e6e37947ed48e362d91e8d03bbeb64371993cb8160"
 ],
 "9605": [
  "cl1329_keyan11/p09_admin_30j/records/roles_j.txt",
  "baf7d19d5ff7731fcb203b7e5b565ea766ff3045c882be348136e60e65b466e8"
 ],
 "9606": [
  "cl1329_keyan11/p09_admin_30j/gate_p.py",
  "1518e0ca00807c1f7ada975240041ebece076de09ee8f80085eeb05cec7f5a89"
 ],
 "9607": [
  "cl1329_keyan11/p09_admin_30j/records/p09_session.json",
  "8bebabe9023d43e76f652e4fc151bfe76f07edfa53d6ffa45114dc37448cbbf8"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])

import re
def clean(s):
    return re.sub(r'(?i)\b[a-f0-9]{24,}\b|(?:[A-Za-z]:[\\/]|/(?:home|mnt|root|opt|srv|var|tmp|scratch|data)/)\S+|(?:[a-z0-9_.\-]+[\\/]){3,}[\w./\\\-]+','<held>',s)
def cites(doc):
    return {int(v[0][1:]):[v[2].replace(chr(92),'/').removeprefix('T5/'),v[3]] for l in doc if ' | sha | ' in l and l.startswith('C') for v in [l.split(' | ')]}
def install(i,pair):
    ref[str(i)]=pair
    print('bind',i,pair[0],pair[1])
def desc(i,doc,show=lambda s:True):
    for n,l in enumerate(doc,1):
        if l.startswith(chr(96)*3+'claims'):break
        if l and show(l):print('note',i,n,clean(l))
    print('pointers',i,[(k,Path(p).name) for k,(p,h) in cites(doc).items() if p.endswith(('.md','.py','.tsv','.sh','.ps1'))])

def local(i,p):
    ck('named '+p.name,p.is_file(),True)
    install(i,[p.relative_to(T).as_posix(),hashlib.sha256(p.read_bytes()).hexdigest()])
def line(i,n,l):print('line',i,n,clean(l)[:390])
def view(i,pattern='',start=1,stop=5000):
    for n,l in enumerate(raw(i),1):
        if n>=start and n<=stop and l.strip() and re.search(pattern,l):line(i,n,l)

import json,re
rec=json.loads('\n'.join(raw(9607)))
ck('self thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',rec['turns'],['01a2c567-565b-7e73-b225-89a9940cb804'])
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
            if kind!='add' or it['status']!='completed' or not (name.parent in (D,R) or any(name==T/path for path,_ in ref.values())):other.append((i,kind))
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
ck('30J command errors',rc,[])
ck('destructive or external matches',bad,[])
ck('other patch or unguarded output',other,[])
print('unmapped tokens',sorted(opened-{Path(x[0]).name for x in ref.values()}-{'SKILL.md'}))
print('not covered: V8 and program internals, nested processes, post-capture tail; see manual supplement. No other sessions.')
out=['id\trole\tsource\tpath\tsha_or_ref']
def put(k,role,origin,path,h):
    out.append('\t'.join((str(k),role,origin,str(path),str(h))))



ck('capture size',(len(p),len(items),cmds,edits),(2,83,70,13))
ck('ends at collector','pages_j.js' in items[-1]['command'],True)
print('task event span',69,83,'all captured commands scanned')
for i,j in [[9603,9602],[9605,9604]]:
    lines=raw(i)
    h=ref[str(j)][1]
    ck('before '+str(i),lines[0],'before observed '+h+' expected '+h)
    ck('after '+str(i),lines[-2],'after observed '+h+' expected '+h)
    ck('archive exit '+str(i),lines[-1],'exit observed 0 expected 0')
    ck('invocations '+str(i),sum(('python -B -X utf8 '+Path(ref[str(j)][0]).name+' ') in it.get('command','') for it in items),1)
for k,(path,h) in ref.items():
    i=int(k)
    role='背景'
    for rr,nums in {"工具":[3295,3296,3479,9602,9604,9606],"前提 R1":[7012,7013,9504,9527,9528,9529,9600,9601,9603],"前提 R2":[8971,8972,8978,8979,8980,9605],"前提 R3":[9607,9525,9526],"前提 A04":[8914,8915,8521,9018,9053,9054,9065,9075,9076]}.items():
        if i in nums:role=rr
    put(k,role,'public administration or named local program',path,h)
for it in items[:68]:
    if it['type']=='commandExecution':
        for label in sorted(set(re.findall(r'[\w./-]+\.(?:txt|py|md|js|json|sh|tsv|diff)\b',it['command']))):
            put('other','背景','prior local step, outside current statements',label,it['id'])
for line in raw(9504):
    if line.startswith('version '):
        _,n,h=line.split()
        put(n,'前提 R1','07 release','skills/'+n+'/SKILL.md',h)
for x,y in [('audit_p.py','工具'),('records/audit_p.txt','前提 R4'),('records/audit_p.tsv','前提 R4'),('ADMIN_P09_J.md','背景'),('CLAIMS_ADMIN_P09_J.txt','工具'),('records/gate_p.txt','工具')]:
    put('tail',y,'post-capture supplement',(D/x).relative_to(T),'see handoff and gate')
put('local','工具','PowerShell, V8, Python and imported libraries','no station','1-13 A04, 14-68 ND independent review, 69-83 P09 admin only')
q=R/'audit_p.tsv'
with q.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(q.read_bytes()).hexdigest())
print('After snapshot: collector hash, capture filing, scan, handoff, local receipt check. No real input.')
print('RESULT: PASS')
