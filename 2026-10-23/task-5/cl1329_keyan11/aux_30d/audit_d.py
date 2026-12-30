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
 "5119": [
  "cl1329_keyan11/aux_nd_28k/HANDOFF_AUX_K.md",
  "bdee24b47dde9b3a257b2e7ed512529ae139b55e8fdceaacc21a0db0fb3744ec"
 ],
 "5387": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/REVIEW_C.md",
  "54d1700ee07a5f0edbd2704fc9e354f0056fd2b614a0895ab1bda006e09fe666"
 ],
 "5388": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/CLAIMS_REVIEW_C.txt",
  "ba3f63c2a9aedeae773cb8cd0f570f96caa02975373b2c6b6825cb0505da2a30"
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
 "7820": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/HANDOFF_AB_A24_Q5_r2.md",
  "3e2fd4c0de265a394383d4580c62acdd33b78dc5064d0630f4016066034967da"
 ],
 "7821": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/CLAIMS_HANDOFF_AB_A24_Q5_r2.txt",
  "7c33a5cd03740846a3e702b7620fc98328af66c2103f189f4425e78c0e213d74"
 ],
 "7822": [
  "cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/HANDOFF_WF_Q5.md",
  "54662feae678def5e7a2fdf465eebceae7759a495eb97c227588482d37f1fead"
 ],
 "7823": [
  "cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/CLAIMS_HANDOFF_WF_Q5.txt",
  "6025d409997f06a9c678e0c8bfe4b1bcbb971d46f37b82a0c3ee656be23f91e1"
 ],
 "7824": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/HANDOFF_A04_29Q5.md",
  "0bb4bb663395b53d1513dea2fdefd5e53d9cb0bf22bd5b9a3373f6560899e06d"
 ],
 "7825": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/CLAIMS_HANDOFF_A04_29Q5.txt",
  "f3354b58def6a37137cd65ce8ee8d99d1356cf739df2a267397ac92c13017497"
 ],
 "7826": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/entry_gaps.tsv",
  "833c90b777b79739237d62878d55f1cecdfcdd78c67ec8b76a390239f1c6298d"
 ],
 "8275": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/HANDOFF_AB_Q7_r2.md",
  "bd51a318a296693c18ec722f212ca0d41aaa164be004626c0046837d16ce5936"
 ],
 "8276": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/CLAIMS_HANDOFF_AB_Q7_r2.txt",
  "e24bb25d19976c280aab9b014cb926caf2f9a958b47e4ab1ea40fc7f5d9b6002"
 ],
 "8277": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/HANDOFF_A04_29Q7.md",
  "9ea34013d067bc965d869410a2b979319653b461bc471524d47a8b84c97c6dd7"
 ],
 "8278": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/CLAIMS_HANDOFF_A04_29Q7.txt",
  "8608eee1d7284f83538d9e1738a4bfe1e4eaf67ca5d306d79d10e0ae8913ebff"
 ],
 "8279": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/REVIEW_C.md",
  "54d1700ee07a5f0edbd2704fc9e354f0056fd2b614a0895ab1bda006e09fe666"
 ],
 "8280": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/CLAIMS_REVIEW_C.txt",
  "ba3f63c2a9aedeae773cb8cd0f570f96caa02975373b2c6b6825cb0505da2a30"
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
 "8510": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/entry_gaps.tsv",
  "833c90b777b79739237d62878d55f1cecdfcdd78c67ec8b76a390239f1c6298d"
 ],
 "8511": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/bridge_q5.py",
  "7cf7d4777c28f25a28c0b111eeea27ac6bf22680d17d43355093043df948fad3"
 ],
 "8516": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/ports_q4.py",
  "eb1604a665870f1b7ff81c9f7d08fc7422b774a7793c32ff365b29b05906c2ec"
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
 "8525": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/range_a04_29l/connect_l.py",
  "314e50834aacff8767ba41727ed45f06446906271e0d9f9eaf3397b0e0a927ab"
 ],
 "8526": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/range_a04_29l/dense_join_l.py",
  "a6ea225887df256741ddf4608cfd260a0c767355202714cef14ccc570b71b9ac"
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
 "8533": [
  "cl1328_wf_origin/range_a04_28h/HANDOFF_A04_WF_WOMD_28H.md",
  "bcf4dc21e69972436c452e7f8f5ade136849515c4213d800c3f41252e9f0bd0b"
 ],
 "8534": [
  "cl1328_wf_origin/range_a04_28h/CLAIMS_HANDOFF_A04_WF_WOMD_28H.txt",
  "b087b805256f6a842501a7e54a4f72ca1602091e99f11da47c639884e68d5f12"
 ],
 "8535": [
  "cl1331_wf_nuplan_142/range_a04_28h/HANDOFF_NW_A04_28H.md",
  "32ca4d46569749e6c93d8904412f723bafc20dc621be7600b4ed0c750e00c837"
 ],
 "8536": [
  "cl1331_wf_nuplan_142/range_a04_28h/CLAIMS_HANDOFF_NW_A04_28H.txt",
  "3518990535b7b69e121418a6ffb3cfb5d52423b3870755370628ac6c3b136a1b"
 ],
 "8537": [
  "cl1332_mtr_nuplan_118/range_a04_28h/HANDOFF_NM_A04_28H.md",
  "657ba6e3fe52fb624e9f55669cd15e4f461a09d65eafe79aec1c7a32c795d54f"
 ],
 "8538": [
  "cl1332_mtr_nuplan_118/range_a04_28h/CLAIMS_HANDOFF_NM_A04_28H.txt",
  "f192fd39d606b3aadb1eb6fe98d47084a9f6e61fa8b51bbe42cc7c06dc54f630"
 ],
 "8539": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/range_a04_29l/HANDOFF_MT_29L.md",
  "27def9dd918df87b97b8833d1a57c0e6293d6af50137342372e234e12096df2d"
 ],
 "8540": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/range_a04_29l/CLAIMS_HANDOFF_MT_29L.txt",
  "e0a2dd1c7f5680a8a151207279ae258ff58e6cb7df32ff013d4f93447e67ec90"
 ],
 "8541": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/range_a04_29l/HANDOFF_DENSE_A04_29L.md",
  "bd8b2c63545d038c8fd3bf3451c680c0166e7328a19e0999297bf4074d0f55de"
 ],
 "8542": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/range_a04_29l/CLAIMS_HANDOFF_DENSE_A04_29L.txt",
  "8e37608b57f4e3a3cc56c057ba53223a6fab7c22302b9c7879990b155b6a28d1"
 ],
 "8543": [
  "cl1329_keyan11/range_a04_28h/adapt_h.py",
  "1694b8566fda7dbf14e332a495cb9397dcc681945098aa8abecc73971bb3a206"
 ],
 "8544": [
  "cl1331_wf_nuplan_142/range_a04_28h/nw28h.py",
  "e8aa04a768156abd9a469680e262db57670abe0f7e74d5f87a269b2338afd5cc"
 ],
 "8548": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/bind_q7.py",
  "fef8a907d03e51ee61a4299891c77f603e5d85fc422861e83160c2c43dd72298"
 ],
 "8549": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/calls_q7.tsv",
  "ceb4505a4b541b38c4aae57e28acb47e45518209d9ebefedc9ad18feb2125b43"
 ],
 "8605": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/HANDOFF_AB_A24_Q5_r2.md",
  "3e2fd4c0de265a394383d4580c62acdd33b78dc5064d0630f4016066034967da"
 ],
 "8607": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/HANDOFF_A04_29Q5.md",
  "0bb4bb663395b53d1513dea2fdefd5e53d9cb0bf22bd5b9a3373f6560899e06d"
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
 "8628": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/AB_A04_INPUTS_Q7.tsv",
  "984d728ef17eb1292482c98d0e93a461de6eb32076815077c6e9cc7f03fe7a74"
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
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])
import json,re
rec=json.loads('\n'.join(raw(5408)))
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
ck('single recorded parser exit',rc,[[13,1]])
ck('destructive or external matches',bad,[])
ck('other patch or unguarded output',other,[])
print('unmapped tokens',sorted(opened-{Path(x[0]).name for x in ref.values()}-{'SKILL.md'}))
print('not covered: V8 and program internals, nested processes, post-capture tail; see manual supplement. No other sessions.')
out=['id\trole\tsource\tpath\tsha_or_ref']
def put(k,role,origin,path,h):
    out.append('\t'.join((str(k),role,origin,str(path),str(h))))

ck('full 30D range',(len(items),cmds,edits),(36,27,9))
ck('failed command identified','ports_d.py' in items[12]['command'] and 'records/ports_d.txt' in items[12]['command'],True)
for i,j in ((5390,5391),(8277,8278),(8275,8276),(8281,8282),(8283,8284),(8651,8652)):
    verified(i,j)
for i,j in [(5393,5392),(5395,5394),(5397,5396),(5399,5398),(5402,5401),(5404,5403),(5406,5405)]:
    lines=raw(i)
    h=ref[str(j)][1]
    code=1 if i==5397 else 0
    ck('before '+str(i),lines[0],'before observed '+h+' expected '+h)
    ck('after '+str(i),lines[-2],'after observed '+h+' expected '+h)
    ck('archive exit '+str(i),lines[-1],'exit observed '+str(code)+' expected 0')
    if code==1:ck('first failure',lines[-3],'same handoff 8605 observed False expected True')
    elif i==5402:ck('fixed comparisons',[s for s in lines if s.startswith('same handoff ')],
                    ['same handoff '+str(k)+' observed True expected True' for k in (8510,8605,8607)])
diff=raw(5400)
ck('one-line difference',[s[1:] for s in diff if s.startswith('- ')],
   [x for x,y in zip(raw(5396),raw(5401)) if x!=y])
ck('one replacement',[s[1:] for s in diff if s.startswith('+ ')],
   [y for x,y in zip(raw(5396),raw(5401)) if x!=y])
ck('same line count',len(raw(5396)),len(raw(5401)))
for k,(path,h) in ref.items():
    i=int(k)
    if i in (3295,3296,3479,5392,5394,5396,5398,5401,5403,5405,5407):role='工具'
    elif i in (5390,5391,5393,5395,7012,7013,8279,8280,8281,8282,8285):role='前提 R1'
    elif i in (8277,8278,7824,7825,8510,8511,8516,8524,8530,8543,8548,8549,8628) or 8531<=i<=8542:role='前提 R2'
    elif i in (8275,8276,7706,7707,7822,7823,8283,8284,8618,8619,8621,8651,8652,8701,8704,8706):role='前提 R3'
    elif i in (5397,5399,5400,5402,5404,5406,5408):role='前提 R4'
    else:role='背景'
    if role=='背景':origin='pointer or duplicate in existing handoff only'
    elif i in (8279,8280):origin='previously verified, compared to 5387 and 5388'
    elif i in (3295,3296,5407):origin='gate and original bound rules, after cutoff'
    elif 5392<=i<=5408 or i==3479:origin='local check or original record'
    else:origin='named administrative handoff or ordinary interface'
    put(k,role,origin,path,h)
for l in raw(5393):
    if l.startswith('version '):
        _,name,sha=l.split()
        put(name,'前提 R1','07 verified against release','skills/'+name+'/SKILL.md',sha)
for n,how in [('records/session_d.json','前提 R4'),('audit_d.py','工具'),('records/audit_d.txt','前提 R4'),('records/premises_d.tsv','前提 R4'),('HANDOFF_D.md','背景'),('CLAIMS_HANDOFF_D.txt','工具'),('records/gate_d.txt','工具')]:
    if n=='records/session_d.json':continue
    put('tail',how,'manual supplement after cutoff',(D/n).relative_to(T),'see receipt')
put('order','前提 R1','current delegation','PARALLEL_PORTS_30D, item 4','no new input')
put('interpreter','工具','local','Python, PowerShell, JS, original gate','no SSH')
q=R/'premises_d.tsv'
with q.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(q.read_bytes()).hexdigest())
print('Manual supplement: original metadata collector post-hash, capture, audit, document and gate. No extra input or site commands.')
print('RESULT: PASS')
