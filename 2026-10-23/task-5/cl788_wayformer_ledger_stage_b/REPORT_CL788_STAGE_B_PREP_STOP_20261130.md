# CL788 Wayformer B 阶段准备停步报告

Tier 1 - 生产构造器及配置绑定错误会使后续放行依据失实，可从现有源文件和只读回执重新核对。
Action: none
写于 2026-11-30 10:08（台北时间）。

## 1. 第 0 步与停步

派发原件的 SHA-256 与用户提交值及旁置 CLAIMS 一致，回执末行为 RESULT: PASS。A 阶段交付与审查方接受记录的摘要均匹配。现场源文件核对前，未见与派发所列 A 阶段接受或 B 阶段需绑定真实生产者相冲突的证据 [C01][C02][C03][C04][C05]。

在 142 的第二次只读核对中，本会话新写的配置探针因 `KeyError: 'unitraj_root'` 退出。SSH 回执 #167 的远端退出码为 1，失败时间为 2026-11-30 10:06:22（台北时间）。已留存命令、标准输出、标准错误及元数据。此处为核对纪律 v4 A 第 6 类，停在生产配置提取，未向 142 再发送命令 [C05][C09][C10][C11][C14]。

## 2. 原始读数与原因

| 回执或依据 | 读数及边界 |
| --- | --- |
| #166，10:05:01，远端 rc=0 [C06][C07][C13] | 在已知 UniTraj 树读取了 10 个明确列名的代码及配置文件。构造器 `unitraj/models/wayformer/wayformer.py` 的 SHA 前缀为 `98c0ea8b`，基础 YAML 为 `d26a1f3f`，方法 YAML 为 `eecbb007`。另外记录了 Wayformer 工具、BaseModel、可视化和数据模块的摘要与导入。输出的两个开训配置候选路径未找到，随后从已存守护源码定位到 `formal_v3_2/configs`。 |
| #166，训练文本 [C07] | 20261008 仍在 GPU 1 训练，末次完整 RUN_LINEAGE 行记录 epoch 80。该读数是 10:05:01 的历史快照，来自谱系文本。 |
| #165，两颗末轮的已存文本 [C08] | 20261006、20261007 均有 epoch 150 的 RUN_LINEAGE 与终态摘要记录。本轮未读取任何 checkpoint 文件。 |
| #167，10:06:21–10:06:22 [C09][C10][C11][C14] | 报错发生在首颗的配置字段提取。脚本设计先对照守护记录中的配置路径与 SHA，再格式化所选字段。标准输出没有 CONFIG 行，也没有后续包元数据行。 |
| 本机配置生成器与失败探针 [C12][C14] | 生成器写入的 JSON 模式是 `cl94-run-config-v2`，配置值在 `doc["fields"][key]["value"]`。本次探针把 `unitraj_root` 当作顶层键读取，是本会话的解析错误。现有回执未保存配置正文或字段值，不能在同一份输出上离线重做该核对。 |
| CL447 补充 14 的本机归档 [C15][C16][C17] | 已定位 241 的开发 H5 身份记录、真实读配置与场景清单绑定，以及 2,915 个 ego 键的覆盖表。覆盖表按 CL447 记录的摘要复核一致。H5 路径及摘要引用原构建记录，本轮未连接 241。 |

## 3. 尚待交付的项

1. 核对训练运行所用的配置字节、UniTraj 依赖闭包和解释器包身份，交付生产适配器。20261008 的末轮绑定仍需终态与 epoch 150 谱系记录 [C01][C07][C08][C09][C10]。
2. 交付 241 白名单缓存生产与日志准备、真实输入的标签前验收与测速名单绑定、装批判定记录的入口、卡与磁盘预算及续跑方式 [C01][C15][C16][C17]。
3. 固定真实演练子集及顺序，交付其脚本、验收计划、替身运行、WALK 与 EVIDENCE。此轮停步发生在这些交付的生产前提核对 [C01][C05][C09]。

需要裁定的下一步是从新脚本读取三份已定位的开训配置，按 `fields → value` 提取相同字段，并照旧对照守护记录内的路径和摘要。先在本机合成同格式文档上核对解析，再决定是否允许一次同范围远端重读。失败回执保留 [C05][C09][C10][C11][C12][C14]。

## 4. 前提、缺失与审计

| 角色 | 文件或证据 | 对应陈述 |
| --- | --- | --- |
| 前提 | CL788 派发、旁置 CLAIMS、A 阶段交付与审核、纪律 v4 | 第 1、3 节范围、停步与未交付项 [C01][C02][C03][C04][C05]。 |
| 前提 | SSH #165–#167 的文本结果及元数据、本机配置生成器及守护源码 | 第 2 节源文件、队列状态、末轮记录与失败原因 [C06][C07][C08][C09][C10][C11][C12][C18]。 |
| 前提 | CL447 补充 14、构建计划与覆盖表 | 第 2 节 H5 身份的转引依据 [C15][C16][C17]。 |
| 背景 | CL784 原派发与补充、CL443 计划、CL779 修订、CL722 Phase C、既有 CL471 WALK 与 EVIDENCE | 读取范围、后续性质与文档体例。Windows 技能目录未找到单独的 pre-launch-gate 文件，已定位既有 CL471 格式参考。 |
| 工具 | 两份只读脚本、CL471 SSH 日志包装器、Codex 父层扫描与提交检查 | 命令和原始输出的留存方式 [C06][C09][C13][C14][C19]。 |

**缺失与孤儿。** 本次缺少三颗开训配置的提取回执、142 运行环境的包元数据回执，以及第 3 节列出的新交付。20261008 的 epoch 150 与终态未在本次只读记录中出现。以上缺口未作为实测材料，无孤儿事实 [C01][C07][C09][C10]。

**破坏性命令扫描。** 原样扫描见 `SCAN_CODEX_CL788.txt`，覆盖本轮用户消息行 1476 起至快照行 1674 的 24 次父层调用。扫描之后只核对已点名的本机回执、写停步报告、跑提交检查及读回复核。实际远端命令共两次，在 142 读取 GPU 标识、指定代码、配置与文本状态。包装器只在本机新增 #166、#167 回执和索引记录。0 次远端写入、删除、发信号、实际模型前向或 H5／标签读取 [C06][C09][C13][C14][C19]。

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/DISPATCH_CL788_WAYFORMER_LEDGER_STAGE_B_PREP.md | 9be74db0ff95073c317359aaeae1212648de118127b1c1e1e9b60d62af47f540
C02 | output | cl788_wayformer_ledger_stage_b/CLAIMS_DISPATCH_CL788_WAYFORMER_LEDGER_STAGE_B_PREP.txt | regex ^RESULT: PASS$ | exactly 1
C03 | sha | cl471_wayformer_training/REPORT_CL787_STAGE_A_20261130.md | 03e6c3da5b5cc5f2404ba5bf27add5a179ea7397ff7651f0cab0c47adf033b3a
C04 | sha | cl788_wayformer_ledger_stage_b/GATE_CL787_STAGE_A_r3.md | bfddd7aac70a61774126a5d9dd4f831bc99abee4a5b457c282837a69637f802b
C05 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C06 | sha | cl471_wayformer_training/remote/ssh142_log/0166_10.2.15.142/meta.json | 262ba1cb53a255c4f159b38553354243a2c77d6cbfebdf25c8468ad9e777a91f
C07 | sha | cl471_wayformer_training/remote/ssh142_log/0166_10.2.15.142/stdout.txt | e5dc52ce31bf3a5c915348cb04720e9bd4a3e04dcf4964ad3a4d3e985091084f
C08 | sha | cl471_wayformer_training/remote/ssh142_log/0165_10.2.15.142/stdout.txt | 58eef26a14823a1a31630edd532e6a14dd04c4e2faf17a81df606cf6a49fbe4f
C09 | sha | cl471_wayformer_training/remote/ssh142_log/0167_10.2.15.142/meta.json | f52090c42722ff756865e618e735555b5f9c94824e8bc79d9d1cfbf8504163b7
C10 | sha | cl471_wayformer_training/remote/ssh142_log/0167_10.2.15.142/stdout.txt | 39f76b55a0ecbb9803893a7ad91b223d5632befe563598e1ff5c03e9fd13a74d
C11 | sha | cl471_wayformer_training/remote/ssh142_log/0167_10.2.15.142/stderr.txt | e1f2be761502d42a720cc832ceaf2d9131676a652854aa78da12863fca79c251
C12 | sha | cl471_wayformer_training/remote/make_config_v2.py | 94cedeed9367797690e9d2229a6557b01ef206c84c6d36580781066b73ed977c
C13 | sha | cl788_wayformer_ledger_stage_b/probe_142_sources.sh | 86312bf21c20179f0cb071d519f840d1030246a99a953bafe0c57a308f374b77
C14 | sha | cl788_wayformer_ledger_stage_b/probe_142_launch_bindings.sh | bc1686f0d1416f8c7f6572077b0e7cca0136df50582079923805d2069d36fd46
C15 | sha | cl447_wayformer_train_h5_build/REPORT_CL447_SUPPLEMENT_14.md | 63de16690c021c1145abae74b5813a9a5f52334dab81a8ca5943bf1961347a92
C16 | sha | cl447_wayformer_train_h5_build/evidence/s14/real/real/plan.json | c54a86a681454e6cd11af7f6d388c9a680af0156c92e0033ad8df18b8e0dc9f0
C17 | sha | cl447_wayformer_train_h5_build/evidence/s14/real/real/run/acceptance/ego_coverage.csv | ce925a49b56081f5a8b663a1332eb34ed771c955a4e926d83943043b9c98b958
C18 | sha | cl471_wayformer_training/remote/formal_daemon_v3_2.py | 07ed3b73cab807b3278c335d6d7e6cc467b44ac19bd271086a19b91dd1dd1053
C19 | sha | cl788_wayformer_ledger_stage_b/SCAN_CODEX_CL788.txt | fbc1fe2ac073c48648dcda256c4b810ffeef32c73bdd0398c26fcc8d8b2960a0
```
