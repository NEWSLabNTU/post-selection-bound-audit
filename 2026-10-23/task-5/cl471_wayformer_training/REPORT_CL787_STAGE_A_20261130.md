# CL787 Wayformer 账本与双账本打分 A 阶段

Tier 1 - A 阶段的代码或验收错误会影响 B 阶段，恢复由 B 放行前独立审读及替身复核完成。
Action: none

## 1. 授权与验收摘要

第 0 步已核对 CL787 r2 本机字节、用户给出的 SHA、旁置 CLAIMS 的摘要及末行 PASS。关联的 CL784 报告、修订 02、修订 03、计划及原 CL784 派发摘要均匹配。旧工具仍是已验明的 AutoBot 路线，A 阶段新增独立包，未见与派发理由冲突的本机证据 [C01][C02][C03][C04][C05][C14]。

代码位于 `cl787_stage_a/wfledger`。验收计划和 12 个代码、测试及说明文件的摘要在执行前记录，计划先通过 7 项提交检查。2026-11-30 03:09:42（台北时间）运行本机 CPU 套件。Python 3.9.13、NumPy 2.0.2、Torch 2.8.0+cpu；首次 **10/10 通过**，退出 0，运行前后代码和计划摘要相同 [C06][C07][C08][C09][C10]。

## 2. 十项性质的执行结果

代码路径相对于 `cl787_stage_a/wfledger`。每项反例都在验收计划内，原始日志和可重查的合成产物另存 [C06][C07][C08]。

| # | 实现与对照 | 首次替身结果 |
| --- | --- | --- |
| 1 模型适配 [C04][C06][C08] | `adapter.py:25–43,95–117` 先绑定检查点原始字节 SHA，核末轮 150，以 strict=True 加载。eval 与 deterministic highest 生效。使用原生 _forward 的历史张量组合，调用一次 softmax 并从存储概率取首个 argmax。配置和来源摘要随模型身份存储。 | 6×60×5，合成最高分并列时取索引 1，与原序一致。logits、重复 softmax、错摘要、缺 state_dict 键和 epoch 149 各被拒绝。 |
| 2 未来字段 [C02][C06][C08] | `adapter.py:74–117` 忽略传入未来数据，创建五个类型和尺寸固定的全零张量。模型的历史 _forward 只接收 ego、agent 和 map 的派生历史输入。 | 两种不同合成内容得到轨迹、概率及 Top-1 各自逐字节相同；五键两批都为零，改单个掩码为非零时核验失败。 |
| 3 缓存与动作 [C04][C06][C08] | `history.py:55–85,135–199` 验证 32 槽、目标及历史锚点，按 byte-ordered 候选构造 S0、逐槽删除、31L 替换。压紧后补末槽。缓存、动作行及前向输入摘要彼此绑定。 | 满槽及 4 个候选得到 1／31／124 行；重建和比对两窗 159 行，固定槽改为 15 或减成 14L 均被拒绝。 |
| 4 装批 [C03][C06][C08] | `ledger.py:11–18,27–69` 每窗独立切片。两个新目录的头分别保存 128 与 1，并绑定相同的模型、缓存、代码及精度。账本重开时复核已记录的切片、身份和顺序。 | 正式实际调用 128、28、3。证书实际 159 次，全为 1。把正式头内批大小改成 127 后打不开该账本。 |
| 5 账本内容 [C04][C06][C08] | `ledger.py:42–69,73–115` 按窗封装完整 float32 轨迹及六概率、int16 Top-1、动作键和输入 SHA。每个 NPZ 与头部均有索引摘要。 | 两份账本重开后，大窗均是 (156, 6, 60, 5)、(156, 6)、(156,)。xy30 轨迹和改动一个 Top-1 各被拒绝。 |
| 6 无标签 packing 比较 [C03][C06][C08][C11] | `packing.py:13–91` 校两份动作及输入身份、概率和与首最大。计算 e、e6、逐同索引模态的最大 xy 欧氏差，记录翻转两侧边际及 2 倍可及条件。保存差异及状态回执。 | 实际两份玩具模型账本的 159 个动作最大坐标差为 0，翻转 0。另给已知单翻转，e=1000 mm、e6≈0.01 mm、最大差≈0.3 mm；概率和超限及不可及反例通过核验。0.1 与 1 的比较按严格大于分档。 |
| 7 同一次双账本打分 [C03][C06][C08][C12] | `scoring.py:98–117,143–213` 绑定无标签预检回执。打开一次合成来源，每窗读取一次后保留投影。等正式输出、摘要及回执落盘，再运行正式半径与证书，分别留回执。 | 观察顺序 formal、formal_radii、certificate、certificate_radii。证书缺失时记录证书失败，注入半径失败时证书仍完成。两反例正式动作 SHA 均等于正例。改动预检摘要时来源没有打开。 |
| 8 逐损失半径 [C03][C06][C08][C13] | `scoring.py:48–58,120–140`、`radii.py:9–57`。登记评分仍走 float64 norm、fsum、单位换算及差值。半径另作有理区间及严格外向取整，和每个动作的损失、身份一起落盘。 | 3–4–5 精确范数通过。sqrt(2) 示例半径约 6.71e−10 mm，缩一格 binary64 即不能覆盖原来的闭区间。成功及失败的独立回执已保存。 |
| 9 逐窗最好动作 [C03][C04][C06][C08] | `scoring.py:61–67,89–96` 只在严格正收益时选，按账本顺序保留正并列第一个，其他情况输出 abstain。两份账本分别落盘 WINDOW 结果。 | 正并列选择第一个 R；第二个加一格时切换，非正最大时弃权。 |
| 10 标签前验收 [C04][C06][C08] | `history.py:87–98,135–168` 与 `preflight.py:12–147` 提供 SHA、锚点、动作逐位核、写回、置换、N/L/占用及 7a 分组、HF7 与测速名单摘要。测速助手核已绑定名单的字节与顺序。 | 假 H5 字节摘要、白名单投影、压紧 156 动作、固定置换、两窗 124 替换数、HF7 及名单核对通过。改一字段的锚点、置换、对照计数和摘要反例被拒绝。旧 AutoBot 复现门在合成多重集上测试，未用真实 AutoBot 输入。 |

## 3. 本次覆盖与仍需绑定的前提

- 在本机以自造小模型执行严格加载测试和历史 _forward 接口。未测试真实 Wayformer checkpoint、依赖库、GPU 或原生 ScenarioNet→历史张量的集成。新缓存从外部已投影的原生历史行与独立对象池开始；B 阶段需要绑定两路生产器、正式模型构造器、配置及输入摘要 [C01][C04][C06][C08]。
- H5 控制用自造字节文件核身份，用合成 group 测白名单。未打开真实 H5，也没有测试实际 HDF5 读取库的集成。测速名单工具核已绑定名单，未生成真实登记名单或运行测速。逐折特征、策略、描述和噪声程序的 31 槽改版仍是原派发排除的范围 [C01][C04][C06][C08]。
- 评分入口限制为 `SyntheticLabels`，没有 B 阶段的生产解锁。B 阶段仍需单独验证真实授权、共同支持与生产模型接口。超过 0.1 mm 的预检回执进入 investigate，超过 1 mm 则 hold；本包只接受 ready。未导出面向审查方批准调查解释后的特殊入口 [C01][C03][C06]。
- 半径证明以实际存储的坐标、概率和传入评分坐标为精确二进制值。其核对对象为评分算术，区别于模型前向的 packing 差异。未测实盘处理规模，也未计算 r10 的后续区间带、逐日统计或下游科学结论 [C03][C08][C13]。

## 4. 前提文件、缺失与执行范围

| 角色 | 实际范围 | 支撑 |
| --- | --- | --- |
| 前提 | CL787 派发及同目录 CLAIMS、原 CL784 派发与 walk r2、核对纪律、计划、修订 03、修订 02 | 第 1–3 节的授权、基线、装批和评分定义。 |
| 前提 | 本机保存的 142 SSH 回执 #164 的 Wayformer 源码片段，CL131 scoring、invariants、common 和已绑定 CL100 评分证据 | 第 2 节第 1、2、6、7、8 项的输入拼装、数值口径。#164 是旧记录，本轮未连服务器。 |
| 前提 | 新代码的逐文件清单、已提交测试计划和原始测试日志，合成窗口、ledger、packing 及独立评分回执 | 第 1–2 节的实际通过项、对照和错误分支。 |
| 背景 | CL722 补充 06 的 10% 保护条款 | CPU 本机执行避免触发 142 上的负载观察。本轮未改训练与服务器。 |
| 工具 | Python、NumPy、CPU PyTorch、commit_gate v4、Codex 父层扫描和 PowerShell | 计划绑定、执行与留存方式。 |

**预期但缺失、孤儿 [C01][C06][C07][C08][C12]。** A 阶段十项的脚本、测试输出与所需回执均到齐。第 3 节列出 B 阶段仍需绑定的前提。没有用超范围来源补证，孤儿事实为 0。

**破坏性命令与范围。** [Codex 父层原样扫描](records/cl787_stage_a/SCAN_CODEX_CL787.txt) 覆盖本派发用户消息起的 24 个工具调用，来源和截止位置随扫描。扫描后追加生成本报告、提交回执、汇总摘要和读回验证。人工核对区分了源代码中的测试失败示例与实际命令。0 次远端调用、0 次远端写入、0 次删除、0 次覆盖既有交付或冻结原件。所有新增文件及替身产物均在本任务目录。计划准备时一次可选 PowerShell 存在性表达式缺括号，参数解析报错，实际未运行文件操作；其后在新产物生成命令中使用了明确的两个括号表达式。没有重跑验收套件 [C08][C09][C15]。

报告草稿生成器首次未能替换含数字的两个占位符。失败发生于写入和正式提交检查之前。保留[第一次标准输出](records/cl787_stage_a/BUILD_REPORT.txt)、[标准错误](records/cl787_stage_a/BUILD_REPORT_STDERR.txt)和[诊断原值](records/cl787_stage_a/DIAG_BUILD_REPORT.txt)。新版生成器仅扩展占位符的匹配式 [C16][C17][C18][C19]。两条绑定仍按原摘要核对，合成验收代码、输入和判据保持各自的已记录摘要。

```claims
C01 | sha | cl787_wayformer_ledger_stage_a/DISPATCH_CL787_WAYFORMER_LEDGER_SCORING_STAGE_A_r2.md | 7f82c511fad4b89db326f5e2e7c6382fe728972313237f4f4d51a01200a43de3
C02 | sha | cl471_wayformer_training/REPORT_CL784_WAYFORMER_LEDGER_WALK_20261130_r2.md | 9230fb81c1aef5608ea21b2dd02c9053399bd07f7b45b8474649326cff6b4e90
C03 | sha | cl779_wayformer_amendment_03_packing/AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C04 | sha | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C05 | sha | cl785_wayformer_amendment_02_r4/AMENDMENT_02_WAYFORMER_NUPLAN_v1_0_DRAFT_r8.md | 691d068a77959d0f8af11b3aa20df9128c1965eb468341e6821b940abe64fb0c
C06 | sha | cl471_wayformer_training/cl787_stage_a/SHA256SUMS_CODE.txt | 9a05e5a0a0a888c1fec6ee76d8d2287a022dccc0866dda9ed21e2c6d0ed2e639
C07 | sha | cl471_wayformer_training/ACCEPTANCE_PLAN_CL787.md | 99b1999b6603e106c85a62dcbe271ae3629ed15f106396356672f3094387473b
C08 | sha | cl471_wayformer_training/records/cl787_stage_a/TEST_OUTPUT.txt | 763270a7717164668ad296dc3aea6ffeab9b3b1511326061389207cc39bcb51b
C09 | output | cl471_wayformer_training/records/cl787_stage_a/TEST_OUTPUT.txt | regex ^Ran 10 tests in | exactly 1
C10 | output | cl471_wayformer_training/CLAIMS_ACCEPTANCE_PLAN_CL787.txt | regex ^RESULT: PASS$ | exactly 1
C11 | sha | cl471_wayformer_training/records/cl787_stage_a/synthetic_run_01/packing/RECEIPT.json | 7693d5638c116f107011aae827b86dd32efdc5c6c8b7fbf6143f59d248e95a7e
C12 | line | cl471_wayformer_training/records/cl787_stage_a/synthetic_run_01/scores_radius_failure/FORMAL_RADII_RECEIPT.json | 1 | contains "undetermined"
C13 | sha | cl471_wayformer_training/cl787_stage_a/ERROR_RADIUS_CL787.md | ddb48c0f252bcd8652309b07845d18aaad3e4129fe76bee3a55a6b46e2f0c9fb
C14 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C15 | sha | cl471_wayformer_training/records/cl787_stage_a/SCAN_CODEX_CL787.txt | 8546114afe764f7f83d6aee82776af67c1741a39aa31f8abd21aef198e776d8c
C16 | sha | cl471_wayformer_training/records/cl787_stage_a/BUILD_REPORT.txt | ac705c1367f0aa7021a04ca22d6b9d0ec990ffa5f127678bf73fa917f2965672
C17 | sha | cl471_wayformer_training/records/cl787_stage_a/DIAG_BUILD_REPORT.txt | 20c81514da328089e0d65900704313f7c124673af354366b23fc3fb61b98515d
C18 | sha | cl471_wayformer_training/records/cl787_stage_a/BUILD_REPORT_CHANGE.diff | d03667a90f02a4bacd2c7a85c7ba3dec47b53f50ce07ff155ca941687f5e671f
C19 | sha | cl471_wayformer_training/records/cl787_stage_a/BUILD_REPORT_STDERR.txt | b08046499e96bd5ee60303540683c52cfd862434659c77417cd2a61425f94bd9
```
