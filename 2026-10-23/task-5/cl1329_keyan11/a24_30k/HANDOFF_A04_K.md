# AutoBot WOMD · A04 全窗计数接收单 [C9700][C9701]
Tier 1 - 科研十一，第三项本机软件交接，沿原受托域 [C9700][C9035]。
Action: none

## R1 第零步与受理状态 [C9703][C9705]
本机增量通过，可交 CL436 原保管岗。尚未受理真实读取。本批交件没有可独立核回的实际 F0 全窗序、原索引及原池与自车对应。可在同一次原域受理中核齐，无需预交另一张历史签收。原投影不齐时停在打开两表之前 [C9035][C9036][C9037][C9713][C9755][C9761]。
原单与相邻回执、两技能第七版及纪律 v4 已核。第三项与原分工未见具体冲突。负责人两项新答复不扩展 A04。仅沿原历史用途，现场由统筹另发令，不动其他任务及旧停点 [C9700][C9701][C7012][C7013][C9703][C9754][C8914][C8915][C8483][C8484]。

## R2 交 CL436 的原进程调用 [C9755][C8973]
在原已准进程中，保持 T5 相对布局和八件软件版本，工作目录为该布局根。软件装入在单线程阶段完成。下列调用只在原岗核实准入并由统筹核发后用一次，返回值留在原域内存 [C9755][C9035][C9700]。

```python
from runpy import run_path
receive = run_path("cl1329_keyan11/a24_30k/ab_all_30k.py")["receive"]
all_vectors = receive(issued_config_bytes, target, source_scope,
                      verified_proof, independent_rows, admissions)
```

1. CL436 原评估岗核原批、原窗口与场景对应，含不可换窗。科研十一在同域按接收方原证独核相同主视图、顺序、全窗、完整池与自车、纯历史及原锚速来源。两端的 `route_h.Scope` 必须逐项相等，`route_h.Proof` 原六项须有证据。可换依据缺失仅后置可换分支 [C9713][C9721][C9035][C9755]。
2. 科研十一将原核定的 F0 投影按原序传作元组 `independent_rows`。每行取原窗口对应中的场景键与超集索引，或用第四稿含折号的三元组。键唯一，索引严格递增可跳号。用原 `fold_of` 从键复算，已有折号也须相等。独立出处为原评估岗已准投影，原写端定位见 `seed_main.py` 第 210 至 220 行和 `census.py` 第 90 至 118 行。折承诺覆盖缓存全轴，正式序经过筛选，不能用待验两表、缓存顺序或窗口总数反造独立序。不新开身份或映射件，不重筛 [C9717][C9734][C9748][C9719][C9726][C9035][C9755]。
3. CL436 原历史保管岗在原锁内供正式配置原字节及两条已核准入 `admissions`。各为目的、原范围、角色、位置、摘要五元组，外层为元组。目的 `CL436-A04-AutoBot-F0-all`，角色各一条 `history`、`folds`。原配置证明身份，不能抄成准入。接头按两条真实决定实现逐项匹配，第四稿先核配置和两项准入，再按历史、折顺序各调用一次原加载器，每件先开核摘要再开读 CSV。接头没有额外取数 [C9715][C8973][C9716][C9748][C9746][C9755][C9035]。
4. 原候选程序第 68 至 99、175 至 180 行保留历史曾有效对象，检查自车首位并剔除，截断前计数。准备程序第 118 至 145 行沿用原计数。历史写端取原始 `N_w` 与锚点 `ego_speed_t0_mps` 对应的 `v0`，按缓存序分别写历史及折。原预检核占位、外池和历史列，不能替代原池与自车的同批对应 [C9747][C9725][C9718][C9719][C9751][C9744][C9746][C9750][C9754]。
5. 只交六组 `count.*.all`，对象数按不超过 14、15 至 31、大于 31 及其三个子档 32 至 44、45 至 64、65 以上分列。每组保留原三速档和缺速。逐档核父子和，仅用三个粗档核全窗总数。新计数不登记为既有表一或旧基表签收 [C9720][C8530][C8973][C9755][C9721][C9035]。
6. 标量口在原池对应有据时不另读名单。若不能证实原池，不用数量替代。完整历史口须由原保管岗按已准独立窗口对应，逐窗核自车、原槽与槽外完整名单及掩码，与接收方原 Contract 相符后才可用。本件不启动该口，不取预测、真值、混存或逐窗输出 [C9713][C9726][C9035][C8914][C9700]。

## R3 验收计划与首证 [C9758][C9759][C9760]
计划和检查脚本先固定。人工四窗及一条缓存额外行，调用真实折函数、第四稿归约与列核验。两列和三列接入、六向量与总数符合预期。错折、错序、缺证明、错准入及输出不符按计划拒绝。原业务读入只静核调用位置，未运行。原始输出 `records/check_k.txt` [C9756][C9758][C9761]。
工具首错单列。资料核对首稿漏列第四稿 C18 的同源编号 9728，原输出 `records/scope_a04_k.txt`，原值诊断 `records/diag_k.txt`。原因、逐行差异及一次修复输出分别见 `repair_reason_k.txt`、`scope_a04_k.diff`、`records/scope_a04_k_e.txt`。保留原稿，仅增同源映射，比较与预期未变 [C9706][C9707][C9708][C9709][C9741][C9742][C9743][C9744][C9750]。

## R4 前提文件与命令扫描 [C9762][C9763][C9764][C9765]
本会话本轮 Codex 命令和文件变更记录两页，扫描事件 1 至 69，含 55 条命令、14 次新增。唯一非零为上述工具首错。未匹配破坏性或外部命令，未映射文件名为空。前提、背景、工具逐行见 `records/audit_30k.tsv`，原输出见 `records/audit_30k.txt` [C3479][C9762][C9763][C9764][C9765]。
手补范围含 V8 组稿与取页、软件内部导入、原文证核验子进程及快照后采集器复核、存档、扫描、本单和相邻回执核对。只用本机普通依据及虚构用例，无站端读数或业务文件缺失断言 [C9757][C9760][C9761][C9764][C9765]。

```claims
C3479 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\pages_j.js | ce062d64553d196601fd1d8e482a0edc04ab4e174a18e28f71d366787d8c791d
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C8483 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_PRODUCE_30G.md | 5d172ca573dbc1c7c14170ffbf7a356df3fed799c2f9ec563368c926419157d2
C8484 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_AUX_PRODUCE_30G.txt | 2a5df3c665901e83827e9af412ed010c97eed5dc6beb7fed3c61b53d155bf008
C8530 | sha | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\check_cell_q.py | 120ae3060f65f40ff349d9ee3589ce802cb2e0f3f8c03ad17ac359956429afc1
C8914 | sha | T5\cl_mainline_coord_resume_20261226\takeover\SOURCE_DUTY_30J.md | a950685b98fda44b12f6eef6aa21142e1f5f363fe80179ab92120f2956e82820
C8915 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_SOURCE_DUTY_30J.txt | 0ebc16090fc188e880a33549e467c3245fbca7435a89cb8983a05d1a17564692
C8973 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\step_30g\step_30j\read_ab_a04_all_30j.py | d5e76f083409cb4f05fb982a1f0180430fa66795b0e4dec36b528b63ba3f1a22
C9035 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\step_30g\step_30j\REQUEST_AB_A04_SOURCE_30J_r4.md | d0c0224988f0d5be60a1a3ed6f3419e62ba1e709505bc4e58c2dbca1529e62a4
C9036 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\step_30g\step_30j\CLAIMS_REQUEST_AB_A04_SOURCE_30J_r4.txt | 3f3ea24544b427b24f3d8d0d3e6d970c45b429e61e98b862921140dc3cd4888f
C9037 | sha | T5\cl1329_keyan11\direct_30e\records\a04_held_e.tsv | b971cc7bb6c31a5b624cf103d04a63e6d5e0ee39003ed06aab9d4521f9c2f5ca
C9700 | sha | T5\cl_mainline_coord_resume_20261226\takeover\W06_A24_SCOPE_30K.md | de6a79293f3f1634d5f86fba0830c895df00d1ebcc802978dd4d9b43c19b2286
C9701 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_W06_A24_SCOPE_30K.txt | a678119637d77796246dbcb543d766fb2cdc8c61f7ab816d9350a48ef04d8bb9
C9703 | sha | T5\cl1329_keyan11\a24_30k\records\zero_k.txt | 0355ef5f31f0d7bf0857469ead3f57834b363008af6c11c26e2782abc39f2596
C9705 | sha | T5\cl1329_keyan11\a24_30k\records\basis_a04_k.txt | 0402af3b31368300907fd2265717be1cd1fcea42e075ab40fe87e989ab019dde
C9706 | sha | T5\cl1329_keyan11\a24_30k\scope_a04_k.py | 220e448f40901e98c0f0d2bb6ff9f898d4839dd2e5a8f8aa03ecb6999f7e87b6
C9707 | sha | T5\cl1329_keyan11\a24_30k\records\scope_a04_k.txt | a4f0322202dc4ac036bb70022543330092234735dee680232410f451bd76f3a7
C9708 | sha | T5\cl1329_keyan11\a24_30k\diag_k.py | 77be7fe644f4d1c37c05baf2d415671f44931983472ed7dde17875a33adcafb6
C9709 | sha | T5\cl1329_keyan11\a24_30k\records\diag_k.txt | 3035a88ee17d6af94f20535899cd54372235ad430dadfece783adb32b54f4e37
C9713 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\step_30g\REQUEST_AB_A04_ORIGIN_INTAKE_30G.md | e6f445d66aeb678be6086e74b553eac671517f352d85deb3b45ad8c45f9ea96b
C9715 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\issued_20261206\config.json | 1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1
C9716 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\inputs.py | 9aa893271eb7e8e2fd6c384c812bc2c206d9be986b0f0670f807ac418c690b99
C9717 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\seed_main.py | c53e6535ce7602fc125ea339818069db215e3cf4b25d6b6c4c6d158b7fdc231a
C9718 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\adapters.py | 3e3383f56c7bec8f6c9d7f9d8b02c2e69d5b063ec130808bd0b1107dc1b5e481
C9719 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\features.py | 3f5a04e2c8c6d16cb525d99a9da9b64a596d2dc4186195397d11decfde4346e3
C9720 | sha | T5\cl1329_keyan11\four_tables_28f\extensions.py | 92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe
C9721 | sha | T5\cl1329_keyan11\range_a04_28h\route_h.py | 88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44
C9725 | sha | T5\cl250_womd_eval_ledger_forward\prepare_inputs_cl250.py | 9265474637ccda3cdd702de644c0b7108b54938a7cdd481488cc7f194c738da4
C9726 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\step_30g\ab_a04_source_30g.py | 44add640e907ed744f13aecf73b07ca0b2134e366e911b4ac69f73de3926b1e2
C9734 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\census.py | aaa31d297b64d1b306852f1ee4e8e5d8da7f06b5f561acc4759e66ccf75384e7
C9741 | sha | T5\cl1329_keyan11\a24_30k\repair_reason_k.txt | 76abb9095c105647594c0735b575eaed644ed31fd3226db14cd03c36c1c8d023
C9742 | sha | T5\cl1329_keyan11\a24_30k\scope_a04_k.diff | 70782f8f77e219d3c99498622df473e1c2050259d42642c5bbaa7aeef67a1df9
C9743 | sha | T5\cl1329_keyan11\a24_30k\scope_a04_k_e.py | 357bbc5eeade05971d4a94881b7eaabe58cc2e25c59cc2377c1321ef6af585a7
C9744 | sha | T5\cl1329_keyan11\a24_30k\records\scope_a04_k_e.txt | 7e1dcbde84051926c2718fc86eea58dae85f818499e25defc977a058dd1df570
C9746 | sha | T5\cl1329_keyan11\a24_30k\records\writers_k.txt | 96a1e89d470c3ff2f098887be70bd284d0fb1907d68146bf2ffa1823a42c6271
C9747 | sha | T5\cl250_womd_eval_ledger_forward\window_candidates_cl250.py | 2332f1cc8f44ec627bdd6e6117bf0cff0e8c62622ac09c17471ce7d4c1eb809a
C9748 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\common.py | 01b2b80b24dc0d1bfb981467c123847af9479d42db87cd63c4cc9db2284fb4f4
C9750 | sha | T5\cl1329_keyan11\a24_30k\records\actual_k.txt | aebec9689f40c8a14bf1d17069d77dc1ed7a525024bf1e200a13ff0904b6ae0f
C9751 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\preflight.py | 91487a8bd37d53ef1d8faed6cf36fa33e1dfa8e227dba539efeeded43a66ff7f
C9754 | sha | T5\cl1329_keyan11\a24_30k\records\proof_scope_k.txt | bd671140f897869889f48576944b2b5ce562d9e9439e967811a935a934c82432
C9755 | sha | T5\cl1329_keyan11\a24_30k\ab_all_30k.py | 14b2b91f27b1d22d5d95c5e6f5224aaeee82cdf3b22579ce19ce1186d35fe80b
C9756 | sha | T5\cl1329_keyan11\a24_30k\check_k.py | bcd908d47b04ba441b0823468fe3e8d1d86a9466accec37f6f1b8ed485d9cf4a
C9757 | sha | T5\cl1329_keyan11\a24_30k\gate_k.py | 1518e0ca00807c1f7ada975240041ebece076de09ee8f80085eeb05cec7f5a89
C9758 | sha | T5\cl1329_keyan11\a24_30k\PLAN_A04_K.md | 5853abecda4c4fb7697b3404a66a9af6eb477aba220425071f67e5b5307b4bd9
C9759 | sha | T5\cl1329_keyan11\a24_30k\CLAIMS_PLAN_A04_K.txt | e5deefb4e1d93337e85ca1666501aa6022982c389664877c5884bd7de5d0492f
C9760 | sha | T5\cl1329_keyan11\a24_30k\records\gate_plan_k.txt | 02c02d6c81f0835fd6358ac2d1baeb37a851d50a8af41b5162052a6fe560506b
C9761 | sha | T5\cl1329_keyan11\a24_30k\records\check_k.txt | 6d3865af1bf7eb60e76f1558161f54d841d6603c135df06e6590a663fa459f13
C9762 | sha | T5\cl1329_keyan11\a24_30k\records\session_k.json | 0ef0fca0b74b9b1add844575698d15e08bba70ab31bc096f8f3b5e34a665c296
C9763 | sha | T5\cl1329_keyan11\a24_30k\audit_30k.py | d52dee86a6e3b7549d1f79a1916da8c70415ab8b65fb612a9ac5fe0aad20a7ec
C9764 | sha | T5\cl1329_keyan11\a24_30k\records\audit_30k.txt | cbcd871b5e3e5d00081b870b50c53fb72a6c4e1e0ba4d1ceb8048bc336660ac2
C9765 | sha | T5\cl1329_keyan11\a24_30k\records\audit_30k.tsv | 83add5685ab99ec5499364204c1912f1f2a7b90a9904f1ee5d130172415fa64d
```
