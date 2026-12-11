# CL966 段 A 验收计划（替身标签走通；P6–P10 在 A 段判，P1–P5 备好、在 B 段判）

依据：SUPPLEMENT_01_CL966_STEP2_SEGMENT_A.md（040c223b…1ed9b）第 2 节；DISPATCH_CL966_D2_DEV_DEPENDENCE.md（5058c8f3…51202）第 2、3 节；F1_SPEC_v1.md（ece4f5c3…d9e0）第 3–6 节。
本计划的摘要在第一次运行（241 上的部署与启动）之前记在 `records/acceptance_plan_digest.txt`。

## 0 被检的脚本（exec/code，部署包内容；摘要来自 records/bundle_sha256.txt）

| 文件 | SHA-256 |
|---|---|
| d2_lib.py | 418f0f4489c4a50674409cf1590df147b29bd0b3f2b19b8d528188e73badff8b |
| d2_compare.py（脚本 3） | 2a0a5bc47f7f927394b2ca5fe14a9c4368430e16e48d6f274065a503fcfdae7e |
| d2_dayseries.py（脚本 1，内含脚本 3 的调用） | ff0770c8e78f105bc69f4d0ba222e7b4e5c5cc645410258c453e433cebe13b3f |
| d2_synth_ref.py（只用于 A2） | 6230ea0e70ea3db87e1449149673c61a89ed18c6dcc64f679800f752df098ac7 |
| d2_f1.py（脚本 2） | 03de7b7f54462eea32d46540de4442c8c569fe88fd8efb574e8a81208d31a1a7 |
| d2_selftest_f1.py | e2504b709f6b353e44585e84373b7492becbabbf38f4cb62e6a14361c8482c3a |
| d2_selftest_server.py | c2a42705452726e5fb1f7382081aeb2f5806a940b107f05e492ce9d7a54f2834 |
| run_d2.sh（启动脚本，A、B 同一文件） | 00c87c3606cb3c78cc705a05d53b799f022e9ed2ca1787aad2478f32281d9fc8 |
| rehearsal_a.sh（A 段驱动） | 233c67a88a4773da9bc6939fd33e77614c8121966829fb855f3fa1aaeb8d99f0 |
| f1_cluster_structure.json（事实文件副本） | b7ad2b86f7f416c0468a6cf33f9bb18ebcaf4e821135217e8391bd2e96ff53e6 |

本机判定工具：verdict_a.py 71f85d48801ea148488631924f120b08ccf1f764254d1803e676b8b7df3b8551；P10 清单 P10_B_INPUTS.tsv 2169eea501d18dd0359954eaca17d2641ae23b4a07b293b2b3d7cdecd6eb723e；远端脚本 s03（由 build_deploy.sh 生成）483e53bcfa40f6f03b44bceb62bbc1cdb038b6c4e7514bb817e09eb24eb37c75，s04 a81f0c10…，s05 d87089e8…，s06 e34f01a6…。

## 1 A 段的运行安排

241 `/home/thsxw/cl131/cl966_d2/rehearsal_a/`，`rehearsal_a.sh` 脱离终端：合成表（冻结 `cl162.labels --kind noise --seed 966`）→ A1：`run_d2.sh full`，参照 = CL231 `report_P7.json` → 合成参照 → A2：`run_d2.sh full`，参照 = 合成参照 → 两个自检 → P10 摘要。A1 与 A2 都按 1（日级复算）、3（比较器，同进程）、2（F1，仅当前两步 rc 0）的次序。

## 2 行（性质、检查、期望值及来源、应过情形、应失败情形）

| 行 | 性质 | 检查（脚本 / 输出） | 期望值与来源 | 应过的情形 | 单字段违反、必须失败的情形 |
|---|---|---|---|---|---|
| P6 | 从 CSV 重建的动作摘要 = selection 的 `oof_actions_sha256` | d2_dayseries.py → `a2/s1/actions_check.json`；verdict_a.py | 期望 = 各 selection 文件里的 `oof_actions_sha256`（运行时记录）；CSV 与 selection 文件本身的摘要 = CL231 `results/logs/runs_sha256.txt` | 六对（P_del、G_direct × 3 系统）全部相等 | d2_selftest_server.py：把 s20261007 的 G_direct CSV 对 s20261006 的摘要，必须不等（输出 `selftest_server.txt`）。脚本 1 在不等时 rc 4、不开标签表 |
| P7 | 每列日级序列按日等权均值 = 同一调用的点值；独立聚合 = 冻结代码 | d2_dayseries.py → `a2/s1/internal_check.json`（16 行：4 θ × 3 系统 + 4 个三系统均值）；d2_selftest_server.py | 容差 1e-9 mm（派发第 2 节第三条）；n_days = 40（REPORT_CL231 与 Dev） | 16 行全部 pass；自检中 4 θ 的 agg3 与 indep_agg 差 ≤ 1e-9 | 自检：录制按窗口数加权的变体与 agg3 之差必须 > 1e-9（至少一个 θ）。脚本 1 在不符时 rc 5、不写表 |
| P8 | 替身标签下比较器对 `report_P7.json` 判不一致、返回非零、不写日级表 | A1 的 `rc`、`s1/STOP_rc3`、`s1/compare.json`、无 `s1/day_table.csv`、无 `s2`；verdict_a.py `p8_verdict` | `rc` 文件内容 `s1=3 s2=skipped`（run_d2.sh 第 44 行格式；rc 3 = d2_dayseries 比较器不一致） | A1 判拦 | 同一判定函数用在 A2（比较器对合成参照通过）上必须给出“未拦” |
| P9 | 重抽实现：iid 表的 DE 落在 1 附近的蒙特卡洛区间；植入车辆效应的 DE_veh 超出 | d2_selftest_f1.py（R = 200 张 iid 表与 200 张植入表，B = 10,000）→ `selftest_f1.txt` | 区间 = c·e^{±δ}，c = (N − Σn_c²/N)/(N − 1)（簇有限样本因子），δ = 3.29·sqrt(v_data + v_mc)，v_data = (2Σn²/N² + 2/N)/R，v_mc = 4/(B − 1)/R；植入表须 DE_veh > max(c·e^δ, e^δ)。这是我的选择（第 3 节） | iid：DE_veh、DE_date 的合并值在区间内；植入：DE_veh 在界上 | 变体“车辆方案实际按车日抽”：植入表的 DE_veh 必须不在界上（变体给 1.0） |
| P10 | B 段输入清单完整，每项有期望摘要与来源；A 段核其中不涉及真实标签表的项 | P10_B_INPUTS.tsv；rehearsal 第 5 步 `inputs_sha256.txt`；s06（五个特征文件）；verdict_a.py `p10_check` | 期望来源逐行写在清单里：标签表数组 = CL231 CONFIG.json `label_header`；表头与解锁 = REPORT_CL231 第 23、24 行；代码 = REPORT_CL231 第 22 行前缀 + 本机冻结副本全长；特征 = REPORT_CL231 第 27 行；动作、selection、P7 = runs_sha256.txt | 22 个必列项 + 6 个动作文件都在；check_in_A = yes 的项观察值等于期望；6 个真实表项 check_in_A = no | 去掉解锁文件一行的清单必须被拒；去掉表头一行的清单必须被拒 |

## 3 我的选择（写明，供审阅）

1. P9 判据：单张 iid 表的 DE 受数据随机性支配（40 个日、≤ 22 个车辆簇），只用重抽的蒙特卡洛误差推区间会对正确实现也频繁报错；故把 R = 200 张表的 SE² 合并后取比值，期望中心用簇有限样本因子 c 而非 1，区间半宽含数据项与蒙特卡洛项，3.29 对应双侧约 0.1%。
2. 簇映射：车辆与日期从 vehicle_day 名在第一个 `_` 处拆分（DATE_VEH），城市组取 Dev 的 city_stratum，`未认证` → `城市未知组`；在 d2_f1.py 中用这套规则重算 f1_cluster_structure.json 的各项计数与跨组簇，不等则 rc 6。
3. 三系统均值的日级序列 = 三个系统日值逐日平均（与 report.py `average` 的 `_days` 相同，内部检查核这一相等）。

## 4 P1–P5（备好，B 段判）

| 行 | 检查 | A 段已做的 |
|---|---|---|
| P1 输入正确 | B 段比较器（d2_compare，容差 1e-9）对 CL231 `report_P7.json` 判通过 | A2 走通比较器通过路径；A1 走通拦截路径（P8）；P7 的独立聚合 |
| P2 重抽单位与均值 | d2_selftest_f1.py P2 行（生产与慢循环一致；固定 N、簇等权两变体被检出） | A 段在 A2 表上跑一次 |
| P3 随机流与次数 | d2_selftest_f1.py P3 行（索引 SHA 复现、B、生成器、共用索引；各 θ 各抽的变体被检出） | 同上 |
| P4 退化与 NA | d2_selftest_f1.py P4 行（非有限输入、G < 2；先删后算的变体被检出） | 同上 |
| P5 披露 | d2_selftest_f1.py P5 行 + verdict_a.py（披露文本是 F1_SPEC 第 56 行的子串） | 同上 |

## 5 未列出的性质（至多三条）

1. 启动脚本拒绝已存在的输出目录（`run_d2.sh` 第 32 行）：防止 B 段在同一目录上悄悄第二次读真实表。A 段不额外测（读脚本即可见）。
2. 脚本 1 在环境变量 `CL162_REAL_LABEL_UNLOCK` 已设时 rc 2，启动脚本以 `env -u` 去掉它：防止解锁经环境变量进入。A 段不额外测。
3. 脚本 1 在开标签表之前先核动作身份（P6 不符则 rc 4、不开表）：防止动作文件错时白白消耗一次真实读取。
