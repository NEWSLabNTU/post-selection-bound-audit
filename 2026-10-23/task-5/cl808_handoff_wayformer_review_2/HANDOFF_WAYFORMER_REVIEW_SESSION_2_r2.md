# 交接：审查会话“Wayformer装批修订审查(2)”

Tier 1 - 交接写错的代价是新会话按过时或错误的状态工作；新会话第一步按本文件逐项核对后再动手。
Action: none
写于 2026-11-30 19:59，审查会话“Wayformer装批修订审查”（skills 发布 `T5\cl635_skills_release_active`）。原会话上下文已很长，负责人 19:57 同意另开新会话。

## 0 新会话的名字与开场

- 会话名：**Wayformer装批修订审查(2)**（负责人按此命名，此后称呼都用这个名字）。
- 开场顺序（delivery-gate-procedure 第 0 节）：先读假设与推理账本 Google Doc（10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU）末尾 11-30 的条目，再读研究日志最后几节，再读本交接。
- 每次任务先调 `research-core`；判读结果调 `result-reading-discipline`；写派发调 `executor-dispatch-writing`；核交付调 `delivery-gate-procedure`；评审意见调 `research-gatekeeping-discipline` 第 1 节。提交检查用 v5：`T5\cl801_reviewer_tools_v5\commit_gate.py`（755a9086…），本机设备上 T5 在 `$HOME/mnt/task-5`。

## 1 当前第一件事：核对 CL807 的 Codex 审查（REVISE，六条 MUST）

- 被审派发：生产派发 r2 [C01]，审查派发 r2 [C02]，审查答复 [C03]。r1 两份未发，作废。
- 负责人 19:57 的要求：精读并逐项核对，独立推演，分清有价值与无用，可以反驳；核完再改派发（r3），送 Codex 确认后交负责人。
- 原会话已读：`cl286_forward.py` 全文；`cl286_constructed.py`、`cl286_rinv.py`、`tests/cl286_reference.py` 全文；`cl286_gates.py` 第 1–120 行及函数与计数常数；`cl286_gpu.py` 第 1–40 行及阈值与封存段；SPEC v0.3 第 3、4 节与第 5 节计数；补充 01 全文；wfledger `history.py`、`ledger.py` 全文。**未读**：`cl286_gates.py` 第 120–659 行正文（K、伪真值、cmd_* 的细节）、`cl286_gpu.py` 第 40–544 行正文（cmd_rv、cmd_pos、cmd_seal）、wfledger `adapter.py`、`scoring.py`、SPEC 第 6–9 节。Codex 的 MUST 2、3、4、6 引的行号多在未读部分，**必须先打开核对** [C03][C10][C11]。
- 原会话的初步判断（只读了审查档，行号未核，供参考与推翻）：
  - MUST 1（第七闸构造部分不能挪到真值阶段，且演练回执与正式回执要分开）：后半句成立。前半句可能部分反驳：噪声预测不依赖打分代码，计划第 276 行写的是“冻结代码前”须通过，不是“GPU 前”；但 AutoBot 的 SPEC 把它放在 GPU 前，偏离须明写，或改为现在就建所需的 Wayformer 打分与构造依赖。需核 SPEC 第 58–64 行和 `cl286_gates.py:611–634` 后定 [C03][C10]。
  - MUST 2（K 门的期望标记按 R 槽位排，S 会被误拒）：若行号属实则成立，属于我列的“四处”之外的第五处。
  - MUST 3（R/S 版本身份要贯穿输出目录、续跑、K 标记、封存清单；60 份逻辑份额）：若行号属实则成立，且重要：续跑逻辑可能把已有 R 分片当成 S 跳过。
  - MUST 4（N2 的动作引擎、输入摘要格式、适配器签名与底本不同，零幅也受影响）：成立，“只换常数”低估了；作为性质写进派发（摘要等价、四字段逐字节核对、V 的语义相等），具体实现交执行方。
  - MUST 5（K 门调用分析代码的 `aligned_mask`；构造夹具 q=500 在 992 前缀内会误判；打分调用要点名）：若行号属实则成立。
  - MUST 6（演练要走真实父进程、回执核验、按预先绑定的小清单做封存；覆盖 L=0、未满槽、续跑等分支）：方向成立，与“演练按真实顺序”的既有规则一致；注意不要扩成全量。
  - 第 4 节逐门表格：多为确认，不需改动。
- 改 r3 时：每条 MUST 写清采纳、改写后采纳或反驳，并给一个被否的备选；派发只写性质与约束，不写实现。

## 2 本线已完成、已签字的东西（不要重做）

- 修订 04 r5 [C04] 与设计页 r6 [C05] 负责人 18:42 签字，签字记录 [C06]；第 806 次推送提交 `ad45acda…`（18:49:10），新克隆 6/6 核对通过 [C07]。此后 Wayformer 的噪声前向、打分、开发集标签读取才可开始。
- 修订 04 要点：B10 固定置换改为同步置换门（测速名单的原生、未满槽、删除输入；四种登记顺序；位置参数 0、1 号与空槽索引不动；执行见证 (a)(b)(c)；恒等顺序记无信息；全账本名次检查）。噪声对照 N1/N1b/N2 主读数为 S（成员不变时的原生距离重排，稳定并列规则），R 为配对次要读数，两版各自按冻结判读器读；越界两模型对等披露，不剔除不重选。
- 补充 07（AutoBot 越界份额，报告 3c9453a2…）已核 [C08]，随推送绑定。0.1 m 向外越界 AutoBot/Wayformer：N1 0.350%/0.230%，N1b 4.743%/6.706%；N2 新增 1.252%/1.537%。AutoBot 既有固定置换：20261007 epoch 100，400 次最大 2.29e-5 m，Top-1 0 变化。
- 负责人 19:30 同意的三条更正：同规模对比应用 20261006 正式模型检查[C12][N01]：Wayformer 400 次固定置换最小 0.011 m、中位 0.110 m、最大 1.364 m，Top-1 变化 7/400；N1b 越界差异不能用 √K·δ 解释（每个对象都只移动 δ）；论文可写同规模对比，放方法或附录，注明种子与名单不同。

## 3 仍在进行、要继续把关的

- CL788 账本线（执行方最近交付 `REPORT_CL788_SUPP07_AUTOBOT_BOUNDARY_20261130.md`）：20261006 正式账本已完成；8 进程证书 16:56 起跑，约 9.8 h（估计），然后 20261007、20261008（08 训练终态后绑定末轮）。每颗：证书、4 窗串行抽验、比对、access_check。最近把关记录 [C09]。
- 20261006 正式模型检查里的固定置换 hold：按修订 04 由同步置换门取代，须在 CL807 里落实，不另行解释。

## 4 较早的待办（照旧带着）

MTR 设计 8.6 在第一个 MTR 标签前；MTR 复现计划；计划 136 的其余程序绑定（CL152/CL168/CL155/CL158/CL160/CL137/CL143/CL162/CL173 等，CL784 走查表）；CL722 各项（WOMD 构建主机、意图点重聚类、MTR 正式训练派发、WOMD 噪声模块签字）；日志与记忆更新。

## 5 本会话的错误（TALLY 已记）与要记住的做法

- 绑定脚本前不读就下约束（CL807 r1 的“只换常数”）。规则：派发绑定的每份脚本，写约束前全文读；读不完的列为未读，不对它下约束。
- 写见证条件前没在登记生成器上跑（恒等置换）。规则：凡涉及生成器、计数、阈值的条件，先在真实代码上跑一遍再写。
- 设计页句子比证据宽（“任意重排”“同一估计量”“两模型都在原生顺序输入上读”）。修订后的写法以第 2 节为准。
- 负责人偏好：回复用中文；路径与 SHA 放同一个 bash 代码块；派发标明收件会话（按它最近交付的文件名）；工程问题授权执行方自修；不要停在检查。

```claims
C01 | sha | T5\cl807_wayformer_noise_production\DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r2.md | 7744765d41ed1335a168edf5e33327e0950c8d3a5e1e23c8c6a38ccb004d9433
C02 | sha | T5\cl807_wayformer_noise_production\DISPATCH_CL807_CODEX_REVIEW_r2.md | 9667f7bc5dbef2cd93c52c74512baf8ea7040feb833ebe86dd1aa960a1e08768
C03 | sha | T5\cl807_wayformer_noise_production\REVIEW_CL807_CODEX.md | 982296c73ce095921813b4bd51bb1cdff177d4972aa3801dcdac3d4aaebad30a
C04 | sha | T5\cl805_wayformer_amendment_04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | b3c1b3b3abc43912f37a3bf4b87448433035652edc1f6d70a8f6e063f4e73ffa
C05 | sha | T5\cl805_wayformer_amendment_04\DESIGN_WAYFORMER_AMENDMENT04_SLOT_ORDER_20261130_r6.md | 5fceac298dcbe94fcdfac04cd8527c8acb5568ef262a6579bd7643b74a3161fe
C06 | sha | T5\cl805_wayformer_amendment_04\SIGNATURE_2026-11-30_1842_WAYFORMER_AMENDMENT04_r5_b.md | 80a36269cfa92b217252cf3f2c7d2358e7b15846cd32c65d10bd2b8dc97d920b
C07 | sha | T5\cl806_push_amendment04\REPORT_CL806_PUSH.md | 87838428bbb2fd3f91524e628b38bbe992a435e246c9c2901443b08b0af309e8
C08 | sha | T5\cl805_wayformer_amendment_04\GATE_CL788_SUPP07_r2.md | 37343870f73bc26b26cc02309a1eb5f46ce03a656ce1b18dfb0c91c86b8db533
C09 | sha | T5\cl788_wayformer_ledger_stage_b\GATE_CL788_S06_FORMAL_AND_SUPP06.md | 1b18fa69ed04d884464d9692da1de3f7af94b9a084ea9172e2f13b57853b6d00
C10 | sha | T5\cl286_noise_controls_execution\stageB\code\cl286_gates.py | 8c8892bdd0a1dea06bff8d487fb1783376f41fcc552763f14abeccbd77bcd535
C11 | sha | T5\cl286_noise_controls_execution\stageB\code\cl286_gpu.py | 728a5ff4ff484a9db9321e710b6c978e68ad78f1f5065b0d95504469ed781e2e
C12 | sha | T5\cl788_wayformer_ledger_stage_b\records\s20261006_formal_first_readback\model_check.json | 98e4845ad719586b7ee3aad126ed6bfef19d607bfc539c67eaf52e4d2eb74b98
N01 | nocode | 交接说明，不是对代码的断言
```
