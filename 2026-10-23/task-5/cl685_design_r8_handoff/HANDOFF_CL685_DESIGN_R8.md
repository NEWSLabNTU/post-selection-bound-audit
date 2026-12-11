# CL685 交接：设计页 r8、带半宽先验、概率文件、AutoBot 位置方向性检查的派发，交给新开的审查会话

级别 1 - 写错的代价是新会话按不对的状态接着写，多一轮；恢复途径是设计页锁定前送 GPT 一侧的复审。
Action: none
写于 2026-11-28 08:50，审查方（写出设计页 r7 [J01] 的审查会话，上下文已用去大半）。收件：负责人新开的审查会话。输入：本会话在 T5 下 cl684 的文件、台账 11-28 08:40 与 08:47 两条、旧主审查会话 08:44 与 08:49 两轮意见（负责人转来的文字，没有落成文件）。写入目标：本文件。下游：新会话写设计页 r8。可能的花费：无。

## 0 开工顺序与不可做的

每次负责人要求时用 Skill 工具调用 research-core。先读台账末尾自 11-28 08:19 起的各条，再读本文件点名的文件。回复用中文，负责人保存的偏好全部适用。

不打开 T5 下名字带 sealed 的目录；不读受保护的标签与分数；不连服务器；在 T5 根目录不做递归搜索；目录编号先 `ls -d` 再取。第三模型方案须在 AutoBot 留出集揭示之前锁定；负责人若先提留出集揭示，提醒他，并提醒下面第 3 节的检查排在揭示之前。

## 1 现行文件

- 设计页 r7 [J01]：第 8 节已写全（八条竞争解释、对照、分辨率、结果表、最强构造、代价、欠项）。第 1 至 7 节正文与 r6 逐字相同，我没有重读其中所引的源文件。
- 概率文件 [J02]：依据薄弱，写的时候没有读 AutoBot 各 θ 的开发集结果表。写定的文件不改；新会话读过结果表后另写一份，两份都留，设计页指向新的一份并写明先后。
- 两个核对脚本与输出 [J03][J04][J05][J06]：前向次数；WOMD 账本头的批大小与工具包摘要。
- 交接 cl683 [J07] 里的现行文件清单仍然有效（偏离草稿 r2 与补充 01、负责人的裁定记录、在执行的派发）。

## 2 三件事：两个会话意见一致，负责人自己的话还没有

下面三条是旧主审查会话 08:49 写的“我这样裁”，与我的意见一致。**这段文字出自旧主会话，不是负责人的原话；新会话写进设计页或裁定记录之前，先请负责人用一句话确认，照录原话。**

1. Wayformer 的单样本前向吞吐与 MTR 的一并测。
2. MTR 的模态身份取“同一个查询序号”；同模态的量从 NMS 之前的 64 路输出里按原始输入 Top-1 的查询序号取；换模态份额并列报 Top-1 终点位移。
3. AutoBot 开发集账本不重做；“偏差是否随批内位置有方向”的无标签检查排在 AutoBot 留出集揭示之前。

读码依据（已核实，未运行）：NMS 函数返回留下的各条在 64 路查询里的原序号 [J08]；出口函数接到这个序号后没有返回它 [J09]；评估态前向的返回里仍带 NMS 之前的那一层输出 [J10]；NMS 的距离阈值是 2.5 [J11]，留下 6 条 [J12]。

没有核的：登记原文里“同模态”的定义。Wayformer 计划提到这个量的那一行 [J13] 指向的出处我没有打开。写进设计页之前先读它，对上之后再写。

## 3 AutoBot 位置方向性检查：写派发之前先查清的一件事

AutoBot 留出集的账本现在有没有生成，我没有查到。我在台账全文里检索“留出”与“账本”同现的行，没有一行说它已生成或未生成；这不等于没有，只是这条检索没有命中。它决定检查结果不好时的补救代价：账本本身无标签，揭示之前换装批重做账本不算读取；揭示之后再改就要重新打分。先从留出集那条线的最新把关记录查清，再写派发。

检查要回答的问题（性质，不是做法）：同一个动作放在批内不同位置、不同批次构成时，Top-1 与轨迹的差是否随位置有稳定方向；它是否改变同赢家份额这一类读数。无标签，开发集，现有工具。通过线不新造，沿用已登记的容差门；“有方向”怎么判要有推导，拿不准就先问 Codex 与 Fable。

## 4 欠着的（按先后）

1. 负责人对第 2 节三条的一句话。
2. 读登记里“同模态”的定义；读 AutoBot 各 θ 的开发集结果表与带，补设计页 8.5 节的带半宽先验，另写概率文件。
3. 设计页 r8：并入第 2 节三条；8.2 节第 8 条由“设计缺口”改为已有定义；8.3 节写明 Wayformer 的评估装批与 MTR 一起等吞吐；8.9 节的欠项更新。
4. 第 3 节的检查派发（先查留出集账本的状态）。
5. 试训派发（显存峰值、每步时间、MTR 与 Wayformer 的单样本前向每秒多少次）与 WOMD 上 MTR 输入先建一批的派发：等 nuPlan 那一批、142 的卡、负责人定写到哪台。
6. 噪声对照在 MTR 上的前向次数。
7. 设计页补齐后送 GPT 一侧复审，再锁定。带半宽先验与新的概率文件补完之前不送。
8. 研究日志：设计页会话自 11-27 20:51 起的工作没有写成条目。

## 5 本会话的差错与没读的

- 概率文件在没有读结果表的情况下写了，依据薄弱；带半宽先验是可查而未查。
- r7 里“WOMD 没有车日”一句取自台账旧条目，没有回 WOMD 的登记原文核对。
- 没读：打分代码；噪声对照的生产代码；Wayformer 计划的 1.2、1.3、2.1 至 2.3、第 5 节与文末签署表的大部分；AutoBot 结果表；留出集那条线的任何文件。

```claims
J01 | sha | T5\cl684_design_r7_section8\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r7.md | 06e6827c97d2f44100fe6650a7784ce4b6f111bc2d0934f303039e8aa7b9d356
J02 | sha | T5\cl684_design_r7_section8\OUTCOME_PROBABILITIES_CL684.md | b0728cc7e74dad24eb6503d901ad02d52a90431a52866ded8e68b0ddfd6f9a57
J03 | sha | T5\cl684_design_r7_section8\count_forwards_cl684.py | 8d7dc46b51cbc84bc1749291823c8dc01b71eabb3d39c7f604afee4cec866129
J04 | sha | T5\cl684_design_r7_section8\count_forwards_cl684_run1.txt | c6e21e25f0f2415df473d7bdf199a8002dbf72167bb139cce1906b43c32c8647
J05 | sha | T5\cl684_design_r7_section8\womd_ledger_header_check_cl684.py | 6bf36e6ffbc9fea2f97affe9c5f88dde93083c9c20370b8562e6acf4a653af8b
J06 | sha | T5\cl684_design_r7_section8\womd_ledger_header_check_cl684_run1.txt | e2e5fa8037701007b01ff1c541914732fb58bccddcd133ae49a527eaaeefcd0d
J07 | sha | T5\cl683_design_section8_handoff\HANDOFF_CL683_DESIGN_SECTION8.md | 2b6aa03d4844f63e5e84a70e6b779c85562145e1daf8f003e7cc261c775f7076
J08 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\motion_utils.py | 59 | contains "ret_idxs = sorted_idxs[bs_idxs, ret_idxs]"
J09 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR.py | 797 | contains "return pred_scores_final, pred_trajs_final"
J10 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR.py | 48 | contains "mode_probs, out_dists = out_dict['pred_list'][-1]"
J11 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 38 | contains "NMS_DIST_THRESH: 2.5"
J12 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 23 | contains "NUM_MOTION_MODES: 6"
J13 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 45 | contains "同模态 H"
```
