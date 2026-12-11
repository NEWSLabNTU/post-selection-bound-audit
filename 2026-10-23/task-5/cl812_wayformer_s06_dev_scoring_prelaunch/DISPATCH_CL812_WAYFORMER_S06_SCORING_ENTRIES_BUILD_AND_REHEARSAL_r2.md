# CL812（r2，取代未发出的 CL809 草稿）：Wayformer 开发集 F3 入口与登记打分入口的构建和整链演练（20261006；不读任何开发标签）

Tier 3 - 写错的代价是：20261006 的 F3 或登记打分访问在打开开发 H5 之后失败、留下不能核对的输出，或演练时误开了真实开发 H5；恢复途径是本派发只建入口、只用合成真值演练，真实访问另行放行（放行前我按入口代码重做走查与证据清单，并送 GPT 一侧终审）。
Action: run [cl471_wayformer_training/cl787_stage_a/wfledger/scoring.py]
写于 2026-11-30 23:09，审查会话“Wayformer装批修订审查(2)”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]）。收件：新开的执行会话，与正在做 CL807 的 CL788 执行会话并行（负责人可改派）。依据：走查 r2 [C03]、证据清单 r2 [C04]。草稿原编号 CL809 与另一会话的目录重号，已改为 CL812；r1 未发出。

## 0 第 0 步

1. 核对本文件、走查、证据清单三者的 SHA-256 与同目录 CLAIMS 回执（末行 `RESULT: PASS`，且记录的是你收到的字节）。不符即停。
2. 对第 2 节每条理由，列出与之相矛盾的文件或现场状态；有文件或原始输出支撑的矛盾即停并报告。
3. 先读完下列文件再动手：Wayformer 打分包 [C14]（及同包被它引用的模块）、CL149 门脚本 [C05]、CL131 读取类与过门函数 [C11][C24]、CL788 的装批比较与处置 [C25][C21]、计划第 71、136、310–327 行、修订 03 第 5A 节、修订 04 第 2 节、服务器参考 [C26]。
4. 第 1 步（只读）：241 与 142 的连接方式、241 的可用磁盘、142 上第三颗训练是否在跑及其护栏基线（见 CL788 停步报告 [C02] 第 3 节）。一并报告，不在 142 上启动任何东西。
5. 不动 142 上的任何作业、GPU、训练护栏、CL807 目录与 CL788 证书续跑。

## 1 要做什么

在 241 上建两个入口，并在 241 上用真实无标签输入、合成真值、一次性根目录、由真实启动器启动，整链演练。交付入口代码 SHA、验收计划、演练回执后停步。**不放行、也不进行任何真实开发标签访问。**

- 入口一（F3）：Wayformer 版最低可用性门。组装方式沿用 CL149 门脚本 [C05]：评估名单取 matched，目标历史取 Wayformer 缓存，模型输出只取正式账本的 S0 行 [C06]，打分器原样调用 CL100 打分器 [C07]。把账本读取换成 Wayformer 正式账本格式（现脚本读的是 CL131 账本 [C08]）。保留“演练模式 A1 不碰真值、真实模式的评估身份摘要必须等于演练”的结构 [C09]。
- 入口二（登记打分）：把 `run_dual_scoring` 的流程 [C10] 接到真实读取类（过 check_split 门后再打开 H5 [C12]）。正式账本与证书账本同一次访问、先正式后证书 [C13]。Wayformer 打分包本身 [C14] 不改，新入口包住它或按它的函数调用。
- 入口二另加一步（修订 03 第 5A 节第 3 项 [C27]）：在同一次访问里，为 matched 窗保留 `center_gt_trajs` 与 `center_gt_trajs_mask` 原件（F3 打分器要原件 [C28]，现有读取只留 30 帧坐标 [C29]），用证书账本的 S0 行和与入口一相同的组装输入，算出 F3 两项比较的描述值（均值与上界），连同评估身份摘要写进证书侧回执。这一步不判 F3、不影响正式输出，失败只记失败。访问结束后算不了，补算要再访问，须负责人裁定 [C30]。

## 2 科学约束（必须保持；其余工程问题你自行处理并事后记录）

1. 打分数值、容差、阈值、打分器、窗集、动作集一概不变。
2. 现有代码在读真值之后有四处会抛异常中止：T6 残差 [C15]、分解残差 [C31]、真值形状不符 [C32]、真值含非有限值 [C33]。新入口在这四处都不得中止访问：
   - 两种残差按原容差判定。超限窗的每一行打分照常写出，只加超限标记和残差值，不得整窗丢掉，也不得改分数。
   - 真值形状不符或含非有限值的窗：记录窗号与原因，该窗不给分，也不改作弃权或不可打分，其余窗继续。访问结束后汇总报告，由负责人裁定这些窗怎么处理。
   - 计划第 71 行：T6 在打分后、解释前，超限先调查后解释 [C16]。
3. 每次访问内每窗真值只取一次（现有缓存与重复取值报错 [C17] 保留）。证书和证书侧 F3 描述值复用内存中已取的真值，不重读。
4. 输出不含真值坐标，只含损失、收益、最佳动作或弃权、半径、F3 描述量。保留的原件只在内存里。
5. 打开 H5 之前完成两份账本摘要、名次检查回执、B10 同步门回执、装批处置回执的核对，入口二另核 F3 通过回执；任一不符在打开前拒绝，且不记为一次访问。
6. 打开 H5 之后、读任何窗之前，对整文件算 SHA-256 并与登记值比对 [C18]，写入本次访问记录。
7. 登记结果先落盘：正式输出与回执写完，再做半径、证书和证书侧 F3 描述值；这些失败只写失败回执，不改、不延误正式输出 [C13]。结果另存一份到第二路径，写盘失败时进程内结果不丢。
8. 访问日志条目在打开前写，点名两份账本（入口二）；格式按共用访问日志 `T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md`，追加前重读末号。演练时日志写到一次性根目录里的副本，**不写真实日志**。
9. 解锁记录按计划第 136 行改绑 Wayformer 计划 [C19]；用途 `minimum_usability_gate` 与 `scoring` 各一份。本任务只写草稿，不签。
10. 读取主机：真值只在 241 读，开发 H5 不复制出 241 [C18]。20261006 的正式账本（以及完成后的证书账本）带摘要复制到 241，复制后在 241 重算摘要。
11. 复制要读 142 的 `/tmp3`，第三颗训练也在读这块盘；证书刚因训练中位步时升 10.0191% 被护栏停下 [C34]。复制期间第三颗训练的中位步时不得超过启动前基线的 110%：要么控速复制并持续读护栏读数、到线即停，要么等第三颗训练结束再复制，由你选，选哪种都在报告里写明读数。先实测两份账本的体积（证书 818 窗约 8.84 GB [C02]，按比例全量约 31.5 GB，这是推算）。

## 3 演练（全部用合成真值，在一次性根目录）

- 合成 H5：在一次性根目录按真实 H5 的分组与字段布局生成，内容为合成轨迹；不打开、不复制、不列出真实开发 H5 的内容。演练用的拆分名不是 `dev`，演练解锁的登记摘要不是真实登记。
- 次序与真实访问相同（见走查第 2、3 节），由真实启动器启动，不在测试框架里拼接。
- 证书账本当前只有 818 窗 [C20]：本轮先演练“证书窗集不符 → 证书与证书侧 F3 描述值失败被隔离、正式结果完整”的路径；证书完成后，用完整证书账本再整链演练一次，这第二次另行通知。
- 故障演练各一次：打开前门拒绝（应不记访问）；整文件摘要不符；某窗 T6 超限；某窗分解残差超限；某窗真值含非有限值；正式输出写盘失败（第二路径应有结果）；证书失败。

## 4 验收计划（你写；我给属性）

按 research-core 第 3 节：每条属性一行，写检查脚本（路径、SHA-256）、期望值及其来源、一个应通过的情形、一个只改一个字段就应失败的情形；首次运行前记录计划的摘要。属性：

1. 演练全程没有打开真实开发 H5：必须失败的情形是把路径指向真实 H5 时入口拒绝。
2. 入口一的评估身份摘要在演练与“真实模式（合成）”相同；改一个窗即不同。
3. 入口二在任一前置回执缺失或摘要不符时于打开前拒绝，且不写访问记录。
4. 整文件摘要不符时，本次结果被标为不可采用。
5. 残差超限窗的打分行全部写出且带标记，分数与原 `score_window` 逐位相同；未超限窗与合成版第一阶段结果逐位相同 [N01]。
6. 真值异常窗被记录、不给分、不改作弃权，其余窗照常打分。
7. 每窗只取一次真值。
8. 正式回执先于证书和证书侧 F3 描述值写出；后者失败时，正式输出与回执摘要不变。
9. 证书侧 F3 描述回执里的评估身份摘要等于入口一的身份摘要；在合成真值上，把证书账本换成正式账本时，描述值与入口一的 F3 结果逐位相同。
10. 输出字段中没有真值坐标。
11. 入口二与合成版 `run_dual_scoring` 在同一合成真值上，正式与证书输出逐位相同。
12. 复制期间第三颗训练的护栏读数始终低于停止线，或复制发生在训练结束之后。

另可加至多三行“未列出的属性”，各写明它防止的损失。

## 5 停下来问我

- 任何一步需要打开、复制、列出真实开发 H5 或任何开发、保留集标签。
- 需要改打分数值、容差、阈值、打分器、窗集或 Wayformer 打分包本身。
- 241 磁盘不够放两份账本（先只读实测、再报）。
- 装批比较的 `settled` 结果 [C21] 与打分入口要求的装批回执 `ready` [C22] 的对应关系你判断不了。
- matched 窗里有不在正式账本里的窗。
- 任何地方看不懂。不要猜。

## 6 交付

报告（含前提段）、两入口代码与 SHA-256、验收计划与摘要、演练回执、241 上账本副本的摘要、复制期间的护栏读数、解锁与日志条目草稿、磁盘实测。核对纪律 v4 原文见 [C01]，按其从 `---` 起至末尾执行。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_CERTIFICATE_R7_GUARD_STOP_20261130.md | 131d95b95f492a910bdd6d89f06155839daab93ea2a087bad413288fe5addada
C03 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\WALK_CL812_WAYFORMER_S06_DEV_SCORING_20261130_r2.md | 6e9507b8f66e4649d205575581ff7875839f30e441473c626dfca36c0de3deae
C04 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\EVIDENCE_CL812_WAYFORMER_S06_DEV_SCORING_20261130_r2.md | 1782fba961a2c7d530bd0e5d52b4321c001ed6083015d88fcbdd3e504738196f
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
C24 | sha | T5\cl131_post_seed2_tools\tools\cl131\common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C25 | sha | T5\cl788_wayformer_ledger_stage_b\code\run_stage_b_r6.py | 0f8bad32627c135db93ebe506845e7314b4e10238e5aace9673aa305cdf4ecd4
C26 | sha | T5\cl706_servers_reference_and_design_fix\SERVERS_142_243_241_REFERENCE_20261128.md | ca61b953a18a0c75b2830e8357ce479339af3fea844d914b10bd94621ac0ef0e
C27 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 59 | contains "certificate-ledger values of its quantities are reported descriptively"
C28 | line | T5\cl149_seed2_usability_gate\cl149_gate.py | 197 | contains "center_gt_trajs=np.asarray(gt), center_gt_trajs_mask=np.asarray(mask)"
C29 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 42 | contains "gt = np.array(gt[:FRAMES, :2], dtype=np.float64, copy=True)"
C30 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 58 | contains "no further label access is made for the certificate ledger without the owner's ruling"
C31 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 82 | contains "raise ValueError('registered decomposition residual exceeds tolerance')"
C32 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 39 | contains "raise ValueError('scoring requires the registered 30-frame coordinate and mask shapes')"
C33 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 44 | contains "raise ValueError('nonfinite scoring coordinates')"
C34 | line | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_CERTIFICATE_R7_GUARD_STOP_20261130.md | 14 | contains "0.434104114"
N01 | nocode | 对新入口的验收属性，不是对现有代码行为的断言
```
