# WALK r2：Wayformer 20261006 开发集标签访问（F3 与登记打分）的真实流程走查

Tier 3 - 走查漏一步的代价是 20261006 的开发标签访问在读真值之后失败、或读出不能用的结果，且不能原样重来；恢复途径是本走查在任何访问之前完成，列为“未演练”的步骤全部在真实顺序、真实入口、合成真值上演练后才放行。
Action: none
写于 2026-11-30 23:08，审查会话“Wayformer装批修订审查(2)”（skills 发布 `T5\cl635_skills_release_active`，提交检查 v5）。配套：证据清单 EVIDENCE_CL812 r2（同目录）。取代同目录 r1（原编号 CL809，与另一会话的 cl809 目录重号，未发出；本版改号并补三处，见第 6 节）。本文件不放行任何访问。

## 0 结论先行

- **三颗账本不必都齐。** 计划第 327 行：逐颗按登记打分、记录描述量，三颗全部到齐才选阈值、B* 并冻结策略 [C01]。Δ_WF 要三颗的 S0 基线，但只需在看到任何策略收益前锁定 [C02]。
- **次序（每颗）：** 标签前无标签核对全部完成 → 第一次访问做 F3（matched 子集，用途 `minimum_usability_gate`）→ F3 通过才做第二次访问：登记打分，先正式账本、落盘并记摘要，再写误差半径，再在同一次访问里给证书账本打分 → T6 在打分后、解释前 [C01][C03][C04][C05][C06]。F3 不通过即停，该检查点不作 headroom 科学解读 [C07]。
- **证书与 F3 的关系：** 装批比较（完整性与坐标线）只须在打分访问之前了结 [C05]；F3 只用正式账本的 S0 行 [C08]，不等证书。但修订 04 的全账本名次检查在该颗任何开发标签访问之前完成 [C09]，所以 F3 要等 CL807 的名次检查与 B10 同步置换门。
- **现在不放行任何访问。** 两个入口（F3、带真值读取的打分）都还没有 Wayformer 版：现有 Wayformer 打分只接受合成标签 [C10]；AutoBot 的 F3 入口读的是 CL131 账本格式 [C11]。下表“未演练”的行都在第一次花费之后，按 pre-launch-gate 第 1 节第 7 条阻挡放行。

## 1 标签前（无标签，可重做）

| 步骤 | 输入 | 留给下一步 | 可能失败 | 失败的后果 | 演练情况 |
|---|---|---|---|---|---|
| P1 正式账本 20261006 完成并读回 | 142 `/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261006/formal`，头与完成记录摘要 [C12][C13] | 账本摘要 | — | — | 已完成，#224 只读复核摘要相符 [C14] |
| P2 T5 重复前向 | 测速名单 100 窗 [C15] | model_check 回执 | 重复差超 T5 | 停，查原因 | 已完成（执行方 model_check，repeat 0）[C15] |
| P3 B10 同步置换门（修订 04 第 2 节第 1–3 项） | 末轮检查点、测速名单与未满槽、删除输入 | 门回执；无信息检查点即 hold | 见证 (a)(b)(c) 不过 | 该检查点完整性 hold，不进读取 | 未完成：CL807 r4 第 2.1 节第 12 项 [C16] |
| P4 全账本名次检查（修订 04 第 2 节第 5 项） | 正式账本全部输入，由缓存重建并核输入摘要 | 计数回执 | 任一违反 | 该颗完整性 hold | 未完成：CL807 r4 第 2.1 节第 13 项；期限在该颗第一次开发标签访问之前 [C09][C16] |
| P5 T3 填充补查 | 全部未满槽 S0、名单上全部删除 | T3 回执 | 填充差 | 报告受影响结果，仍可打分 [C17] | 未完成：Wayformer 版 CL143 不存在 [C18] |
| P6 B10 改批对照 | 测速名单 | 回执 | 超 1e-3 m（修订 03 改 Top-1 规则） | 先调查后解释 | 未完成（CL788 写明是另一份回执）[C19] |
| P7 证书账本 20261006 完成 | 正式账本、同卡 | 证书账本摘要 | 训练护栏、断线 | 可续跑 | 未完成：停在 818 窗 [C20]；CL788 停步报告称停因是训练护栏（中位步时升 10.0191%），818 窗经原校验器核过可续跑，续跑待另行放行 [C33] |
| P8 装批比较 → 访问前处置 | 两份账本 | DIFFERENCES 与回执；`access_gate` 输出 settled | 完整性故障；>0.1 mm 调查；>1 mm hold | 打分访问不能开始 | 未完成；处置代码已存在 [C21][C22] |
| P9 修订 02、03、04 外部推送 | — | 推送提交 | — | — | 已完成：修订 02、03 随提交 `ff728a31` [C23]，修订 04 随提交 `ad45acda` [C24] |
| P10 7a 计数与 L 切点 | 冻结缓存 | 未取整切点已记录 | — | — | 已完成：切点 [19.0, 44.0] 写在输入验收记录里 [C25]；AutoBot 复现门在全量执行 [C26] |
| P11 读取主机 | dev H5 在 241 [C27]；账本在 142 | — | — | — | 待定：真值只在 241 读，H5 不复制；账本带摘要复制到 241。复制要读 142 的 /tmp3，第三颗训练也读这块盘，复制期间训练中位步时不得触发 10% 护栏，或等第三颗训练结束再复制 [C38] |
| P12 解锁记录与访问日志草稿 | 两种用途各一份解锁；登记文件按计划第 136 行改绑 Wayformer [C28] | 解锁文件路径与摘要 | 用途、口令或登记摘要不符时拒绝打开 [C29] | 拒绝发生在打开 H5 之前，不耗访问 | 未完成 |

## 2 第一次访问：F3（20261006）

| 步骤 | 输入 | 留给下一步 | 可能失败 | 失败的后果 | 演练情况 |
|---|---|---|---|---|---|
| F3-1 组装（无真值） | 窗名单、matched 名单、场景清单、Wayformer 缓存的目标历史、正式账本 S0 行 | 评估身份摘要 | 覆盖缺口、身份不符 | 停，不耗访问 | 未演练：AutoBot 版按 CL131 格式取 S0 行 [C11] |
| F3-2 演练模式 A1 | 同上 | 演练报告与身份摘要 | — | — | 未演练 |
| F3-3 写访问日志条目（打开前） | 日志末号与摘要 | 条目 | 抢号 | 重读末号再编号 | 未演练 |
| F3-4 过门并以只读打开 H5 | 解锁记录 | 打开的句柄（从这里起计为一次访问） | 门拒绝（打开前） | 不耗访问 | 未演练 |
| F3-5 逐窗取真值并调用 CL100 打分器原样计算 | 句柄、组装结果 | 门结果在内存 | 键映射缺失、打分器异常 | **已耗访问**；无结果 | 未演练 |
| F3-6 写门结果并关闭句柄、补记日志 | 门结果 | 结果文件与摘要 | 写盘失败 | **已耗访问**；须先在内存与另一路径各存一份 | 未演练 |

判读：两项比较各自的均值与配对车日 bootstrap 双侧 95% 上界都严格小于 0 才通过 [C30]；不通过则停 [C07]。

## 3 第二次访问：登记打分（20261006，正式账本与证书账本同一次访问）

| 步骤 | 输入 | 留给下一步 | 可能失败 | 失败的后果 | 演练情况 |
|---|---|---|---|---|---|
| S-1 前提核验（无真值） | P3、P4、P8 的回执摘要，F3 通过回执，两份账本摘要 | — | 任一缺失或不符 | 停，不耗访问 | 未演练 |
| S-2 写访问日志条目，点名两份账本 [C05] | 日志 | 条目 | 抢号 | 重读末号 | 未演练 |
| S-3 过门、只读打开 H5，并在本次访问内核整文件摘要 | 解锁记录 | 句柄 | 门拒绝在打开前；摘要不符在打开后 | 摘要不符：本次打分不采用 | 未演练 |
| S-4 正式账本逐窗打分，每窗只取一次真值 [C31] | 句柄、正式账本 | 每动作损失与收益、逐窗最佳动作或弃权 | 读后四处会抛异常中止：T6 残差 [C32]、分解残差 [C34]、真值形状不符 [C35]、真值含非有限值 [C36] | **已耗访问**，正式输出半截、无回执；派发要求四处都改为记录后继续，残差超限的打分行照写并加标记，真值异常窗记原因、不给分、不改作弃权 | 未演练（合成标签版在第一阶段测过 [C10]） |
| S-5 正式输出落盘并记摘要 | — | 正式回执 | 写盘失败 | **已耗访问** | 未演练 |
| S-6 正式误差半径，独立回执 | 内存中的真值、正式输出 | 半径文件或失败状态 | 失败只使第 6 节轴 1 未定 [C05] | 不影响正式输出 | 未演练 |
| S-7 证书账本打分，复用内存中已取的真值 | 证书账本 | 证书回执或失败状态 | 窗集或角色不符 | 证书失败不改、不延误、不作废正式输出，不重读 [C05] | 未演练 |
| S-7b 证书账本的 F3 描述值（修订 03 第 5A 节第 3 项 [C37]） | 本次访问内为 matched 窗保留的 `center_gt_trajs` 与 mask 原件（F3 打分器要原件 [C39]，现有读取只留 30 帧坐标 [C40]）、证书账本 S0 行、与 F3 访问相同的组装输入 | 证书侧描述回执：两项比较的均值与上界，评估身份摘要 | 证书窗集不全、组装或打分器异常 | 只记失败，不影响正式输出；访问结束后算不了，补算要再访问，须负责人裁定 [C41] | 未演练 |
| S-8 证书误差半径 | — | — | 同 S-6 | 同 S-6 | 未演练 |
| S-9 关闭句柄、补记日志 | — | — | — | — | 未演练 |
| S-10 T6 汇总（打分后、解释前） | 正式输出 | T6 记录 | 超限 | 调查后解释 [C04] | 未演练 |

## 4 等待、共享资源与恢复

- 等待：S-1 前要等 P3、P4、P7、P8；F3 前要等 P3、P4。等待期间什么也不花费。
- 共享资源：241 的磁盘（复制来的两份账本，按回执实测体积留余量）；142 的 GPU 与训练护栏不参与（打分只用 CPU）；访问日志由多条线追加，编号在追加前重读末号。
- 花费之后的检查：S-3 的整文件摘要、S-5 的写盘。写盘失败的恢复办法要在第一次花费前写定：输出先写本任务新目录，失败时保留进程内结果另存一份，不重读。
- 停止的状态机：P 阶段与 F3-1 至 F3-4、S-1 至 S-3 的门拒绝都发生在打开 H5 之前，不耗访问，可在原授权下重试；F3-4、S-3 打开之后的任何失败都计为一次已用访问，重读须负责人裁定。

## 5 放行条件

本文件所有“未演练”的行，在真实主机、真实入口、真实无标签输入、合成真值上，按本表顺序整链演练通过；P3、P4、P7、P8 完成；解锁与日志草稿就绪；EVIDENCE_CL812 r2 中没有“取不到”的行 [N01]。届时我另写放行记录，并把本走查与证据清单送 GPT 一侧终审 [N01]。

## 6 r2 的改动

- S-4：读后中止从一处补到四处。
- 新增 S-7b：证书账本的 F3 描述值。
- P11：复制受训练护栏约束。
- P5、P6 照旧标“不挡访问”，与第 0 节一致。

```claims
C01 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 327 | contains "三颗全部到齐才选阈值、B* 和冻结策略"
C02 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 312 | contains "必须在查看任何 Wayformer 策略收益前锁定"
C03 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 327 | contains "依访问门在 matched 作 F3，再按登记打分、T6、描述"
C04 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 71 | contains "计分后解释前做 T6"
C05 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 58 | contains "The formal scoring is completed first"
C06 | line | T5\cl192_wayformer_plan\WAYFORMER_REPLICATION_PLAN_v0_2_DRAFT.md | 95 | contains "最低可用性门 → dev 账本 → 打分与登记描述量"
C07 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 383 | contains "报告失败，该 checkpoint 不作 headroom 科学解读"
C08 | line | T5\cl149_seed2_usability_gate\cl149_gate.py | 14 | contains "model_outputs      the S0 row (a_type == 0) of each ledger shard only"
C09 | line | T5\cl805_wayformer_amendment_04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | 20 | contains "before its development label access"
C10 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 163 | contains "Stage A scoring supports synthetic label access only"
C11 | line | T5\cl149_seed2_usability_gate\cl149_gate.py | 94 | contains "arrays, side = L.load_shard(ledger_dir, lrow)"
C12 | sha | T5\cl788_wayformer_ledger_stage_b\records\s20261006_formal_first_readback\formal_header.json | 147e91e16a8f9c088a6388e3d7c236513ba743dfbffdc497620aa2707d294d7b
C13 | sha | T5\cl788_wayformer_ledger_stage_b\records\s20261006_formal_first_readback\formal_complete.json | 8897c29c25f65c56a68738b93ce7ed019e4a31204dc30271bf2cc2613033267a
C14 | output | T5\cl471_wayformer_training\remote\ssh142_log\0224_10.2.15.142\stdout.txt | regex "path": "/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261006/formal/COMPLETE.json" | exactly 1
C15 | sha | T5\cl788_wayformer_ledger_stage_b\records\s20261006_formal_first_readback\model_check.json | 98e4845ad719586b7ee3aad126ed6bfef19d607bfc539c67eaf52e4d2eb74b98
C16 | sha | T5\cl807_wayformer_noise_production\DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md | 143778a5fafe028377aaa36e15b9494dffb70c3f5a6f35d28684c12e6513c2c0
C17 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 71 | contains "可重现的 T3 填充差报告受影响结果，仍可打分"
C18 | line | T5\cl471_wayformer_training\REPORT_CL784_WAYFORMER_LEDGER_WALK_20261130_r2.md | 76 | contains "cl143_t3.py"
C19 | line | T5\cl788_wayformer_ledger_stage_b\code\prechecks_r2.py | 114 | contains "B10 writeback, T3 and changed-batch receipts are distinct"
C20 | output | T5\cl807_wayformer_noise_production\records\CL807_SCHEDULE_R2_142_RAW.txt | regex "committed_windows": 818, .*"r7_status": "stopped" | exactly 1
C21 | line | T5\cl788_wayformer_ledger_stage_b\code\run_stage_b_r6.py | 131 | contains "compare_ledgers(f['directory'], f['sha256'], c['directory'], c['sha256'], dest)"
C22 | line | T5\cl788_wayformer_ledger_stage_b\code\packing_gate.py | 18 | contains "return dict(status='settled', comparison='include', decision_sha256=None,"
C23 | line | T5\cl786_push_amendments_02_03_mtr\REPORT_CL786_PUSH.md | 28 | contains "ff728a31b4eb5a93b7e6868827708f7447ee69b7"
C24 | sha | T5\cl806_push_amendment04\REPORT_CL806_PUSH.md | 87838428bbb2fd3f91524e628b38bbe992a435e246c9c2901443b08b0af309e8
C25 | output | T5\cl788_wayformer_ledger_stage_b\records\s05_full_01\INPUT_PREFLIGHT.json | regex "positive_L_cuts": ?\[19\.0, ?44\.0\] | exactly 1
C26 | line | T5\cl788_wayformer_ledger_stage_b\code\prechecks_r2.py | 53 | contains "check_autobot_reference(ref['positive_L'])"
C27 | output | T5\cl788_wayformer_ledger_stage_b\records\rehearsal_r4_exec_01\build_log_full.json | regex "h5_sha256":"b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560","host":241 | exactly 1
C28 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 136 | contains "Rebind the per-seed scoring unlocks of F2:112 to this plan and the Wayformer seeds"
C29 | line | T5\cl131_post_seed2_tools\tools\cl131\common.py | 72 | contains "or unlock.get('phrase') != 'DEV-UNBLIND:%s:%s' % (purpose, reg):"
C30 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 318 | contains "nuPlan F3 两比较各自均值及双侧 95% 上界严格 <0"
C31 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 184 | contains "raise ValueError('label window requested more than once')"
C32 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 91 | contains "raise ValueError('registered T6 residual exceeds tolerance')"
C33 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_CERTIFICATE_R7_GUARD_STOP_20261130.md | 131d95b95f492a910bdd6d89f06155839daab93ea2a087bad413288fe5addada
N01 | nocode | 放行条件，是对今后演练与放行的要求，不是对现有代码行为的断言
C34 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 82 | contains "raise ValueError('registered decomposition residual exceeds tolerance')"
C35 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 39 | contains "raise ValueError('scoring requires the registered 30-frame coordinate and mask shapes')"
C36 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 44 | contains "raise ValueError('nonfinite scoring coordinates')"
C37 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 59 | contains "certificate-ledger values of its quantities are reported descriptively"
C38 | line | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_CERTIFICATE_R7_GUARD_STOP_20261130.md | 14 | contains "0.434104114"
C39 | line | T5\cl149_seed2_usability_gate\cl149_gate.py | 197 | contains "center_gt_trajs=np.asarray(gt), center_gt_trajs_mask=np.asarray(mask)"
C40 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 42 | contains "gt = np.array(gt[:FRAMES, :2], dtype=np.float64, copy=True)"
C41 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 58 | contains "no further label access is made for the certificate ledger without the owner's ruling"
```
