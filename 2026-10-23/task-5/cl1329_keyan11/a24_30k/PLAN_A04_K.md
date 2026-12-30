# A04 · AutoBot 全窗接收增量验收计划 [C9700][C9701]
Tier 1 - 第三项本机人工边界，只用普通软件 [C9700][C7012]。
Action: none

## 第零步与前提 [C9703][C9705]
核对原单与相邻回执、两技能第七版及核对纪律 v4，第四稿的正式配置和读取器已对应，未见与本岗分工矛盾的原证 [C7012][C7013][C9700][C9701][C9703][C9035][C9036][C9744]。
两项最新答复都未扩大 A04 范围。全窗输入沿原 A04 分工，仅允许受托域内原历史与折，保留原池、自车和窗口原序证据，缺可换资格时仅接全窗 [C9700][C9754][C8914][C8915][C8973][C9713][C8531]。
本计划与其相邻回执先固定，程序 ab_all_30k.py 与本目录 check_k.py 的 SHA-256 分别见 C9755 和 C9756，先核再运行一次，原始结果记录在 records/check_k.txt [C9755][C9756][C7012]。

## 新增边界 [C9755][C9756]
- 独立 F0 序与折。用四个虚构场景及递增且不连续的原索引输入，两列复算与三列核回须一致，只改一行折号或索引须分别拒绝，单改原折表一折也须拒绝 [C9756][C9719][C9748][C9734][C8973]。
- 同批接件。两份虚构准入分别精确对应目的、范围、角色、位置和版本，只改一项即不能匹配，缺一件或重复角色须拒绝，去掉原池等六项中任一证明也须拒绝 [C9756][C8973][C9721]。
- 全窗计数。原可换依据未给的正例含 14、31、32、65 四种非自车数，依次命中低速、中速、缺速、高速，额外一窗只属缓存，预期六个向量逐项见原脚本，核过大于 31 与子档，单改子档、总数或删一个输出均须拒绝 [C9756][C9720][C8530][C8973]。
- 实接范围。导入固定八件普通软件，核同一模块实例和单处原第四稿调用，人工检验只接 prepare、原 reduce_counts 和 checked，不调用业务读入，不改原配置或原程序，不把本机核验写成受理 [C9755][C9756][C9700][C8973]。

## 本机工具首错 [C9707][C9709]
资料核对首稿漏登记 C18 对应的第二个编号，保留首证及原始诊断，仅补同一源文件的别名，比较和预期全保留，另版一次已通过，底单和取页随终交 [C9706][C9707][C9708][C9709][C9741][C9742][C9743][C9744][C9750]。

```claims
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C8530 | sha | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\check_cell_q.py | 120ae3060f65f40ff349d9ee3589ce802cb2e0f3f8c03ad17ac359956429afc1
C8531 | sha | T5\cl1329_keyan11\range_a04_28h\HANDOFF_ROUTE_H.md | d6bc845d581aa0f1d27cb1f34ea0d67de1df259ffb5e484cad79e1c2a9b86a7e
C8914 | sha | T5\cl_mainline_coord_resume_20261226\takeover\SOURCE_DUTY_30J.md | a950685b98fda44b12f6eef6aa21142e1f5f363fe80179ab92120f2956e82820
C8915 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_SOURCE_DUTY_30J.txt | 0ebc16090fc188e880a33549e467c3245fbca7435a89cb8983a05d1a17564692
C8973 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\step_30g\step_30j\read_ab_a04_all_30j.py | d5e76f083409cb4f05fb982a1f0180430fa66795b0e4dec36b528b63ba3f1a22
C9035 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\step_30g\step_30j\REQUEST_AB_A04_SOURCE_30J_r4.md | d0c0224988f0d5be60a1a3ed6f3419e62ba1e709505bc4e58c2dbca1529e62a4
C9036 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\step_30g\step_30j\CLAIMS_REQUEST_AB_A04_SOURCE_30J_r4.txt | 3f3ea24544b427b24f3d8d0d3e6d970c45b429e61e98b862921140dc3cd4888f
C9700 | sha | T5\cl_mainline_coord_resume_20261226\takeover\W06_A24_SCOPE_30K.md | de6a79293f3f1634d5f86fba0830c895df00d1ebcc802978dd4d9b43c19b2286
C9701 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_W06_A24_SCOPE_30K.txt | a678119637d77796246dbcb543d766fb2cdc8c61f7ab816d9350a48ef04d8bb9
C9703 | sha | T5\cl1329_keyan11\a24_30k\records\zero_k.txt | 0355ef5f31f0d7bf0857469ead3f57834b363008af6c11c26e2782abc39f2596
C9705 | sha | T5\cl1329_keyan11\a24_30k\records\basis_a04_k.txt | 0402af3b31368300907fd2265717be1cd1fcea42e075ab40fe87e989ab019dde
C9706 | sha | T5\cl1329_keyan11\a24_30k\scope_a04_k.py | 220e448f40901e98c0f0d2bb6ff9f898d4839dd2e5a8f8aa03ecb6999f7e87b6
C9707 | sha | T5\cl1329_keyan11\a24_30k\records\scope_a04_k.txt | a4f0322202dc4ac036bb70022543330092234735dee680232410f451bd76f3a7
C9708 | sha | T5\cl1329_keyan11\a24_30k\diag_k.py | 77be7fe644f4d1c37c05baf2d415671f44931983472ed7dde17875a33adcafb6
C9709 | sha | T5\cl1329_keyan11\a24_30k\records\diag_k.txt | 3035a88ee17d6af94f20535899cd54372235ad430dadfece783adb32b54f4e37
C9713 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\step_30g\REQUEST_AB_A04_ORIGIN_INTAKE_30G.md | e6f445d66aeb678be6086e74b553eac671517f352d85deb3b45ad8c45f9ea96b
C9719 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\features.py | 3f5a04e2c8c6d16cb525d99a9da9b64a596d2dc4186195397d11decfde4346e3
C9720 | sha | T5\cl1329_keyan11\four_tables_28f\extensions.py | 92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe
C9721 | sha | T5\cl1329_keyan11\range_a04_28h\route_h.py | 88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44
C9734 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\census.py | aaa31d297b64d1b306852f1ee4e8e5d8da7f06b5f561acc4759e66ccf75384e7
C9741 | sha | T5\cl1329_keyan11\a24_30k\repair_reason_k.txt | 76abb9095c105647594c0735b575eaed644ed31fd3226db14cd03c36c1c8d023
C9742 | sha | T5\cl1329_keyan11\a24_30k\scope_a04_k.diff | 70782f8f77e219d3c99498622df473e1c2050259d42642c5bbaa7aeef67a1df9
C9743 | sha | T5\cl1329_keyan11\a24_30k\scope_a04_k_e.py | 357bbc5eeade05971d4a94881b7eaabe58cc2e25c59cc2377c1321ef6af585a7
C9744 | sha | T5\cl1329_keyan11\a24_30k\records\scope_a04_k_e.txt | 7e1dcbde84051926c2718fc86eea58dae85f818499e25defc977a058dd1df570
C9748 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\common.py | 01b2b80b24dc0d1bfb981467c123847af9479d42db87cd63c4cc9db2284fb4f4
C9750 | sha | T5\cl1329_keyan11\a24_30k\records\actual_k.txt | aebec9689f40c8a14bf1d17069d77dc1ed7a525024bf1e200a13ff0904b6ae0f
C9754 | sha | T5\cl1329_keyan11\a24_30k\records\proof_scope_k.txt | bd671140f897869889f48576944b2b5ce562d9e9439e967811a935a934c82432
C9755 | sha | T5\cl1329_keyan11\a24_30k\ab_all_30k.py | 14b2b91f27b1d22d5d95c5e6f5224aaeee82cdf3b22579ce19ce1186d35fe80b
C9756 | sha | T5\cl1329_keyan11\a24_30k\check_k.py | bcd908d47b04ba441b0823468fe3e8d1d86a9466accec37f6f1b8ed485d9cf4a
```
