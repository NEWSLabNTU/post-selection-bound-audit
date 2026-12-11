# CL807 r4 最终证据、验收与启动准备交付

Tier 2 - 若本交付混淆门的覆盖、生产身份或成本，会误用数日 GPU 产物；通过逐项证据、独立文件复核和单独生产放行恢复。
Action: none

## 1 交付结论与负责会话

本次执行方的最终自验通过，原 r4 要求的 20261006 无标签门、真实正幅演练、证据汇总、成本估算、差异表及启动前材料已准备齐，可交原审查会话接收。这个结论不代替原审查方的接受、生产放行或科学结论。[C01][C02][C03][C04][C05][C06]

负责的审查会话为 **“Wayformer装批修订审查(2)”**。依据是原 r4 及补充 01–04 的署名；本次重新核对 r4、四份补充、两份阶段裁定和验收计划，共八份相邻 CLAIMS 回执均为 PASS 且摘要与当前文件相符。[C01][C07]

本线服务的问题是 Wayformer 的收益空间对输入扰动是否稳定，S 为主读数、R 为次读数。当前结果证明已执行输入/身份/存取和模型控制的性质；没有读取噪声真值，也没有据此回答收益稳定性本身。[C01]

## 2 最终证据及范围

最终目标机核对时间为 2026-12-03T21:51:18+08:00。26 份演练/生产回执核验通过；CPU 回执 18 份的源摘要和重新绑定后摘要分别与来源记录相符，依赖代码清单成员逐文件一致；64 个清单文件的实际集合、大小和 SHA 相符，26 个预测分片逐个解码核验元数据、dtype、shape、有限性及 Top-1。此前完成记录只核回执，缺少这些独立检查，本次已补齐。[C02][C08]

原完整 CPU 运行覆盖 2915 窗、29150 个窗/方法/幅度组合。范围切换修复后，CPU 数值证据被采纳并重新绑定，而非把训练护栏停下的旧 1112 窗拼入。源证据、工程停步及两次入口修订均保留。[C08][C09]

| 原派发条款/门 | 结果 | 全量覆盖和观测值 | 证据 |
|---|---|---|---|
| 2.1.1 P | pass | {"P_rows_two_versions": 9938724, "zero_equal_batches": 62521, "zero_equal_rows": 7532532} | [C02] |
| 2.1.2 T | pass | {"S0_before_and_after": 5830, "checked_positive_rows": 50007576, "method_rows": 25003788, "reordered": 15933984, "verified_vector_assignments": 636701236} | [C02] |
| 2.1.3 U | pass | {"checked_positive_rows": 50007576, "method_rows": 25003788, "reordered": 15933984, "verified_vector_assignments": 636701236} | [C02] |
| 2.1.4 K | pass | {"batches": 412908, "rows": 50007576, "tail": 2569752, "windows": 2915} | [C02] |
| 2.1.5 PREFIX | pass | {"N1_prefix": 32, "N1b_prefix": 992, "fixture_L": 40} | [C02] |
| 2.1.6 PSEUDO | pass | {"inputs": 2563170, "windows": 2915} | [C02] |
| 2.1.7 CONSTRUCTED_LOCAL | pass | {"false_frame_scorable": false, "gains_mm": [3000, -1000], "native_ade_mm": 4000, "remaining_seventh_gate": "pending", "tail_invariant": true, "tie_top1": 1} | [C02] |
| 2.1.8 R | pass | {"R_batches": 20353, "R_max_abs_probability": 8.940696716308594e-07, "R_max_abs_xy_m": 0.00017070770263671875, "R_rows": 2484681, "R_top1_changes": 0, "V_rows": 2563170, "common_forward": "cl807_forward.invoke", "storage_roundtrip": "cl807_artifacts.encode_predictions/decode_predictions", "windows": 2915} | [C02] |
| 2.1.9 ZERO_RS | pass | {"P_rows_two_versions": 9938724, "zero_equal_batches": 62521, "zero_equal_rows": 7532532} | [C02] |
| 2.1.10 RECON | pass | {"exact": true, "groups": 29150, "windows": 2915} | [C02] |
| 2.1.11 V | pass | {"R_batches": 20353, "R_max_abs_probability": 8.940696716308594e-07, "R_max_abs_xy_m": 0.00017070770263671875, "R_rows": 2484681, "R_top1_changes": 0, "V_rows": 2563170, "windows": 2915} | [C02] |
| 2.1.12 B10 | pass | {"informative": 12800} | [C02] |
| 2.1.13 RANK | pass | {"D": 75574, "R": 2484681, "S0": 2915} | [C02] |

R 的逐窗证据覆盖 1915 个有候选窗；L=0 的 1000 窗跳过搜索 R，V 则覆盖全部 2915 窗。R 最大坐标差 0.00017070770263671875 m，仅一窗触发调查；原程序确认正式批首行及相同噪声批重复结果逐位相同，并重现批大小效应，Top-1 全程不变。V 原始逐窗证据全部 identical，覆盖 2563170 动作。[C10]

原验收计划在运行前登记；原 23 个反例拒绝记录保留。本次补足伪参照原生误差、正收益、零幅 S 字段一位变化、并列 Top-1 错索引四个针对原门的本机反例，均按预期失败；被测门摘要没有改变。它们使用合成对象和已绑定代码，不接触真实标签。[C11][C12][C20]

第七闸的分析、迁移、比值及 NA 等其余子项仍按 r4 2.2 留待后续派发，不能写为“全部门通过”。负责人已明确演练和长跑不必等待这些子项，期限仍是噪声代码冻结和读真值之前；生产放行须披露该阶段次序偏离。[C01][C13]

## 3 演练、吞吐和磁盘成本

六份演练均通过原父子流程写盘。两种准入拒绝均触发；已提交 N1/R 份额四窗均被续跑复用，GPU 回执显示续跑前向动作数为 0。演练产物合计 161843944 B，64 文件清单包含 26 个预测分片。[C02]

下面是每份从 worker 内开始计时、包含 GPU 入场/模型加载/构造/前向/存取的实测值；不含进程启动至进入 worker 前的源元数据读取时间。GPU 回执中的纯前向时间另存在成本 JSON，不能混为同一口径。[C02][C03]

| 演练份额 | 动作数 | worker 秒 | 动作/秒 | 文件总字节 | 证据 |
|---|---:|---:|---:|---:|---|
| N1_a0_R | 7409 | 31.767 | 233.23 | 11934076 | [C03] |
| N1_a0_S | 7409 | 20.307 | 364.84 | 11934076 | [C03] |
| N1b_a0_R | 7409 | 25.349 | 292.28 | 11934092 | [C03] |
| N1b_a0_S | 7409 | 25.473 | 290.85 | 11934092 | [C03] |
| N2_a1_R | 7540 | 21.348 | 353.19 | 57053804 | [C03] |
| N2_a1_S | 7540 | 21.076 | 357.76 | 57053804 | [C03] |

实测完整 R/V GPU 上下文约 10954 秒，六份演练后续的生产 B10 约 1658 秒；B10 结束到名次回执落盘约 1270 秒，是 CPU 名次段及收尾的壁钟估计。原接续链在台北时间约 21:44:19 正常退出。[C02]

容量与工期外推方法：按登记表逐方法、逐幅度累加动作；每方法分别使用其 R/S 实测动作每秒和文件字节每动作，乘全部幅度的动作量，再对三颗求和。没有给 R/S 物理共用折扣。[C03]

- 每颗两版 50007576 动作；三颗 150022728 动作。[C03]
- 每颗约 46.35 小时卡占用时间；三颗约 139.06 小时，约 5.8 个单卡连续日。纯前向部分约 67.21 小时，不把它当成实际交付工期。[C03]
- 每颗预测文件约 141.62 GB，三颗约 424.85 GB。登记存储数组的旧估计约 397.10 GB；本次按实际文件多计入元数据和索引等开销。[C03][C14]
- 观测任务卷余量约 2.877 TB，减上述三颗文件后约 2.452 TB，估计满足 1 TB 写后停止线。当前已有缓存、账本和演练占用已反映在余量中；不通过清理别的作业取得空间。[C03]

这些是五个演练窗、每种方法一个正幅和 06 checkpoint 的外推，不是其它幅度/种子的实测工期或置信区间。小窗模型加载摊销、其它幅度、主机负载、索引存储、日志和未来作业都会改变实际时间/磁盘；启动前重取余量，长跑继续原分片写前 1 TB 检查。保留现有文件，先考虑单卡串行 06；07/08 按各自完整门和账本接受情况另行排期。[C03][C01]

## 4 差异、正式入口与启动前材料

DIFFERENCES_CL807 提供逐文件替换表及对应授权，DIFF_INVENTORY 绑定六份完整 unified diff；冻结随机流/平移内核、独立参照、S 排序、Wayformer 适配器、存储、门和生命周期修复分别披露。没有把推迟的分析模块写为已完成。[C04]

PRELAUNCH_WALK_AND_EVIDENCE_CL807 写明输入来源、真实父子步骤、范围、目的地、身份、失败/续跑处置、环境、未来正式命令形状和待放行文件。原入口只支持演练这一缺项已通过单独生产候选补齐，生产候选及未放行模板摘要均绑定。[C05]

生产候选本机检查覆盖 9 个身份/份额/目的地拒绝例、全窗序号访问和生产头身份，produce/finish 调用 AST 与原 worker 相同。目标机只读 plan 重新核源清单、模型身份字段、缓存/账本绑定和正幅前置门，枚举 2915 窗、20 份。未批准模板的 parent 被预先约定地拒绝，生产目的地未创建；这不是正式全量前向或生产代码冻结。[C06][C15]

本次交付的准备候选仅支持 06。07/08 的全量门及生产身份不由 06 自动满足。原审查会话须审阅新的控制入口，另行签发绑定的生产批准文件；本次不启动三颗全量正幅、不封存、不进入标签评分。[C01][C05]

## 5 第 0 步、前提及审计闭合

第 0 步：当前八份管辖/计划回执重核通过，没有发现与 r4 继续裁定相矛盾的真实状态；实际入口仅演练的缺口及生产控制候选已如上单列。执行依据为 research-core、现行 v4 纪律和 v5 提交工具；验收仍按原派发范围。[C07][C16]

角色与陈述对应：第 1、2 节的前提是管辖文件、26 回执、CPU 采纳来源、原始 R/V 调查、B10 明细和预测文件；第 3 节前提为实际计时、文件大小和登记逐窗表；第 4 节前提为新旧代码、完整 diff、生产候选测试及目标机只读计划。PREMISE_DIGESTS 是本次生成前提的摘要底单，新增候选与补足反例由本报告直接绑定。没有依赖未绑定数字作验收结论。[C08][C17]

背景闭合：ENVIRONMENT；自身旁支按候选集合的最低 SHA 选取前一份 COMPUTE_CHAIN_COMPLETED 记录（早先两份修复/进度报告 SHA 更高），其“材料尚待”已由本交付承接。原始真值、封存数据与后续生产/分析结果未读；后续结果未产出不是当前门的通过证据。[C18]

生成链：目标机 audit_cl807_final_142 只读产出最终审计原始输出；compute_final_delivery 读取同一输出及登记表生成证据、成本、验收矩阵、完整差异和摘要底单；本报告由 write_final_report 从这些文件生成。生产候选由生成器及本聊天保留的草稿修补产生，本机测试与目标机摘要验证绑定最终字节。子代理调用为 0。[C08][C15][C17]

父层扫描覆盖本轮请求到包装器 #1959：24 次调用，未匹配实际进程信号或删除移动命令；路径 token 包含嵌入代码、命令形状和文件名，不能当作实际访问日志。服务器实际动作是 #1957 只读验收、#1958 创建本任务准备目录、SFTP 传两个候选文件及 #1959 只读 plan/预期拒绝，未启动正式前向。扫描端点之后补充本机四反例、八份回执核验和文档/提交工具，没有新增服务器动作。[C19][C15]

工具自修：候选本机 mock 工作瞬间结束，初次测试因真实单调钟分辨率得到零耗时而除零；原因和原输出保留，另存 r2 给 mock 注入两次固定时刻，所有比较项保留，生产代码未因此修改。WALK 首次提交失败是一条源码行引用错一行，按实际原文修正后重交，未改变所述源代码或判据。[C06][C05]

应有但刻意不提供的有效文件：生产批准版 release、生产预测清单及最终分析结果。交付里有未批准模板及未来命令形状；完整核验范围、例外和未读范围均已说明。交付后按 r4 停在启动前。[C01][C05]

```claims
C01 | sha | cl807_wayformer_noise_production/DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md | 143778a5fafe028377aaa36e15b9494dffb70c3f5a6f35d28684c12e6513c2c0
C02 | sha | cl807_wayformer_noise_production/final_delivery_20261203/FINAL_EVIDENCE.json | 1895ae799d500c75665d586f5293ec09aa5ae27a381d367c9f13f95977e210c1
C03 | sha | cl807_wayformer_noise_production/final_delivery_20261203/COST_ESTIMATE.json | 039978282fb01d5bc7ddeb96d2b00ddb0b8b12989a116259c844bed91d4c3879
C04 | sha | cl807_wayformer_noise_production/final_delivery_20261203/DIFFERENCES_CL807.md | 21ee1cc9ef65549db09a26222d0241ccecaa5d9f49668846088fb76aab3941a8
C05 | sha | cl807_wayformer_noise_production/final_delivery_20261203/PRELAUNCH_WALK_AND_EVIDENCE_CL807.md | cfba4486593f8b07538068a4af0c13a58d724247e7147cc3c039b74b040d5215
C06 | sha | cl807_wayformer_noise_production/records/CL807_PRODUCTION_CANDIDATE_TEST_R2_RAW.txt | 99ad648d07ee7558e2e7299195e45b248670aea18e6c1e6d0f3dded90769b533
C08 | sha | cl807_wayformer_noise_production/records/CL807_FINAL_AUDIT_20261203_RAW.txt | 5d62624334256067d3f99d49491614cdad9effa48ea3a5184ecb1d72aef1bb57
C09 | sha | cl807_wayformer_noise_production/records/CL807_CPU_REBIND_20261203_RAW.txt | 2096117d77a7a4ba7399c29e879c84d4fe7f763bb7f2a4c017e46576059abf67
C10 | sha | cl807_wayformer_noise_production/records/CL807_POSTZERO_STATUS_02_20261203_RAW.txt | e061ccdd943565905cae7ae4e7ebc7b0b419d965422b0675d1f7c37809279b13
C11 | sha | cl807_wayformer_noise_production/ACCEPTANCE_PLAN_CL807_R4_20261130.md | dfa75e94702b5fd2dd1f7e218807bb13488633b0d07e30aa6bd4fcb9abe4f09d
C12 | sha | cl807_wayformer_noise_production/records/CL807_FINAL_NEGATIVE_CASES_RAW.txt | 95d560e33d7e0d41d07d928f72bd39643b2f521f58375b13496a02fbbbdc7c50
C13 | sha | cl807_wayformer_noise_production/RULING_CL807_STAGE_ORDER_20261130_ADDENDUM_01.md | a476bd8068ccb0124e7098b32934c12369c9076c42ca35463ee7410f97affce4
C14 | sha | cl807_wayformer_noise_production/SUPPLEMENT_01_CL807_r4_DATA_VOLUME.md | 3deaf073ccec6ff6985a6e5f265815269c1157849b69982dfe7f7706ecbae3a3
C15 | sha | cl807_wayformer_noise_production/records/CL807_FINAL_CANDIDATE_PLAN_RAW.txt | 3764a8b2398de33f9c54eb91ce132ded2d6aeeac3b84b1969b496c61c65fff91
C17 | sha | cl807_wayformer_noise_production/final_delivery_20261203/PREMISE_DIGESTS.json | d893e16ca2b7cd7702d94581ae43ceba379fd91d4becf39d607f5bf742a18ede
C18 | sha | cl807_wayformer_noise_production/REPORT_CL807_COMPUTE_CHAIN_COMPLETED_20261203.md | c7add3330beeb89556e30872f237aed55c089eac5185df22debe6aee2dfbabbc
C19 | sha | cl807_wayformer_noise_production/records/CL807_FINAL_SCAN_RAW.txt | ab7d926521307f896ce9c9be24b2031e2760520a9be9384574f6b9fd2d9a820d
C20 | sha | cl807_wayformer_noise_production/records/CL807_FIXTURE_V1_RAW.txt | 1d35cb8999a69913ce43ae076dedbb035a4fc6774b16bb3cf6ce849510a18f75
C07 | sha | cl807_wayformer_noise_production/records/CL807_FINAL_AUTHORITY_RAW.txt | 65740499d59161294631a176c7b186d75518304016039f21b307240f340915a9
C16 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
