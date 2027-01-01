# AutoBot WOMD 机制读取实跑走查｜单格拟批稿
Tier 3 - 一次性读取如混用首读权限或错误样本，机制结论无法补救。本文止于本机审阅，未获准开读 [N01]。
Action: none
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 主件及补充 01、02 第九版、03 第十六版和签页、04 第五版合用。逐格单批，MTR 另案 [C1][C2][C3][C4][C5][C6][C7][C8]。

限 CL436 原岗在 241 使用，沿原三颗 20261006、20261007、20261008。拟发树按 29j 下 ready_31f 为底、aim_31f 同名覆盖。保留原八工人、31H2 原库、原折和抽号。共同方法沿 Wayformer 走查第二节，读取、写回和特征的差异以本格为准。无读数授权 [C9][C10][C11][C12][N01]。

## 一　AutoBot｜CL436 的 dev35
**命令。** 由原岗在正式 dev35 目录用原 241 环境填入本格参数。CFG 指向固定配置，NEW_ROOT 与首读目录隔离，RELEASE 及其摘要只认本次授权，三个外置历史各自独立。此处为源码命令模板，未执行 [C10][C13]。
```sh
python -B -m womdr.entry --config "$CFG" --mode real --root "$NEW_ROOT" --release "$RELEASE" --release-sha "$RELEASE_SHA" autobot-mechanism --seed-history "$H06" "$H07" "$H08"
```
entry.py 的 autobot_first_read 通过原 Products 取得三颗 FINAL_IDS、ARM_GAINS、SEED_AGGREGATES 和原抽号前缀。逐颗名单、折、映射、场景抽样矩阵与前缀相符后同进程按颗推进。交付包按原 dev35 完整树叠加拟发改件，须包含原 joint_main.Products 和原生计算库 [C10][C14]。

**读取单位。** 三颗各一次完整原预筛扫描。每颗在首次查找前独占写 run/ACCESS_{seed}.jsonl，再按原名单读源核摘要和有效位。只把已缓存且有效的目标交给机制计算。原预筛、合格轴、可换窗、共同支持是四种范围。不得改为只读共同窗，也不得另取标注。某颗未完成，原流程不启动下一颗 [C15][C16][C14]。

首读行逐窗核键、折、可换性、四臂有符号增量和逐折原选。S 核动作行号及出手，C 核可换性，CG 与 N6 的旧门按原计数对。同一场景三颗目标必须一致。签定的门与增量闭合仍逐窗执行 [C17][C18][C2]。

**共同窗附报。** 12 月 26 日原程序第 1148–1155 行用整列布尔掩码比集合。28G 对接记录第 12–14、29–30 行确认，原四格共同集合的补集在 AutoBot 自身可换窗内恰为旧首档。先核同批原键序、过门颗、资格和合法替换数，再在自身可换窗内按过门颗平均条数及旧三分位严格大于规则恢复首档以外的成员。3,247 只核总数，不能据此截断或拆同值。无需重开 28G 或第四格 [C19][C20][C21][C18]。

ledger_fields_j.py 第 109–170 行把同一全轴重抽的场景次数按已恢复掩码筛选，重复次数保留。packet_fields_j.py 第 630–637 行单列 primary.common。主读仍用本格全部可换窗，共同窗不判档 [C22][C23][C1]。

**写出。** 三颗完成后原岗按颗写 mechanism/AutoBot/seed/{seed}/SECOND_USE_31F.npz 并逐件回读，再出 mechanism/AutoBot/SECOND_USE_31F_SUMMARY.json。run/ 内原状态、访问记录及外置逐颗历史照旧。某颗状态 complete 早于三颗汇总写回，最终以写回、总退出和窗数同到为准 [C10][C24][C25][C15]。

## 二　第三颗不碰旧特征件
原 29K 的限制继续有效。拟发 entry.py 第 99–122 行把原 CL436 的 autobot_p12.py 与 fit_h/29i/next/rebuild_s0_29i.py 纳入本次代码清单。原运行环境通过原作者模块重建，缓存逐行过账，按原配置核整份 CSV 摘要，签名口径不变 [C26][C27][C10][C28][C29]。

seed_main.py 第 152–173 行在第三颗将同一份已核缓冲解析为表，分别交给预检和拟合。arms.py 第 96–100 行只在未提供表时按路径取值。第三颗走内存分支，release 排除旧件，配置仅传承其原摘要。前两颗保留原路径。不得对第三颗做旧件内容核算或随包分发 [C15][C30][C13][C10][C24]。

## 三　实跑与退出
测量沿原预筛范围。推断单位是场景，先在场景内合并种子，再沿原 2,000 抽。动作用三秒最高分轨迹平均距离，门位、符号和求解界照已签主件及四补充。按门的三项贡献在同一分母算，学生只解释所用的拟合器。补充 04 主比较为多未来选择相对同条件修正，附加诊断不重判首读 [C1][C2][C3][C4][C5][C6][C9][C22][C23]。

执行前交实装程序和输入摘要、原三颗访问史与本次批准。摘要不合、读标签后异常、对账或回读失败时保留访问日志及首次错误并停报，禁止补读。原域内按标签级保护逐窗件，目标不落盘。未准删除或其他用途 [C7][C10][C16][C24][N01]。

```claims
C1 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C2 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md | a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6
C3 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C4 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C5 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C6 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 35c3e7eae713dbf8d2cb92f5da2d8dc1caac2ecfd4c8819458aca6e7806f5f8a
C7 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_PER_CELL_29J_r3.md | 4304ce4fb78103de7761f95b12bdb7ac6ffa235e7bf4ca9e02f3777006562bfd
C8 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_29j.json | b8102c2b05939e8f2653d6db2542d852df6c44804cb83ab60ed0a309c6e142f8
C9 | sha | T5\cl_mainline_second_use_20261226\p12_walk_20270101\WALK_WAYFORMER_WOMD_P12_20270101.md | dda3b226f7b92a5cc44b6923a2311e6cd542fb392d96589b6f9f9e5080f73f22
C10 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\entry.py | b07646fc69646a7f513a3cfd20b2516717fd11bdd0f3932fdfb8c0901df67a9e
C11 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\aim_31f\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\measured_next.py | 880415faaa74f69fc32d97e415bdd6972cacd2e5a400bc764fcda46c1d03e360
C12 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl_supp04_paired_futures_20261229\cpu31\paired_cpu.py | 6d919f859935cc5bccb2bac26944d987a3a813875280b9b717946c233f3bab91
C13 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\release.py | 08654da438a5a36ee36db0aceebb792296bb238f08cc01e1f0ac5fb7c39c6cb4
C14 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\common.py | 01b2b80b24dc0d1bfb981467c123847af9479d42db87cd63c4cc9db2284fb4f4
C15 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\seed_main.py | bd48834817153b35514e9d1225e6bead015cad590e7ee229c03ccbea258a0305
C16 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 54b2bae3afa1329cf8194b5eb6e9217d3136496877467c83a3290befb516fb38
C17 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl436_womd_reader_implementation\s12\records\second_use_r5_interface\autobot_first_read_compare.py | 78c4c70b10105d15cae66947b1a006fa31555f20124b01d8b99cc775040f607a
C18 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\stage_r2\ab_collect_r2.py | 5c39452719f0fb323250ec3a21f3a1fb5f0e82b47b0949fb73c65942c43af612
C19 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C20 | sha | T5\cl1329_keyan11\four_tables_28g\records\bridge_g.txt | da9ec2c6eff73e99569d2f40b6c744be4beabb4895179e53d75ecc64cb5524ab
C21 | sha | T5\cl1329_keyan11\four_tables_28g\old_g.py | 23dd39c0a8f1c9f1fa8e0c5c5e208c689691963c770135bc509a1f13ef9669ec
C22 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ledger_fields_j.py | fc261ba513ac88bfa45d7504f72e362222249f9ca74b176dab77d3c038420d7a
C23 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\aim_31f\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\packet_fields_j.py | 2566e525fea340c2e40d15edd4802ee840f90ebc6e9e39a05e1e14377bfb7e0c
C24 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl436_womd_reader_implementation\s12\records\second_use_r5_interface\autobot_mechanism_31f.py | e848c0a6cf2351950f38dd18c133df49ca47973c0fe1cb1e08a25c5b19f91700
C25 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\writers.py | 8c011ec780ad155db6241497fdf51584cc2edb9f6ead172301dc6316bc1b6769
C26 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_METER_FIRST_29K.md | 2a35fca11abba2173159cfda3db9c0596c7967e6ad01dd91f3c72a798bd3785f
C27 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_ACTIVE_29K_r2.md | 3e837531e82324b859b26488758fee0a42ba4e9cdfd7afb26a66ebf9637887af
C28 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\autobot_p12.py | 491c2e24c3e9db752ea0a43b7bd7742f17b64ae05486bab8bc7c12d9f9d5d365
C29 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\next\rebuild_s0_29i.py | 79deaa1cb487e2f09ff4793592397e88b00de0c06a5e33727bcd5ed0f1d1e3b3
C30 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\arms.py | 1095bc4e06ce404db07488b50c876fb47c4b7c5ec99ae89f471f6ac2c57a4830
N01 | nocode | 本地源码走查、接口衔接意见与拟请批文字。非读取授权，不产生研究结果。
```
