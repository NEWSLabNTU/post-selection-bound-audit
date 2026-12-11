# CL683 交接：第三模型设计页（MTR 部分）第 8 节与后续派发，交给新开的审查会话

级别 1 - 写错的代价是新会话按不对的状态接着写设计页，多一轮；恢复途径是设计页冻结前送 GPT 一侧的复审。
Action: none
写于 2026-11-28 08:27，审查方（写出设计页草稿 r3 至 r6 的审查会话，上下文已压缩多次）。收件：负责人新开的审查会话。输入：本会话在 T5 下 cl665 至 cl681 的文件、旧主审查会话的回复 [H01]。写入目标：本文件。下游：新会话写设计页 r7。可能的花费：无。

## 0 开工顺序

每次负责人要求时用 Skill 工具调用 research-core。先读假设与推理账本末尾自 11-27 20:50 起的各条，再读本文件点名的文件。回复用中文。负责人保存的偏好全部适用。

不可做的：不打开 T5 下名字带 sealed 的目录（cl655、cl661）；不读受保护的标签与分数；不连服务器；在 T5 根目录不做递归搜索；目录编号先 `ls -d` 再取，别的会话也在取号（cl680、cl682 是别人的）。第三模型方案须在 AutoBot 留出集揭示之前锁定，负责人若先提留出集揭示，提醒他。

## 1 现行文件

- 设计页草稿 r6 [H02]：第 1 至 7 节已有；第 8 节只有“数值噪声”一条竞争解释，其余（对照、分辨率、结果表、封存概率、成本）未写。模板在 skills 发布目录的 TEMPLATE_DESIGN_OUTCOME.md，另照 Wayformer 计划 [H03] 的格式。
- 确定性偏离草稿 r2 与补充 01 [H04][H05]：负责人已裁，条文以它们为准；r6 第 6 节是摘要。
- 负责人的裁定记录：槽数 31、先按方案乙建一批实测再定、WOMD 也要重建输入 [H06]；意图点改为两个数据集各自重聚、S4 两级线，见 [H04] 第 1 节。
- 装批方式的发现与 WOMD 计数把关 [H07]；旧主审查会话对它的回复 [H01]（负责人已同意其第 2 至 5 节）。
- 在执行的派发：nuPlan 上 MTR 输入先建一批、两机各建一次 [H08]，及补充 01、第 0 步裁定（同在 cl678、cl679 目录）。执行会话的目录是 `T5\cl680_cl678_mtr_pilot_build_exec`。B 段（142）要负责人说一句可以建。

## 2 我对回复 [H01] 第 3 节的判断（已核对，供你并入第 8 节）

1. 第 1 点成立：同一窗口里各候选减的是同一个原始输入，原始输入一侧的偏差是全窗共同的平移，不改变赢家，移动近零读数的符号。
2. 第 2 点成立，且有记录支持：AutoBot 三颗种子各自按正式账本的分批重做完整零幅账本，8,745 片与正式账本逐位一致 [H09][H10]。所以这种差随装批方式固定，同一装批下可重现。措辞用“取决于装批方式的数值偏差”。
3. 回复第 5 节要补核的第一样已核：我按读到的动作枚举次序与批大小 128，从开发集逐窗对象数算出 1,688,922 个动作、14,828 批，与上述三颗种子的记录逐数相同 [H09]。即 nuPlan 上 AutoBot 三颗种子的正式账本都是这种装批。算式：每窗动作数为 1 加占用槽数加 14 乘槽外对象数；批数为每窗动作数除以 128 向上取整之和。输入文件见 [H11]。
4. 我补一条假设（未核，写进第 8 节时照假设写）：动作次序固定，所以批内位置与“删的是第几槽、换入的是第几个候选”绑在一起。位置带来的偏差若对某些位置有稳定的方向，就可能跨种子、跨窗口一致地偏向某些动作，抬高“同赢家份额”这一类读数。检验办法是偏离草稿 S4(b) 的换批检查里把同一动作放到不同位置，看 Top-1 与轨迹差是否随位置有方向。
5. 单样本前向的次数（回复第 4 节要求重算）：31 槽、nuPlan 开发集，每颗种子 2,563,170 次（其中替换 2,484,681、删除 75,574、原始输入 2,915），单窗最多 8,557 次。同一算式，槽数换成 31。WOMD 的数没有算，逐窗对象数在 [H12] 所述的回执副本里。

## 3 还欠的（按先后）

1. 回复第 5 节另两样：WOMD 账本的工具与批大小；Wayformer 账本的装批。读各自的账本工具代码与账本头记录。
2. 设计页 r7：并入 [H01] 第 3、4 节与上面第 2 节；第 8 节写全；MTR 评估装批并列两个候选（单样本前向；批量前向加两级线与单样本补救），不定。
3. 试训派发（显存峰值、每步时间、单样本前向每秒多少次）：等 nuPlan 那一批建完、142 有卡、负责人定与第三颗 Wayformer 种子的先后。
4. WOMD 上 MTR 输入先建一批的派发：写到哪台负责人未定；241 存 WOMD 的盘约剩 50 GB。
5. 设计页写全后送 GPT 一侧复审，再锁定。
6. 研究日志：本会话 11-27 20:51 起的工作没有写成日志条目。

## 4 本会话犯过的错（别重复）

- 设计页写“先按地图范围筛折线”，没先看 MTR 配置里的手工切段开关（r6 已更正）。
- 241 的窗口计数交付早已回来，两次报成没回来：等交付时先去对方任务目录看。
- 摸查派发漏引较新的记录目录；两次新建目录与别的会话撞号。

```claims
H01 | sha | T5\cl682_reply_to_cl681_findings\REPLY_CL682_TO_CL681_FINDINGS.md | 315aa0def42b53d929429677da525bb2d5aeb6b0b2e096372f5253aafd22f373
H02 | sha | T5\cl679_cl678_step0_ruling_and_design_r6\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r6.md | c17cf1258c3cd21ec5fbad4208afe6a96f7d6264cc2e432071822eee3cb1d929
H03 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
H04 | sha | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 817b12b48eae0f3a8e67216b0c354189c57f58da7bd71abbe4f2624f77630de4
H05 | sha | T5\cl676_supplement_01_to_deviation_draft_r2\SUPPLEMENT_01_TO_DEVIATION_DRAFT_r2.md | f303b76e33f695aa9ba76ea797eef8adbed84989bf7b9bcb649eefdcf786b2da
H06 | ruling | T5\cl674_survey_ruling_design_r4_womd_survey\RULINGS_2026-11-27_2223_mtr_slots_map_intention.md | 5 | contains "槽数：31。"
H07 | sha | T5\cl681_autobot_batch_layout_and_womd_counts_gate\FINDINGS_CL681_BATCH_LAYOUT_AND_GATE_WOMD_COUNTS.md | 169370fb73150b0ae9144ff75125f553abe1a31cd9f1de42a888564f6d46eeda
H08 | sha | T5\cl678_nuplan_mtr_pilot_build_two_hosts\DISPATCH_CL678_NUPLAN_MTR_PILOT_BUILD_TWO_HOSTS.md | 7fc95071c846584324339acdd2e41ce15b38fcf8d8baeb742ebf6f3dad8a408c
H09 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 275 | contains "2,915 窗、14,828 批、1,688,922 个动作"
H10 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 284 | contains "8,745"
H11 | sha | T5\cl135_seed2_formal_labelfree\results\sevena\out\window_details_dev_all_scoring_ego.csv | 46241fb10578f1acacb24d0e14b6461ae1bd2f30ad8e78e07aeef648264ad1f6
H12 | sha | T5\cl250_womd_eval_ledger_forward\cl667_window_counts\REPORT_CL667_WOMD_WINDOW_COUNTS_20261127.md | 3124ddd3295212262eb0440154497057aac69c328d443f22c63ae45d934fc5b2
```
