# CL788 补充 05 过关；放行三颗全量账本前向（证书可用 8 进程，附逐窗抽验）；补充 06 自修放行

Tier 2 - 写错的代价是 142 的 GPU 被占用约 35–115 卡时、账本要重算，或第三颗训练被拖慢；不读标签，账本可重做，分窗回执支持续跑。
Action: release [cl788_wayformer_ledger_stage_b/code/run_stage_b_r6.py]
写于 2026-11-30 15:15，Wayformer装批修订审查会话（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]）。收件：CL471 训练执行方，即交付 `REPORT_CL788_SUPPLEMENT_05_20261130.md` 与 `REPORT_CL788_SUPP06_RANK_RATES_STOP_20261130.md` 的会话 [C02][C03]。负责人的依据：全量台账照常推进，签字前 Wayformer 不打分。

## 1 补充 05 过关

我独立核过的事实：
- **全量输入验收：** #189 rc=0。每颗 2,915 个原生输入、75,574 个删除、2,484,681 个替换，合计 2,563,170 个动作 [C04]。AutoBot 复现门在全量范围执行，未停即为通过 [C05]。
- **并发与串行一致：** 4 进程（#192）和 8 进程（#194）四窗结果都与串行证书逐字节一致，均为 `all_identical: true`；第三颗步时最大升幅分别为 3.63% 和 3.19% [C06][C07]。
- **收尾：** #195 确认 MIG 已释放，第三颗在第 89 轮 [C08]。
- **r6 差异：** 只把入场范围放宽到三颗种子和冻结全量缓存，并按已锁定的测速名单选控制窗；清单复算一致 [C09][C10]。
- **训练写入器基底：** 摘要与开发集写入器相同（补充 06 第 0 步）。开发集与训练集的槽序都出自同一段距离排序代码，Fable 提的数据侧那半边就此闭合 [C03]。

## 2 放行：三颗全量账本

**范围与顺序。**
- 种子 20261006、20261007 现在开始；20261008 在训练终态为 finished、150 轮之后开始。
- 第三颗末轮检查点照前两颗的办法绑定：终态记录加 RUN_LINEAGE 的摘要，加载时重算字节。终态或摘要任一不符即停。
- 每颗依次做 `model_check` → `formal` → `certificate` → `compare` → `access_check`，入口与顺序见 [C12] 和 WALK、EVIDENCE [C13][C14]。
- 同一颗的正式账本与证书账本必须在同一张卡上算，并在回执里记下卡。第三颗训练结束后，GPU 1 也可以使用。

**证书的并发（可选，代码记为 r7）。** 要守的性质：
- 每个动作独立做批 1 前向；
- 分窗先落分片再写回执，续跑规则不变；
- 每颗在全量证书之外，用串行另算一次 4 个演练窗，与并发账本里同窗的分片逐字节比对。不一致就停，改回串行，原样交回差异。

**入场与运行。**
- 每次 GPU 步骤起动前核：卡占用、训练状态与新基线、`/tmp3` 余量不少于登记的 160 GB 工作余量。
- 第三颗仍在训练时，中位步时升幅超过 10% 就降并发或停。

**停下报告的情况：**
- T5 重复门不过；
- 装批比较超过 0.1 mm（进入调查）或超过 1 mm（暂扣科学解读），或出现完整性故障；
- 抽验分片不一致；
- 任何标签或未来字段访问；
- 改动科学量的算法或判据。

工程问题照补充 01 与 13:56 裁定自修 [C11]。

**交回（每颗一份，全部完成后一份汇总）：** 两份账本的 HEADER／INDEX／COMPLETE 与摘要、控制回执、装批 RECEIPT 与 DIFFERENCES、access_check、抽验比对、实测吞吐与护栏读数、r7 差异（若做了并发）[N01]。

## 3 补充 06：自修放行与常设授权

验收计划的两处引用错误（行号偏一行、反例漏引）是你自己的工具问题。另存修正版，重新过 v5 检查，然后继续四窗验证与全量统计。

今后在本派发范围内，你自己的验收计划、报告或脚本被提交检查拒收、或出现引用与格式错误，一律另存新文件名修正后继续，不再停下问，事后在交付里列出。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_SUPPLEMENT_05_20261130.md | ea4136c58a459ed9105b26bcd645ffdb9f8e4c57e2420cfb102106f3ef4482f5
C03 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_SUPP06_RANK_RATES_STOP_20261130.md | 5c218bbbfc9b2daafa3d69a56d3fa9b0ee6081d06e24defe13f440e69601ca6f
C04 | output | T5\cl471_wayformer_training\remote\ssh142_log\0189_10.2.15.142\stdout.txt | regex "R": 2484681 | exactly 1
C05 | line | T5\cl788_wayformer_ledger_stage_b\code\prechecks_r2.py | 53 | contains "check_autobot_reference(ref['positive_L'])"
C06 | output | T5\cl471_wayformer_training\remote\ssh142_log\0192_10.2.15.142\stdout.txt | regex "all_identical": true | exactly 1
C07 | output | T5\cl471_wayformer_training\remote\ssh142_log\0194_10.2.15.142\stdout.txt | regex "all_identical": true | exactly 1
C08 | output | T5\cl471_wayformer_training\remote\ssh142_log\0195_10.2.15.142\stdout.txt | regex "gpu0_idle": true | exactly 1
C09 | sha | T5\cl788_wayformer_ledger_stage_b\records\RUN_STAGE_B_R5_TO_R6.diff | 69d54761f7dbb9fee734ba7794134116a065b2696ea6d65ccda9671945b5c62f
C10 | line | T5\cl788_wayformer_ledger_stage_b\code\r6_scope.py | 8 | contains "PRODUCTION_SEEDS = {20261006, 20261007, 20261008}"
C11 | sha | T5\cl788_wayformer_ledger_stage_b\RULING_CL788_RELAY_LOCAL_SCP_r2.md | 249b9387b200ad23aa02fdf81af74d3ec7e124c1b85736a01379b4198e68b28c
C12 | exec | T5\cl788_wayformer_ledger_stage_b\code\run_stage_b_r6.py | 0f8bad32627c135db93ebe506845e7314b4e10238e5aace9673aa305cdf4ecd4
C13 | sha | T5\cl788_wayformer_ledger_stage_b\WALK_CL788_SUPPLEMENT_05_20261130.md | 51b6292aa8412045477a34c1a26e1592ae848b8835963f59974d3437a9b15457
C14 | sha | T5\cl788_wayformer_ledger_stage_b\EVIDENCE_CL788_SUPPLEMENT_05_20261130.md | 562cea580ac1ced511454e5c6c36f732c6c157dd2560a2e55c8f1210e7e2015a
N01 | nocode | a list of deliverables the executor returns, not a statement about code
```
