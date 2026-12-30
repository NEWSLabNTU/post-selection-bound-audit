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
 "5117": [
  "cl1329_keyan11/aux_nd_28k_pass/HANDOFF_ONE_PASS_K.md",
  "174de5cf03d9abcbec5c83a5b077b5554be10ee0222b1678413ad44925d6f483"
 ],
 "7012": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "7013": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "7824": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/HANDOFF_A04_29Q5.md",
  "0bb4bb663395b53d1513dea2fdefd5e53d9cb0bf22bd5b9a3373f6560899e06d"
 ],
 "7825": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/CLAIMS_HANDOFF_A04_29Q5.txt",
  "f3354b58def6a37137cd65ce8ee8d99d1356cf739df2a267397ac92c13017497"
 ],
 "8277": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/HANDOFF_A04_29Q7.md",
  "9ea34013d067bc965d869410a2b979319653b461bc471524d47a8b84c97c6dd7"
 ],
 "8278": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/CLAIMS_HANDOFF_A04_29Q7.txt",
  "8608eee1d7284f83538d9e1738a4bfe1e4eaf67ca5d306d79d10e0ae8913ebff"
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
 "8511": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/bridge_q5.py",
  "7cf7d4777c28f25a28c0b111eeea27ac6bf22680d17d43355093043df948fad3"
 ],
 "8521": [
  "cl1329_keyan11/range_a04_28d_distance/history_d1.py",
  "7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281"
 ],
 "8522": [
  "cl1329_keyan11/range_a04_28d_distance/summary_d1.py",
  "98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36"
 ],
 "8523": [
  "cl1329_keyan11/range_a04_28e/counts_e.py",
  "b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb"
 ],
 "8524": [
  "cl1329_keyan11/range_a04_28h/route_h.py",
  "88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44"
 ],
 "8530": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/check_cell_q.py",
  "120ae3060f65f40ff349d9ee3589ce802cb2e0f3f8c03ad17ac359956429afc1"
 ],
 "8531": [
  "cl1329_keyan11/range_a04_28h/HANDOFF_ROUTE_H.md",
  "d6bc845d581aa0f1d27cb1f34ea0d67de1df259ffb5e484cad79e1c2a9b86a7e"
 ],
 "8532": [
  "cl1329_keyan11/range_a04_28h/CLAIMS_HANDOFF_ROUTE_H.txt",
  "b7cd74a498c106ae5bd4befc182a8512c9fa19dcb1eb24c544d941038ef9ca3c"
 ],
 "8543": [
  "cl1329_keyan11/range_a04_28h/adapt_h.py",
  "1694b8566fda7dbf14e332a495cb9397dcc681945098aa8abecc73971bb3a206"
 ],
 "8548": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/bind_q7.py",
  "fef8a907d03e51ee61a4299891c77f603e5d85fc422861e83160c2c43dd72298"
 ],
 "8706": [
  "cl1329_keyan11/aux_29l_site/site_nd_v2.py",
  "2bd922c8dde0dc2af86d9ff6d24bfb37742456415c5a72a24eb477cfa74b4eb0"
 ],
 "8888": [
  "cl1329_keyan11/direct_30e/records/a04_held_e.tsv",
  "b971cc7bb6c31a5b624cf103d04a63e6d5e0ee39003ed06aab9d4521f9c2f5ca"
 ],
 "8896": [
  "cl1329_keyan11/direct_30e/HANDOFF_E.md",
  "162a05b09d2e749209da34912a685097b6d5a418ca00804fcb9cf46831065a44"
 ],
 "8897": [
  "cl1329_keyan11/direct_30e/CLAIMS_HANDOFF_E.txt",
  "b5e1ec3d1893b5cba281c6cf86767bf31618d81619944ac4169cf6b852fb1dbe"
 ],
 "9000": [
  "cl_mainline_coord_resume_20261226/takeover/AUX_PRODUCE_30G.md",
  "5d172ca573dbc1c7c14170ffbf7a356df3fed799c2f9ec563368c926419157d2"
 ],
 "9001": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_AUX_PRODUCE_30G.txt",
  "2a5df3c665901e83827e9af412ed010c97eed5dc6beb7fed3c61b53d155bf008"
 ],
 "9002": [
  "cl1329_keyan11/aux_30g/zero_g.py",
  "560a3dd7ebcf6d69e231dcd33380778814b90d912be0d75ea0ac075822597e42"
 ],
 "9003": [
  "cl1329_keyan11/aux_30g/records/zero_g.txt",
  "e866823826c1881e910b3d1a7354691c201537866aa8d0e5010f0b2b7e3cedea"
 ],
 "9004": [
  "cl1329_keyan11/aux_30g/sources_g.py",
  "ce72c6a155cd2adf309f71b628c267285b753083ab064bbc1ae490770ae2729d"
 ],
 "9005": [
  "cl1329_keyan11/aux_30g/records/sources_g.txt",
  "bcad47a6d5650bc400f0be496f2f92b1ea69ebdedcab2f5155892a1a25fd5712"
 ],
 "9006": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md",
  "d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c"
 ],
 "9007": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt",
  "5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3"
 ],
 "9008": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md",
  "bb0ef784a45d06cd6e2009f9cd1217809023ba74416f712afd366e682cc82b7f"
 ],
 "9009": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.txt",
  "74570f8737dd50f7b5297316418d0a5ba6ad38dd620e61bbb76a54946101e7a4"
 ],
 "9010": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_main_29.json",
  "6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20"
 ],
 "9011": [
  "cl_mainline_coord_resume_20261226/takeover/records/pending_owner_28k.json",
  "1f53cae4ea945fb06bc9c6abdf1c7b45231a1005338c7403da5c5e0545192172"
 ],
 "9012": [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_WOMD_THREE_28G_COMPLETE_r3.md",
  "f61d355c40e1d18748d990cc66eb88c87149a90d73cdd7435490aff1c733d4ec"
 ],
 "9013": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_WOMD_THREE_28G_COMPLETE_r3.txt",
  "6ad4f3a2d9483238ec02c9a7fbe2d635dc03257ed90052cf04a4c938189a534c"
 ],
 "9014": [
  "cl1329_keyan11/four_tables_28f/extensions.py",
  "92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe"
 ],
 "9015": [
  "cl1329_keyan11/four_tables_28f/table2.py",
  "347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30"
 ],
 "9016": [
  "cl1329_keyan11/four_tables_28g/additions_g.py",
  "6aabb2055a26cb571442b541190b15464400a4ead67a6e9da3176f61b36ad609"
 ],
 "9017": [
  "cl1329_keyan11/range_a04_28h/schema_h.py",
  "97f3c414c88205125e14e0e5b1ddf5aa85fe83f6f40dbeae6ff2bd488260a916"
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
 "9024": [
  "cl1329_keyan11/four_tables_28g/records/HANDOFF_W28G_RESUME01.md",
  "95d56c0762d32481e2046b78d49c048222da7f3c8d08d35c2789f4be897ba45f"
 ],
 "9025": [
  "cl1329_keyan11/four_tables_28g/records/CLAIMS_HANDOFF_W28G_RESUME01.txt",
  "23d8f94ec9a85db9d8302d009f630348ad2ac3d121593cc81f7ea1c96102ba53"
 ],
 "9026": [
  "cl1329_keyan11/four_tables_28g_print/records/HANDOFF_PRINT_ONCE.md",
  "a53709830ccfb915e986960707e177a4ff956171f4ba66006f742f97a1d98792"
 ],
 "9027": [
  "cl1329_keyan11/four_tables_28g_print/records/CLAIMS_HANDOFF_PRINT_ONCE.txt",
  "eaacdc5441a54aa44b222fcc68ee6c8f5ef8d185237916b5a704cd14e96920ab"
 ],
 "9028": [
  "cl1329_keyan11/four_tables_28g/job_g_wf.py",
  "7f1d2eb7a4dd5aad70de5739ae3b68f6d1e2d9ef2fcd4dce2b12a07ca7fbc97c"
 ],
 "9029": [
  "cl1329_keyan11/four_tables_28g/cells_g.py",
  "e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8"
 ],
 "9030": [
  "cl1329_keyan11/aux_29l/entry29l.py",
  "fbbb897f5dd741dbe5716b3ae1bfd7f833d9787ec6a1371b3072a0c163bbc55a"
 ],
 "9031": [
  "cl1329_keyan11/aux_29l_site/receive_nd_v2.py",
  "e8cde34c0a8de18dcbd673e94df9c2d25dc57bb8e2b52e60dc5a3f6576bcab66"
 ],
 "9032": [
  "cl1329_keyan11/aux_29l_site/bind_abwf_l.py",
  "ae370bc55c267a6de277f73e2d237b0273152fd7230a96ef8b479ca6e1ed4950"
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
 "9041": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/site_ab.py",
  "22e603e4e037ad7ee98e054d83aaa9bd96abce74a4f86d695a3da1e8cd006f50"
 ],
 "9042": [
  "cl1328_wf_origin/aux_29l_envelope/site_wf01.py",
  "1de067d9a45b60fc680cc9f8c3720bbba7daa48ebabab7f7681f1812287f0303"
 ],
 "9043": [
  "cl1328_wf_origin/aux_29l/site_only/wf_site_l.py",
  "5ba2a6f2fe33ebab2c5c97909bfec1ff220b8709ab43d94fa259f96c66843008"
 ],
 "9044": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_AUX_PARALLEL_29L.md",
  "4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41"
 ],
 "9045": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt",
  "e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76"
 ],
 "9046": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/intake_q7.py",
  "531c3d3e302e03a93b5e28ea5591b878b97a9cc43b7ea8893b14702a93f79566"
 ],
 "9047": [
  "cl1329_keyan11/aux_30g/edges_g.py",
  "3736fcd517b3f08ba21bff705a57c0928a5732833cc001ba73b62c243cd4883a"
 ],
 "9048": [
  "cl1329_keyan11/aux_30g/records/edges_g.txt",
  "fd3a5f0af8572d9dc2cdee748b04549614b3721b305614a482ac736a05185d7c"
 ],
 "9049": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/records/sources.txt",
  "e9ea918e6aa46fc7432531e49d8a693ddea5d5743c3e5d67caeaf1e838525705"
 ],
 "9050": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/records/sources.txt",
  "8f2365d56f32a82841a283db92665d436c19cee8a6bfa3cfbbde9d37888c9988"
 ],
 "9051": [
  "cl1329_keyan11/aux_30g/lock_g.py",
  "e9726bd7a22465f7e5ff1f3b8dab487c495c1c60d340f8c9531d674394e9aebd"
 ],
 "9052": [
  "cl1329_keyan11/aux_30g/records/lock_g.txt",
  "c9047e8a25b75bcda983f35a2a685013654c7af255f65e8a5817a9a1f6bd6d89"
 ],
 "9053": [
  "cl1329_keyan11/aux_30g/request_ab_g.py",
  "fadd6c13ecf0049648b611ef490108b6e20ad789514f22bbd6a7fbe83fd0be84"
 ],
 "9054": [
  "cl1329_keyan11/aux_30g/request_nd_g.py",
  "00174cb57b77100dde3c7ae078a802110b43f0e370a5152506207c45e8ae2149"
 ],
 "9055": [
  "cl1329_keyan11/aux_30g/coverage_g.py",
  "1acae6f9a8d3d88fe3bb38023ce909568463740d657357acfca598ed46dd5285"
 ],
 "9056": [
  "cl1329_keyan11/aux_30g/records/coverage_g.txt",
  "a4143943b955b20bf43f0a32c2ce5589a2d146843a46e886be1a3f251bea3e28"
 ],
 "9057": [
  "cl1329_keyan11/aux_30g/gate_r.py",
  "1518e0ca00807c1f7ada975240041ebece076de09ee8f80085eeb05cec7f5a89"
 ],
 "9058": [
  "cl1329_keyan11/aux_30g/verify30g.py",
  "11daa027eeb92960d1d760c6391a03ac24f636f76ee2b98b5b0fe00292e5b0b9"
 ],
 "9059": [
  "cl1329_keyan11/aux_30g/PLAN_30G.md",
  "55136cca456a811ebe3f27651a07ae6ba122c95abefa7abe0df02a21a12fca25"
 ],
 "9060": [
  "cl1329_keyan11/aux_30g/CLAIMS_PLAN_30G.txt",
  "877b7fb8e820f87340ebcd0a0c19fe02b2142409b8cd43b029e1acda07887adf"
 ],
 "9061": [
  "cl1329_keyan11/aux_30g/records/gate_plan_g.txt",
  "5caf5e1578c51fbc520e577e78cf350deddf6e260aaada26462dc0b5f4dcf7eb"
 ],
 "9062": [
  "cl1329_keyan11/aux_30g/records/verify30g.txt",
  "5bddb2470d8a7e2d0666988ac60df5ecba56676ea2526c94cd2268d76b0a10a1"
 ],
 "9063": [
  "cl1329_keyan11/aux_30g/A04_ab_30G.zip",
  "dd2c560bd23bc042fb2539d56d1bf204e14e9f28e2200ee6f36e390c8845a724"
 ],
 "9064": [
  "cl1329_keyan11/aux_30g/A04_nd_30G.zip",
  "7a76a57b2d81fd25c0c8badda71544de62743b870bb729af41a0aca3ed17522c"
 ],
 "9065": [
  "cl1329_keyan11/aux_30g/READ_30G.tsv",
  "27e94954c99abe2b6dec62f7c5a516e5e4657e94dcadb24062d5a35bf7a86dad"
 ],
 "9071": [
  "cl1329_keyan11/aux_30g/records/session_g.json",
  "598afb5b9c4fca38116328b41f86c5301c04fbf0a7fdc072b3a650bb49cf6bfe"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])
import json,re
rec=json.loads('\n'.join(raw(9071)))
ck('self thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',rec['turns'],['01a2c512-5b82-7d80-a385-79dd5261c665'])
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
ck('30G command errors',rc,[])
ck('destructive or external matches',bad,[])
ck('other patch or unguarded output',other,[])
print('unmapped tokens',sorted(opened-{Path(x[0]).name for x in ref.values()}-{'SKILL.md'}))
print('not covered: V8 and program internals, nested processes, post-capture tail; see manual supplement. No other sessions.')
out=['id\trole\tsource\tpath\tsha_or_ref']
def put(k,role,origin,path,h):
    out.append('\t'.join((str(k),role,origin,str(path),str(h))))


ck('captured 30G command and file items',(len(p),len(items),cmds,edits),(2,47,35,12))
ck('first local action','aux_30g' in items[0]['command'],True)
ck('last collector','pages_j.js' in items[-1]['command'],True)
ck('one check run',sum('python -B -X utf8 verify30g.py' in it.get('command','') for it in items),1)
ck('before run','PLAN_30G.md' in items[40]['command'] and 'verify30g.py' in items[41]['command'],True)
for i,j in [(9003,9002),(9005,9004),(9034,9033),(9048,9047),(9052,9051),(9056,9055),(9061,9057),(9062,9058)]:
    h=ref[str(j)][1]
    lines=raw(i)
    ck('before '+str(i),lines[0],'before observed '+h+' expected '+h)
    ck('after '+str(i),lines[-2],'after observed '+h+' expected '+h)
    ck('exit '+str(i),lines[-1],'exit observed 0 expected 0')
verified(9059,9060)
calls=raw(9065)
ck('calls',len(calls)-1,6)
ck('call columns',all(len(x.split('\t'))==9 for x in calls), True)
outcome=raw(9062)
for key,n,idx,flt in [('ab',9063,9053,'AutoBot'),('nd',9064,9054,'NDPNet')]:
    pkg,pin=ref[str(n)]
    path=T/pkg
    ck('final archive '+key,hashlib.sha256(path.read_bytes()).hexdigest(),pin)
    ck('bound record '+key,'bundle '+key+' '+pin+' '+str(path.stat().st_size) in outcome,True)
    ck('child result '+key,'isolated '+key+' exit observed 0 expected 0' in outcome,True)
    ck('printed comparisons '+key,sum(l.startswith(key+' ') and 'observed' in l for l in outcome),72)
    subset=[row.split('\t') for row in calls[1:] if row.split('\t')[0]==flt]
    ck('three routes '+key,len(subset),3)
    ck('package reference '+key,all(row[3]==path.name and row[4]==pin and ref[str(idx)][0] in row[5] for row in subset),True)
    for row in subset:
        compile(row[5],'<in-process call>','exec')
    print('syntax',key,'observed',len(subset),'expected',3)
    for j in [8548,9049,8511,9050,8521,8522,8523,8524,8530,8543,idx]:
        f,h=ref[str(j)]
        put(str(n)+'-'+str(j),'前提 R2','verified software copy for isolated in-memory test',(R/('artificial_'+key)/f).relative_to(T),h)
for k,(path,h) in ref.items():
    i=int(k)
    origin='original handoff, approved ordinary program or administrative evidence'
    if i in (3295,3296,3479,9002,9004,9033,9047,9051,9055,9057):role='工具'
    elif i in (7012,7013,9000,9001,9003,9005,8888,8896,8897,9012,9013,9024,9025,9026,9027):role='前提 R1'
    elif i in (8277,8278,8521,8522,8523,8524,8511,8530,8531,8532,8543,8548,9014,9016,9028,9029,9048,9049,9050,9052,9053,9054,9058,9059,9060,9061,9062,9063,9064,9065):role='前提 R2'
    elif i in (5117,8285,8706,9010,9030,9034,9041,9042,9043,9056) or 9018<=i<=9023 or 9035<=i<=9040:role='前提 R3'
    elif i==9071:role='前提 R4'
    else:role='背景'
    if i in (8888,8896,8897):origin='30E already checked, current dispatch links only'
    if i>=9000 and path.startswith('cl1329_keyan11/aux_30g/'):origin='this local order only'
    put(i,role,origin,path,h)
for line in raw(9003):
    if line.startswith('version '):
        _,name,sha=line.split()
        put(name,'前提 R1','07 verified against release','skills/'+name+'/SKILL.md',sha)
for name,role in [('audit_g.py','工具'),('records/audit_g.txt','前提 R4'),('records/premises_g.tsv','前提 R4'),('HANDOFF_30G.md','背景'),('CLAIMS_HANDOFF_30G.txt','工具'),('records/gate_g.txt','工具')]:
    put('tail',role,'post-capture supplement',(D/name).relative_to(T),'see handoff or adjacent receipt')
put('order','前提 R1','current delegation','AUX_PRODUCE_30G item 2','no new access or station authority')
put('local','工具','standalone software and agreed runtime libraries','Python, PowerShell, V8, commit_gate.py','no site')
q=R/'premises_g.tsv'
with q.open('x',encoding='utf-8') as f:
    f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(q.read_bytes()).hexdigest())
print('Manual supplement: JS tool post-hash, captured record, scanner, handoff and final gate. No new site commands.')
print('RESULT: PASS')
