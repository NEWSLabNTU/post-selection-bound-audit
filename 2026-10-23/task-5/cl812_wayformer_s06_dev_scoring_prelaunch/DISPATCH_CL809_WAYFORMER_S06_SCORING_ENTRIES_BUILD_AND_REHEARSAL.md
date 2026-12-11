# CL809：Wayformer 开发集 F3 入口与登记打分入口的构建和整链演练（20261006；不读任何开发标签）

Tier 3 - 写错的代价是：20261006 的 F3 或登记打分访问在打开开发 H5 之后失败、留下不能核对的输出，或演练时误开了真实开发 H5；恢复途径是本派发只建入口、只用合成真值演练，真实访问另行放行（放行前我按入口代码重做走查与证据清单，并送 GPT 一侧终审）。
Action: run [cl471_wayformer_training/cl787_stage_a/wfledger/scoring.py]
写于 2026-11-30 22:51，审查会话“Wayformer装批修订审查(2)”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]）。收件：交付 `REPORT_CL788_CERTIFICATE_R7_GUARD_STOP_20261130.md` 的 CL788 执行会话 [C02]。依据：走查 [C03]、证据清单 [C04]。

## 0 第 0 步

1. 核对本文件、走查、证据清单三者的 SHA-256 与同目录 CLAIMS 回执（末行 `RESULT: PASS`，且记录的是你收到的字节）。不符即停。
2. 对第 2 节每条理由，列出与之相矛盾的文件或现场状态；有文件或原始输出支撑的矛盾即停并报告。
3. 本任务与你正在进行的 CL807 r4 互不阻塞：不动 142 上的任何作业、GPU 与训练护栏，不动 CL807 目录与 CL788 证书续跑；本任务只用 CPU。

## 1 要做什么

在 241 上建两个入口，并在 241 上用真实无标签输入、合成真值、一次性根目录、由真实启动器启动，整链演练。交付入口代码 SHA、验收计划、演练回执后停步。**不放行、也不进行任何真实开发标签访问。**

- 入口一（F3）：Wayformer 版最低可用性门。组装方式沿用 CL149 门脚本 [C05]（评估名单取 matched、目标历史取 Wayformer 缓存、模型输出只取正式账本的 S0 行 [C06]、打分器原样调用 CL100 打分器 [C07]），把账本读取换成 Wayformer 正式账本格式（现脚本读的是 CL131 账本 [C08]）。保留“演练模式 A1 不碰真值、真实模式的评估身份摘要必须等于演练”的结构 [C09]。
- 入口二（登记打分）：把 `run_dual_scoring` 的流程 [C10] 接到真实读取类（过 check_split 门后再打开 H5 [C11][C12]），正式账本与证书账本同一次访问、先正式后证书（修订 03 第 5A 节 [C13]）。Wayformer 打分包本身（摘要 a6bc9aa3，[C14]）不改；新入口包住它或按它的函数调用。

## 2 科学约束（必须保持；其余工程问题你自行处理并事后记录）

1. 打分数值、容差、阈值、打分器、窗集、动作集一概不变。T6 容差不变。
2. 现有代码在 T6 残差超限时抛异常中止 [C15]。在真实访问里这会在读真值后中止且不留记录。新入口必须改为：该窗按原容差标记超限、写入记录、继续打分，访问结束后汇总；判定数字不变，只是不中止（计划第 71 行：T6 在打分后、解释前，超限先调查后解释 [C16]）。
3. 每次访问内每窗真值只取一次（现有缓存与重复取值报错 [C17] 保留）。证书复用内存中已取的真值，不重读。
4. 输出不含真值坐标，只含损失、收益、最佳动作或弃权、半径。
5. 打开 H5 之前完成：两份账本摘要、名次检查回执、B10 同步门回执、装批处置回执的核对，入口二另核 F3 通过回执；任一不符在打开前拒绝，且不记为一次访问。
6. 打开 H5 之后、读任何窗之前，对整文件算 SHA-256 并与登记值 b31ee1e9 比对 [C18]，写入本次访问记录。
7. 登记结果先落盘：正式输出与回执写完再做半径与证书；半径或证书失败只写失败回执，不改、不延误正式输出 [C13]。结果另存一份到第二路径，写盘失败时进程内结果不丢。
8. 访问日志条目在打开前写，点名两份账本（入口二）；写在共用访问日志 `T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md` 的格式里，追加前重读末号。演练时日志写到一次性根目录里的副本，**不写真实日志**。
9. 解锁记录按计划第 136 行改绑 Wayformer 计划 [C19]；用途 `minimum_usability_gate` 与 `scoring` 各一份。本任务只写草稿，不签。
10. 读取主机：真值只在 241 读，开发 H5 不复制出 241 [C18]。20261006 的正式账本（以及完成后的证书账本）带摘要复制到 241，复制后在 241 重算摘要。

## 3 演练（全部用合成真值，在一次性根目录）

- 合成 H5：在一次性根目录按真实 H5 的分组与字段布局生成，内容为合成轨迹；不打开、不复制、不列出真实开发 H5 的内容。演练用的拆分名不是 `dev`，演练解锁的登记摘要不是真实登记。
- 次序与真实访问相同（见走查第 2、3 节），由真实启动器启动，不在测试框架里拼接。
- 证书账本当前只有 818 窗 [C20]：本轮先演练“证书窗集不符 → 证书失败被隔离、正式结果完整”的路径；证书完成后，用完整证书账本再整链演练一次，这第二次另行通知。
- 故障演练各一次：打开前门拒绝（应不记访问）；整文件摘要不符；某窗 T6 超限（应记录并继续）；正式输出写盘失败（第二路径应有结果）；证书失败。

## 4 验收计划（你写；我给属性）

按 research-core 第 3 节：每条属性一行，写检查脚本（路径、SHA-256）、期望值及其来源、一个应通过的情形、一个只改一个字段就应失败的情形；首次运行前记录计划的摘要。属性：

1. 演练全程没有打开真实开发 H5：必须失败的情形——把路径指向真实 H5 时入口拒绝。
2. 入口一的评估身份摘要在演练与“真实模式（合成）”相同；改一个窗即不同。
3. 入口二在任一前置回执缺失或摘要不符时于打开前拒绝，且不写访问记录。
4. 整文件摘要不符时，本次结果被标为不可采用。
5. T6 超限窗被记录且打分继续；数值与原 `score_window` 在未超限窗上逐位相同（与合成版第一阶段结果比对）。
6. 每窗只取一次真值。
7. 正式回执先于证书结果写出；证书失败时正式输出与回执摘要不变。
8. 输出字段中没有真值坐标。
9. 入口二与合成版 `run_dual_scoring` 在同一合成真值上，正式与证书输出逐位相同。

另可加至多三行“未列出的属性”，各写明它防止的损失。

## 5 停下来问我

- 任何一步需要打开、复制、列出真实开发 H5 或任何开发、保留集标签。
- 需要改打分数值、容差、阈值、打分器、窗集或 Wayformer 打分包本身。
- 241 磁盘不够放两份账本（先只读实测、再报）。
- 装批比较的 `settled` 结果 [C21] 与打分入口要求的装批回执 `ready` [C22] 的对应关系你判断不了。
- 任何地方看不懂。不要猜。

## 6 交付

报告（含前提段）、两入口代码与 SHA-256、验收计划与摘要、演练回执、241 上账本副本的摘要、解锁与日志条目草稿、磁盘实测。核对纪律 v4 原文见 [C01]，按其从 `---` 起至末尾执行。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_CERTIFICATE_R7_GUARD_STOP_20261130.md | 131d95b95f492a910bdd6d89f06155839daab93ea2a087bad413288fe5addada
C03 | sha | T5\cl809_wayformer_s06_dev_scoring_prelaunch\WALK_CL809_WAYFORMER_S06_DEV_SCORING_20261130.md | 18a0c71bc89d0073dde55c4908933f1768203f810ba8c892488578644c12af33
C04 | sha | T5\cl809_wayformer_s06_dev_scoring_prelaunch\EVIDENCE_CL809_WAYFORMER_S06_DEV_SCORING_20261130.md | ffe04ec3753269fc10fa65791d02b89c7643d355459f796faf3f2094c3c20303
C05 | sha | T5\cl149_seed2_usability_gate\cl149_gate.py | 3233149544f42ee7047c720ef71b353b2bee778d127dec928b7281f836de45f8
C06 | line | T5\cl149_seed2_usability_gate\cl149_gate.py | 14 | contains "model_outputs      the S0 row (a_type == 0) of each ledger shard only"
C07 | line | T5\cl149_seed2_usability_gate\cl149_gate.py | 3 | contains "Assembles the four mappings of cl100 ego_scorer.score"
C08 | line | T5\cl149_seed2_usability_gate\cl149_gate.py | 94 | contains "arrays, side = L.load_shard(ledger_dir, lrow)"
C09 | line | T5\cl149_seed2_usability_gate\cl149_gate.py | 259 | contains "asm['identities_sha256'] != a.expect_identities_sha256"
C10 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 163 | contains "Stage A scoring supports synthetic label access only"
C11 | sha | T5\cl131_post_seed2_tools\tools\cl131\scoring.py | 3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231
C12 | line | T5\cl131_post_seed2_tools\tools\cl131\scoring.py | 59 | contains "self.gate = check_split(split, purpose, unlock)"
C13 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 58 | contains "The formal scoring is completed first"
C14 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | a6bc9aa3adb6c30304396de6aa97e1eab4e48bd4ab55a08a3e77aecdd4ab8e12
C15 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 91 | contains "raise ValueError('registered T6 residual exceeds tolerance')"
C16 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 71 | contains "计分后解释前做 T6"
C17 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 184 | contains "raise ValueError('label window requested more than once')"
C18 | output | T5\cl788_wayformer_ledger_stage_b\records\rehearsal_r4_exec_01\build_log_full.json | regex "h5_sha256":"b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560","host":241 | exactly 1
C19 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 136 | contains "Rebind the per-seed scoring unlocks of F2:112 to this plan and the Wayformer seeds"
C20 | output | T5\cl807_wayformer_noise_production\records\CL807_SCHEDULE_R2_142_RAW.txt | regex "committed_windows": 818, .*"r7_status": "stopped" | exactly 1
C21 | line | T5\cl788_wayformer_ledger_stage_b\code\packing_gate.py | 18 | contains "return dict(status='settled', comparison='include', decision_sha256=None,"
C22 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 166 | contains "packing['status'] != 'ready'"
C23 | exec | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | a6bc9aa3adb6c30304396de6aa97e1eab4e48bd4ab55a08a3e77aecdd4ab8e12
```
