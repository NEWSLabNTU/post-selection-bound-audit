# NDPNet 调度交接修复验收计划　第一项 [C5187][C5188]
Tier 1 - 原手例带有衍生字段，可能使原岗在交接时中断。本次只验本机新增交接边界，原有额度和受托条件不变 [C5187][C7012][C7013]。
Action: none
## 第零步 [C5189][C5190][C5191][C5192]
原单及上次交付相邻回执存在，末行、填时字节、派发摘要和第七版依据核符。原调度的 Need 将 work 和 rss_limit 定为属性，原手例自行写入后者。问题与派发依据一致。原手例保留，不复跑 [C7670][C7671][C7673][C5175][C5197][C5198][C5203]。
## 处置与验收计划 [C5200][C5202][C5203][C5204]
本目录 issue_q5.py 只替换原程序 check_terms 中的取值，逐字节比回。调度原件与原保管岗职责不变。验收器为本目录 verify_q5.py，各行路径及摘要见对应引证。用原调度手例的人工时钟、开支和另取的替身回声。原行政依据仅由原绑定软件按原用途读取，不签发、不实扣、不实装、不运行受托父 [C5199][C5205][C5206][C7595][C7628][C7596][C5187]。
- Q51　原调度 proposal、reservation、choose、for_holder 交出四项和单元素元组。应与 Need 的 asdict 往返一致，无两个衍生键。每个分项各单删一次均应拒绝 [C5206][C7595][C7628][C5198][C5187]。
- Q52　原交接对象经 execution 原样进入受托父十六参绑定，不转预算，原单核职位和其余限额不改。各分项每次只改一项加一字节均应拒绝。核调用单原三句未改 [C5206][C7672][C5205][C7619][C7406][C6714][C1575][C1211][C5175][C5187]。
- Q53　五项须为严格正整数，独立相加等于三十二 GiB 且和原属性相同。原件应通过。每项分开只改单值为同值浮点、布尔、零、负一均应拒绝。连前两行共三十个逐一变动的反例，均预期原 q4-binding，原交接不得变动 [C5206][C5199][C5187][C5198]。
## 前提与扫描 [C7012][C5201]
交付附本会话自有扫描、原输出和逐件前提表。仅接本机普通代码和行政手例，旧项的其余结论原范围保留 [C5187][C5206][C7670]。

```claims
C1211 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\SOFTWARE.tsv | 8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790
C1575 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\kit_o.py | d65a97df04196056bb3844cec3ce5f270d177ed36d3daed07adc717d1ded746b
C5175 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\verify_q4.py | 08f6147f1b39ecc121456d2e7296befa9e0bcde054c05390e697d9dcc6d3b143
C5187 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_CALL_FIX_29Q5.md | 6d0ca2a492a3561186763e9d3ab81a81d1d484f99334a4ed5b591de4a58208ce
C5188 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_CALL_FIX_29Q5.txt | 3e8612965c34cdca2fb227c416d2951e0e936d7fa96e7d687addc16db32ccb29
C5189 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\zero_q5.py | 6f7ad72917df8b7712db6b636d5fb05a7f7929754cdeb05091a3c37b3db9e054
C5190 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\records\zero_q5.txt | e9bb0c8f891d6e2ea92241f280021e09d5c5efda4ba549e32fd70b6df603cc92
C5191 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\diagnose_q5.py | fc68bde82ff7f147770945ec0efd68c36e2bfeb84c9684efbb12f37f657850f8
C5192 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\records\diagnose_q5.txt | df05ccac39aa97ad6eea6597f9b0c4fb638aaee64fa67d8059cca984b32416ef
C5197 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\shape_q5.py | 4e9e8bc2d99ca876dfef138d4b5d45cdc8c5560e521c30bb02116afa87d88056
C5198 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\records\shape_q5.txt | b26b9eb6ab83daee2511285c71d0aa353b8104c69b2dbb64b13c82cb270711e5
C5199 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\issue_q5.py | 36c249d946c1d5710e572c4040bfadf715681f2fd7836f434b11337853906c67
C5200 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\CHANGE_Q5.txt | 699b30d81606fd80a859fd6fc9bf395fba32b645a4dfae78d9da5ce568833e2b
C5201 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\gate_q5.py | 03377065e97d1b3f21732a9e99849d1736b944f5a46c45879f342b83d2de821a
C5202 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\diff_q5.py | 06fdf67c3ed6c1823dd9d8ef5f09a9c1b0227aee64298cc1388901165c67fdaa
C5203 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\records\diff_q5.txt | 3c410501388e15238b4f0f56c4ee147b95a4e5166f6b6baf1f921c4cfde25aa5
C5204 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\records\issue_q5.diff | c2a890563a1804e74dc4722b4acaf6750d672d2a95b597d4a46f4cc06c96d33e
C5205 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\CALL_Q5.txt | f6761839481eb9f4d87e71c12351f95b33791f9a15c6db47b7c2226eaf033b06
C5206 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\verify_q5.py | f5f6a1fc16ee9851705e62530a730e90a8d1ab86e68b5a567d61daad13ec4ccc
C6714 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\join2.py | 4ae07b274eb1a494d1c9c63a1f58a02af0ccbad4f95d980d9fb23e3ebeae4a6b
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7406 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\control_joint.py | c184e9dcff045a6000564af3f680a1ff106ac155ab1f28de978d308b0b01811e
C7595 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\nd_book_29q.py | c5cce54414cd62178b81a87428b3c03da1c52b07aa1a47d572a5ef1449b8b51f
C7596 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\nd_book_29q_test.txt | f5ec4a4660136c58e7a7f23ee513488fca85bbaf80b6274f6818baeb556323ef
C7619 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\service_q3.py | 01bedb289774f01412c04cf359d55c6e33e0ca0f85320ceb17acef7bf594405d
C7628 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\nd_book_29q_test.py | 91e7e44fff26dcfe6c3dfff6580e93cb6f92d7ec084459e02d7becf95a655ecf
C7670 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\HANDOFF_Q4.md | c9d22143b72f302f81621681873ec95c55d5d160ed2594c2b3b6d94539a9eb17
C7671 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\CLAIMS_HANDOFF_Q4.txt | dbcef21392bfba60a21c6ce26cda88b56ba4218ba0a072ee02d89a3851ce1b8f
C7672 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\CALL_Q4.txt | 16545d1d1fba43d4a5818198f614fcd3534029bf300f60a47bcb35275e490d5b
C7673 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\issue_q4.py | 6b23774ce231c5e56b7938df918b4a5075b3dc145a120a1d7b80401d4a2b77d7
```
