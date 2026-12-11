# REPORT_CL788_STAGE_B_PREP · Wayformer 正式和证书账本准备

Tier 1 - 错误绑定会使后续实机运行的证据失实，可在真实运行放行前从源记录复核。
Action: none
写于 2026-11-30 10:28（台北时间）。

## 1. 授权与只读重查

原派发和补充 01 的 SHA-256 与各自旁置 CLAIMS 一致。#167 的配置字段提取停止原因见原报告。补充 01 授权一次同范围只读重查，以及本派发范围内工具类错误的有限自修 [C01][C02][C03][C21][C24]。

把原探针另存 r2，按 `cl94-run-config-v2` 的 `fields[key].value` 解析。执行前用本机合成 JSON 验证同结构正常读取和缺少 `value` 时拒绝。2026-11-30 10:13（台北时间），#168 远端 rc=0，记录三颗的开训配置路径等于守护值、各配置的 SHA-256 等于守护记录，并列出训练绑定的 UniTraj 源码、关键解释器文件和包元数据。相同树中本轮直接哈希的 10 个源码／配置与三颗开训配置中的对应摘要均一致。开训绑定与包份额编成 `PRODUCTION_BINDINGS_CL788.json` [C04][C09][C13][C14][C15][C20]。

#165 中两颗末轮摘要留存，适配器准备在真正加载时重算字节并严格加载 state_dict。第三颗的开训配置已绑定，末轮摘要待终态。#166 在 10:05 的文本读数是 epoch 80，#168 重查针对开训配置而未重新采样 epoch [C03][C09][C13][C14][C20]。

## 2. 七项交付及范围

| # | 交付与实证 | 运行时前提 |
| --- | --- | --- |
| 1 生产者 [C04][C09][C14] | `code/model.py` 复用冻结 CL471 的构造器路径与 YAML 合并。按开训配置和依赖清单核源、查包 RECORD，复用 Stage A 的严格加载与历史前向。 | 后续确认加载时依赖路径、GPU 及第三颗末轮真实字节。 |
| 2 历史缓存 [C04][C06][C09][C17] | `project_r2.py` 在 241 用绑定的历史白名单、真实窗口列表和独立 ScenarioNet 原生投影构建缓存。两端核转移 tar 和历史分片摘要。合成 P2 对账 94 个动作，P6 核只含缓存分片和索引。 | 需要单独签定构建登记，实际 h5py、日期／锚点及原生输入需在真实演练验证。H5 留在 241。 |
| 3 输入验收 [C04][C06][C11] | `prechecks_r2.py` 核缓存身份、同锚点来历、压紧、K=31 每窗计数和分组、HF7 切点与定宽四层测速名单。另设 T5 和固定置换控制。替身 P3 得到 124 个替换以及 100 个排序确定的测速键。 | 全量 AutoBot 正 L 绑定、实机置换和正式访问前完整 B10 与折表/列绑定仍待后续。 |
| 4 装批裁定 [C04][C06][C12] | `packing_gate.py` 消费摘要绑定的调查与负责人决定。P5 证明外部 exclude 得到保留，换证书摘要被拒。超过 1 mm 且原因未查明的 include 被拒。 | 真实比较的调查和裁定由审查方与负责人签定，入口只给读回状态。 |
| 5 规模、装批与续跑 [C04][C06][C11][C18] | `production_ledger_r3.py` 写独立全模态账本和每窗完成回执。P4 实际正式切批 128／28／3、证书 159 次单动作；复用首窗后只重算 3 行，整体摘要一致。 | 计划选 142 GPU 0 MIG、每次一进程，训练终态后启动。按 CL722 单样本一工作进程 36.50/s 粗估 19.5 小时/颗/账本。批 128 的数字是规划估计，需固定名单实测。 |
| 6 四窗演练 [C04][C09][C10][C11] | 由 CL447 覆盖表固定原覆盖与补齐各两窗，按身份键选取，四窗均来自同一录制。流程有分步命令及放行格式。 | 真实输入上的批形状、原生缓存和运行时资源仍需实际演练。 |
| 7 文档 [C05][C11][C12][C19] | WALK 和 EVIDENCE 草稿各有通过的提交回执，覆盖步骤、父子、瞬时证据、失败与重启。验收计划 r3 摘要在该版首次测试前锁定。 | 未来真实演练的请求、放行、登记及所有实机回执待绑定。 |

最终替身验收运行 6 项，通过 6 项，退出 0。系统使用 Windows 本机 CPU 和 Stage A 自造 Wayformer 替身。此机无 h5py 和 OmegaConf，所以验收覆盖白名单取值、锚点、缓存与控制接口、两份账本、裁定及续跑，生产 HDF5/API、实际原生模型加载、真实数据和 GPU 表现仍待演练 [C04][C05][C06][C19]。

## 3. 自修记录

| 轮次 | 原始故障与原因 | 修订与原始输出 |
| --- | --- | --- |
| 142 第一次正式配置解析 | #167 取了 JSON 顶层，得到 KeyError。 | 补充批准同范围重读，另存探针 r2，通过合成解析检查后 #168 rc=0。原错误、探针和两份回执保留 [C02][C03][C13][C15][C24]。 |
| 准备套件首次 | 测试夹具把补齐窗称为 added，Stage A 缓存元数据只收 original 或 filled，setup 退出。 | r2 在生产桥接和替身中把加入组映射到 Stage A 的 filled，报告组继续名为 added，计数与算法照旧。保留首份失败输出和 r1 计划 [C04][C07][C22]。 |
| 准备套件第二次 | Windows 向任务目录硬链接分片返回 WinError 5，另五项通过。 | r3 以排他创建、字节复制和 fsync 替代硬链接，仍用同一头、完整身份及 SHA 核对。保留 r2 失败、代码和计划 [C04][C05][C06][C08][C23]。 |

## 4. 前提、缺失及执行审计

| 分类 | 来源 | 对应项 |
| --- | --- | --- |
| 前提 | 原派发、补充、纪律、原停步回执、SHA 清单与三份验收计划 | 第 1 节授权及第 3 节修订原因。 |
| 前提 | CL471 主线 #165–#168、CL447 补充 14、生产绑定生成日志 | 第 1–2 节的代码、H5 身份、窗口与三颗 checkpoint 来源。 |
| 前提 | CL443 计划、CL779 修订、CL135 原规则、CL722 Phase C | 第 2 节计数、锁定名单、装批阈值及初步预算，通过 WALK/EVIDENCE 引用。 |
| 前提 | 本机替身的三轮原始输出、计划 r3 的提交回执 | 第 2–3 节的可重复合成结果与工具故障。 |
| 工具 | research-core、两份 142 探针与 r2、旧 SSH 包装器、Codex 父层扫描、commit_gate | 授权、只读查询和提交核对。 |

**缺失与孤儿。** 缺第三颗末轮，真实演练的步骤批准和原始回执，实际 HDF5 与原生场景投影复核，完整 B10、折表／列的绑定，以及任何科学访问许可。它们在 WALK/EVIDENCE 中保留为后续条件。现有证据无孤儿 [C01][C09][C11][C12]。

**执行范围。** Codex 原样扫描从原派发的用户消息行 1476 到快照行 1999，覆盖 69 个父层工具调用，并包括补充 01。扫描之后为文档整理、提交核对和本机读回。两回合共 #166、#167、#168 三次 142 只读查询，首两次见停步报告。没有连接 241、向服务器写文件、运行真实模型或打开真实 H5、标签、检查点文件。SSH 包装器增加的是本机回执和本机索引 [C03][C13][C14][C16][C21]。

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/DISPATCH_CL788_WAYFORMER_LEDGER_STAGE_B_PREP.md | 9be74db0ff95073c317359aaeae1212648de118127b1c1e1e9b60d62af47f540
C02 | sha | cl788_wayformer_ledger_stage_b/SUPPLEMENT_01_CL788_PROBE_SELF_FIX.md | ca8d954445e160422212fd6b37a9b501d1fc1c0dc214dbdb674cfb94ccfb24a3
C03 | sha | cl788_wayformer_ledger_stage_b/REPORT_CL788_STAGE_B_PREP_STOP_20261130.md | 09c2a379384021d1eb7ed4e34341c95ba6e0b509fd942788e913022a43264745
C04 | sha | cl788_wayformer_ledger_stage_b/SHA256SUMS_CL788_CODE_r3.txt | c8b33b11344d9f261b06e706af2ffa50ea2abec5594f0fe7d3674cebcecc167e
C05 | sha | cl788_wayformer_ledger_stage_b/ACCEPTANCE_PLAN_CL788_r3.md | 079aee86108966f8743950ccb685f98933c1cb66610edd3c97656e227118e9d9
C06 | sha | cl788_wayformer_ledger_stage_b/TEST_STAGE_B_RAW_r3.txt | 5e3dd26fb816e9f5b51165c8babc5ee141052a779b942b16f0d33a8e996ee1df
C07 | sha | cl788_wayformer_ledger_stage_b/TEST_STAGE_B_RAW.txt | a780287b4c2b876a9bb6c1d91e6df983068eee4cab0bf06a7133f6f3fa143e9a
C08 | sha | cl788_wayformer_ledger_stage_b/TEST_STAGE_B_RAW_r2.txt | 95fc34c3b82bc533155154c8c42197a778c11d7b19c84237cfc2c7eb86609501
C09 | sha | cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json | d23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac
C10 | sha | cl788_wayformer_ledger_stage_b/REHEARSAL_WINDOWS_CL788.json | b195fc983c699baa51929b288ad202fce57af5dc535507c5a2a664befd685053
C11 | sha | cl788_wayformer_ledger_stage_b/WALK_CL788_DRAFT.md | aa53146ddeffc39abfead340955ac2c9782cd039ed5b4d7fe6011fb1dd09ce45
C12 | sha | cl788_wayformer_ledger_stage_b/EVIDENCE_CL788_DRAFT.md | a9203f6187b92052cbf8405adb9944515a656f7edb8b2823298f1c3c084fa65e
C13 | sha | cl471_wayformer_training/remote/ssh142_log/0168_10.2.15.142/meta.json | 6d19961a5dd229b2f139b18709ad3198248277cf8454b7ab287d93e7e0eca514
C14 | sha | cl471_wayformer_training/remote/ssh142_log/0168_10.2.15.142/stdout.txt | bfe0922a35921ffeb0393a8997f2d27666f527184439b6aa7cc3cfaa311aa9f4
C15 | sha | cl788_wayformer_ledger_stage_b/TEST_PROBE_CL788_r2.txt | 450a77009c01b37555af56b82fd3459090f4e534c4bf06cf71fee6119d8ab39e
C16 | sha | cl788_wayformer_ledger_stage_b/SCAN_CODEX_CL788_PREP.txt | 50ff7f345063260fe73608ca6dd2cb85ab48d1fcb3fa7e8d1bfe56829e69c880
C17 | sha | cl447_wayformer_train_h5_build/REPORT_CL447_SUPPLEMENT_14.md | 63de16690c021c1145abae74b5813a9a5f52334dab81a8ca5943bf1961347a92
C18 | sha | cl722_mtr_trial_dispatch/DELIVERY_CL722_PHASE_C_20261129.md | 41e2999347a8163bb06ec9ad2f558f4ddf1c9cf2658b7557b62acc78cea7e694
C19 | sha | cl788_wayformer_ledger_stage_b/CLAIMS_ACCEPTANCE_PLAN_CL788_r3.txt | b38689a897260fa5ca7000ebc8239b3a0fe1bd882603b7b92e9d5d26403f1f55
C20 | sha | cl788_wayformer_ledger_stage_b/BUILD_BINDINGS_CL788.txt | bb94c9568aa5dc9cbb1362c77690f18cad07ba740f5893b3efdb35332932b82d
C21 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C22 | sha | cl788_wayformer_ledger_stage_b/ACCEPTANCE_PLAN_CL788.md | 465df59856cc6ad7851c2fd3337c75adf74c019fd775d2fce0d61316953d93c4
C23 | sha | cl788_wayformer_ledger_stage_b/ACCEPTANCE_PLAN_CL788_r2.md | 5fd6ed1df3b8051dc20dbd5dc217c1c0a63c2ffc9ffee1016f6d0e730f348aae
C24 | sha | cl471_wayformer_training/remote/ssh142_log/0167_10.2.15.142/stderr.txt | e1f2be761502d42a720cc832ceaf2d9131676a652854aa78da12863fca79c251
```
