# CL417 暴露对 dev 评估证据清单

Action: none

级别 3。台账构建前、一次性用途消费前、首对触发前和最后写入者关闭后，各保留当时可取得的原始证据。本稿绑定 241 的生成数据演练与已签科学口径。正式项未取得的字段列明负责步骤和最迟时点。[C01][C02][C03][C04][N01]

## 1. 正式训练来历与候选

| 对象 | 已有依据 | 候选表可用字段及缺口 |
|---|---|---|
| M_X v3，首对 | CL612 把 v3 预指定入分析对。旧 DESIGN 和 CL767 记 S1 的 E3/E4 全程证据，终态扰动按 continue_disclose。CL652 接受实测初值比对。 | 可绑定角色、种子 20261007、epoch 100 的选择规则与原证据。正式原生 run、checkpoint 绝对路径及字节 SHA、lineage 字节和末行、删表和配方全摘要，在最小只读范围内取得后钉入。 |
| M_Y，首对 | CL767 接受 #3131，`completed_finished / finished`，lineage 1–100 各一条，末轮与终态相符，global step = 4111 × epoch。第 1 轮扰动以 continue_disclose 处理。CL652 接受的正式步与暴露比对为前 73 行。[C06][C07] | 可绑定角色、种子 20261007、epoch 100 与 411100 步终态、下表历史元数据身份。实际 checkpoint SHA、绝对路径与本轮加载身份待核。平台比较和完整 100 轮暴露对账另留范围。 |
| 20261008，固定追加对 | 确认附记纳入 S3 并保留 M4 的单一身份、同删表与 recipe、epoch 100。 | 计划中预留 M_X、M_Y 各一原生身份，仅凭已批准的前置训练或有效触发启用。恢复条件、真实唯一身份及各用途同实际运行绑定。[C04] |

表中训练已接受证据的范围来自 CL612、CL652、CL767 和确认附记。v3 对 v2 的历史审计与 M_Y 的有限日志核验分列。原件摘要是下列元数据文件的 SHA，checkpoint 对象字段保持待核。当前访问清单未纳入读取这些原件内容。[C04][C05][C06][C07][C08][N01]

| CL767 已核 M_Y #3131 元数据 | 已接受 SHA-256 的前缀，全文见随件候选表和对应引证 |
|---|---|
| `terminal.json` | `f127abe6d512` [C14] |
| `run_record.json` | `13ebe8d65664` [C15] |
| `RUN_LINEAGE.jsonl` | `c641300e5f3c` [C16] |

候选与用途待签字段存于随件 JSON，体现在实际生产者与审批见证中的时点如下。[C02][C06][C07][C08][N01]

## 2. 旧清单 1–14 逐行更新

| 旧行 | 生产者 → 原始证据 → 首个消费者 | 最晚采集时点 | 已闭合范围与正式缺口 |
|---|---|---|---|
| 1 实测初始化 | 修订训练入口 → 每臂参数清单、状态摘要与 CL652 I1–I9/X1 → 候选审计 | 启动时写，评分前读已接受原证 | 已接受两臂实际初值一致。追加臂各自按同入口重新采证。 |
| 2 软硬件 | 训练入口与正式包装器 → run_record 的 launch/platform/packages → 候选对比、新现场 plan | 训练入口建立时或已存原件；正式模型入口启动时重取解释器/GPU/包 | CL767 证明 M_Y 元数据原件。241 本轮 CPU 解释器及包导入有现场证据。两臂实际训练配置和平台逐键对账待收。 |
| 3 数据顺序 | 训练入口 → 步、暴露及冻结删表中的安全身份 → 候选评估前验收 | 每步保存。真实候选启用前闭合保留名单、顺序与计数 | M_X S1 证据沿接受件。M_Y 正式日志前 73 行；后续若获批，逐轮对 526,206 保留条目与预定顺序。 |
| 4 正式入口与来源 | 台账/缓存生产者和装载器 → 包、脚本、窗口表、cache/manifest、CL100 refs/eligibility、CL133、H5 身份与 manifest → B3、identity、F3 和 score | 无标签首个工具启动前 pin，实际加载当时保存 PID、路径、SHA、版本 | 合成目标 241 的实际锁、CL149、CL100、CL131、CL169、CL173 可重核。真实 A3 H5、CL133、场景 mapping、登记窗口和实际台账身份待核。 |
| 5 B128 和数值环境 | CL131 台账和启动进程 → HEADER 模型身份、CUBLAS_WORKSPACE_CONFIG、最高精度、确定性、包与设备 → T1–T5 与评分 | 入口环境随出生保存；ledger HEADER 写成时留副本 | 241 合成台账 B128 和 CPU 依赖实测。原权重与 CUDA ABI、精度、CUBLAS 实参待正式现场。 |
| 6 数值自检 | CL131 `invariants` 及正式 CL135/CL143 → T1–T5 原始差异、置换及批次翻转 → 每臂 identity/F3 | 首个 F3 A1 前完成 | 生成底层与原 CL131 算术已验。CL135/CL143 穿过真实模型与真实台账的完整记录待核。 |
| 7 各臂 F3 | CL149 A1/实际 CL100 load、A2/run_gate → A1、授权、两项均值和上界、掩码/支持、原分布和开闭证明 → 每臂评分门 | A1 和 A2 同批，开 H5 前写消费，阶段退出即封存 | 目标 CPU 18 日层次原分布及 1 日不可算均验。真实 matched、A1 读取披露和真实用途日志须绑定。 |
| 8 先签实现与输入 | 配置发放方、`target_transport.py`、`workflow.execute` → 代码/源锁、预承诺、候选与模拟用途摘要、NumPy/实际加载 → 运行及独立审查 [C10][C11][C13] | 所有真值读取前。真实身份和条件变更重新签 | 241 封包和门前证据已取回。正式 candidate、目录、依赖、用途与描述性材料的 preaccess 待签。 |
| 9 封存与最后写入者 | `entry.py` 父进程、受限 worker、`Producer.stage` → 子进程身份、阶段 raw stdout/stderr、seal、状态 → 触发和放行人 | 读发生后即时封存、写者退出前验哈希，退出后见证封存稳定 | 合成串行阶段实际 worker PID 与 CL100 两路径一致、前台公流边界已验。正式封存权限、读者、发布记录需绑定。 |
| 10 B3 和新臂对账 | `coordinator.audit_historical`、CL131/CL169、`same_arm.convert_and_reconcile` → B3、持久化 raw、T6、原生新臂切片和 reconciliation → 同臂 seal/触发 | 原正式 B3 在任一 F3 前，评分持久化后且触发前核同臂 | 三个合成历史标识通过原 CL173；实际三颗输入授权/盲比较及实际新臂源锁待核。目标机离线恢复未重开 H5。 |
| 11 原触发与后续报告 | D5/trigger/publication、reporting → 首对支持、统计、回执索引、原位、逐 Q 终局及四处 SE → 第二对启用和终局放行 | 首对触发后立即封存，观察第二对前写公开位；终局消费前复核 | 同一首对原区间五场景同摘要。合法未过与异常、待启动分别验。真实输入、支持和发布回执待现场。 |
| 12 P6 | 协调方的正式三地基线快照、父进程或最后写者监督器 → 同清单前后摘要／字节、关闭证明 → 最终可发布决定 | 首个写者前及最后一个写者和捕获文件关闭后 | CPU stand-in 按同一清单前后核验。真实三地凭证和正式保护边界待协调方单独证明。 |
| 13 一次用途日志 | 签认者与固定登记根 `AccessLedger` → 真实用途授权、原生身份、A1 披露、spent/open/exit → `check_split` 及审查 | 一次性 H5 访问之前，先盘写和读回 | 241 模拟作为 `dev` 原分支，盘写早于 H5 身份核和物理打开。换登记根、用途错、臂错和重领均测试。正式登记、固定防重领根和授权签字待核。 |
| 14 扰动披露 | watcher 终态 → disturbed/affected_epochs/原策略 → 评估报告 | 训练终态与后续披露时留身份和范围 | CL767 接受两臂 continue_disclose，M_Y 第 1 轮；M_X v3 扰动在轮次之间。演练只采显存和计算利用率。 |

旧清单 1–14 由上表逐行覆盖。表的实现证据、阶段责任以及正式价值的支持边界按冻结设计、01b、FIX02、源锁和目标原始验收记录；尤其保留历史抽样与本轮合成结果各自的范围。[C01][C02][C03][C08][C09][C10][C11][N01]

## 3. 新增的原始证据索引

以下路径相对本交付根。远端采样时间均可从 wrapper 的 `meta.json` 按台北时间读取，包内进程时间使用 UTC。核实数字以冻结 preflight 和原始回执为准。[C03][C10][C11][C12][C13]

| 证据 | 原始文件或族 |
|---|---|
| 派发、读取闭合 | `records/input_bindings.json`、`step0.stdout.txt`、`target_supplement.json` |
| 默认与拟正式解释器 | SSH #5129 和 #5130，均 rc 0。默认无 h5py，原 B7 钉定环境的源摘要、版本和设备时点见 #5130。 |
| 实际发包、目的地、退出 | `records/cpu_20261202_r01_binding/frozen_requests.json` 与 SSH #5132。 |
| 取回无损证明 | 同 binding 的 `verified_readback.json`，SHA 覆盖 9,912 份普通文件和有意生成的链接条目，SSH #5133 原始传输收讫。 |
| 首轮判定和环境 | `raw_target/target_acceptance/summary.json`、`environment.json`、各 `*.result.json` 及 `first_pair_invariance.json`。 |
| 首对实际入口链 | `pass/parent_control` 及 `pass/entry_control`、`first/M_X/f3`、`first/M_X/score`（位于 pass 内），各阶段 receipt、`process.json` 和原流。 |
| 原分布与故障证据 | `pass/first/M_X/f3/f3.json`；`no_support/second/M_Y/f3/f3.json`；`mixed/second/M_Y/f3/native_streams/stderr.txt`；未来、掩码、错用途和路径拒绝各原 stdio。 |
| 同臂存档恢复 | `convert/first/M_X/score/native` 的持久化文件，`convert/offline_recovery/slice/reconciliation.json`，核原输入 SHA 不变、保留消费记录。 |

词义上“真实场景读取与校验路径本次未演练”指真实 dev 场景文件和现场绑定。241 演练的是同一原版解析与校验代码在独立生成数据上的表现。目标 GPU、真实候选、原正式派生标签、真实访问日志及 7b 均需分别取证。[C02][C03][C09][C10][C11][N01]


## 4. 新生产绑定的采证交接

以下各行补回原 1–14 号中属于真实入口的部分。固定路径和 SHA 按未来独立签认填入，已证据的旧范围依原摘要继承。[C90][C91][C92][N01]

| 对象 | 采集责任、来源、消费者 | 最晚时点与状态 |
|---|---|---|
| 两臂真实端点、删表与配方 | 单独获批的只读核验读取点名 terminal/run record/lineage 末轮以及登记配置与删表。训练证明绑定身份、初始接受、平台、末轮、步数、全程暴露审核摘要。模型 loader 相比实际 checkpoint 元数据，原生账本标明同臂。 | 模型 load 前材料齐备，真正 loader 出生时记录包和最终权重信息。当前首对角色及原 M_Y 元数据摘要已见前表，实际 checkpoint 路径、哈希和平台对照待授权。 |
| M_Y 完整暴露对账 | 训练审计执行方用范围获批的正式暴露记录和登记保留名单比全部轮次与原顺序，记录每轮计数、异常和对应源码。phase 的输入是审计证明和原件 SHA。[C90][C92] | 评估候选签前，当前仅有旧前 73 行和终态原件的历史范围。[C06][C07] |
| 目标机与 GPU | 原日志包装器留 GPU UUID/BDF/索引、计算利用率、空闲显存。批准的算力范围与期限另证。worker 记录实际解释器包、GPU 绑定、Torch 版本、CUDA/cuDNN、实际模型来源及 forward。 | 加载前现场读，模型进程内保留实际内核环境。上轮 CPU 环境结果是历史。 |
| CL135/CL143 与原生账本 | 原 CL135 从获批公开输入字段投影做 403 比较，CL143 生成原 A/B 组的 R0/R0'、P1/2/3、批位和幅度。原 CL131 产生 T1–T5 与 B128 原生台账。 `Producer` 绑定原记录。 | F3 前。脚本及实现 SHA 现已静态定位。正式 cache、CL133 与 native T1 回退，CL135/403 成员和 CL143 吞吐名单完整 SHA 待现场绑定。 |
| B3、联合审批和真值范围 | B3 独立原表/盲对照审计写三种结果，配对批准与本用途登记由独立签认方发放。A1 原始结果、A2 同批身份、挂载与文件对象证明在阶段内记录。 | 两臂均通过读前 rehearsal 后、第一次实际消费前。真值容器的完整 SHA 沿独立只读证据，生产 reader 用同一只读描述符和当前 file stat 证明；实际两字段的开闭和读次数由阶段保留。 |
| 消费与同臂结果 | 固定登记根记录 claim/started，事后 scope 以私有退出、HDF5 close、原 score/store、T6、对账以及单独的离线恢复材料核对。 | 一次用途在开前持久化，操作结束前保全。若回执与消费状态不明，保留证据待裁定。真实初次执行尚未产生。 |
| 保护与最终可审阅结果 | 各次父进程在工作前读 P6 证据，子/流关闭后验 241 元数据。最后独立的 P6 对照提供同一个三地清单、回执、所有操作关闭及实际终局 SHA。 | 所有科学写者退出后，正式披露批准之前。新包当前实际生成此类正式凭证为零。 |

新增运行参数和用途数据契约见 `FORMAL_BINDINGS_DRAFT.json`。候选历史元数据在 `CANDIDATE_ACCESS_CARRY_FORWARD.json`，其中 null 字段保持待决。材料与证据源锁采用当前包 `PRODUCTION_SOURCE_LOCK_r3.json`。 [C90][C91][C92][N01]


## 5. 恢复证据与后续消费者

| 证据 | 生产者及采集时点 | 验证和消费者 |
|---|---|---|
| 同阶段身份、输入与成功前缀 | 原生产者在 identity、F3、scoring 与 T6 逐次持久化。 | 独立复审签入恢复的 `prefix_receipts`。恢复走原 evidence 验证和时间、来源链。 |
| 失败目录及实际写入者 | 初次转换故障时原 `Producer.stage` 写失败 `process.json` 和私有流；父进程最后写退出回执与流摘要。 | `failure_files` 精确绑定六件。核相同工作者、同一前置 T6、源码、同臂且无成功转换或 seal。 |
| 注册用途及实际消费 | 原固定登记根的 `claim.json`、`execution_started.json`、`score_store_completed.json`。scoring 关闭 H5 后的正式阶段引用 `truth_closed.json`。 | 核原 arm/seed/native run/checkpoint、同一 scoring 授权、输出根及消耗状态。换根或相关回执变化拒绝。 |
| 原评分与 store | actions/windows/SUMMARY、`store.npz`、两份持久化 JSON 均在故障前写就。 | 恢复的六个文件 pin、正式评分回执、登记完成记录互核；原生转换保留其普通数值检查。 |
| 离线审查包 | 新操作产出 `offline_slice` 和 `recovery_review.json`。记录输入、失败、登记证据和新结果摘要。 | 先交独立复审。该包明确 `formal_consumable=false` 与 `publishable=false`。获另件授权的正式 reconcile/封存入口是下一位可能消费者，正式 decision/terminal 继续查双臂原链。 |

本轮确证的是本机生成结构的控制流、旧失败链与保存摘要。实际生产环境、数值和新源锁的目标首次执行仍待签批。[C93][C94][C95][C96][N01]

```claims
C01 | sha | cl410_rulings_1539_freeze_exposure/EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C02 | sha | cl857_cl417_handoff_session_2/gate_cl844/release_integration_01/DISPATCH_CL770_REAL_ENTRY_INTEGRATION_01.md | 415ac051131f7f416656b47648951b18a6e5ea151d4f1cfde6fddee674219c2a
C03 | sha | cl857_cl417_handoff_session_2/gate_cl844/release_integration_01/SUPPLEMENT_CL770_TARGET_ENVIRONMENT_01.md | 67fd853e481fa260adc2c304a7f056f9b1dcfac4343a2084ccd380f5a4f556b1
C04 | sha | cl857_cl417_handoff_session_2/gate_cl844/RULING_AND_ADDENDUM_CL417_S3_R5_CONFIRMED.md | e292b86cfc9d9d3bbb1deb2774bf4b81895c9a4d33513c2ce8d4859b51981998
C05 | sha | cl612_cl417_measured_init_refit/RULING_CL417_INIT_MEASURED_REFIT.md | c94b227dda02c61209aba12fe7b33a6bfa0a1e6ac95a8cd33c3d7b5cc45bfdc0
C06 | sha | cl652_cl417_two_comparisons_gate/GATE_CL417_TWO_COMPARISONS_ACCEPTED.md | ef848660dd2c692046bfe78d52e9b9acc6dcc40dbb148db4c89a6459289b9c1b
C07 | sha | cl765_cl417_my_terminal_and_handoff/GATE_CL767_CL765_MY_TERMINAL_ORIGINALS.md | 2919b55838d86efe656a142ad8a0aa47bab8f376dbc1c76ad689880bac62719b
C08 | sha | cl768_cl417_eval_prelaunch/EVIDENCE_CL417_EVAL_20261129.md | 5cd4db06feab8bb1d58f046510955643054cc1624f651a7c5aa3d6640748ec1e
C09 | sha | cl768_cl417_eval_prelaunch/WALK_CL417_EVAL_20261129_ADDENDUM_01b.md | d28be6f38274607369a81e5cf83368f1daf6511b389abb61c0ea99f2ef31c352
C10 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/records/input_bindings.json | 6f6757d20b2f36d136d01e0d51cb5865a707e2a0c29bdaeeec80cb7b7d98f5f3
C11 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/records/cpu_20261202_r01_binding/raw_target/target_acceptance/summary.json | c94a30ed51a7457e794800a023a21e6c10c94252c3877ae77afd5196b7df96cf
C12 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/records/cpu_20261202_r01_binding/verified_readback.json | bd95c04b2fe150839b3d3a8d3b78a2c1d140246579f48cce0e7762780fa57a77
C13 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5132_10.4.42.241/meta.json | aebd590ba0c3e719c858a871f6ab79064c1a3ea2fa188156513c2f24db0e1aa4
C14 | line | cl765_cl417_my_terminal_and_handoff/GATE_CL767_CL765_MY_TERMINAL_ORIGINALS.md | 32 | contains "f127abe6d512ffb6fff3db580389e2f04349dc697654d17bb0114a17805a61ae"
C15 | line | cl765_cl417_my_terminal_and_handoff/GATE_CL767_CL765_MY_TERMINAL_ORIGINALS.md | 33 | contains "13ebe8d65664a25d30fea01a75c70d24b6175bdafa90ab8820d4852e31cfd03b"
C16 | line | cl765_cl417_my_terminal_and_handoff/GATE_CL767_CL765_MY_TERMINAL_ORIGINALS.md | 34 | contains "c641300e5f3cb133f7aeb1c01a688977ca75e525e8dff95ef66bd1f75b8e2da3"
N01 | nocode | Evidence crosswalk, responsible steps, scope and pending authorizations. No protected inputs were used to supply unknown checkpoint fields.
C90 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_real_entry01/SUPPLEMENT_CL770_PRODUCTION_BINDING_PREP_01.md | 0f5c6e00533ab335f98e24e7b898e3532a145f993890ce36659c1f8e86ad3204
C91 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_real_entry01/GATE_CL770_TARGET_CPU_01.md | 292a38592fa3268f890f72173b9b380e333dfc20661ce7718e5ad4ad263665d7
C92 | sha | cl770_cl417_eval_implementation/cl770_production_binding_prep_01/PRODUCTION_SOURCE_LOCK_r2.json | 3a365f4908d1edf8ad7fbbff472f7ec65542770e96d7bf7201c9ddd0079de172
C93 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_production_prep01/SUPPLEMENT_CL770_PRODUCTION_RECOVERY_01.md | 9dae3d2a125f3b5322f1f5285cda42b76e9430b8ccfec9bb72cd585e09d8f897
C94 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_production_prep01/GATE_CL770_PRODUCTION_PREP_01.md | 4e34fc592eae4a09743bb80956fac3c6c73a22e4c975a5ab8de86ec894005c23
C95 | sha | cl770_cl417_eval_implementation/cl770_production_binding_fix_01/PRODUCTION_SOURCE_LOCK_r3.json | 85c0558283dfd47e3bd98547db2963030ac35d980478693d94e18aac145ef13a
C96 | sha | cl770_cl417_eval_implementation/cl770_production_binding_fix_01/target_recovery_cases.py | 1f7e5400d458e1794ef3b679d0890f43aab02383011c6d25ca3e05a937ab0f3b
```
