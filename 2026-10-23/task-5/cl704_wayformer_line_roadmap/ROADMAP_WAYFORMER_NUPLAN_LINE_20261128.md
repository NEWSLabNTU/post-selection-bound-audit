# CL704 Wayformer（nuPlan）这条线的路线与待办：照已冻结计划的先后列出，加上 11-28 新增的几件

级别 1 - 这是备查的路线清单，不批准任何一步；写错的代价是按不对的先后安排工作，多一轮；恢复途径是每一步自己的派发与把关仍照登记原文。
Action: none
写于 2026-11-28 12:39，审查方（写出设计页 r7 的审查会话；skills 发布 `T5\cl635_skills_release_active`）。收件：负责人与各审查会话。输入：Wayformer 次要复现计划 [W01] 的范围段、第 2.4 节、第 3 节表、第 5 节、第 6 节、第 7 节；台账 11-27 20:50 至 11-28 12:05 的各条。写入目标：本文件。下游：备查。可能的花费：无。

**怎么读这份清单。** “状态”一栏分三种写法：已核实（我读了原文或原始输出）、执行方读数（我没有核）、没查。凡没查的，接手的会话动这一步之前先查，不要按本清单当作事实。步骤的条文以计划原文为准，本清单是指路。

## 一 现在在哪

| 项 | 状态 | 出处 |
|---|---|---|
| 计划冻结并对外登记时间戳 | 没查（记忆里是已登记，本轮没有重读回执） | 计划第 5 节首行的要求 [W02] |
| 训练输入 20 批 | 没查（台账 11-23 记为已收尾） | 台账 |
| 种子 20261006、20261007 的训练 | 执行方读数：进程 11-28 11:50 已不在 142；是正常训完还是中途停的，没有核 | 台账 11-28 12:05 条 |
| 种子 20261008 的训练 | 执行方读数：约 07:47 起训，11:39 的最新完整检查点编号 006，外推约 12 月 1 日结束 | 同上 |
| 开发集的 31 槽输入、31 槽版的账本与分析工具 | 没查 | 台账 11-21 记过原有七组冻结程序把槽数写死为 14 |

## 二 计划里的路线（按先后）

1. **两颗已停的种子：确认终态。** 终态记录、轮数、末轮检查点及其摘要。计划取固定的末轮 [W03]。原训练输入在 142 与 243 都留到三颗训完（11-21 的训练设置裁定）。
2. **标签前验收，逐颗做 [W03]。** 核训练输入身份、相同锚点、无标签的原始输入与动作身份、列与折表、压紧与置换测试；按 31 槽算逐窗计数与数据依赖常数；复现候选数三档的切点算法；账本前向之前锁定测速名单的摘要。
3. **评估装批签字。** 计划把实际评估批大小列为待签 [W04]。11-28 的裁定是 Wayformer 的单样本前向吞吐与 MTR 的一并测，读数回来再定装批；这一步排在账本前向之前。
4. **无标签账本前向，三颗各一份。** 完整六模态输出。装批定了才能做。
5. **开发集第一轮读数。** 照访问门在匹配子集做 F3，再按登记打分、T6、描述、基线 Δ、一次策略运行 [W03]。两条先后要守：
   - Δ 取三颗种子开发集原生误差均值的平均的 1%，要在看任何策略收益之前锁定 [W05]。**所以策略阶段要等第三颗种子。**
   - 各颗的事后收益空间描述可以按登记先看并记录；三颗全部到齐才选阈值、基线与冻结策略 [W06]。
6. **开发阶段的策略拟合 [W07]。** 五折嵌套；策略接触真实标签之前，先用合成输入走通特征、训练、选择、报告全流程，并冻结入口、分析代码与列哈希。
7. **噪声对照（开发集）[W08]。** 三颗都做：单对象平移四个幅度、全对象平移四个幅度、重测两个幅度、扰动目标一支、全部零幅核对、正幅封存。零幅一支与原账本的装批要一致 [W09]。
8. **暴露 [W10]。** 历史普查、四项标志、两种命中键。不做重训、安慰剂与 T3。
9. **全开发集盲终拟合 [W11]。** 真实拟合之前先在替身标签上启动两次、两次输出摘要逐位相同 [W12]；中断与重启照已裁的五个条件。
10. **留出集 [W13]。** 十三项回执齐备、负责人批准之后，才在一台机器上构建同一批 243 段录制；无标签前向；先封存动作、参照、难度分等，之后接标签，只接一次。批准之前不列、不读确认集。

## 三 11-28 新加的、与这条线有关的

| 新增 | 对这条线的要求 | 状态 |
|---|---|---|
| 跨模型 θ 读法的修订（修订 02） | 要在首个正式 Wayformer 标签之前对外登记；负责人 10:51 原话“Wayformer 的开发集打分等修订登记完再做” | 草稿已写、待 GPT 一侧复审与负责人对确切字节签字（另一个审查会话的读数） |
| 单样本前向吞吐 | 与 MTR 的试训一并测；见第二节第 3 步 | 试训派发还没写，等 243 那一批的检查结果 |
| 位置方向性检查 | 对象是 AutoBot，排在 AutoBot 留出集揭示之前；结果也用来定 Wayformer 的装批 | 派发还没写 |
| “加强跨模型结论”与植入信号的设计 | 另一个审查会话 11:39 之后的工作，目录 cl698 至 cl703；我没有读 | 没查 |

## 四 不在这份计划里、但别漏的

- Wayformer 在 WOMD 上：计划只登记了 nuPlan，WOMD 要另行登记，并标明登记时已知哪些结果（计划范围段）。不对称方案里 Wayformer 两个数据集都训，这份登记还没有起草。
- 训练线的派发里有没有“训练结束后自动开始开发集打分”的步骤，另一个审查会话今天说没查到、也不等于没有。任何 Wayformer 打分派发发出之前先确认。

## 五 眼下可以并行推进、不需要等第三颗种子的

第二节第 1、2 步（两颗已停种子的终态与标签前验收里不需要三颗到齐的部分）；第 3 步的吞吐测量；31 槽版工具与开发集输入的状态清点；修订 02 的复审与登记。

## 六 读了什么、没读什么

读了：计划的范围段、第 1.1 节、第 2.4 节、第 3 节表、第 5 节全文、第 6 节、第 7 节。没读：计划第 1.2 节的大部分、第 1.3 节、第 2.1 至 2.3 节、文末签署表的大部分；训练线任务目录里的各份报告；31 槽工具的任何代码；cl698 至 cl703。所以第二节各步的细目不全，以计划原文为准。

```claims
W01 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
W02 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 325 | contains "本模型计划也须早于首个正式 Wayformer 标签"
W03 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 327 | contains "逐种子使用固定末 epoch"
W04 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 414 | contains "需签实际 train/eval batch"
W05 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 312 | contains "必须在查看任何 Wayformer 策略收益前锁定"
W06 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 327 | contains "三颗全部到齐才选阈值"
W07 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 328 | contains "以合成输入通过特征、训练、选择、报告全流程并冻结入口"
W08 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 257 | contains "三颗正式 checkpoint 均须完成 N1 四幅"
W09 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 276 | contains "各用本种子账本 batch、实际尾批、不跨窗、不加陪同行"
W10 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 329 | contains "Wayformer 自己的 7b 不等待 M_X、M_Y、placebo 或 T3"
W11 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 330 | contains "40 天不重开 dev 比较"
W12 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 365 | contains "先在替身标签上启动两次"
W13 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 331 | contains "批准前不列、不读 confirmation"
```
