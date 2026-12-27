# 裁定记录 CL1108：MTR nuPlan 种子 06 先往下走；更正我 20:04 的答复

Tier 1 - 判错的代价：06 的读数越过已签字登记的顺序，这一格的盲读就不成立。恢复途径：本件不放行任何读标签的动作，读之前还有单独的放行件 [N01]。
Action: none

写于 2026-12-13 20:16，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：负责人；MTR nuPlan 执行会话（第 5 节）。
本件服务的论文句：MTR 在 nuPlan 上的复现读数（次要复现，三颗种子）[N01]。

## 0 统筹的错

- **我 20:04 说“MTR 的复现登记还不存在，现在没有可违反的登记”，这句是错的** [N01]。登记 12-03 就写好并由负责人签了字，nuPlan 和 WOMD 各一份签字 [C01][C02][C03]。我今天上午的排程记录里也写了“不存在，我写”，同样是错的 [N01]。原因：我没有去找这份文件，照着交接时的印象写 [N01]。
- **负责人 20:12 的裁定是在这句错话的基础上作的** [N01]。所以本件把裁定按已签字的登记重新界定范围（第 2 节），请负责人知悉 [N01]。
- 我 20:04 还说“12-29 前 07、08 没做完就按单颗种子写”。登记不允许这样写，见第 2 节 [N01]。

## 1 负责人的话

2026-12-13 20:12:42，主会话，接在主会话转述我答复的那条帖子之后：「行，那就06先往下走。」[N02]

## 2 已签字的登记怎么限定“06 先走”

- **阈值必须三颗种子。** Delta_MTR 是三颗登记种子正式账本原生误差均值的 1%，要在算出或看到任何策略增益之前锁定 [C04][C08]。
- **不许用单颗或两颗种子代替**，也不许为补缺再开一次标签 [C05]。
- **阈值没锁之前，策略的计算和查看都不许做** [C06]。
- **单颗种子能做的：** 它自己的原生误差、数值检查、不依赖阈值的逐模型描述；它不能补齐三颗的阈值，也不能满足要求三颗的读数 [C07]。
- **三颗齐了才做的：** 阈值锁定、各自的嵌套拟合、对照、θ、迁移、噪声判读 [C09]。

所以“06 先走”的范围是：

| 可以现在走 | 必须等 07、08 的原生误差 |
|---|---|
| 06 的打分放行（读标签，另出放行件，负责人签字）[N01] | 阈值锁定 [C04] |
| 06 的可用性判定和原生误差 [C07] | 第一轮策略、θ1 到 θ4、正对照 [C06][C09] |
| 06 逐动作误差的存储（正式与证书两套）[N01] | 盲拟合、7b、留出 [C09] |
| 不读标签的整条链预演（合成标签）[N01] | |

- **打分能否逐颗种子分开做，我没有核完** [N01]。登记写的是“一颗已放行的可用检查点可以支撑它自己的原生误差”[C07]，但读标签的次序条款在 Wayformer 计划第 5 节，我还没有重读；出打分放行件之前读 [N01]。
- **要想提前看 06 的策略结果，只有改登记这一条路**：改已签字的阈值定义，要 GPT 一侧复核和负责人重新签字 [N01]。**我不建议改** [N01]。理由：最终读数无论如何要三颗；提前看 06 的策略结果不缩短任何期限，只多一处要披露的改动；工程上的好处用合成标签的预演就能拿到 [N01]。

## 3 12-29 前凑不齐三颗时怎么写

登记的写法：阈值标为“不可得”并写明缺哪一项；原生误差、可用性判定、不依赖阈值的逐模型数值照报；依赖阈值的判读句全部标为不可得；要求三颗的拟合写“未完成”，不写“未通过”[C05][C06][N01]。不是“按单颗种子写结论”[N01]。

## 4 06 从现在到打分的每一步

| 步 | 谁做 | 用什么 | 最早 |
|---|---|---|---|
| 1 打分放行的请求包：程序摘要、主机、读标签次数、验收计划 | MTR nuPlan 执行会话 | 只在电脑上 | 12-14 |
| 2 我读 Wayformer 计划第 5 节和打分程序，写走查件和证据清单 | 科研（8） | 只在电脑上 | 收到第 1 步后半天 [N01] |
| 3 放行件送 GPT 一侧复核，负责人签字 | 负责人转交 | 无 | 12-15 [N01] |
| 4 06 打分：可用性判定、正式账本、证书账本 | 执行会话 | CPU，主机由请求包写明 [N01] | 12-15 到 12-16 [N01] |
| 5 整条链的合成标签预演（盲拟合、施加、接标签），用 06 真实的无标签账本 | 执行会话 | CPU，不占卡 [N01] | 可与 1 到 4 并行 [N01] |

06 的正式账本、证书账本、六本噪声账本已做完（执行方报告，结项报告我还没有把关）[N01]。执行方自己列的未做项里有“开发集整程彩排”[C10]。时间都是我的估计 [N01]。

## 5 给 MTR nuPlan 执行会话

次序排在 08 续训准备之后；08 的准备在等负责人答复时可以先做这里的 [N01]。只在电脑上准备，不连服务器，交付后停下 [N01]。

1. **06 打分放行的请求包。** 我要的性质：只读 06 一颗；读标签的次数和次序与已签登记及 Wayformer 计划第 5 节一致，逐条给出处；正式打分及其回执先于证书打分；只存登记允许的逐动作标量，不存未来坐标；**任何策略增益都不计算、不打印**；读后任何一步失败不多耗一次读取 [C04][C06][N01]。每条性质请配一个必须失败的情形 [N01]。
2. **合成标签整链预演的方案。** 用 06 真实的无标签账本和合成标签，从盲拟合到接标签走一遍，丢弃式目录，由正式运行的启动器启动，全程不出现真实标签路径 [N01]。请列出要跑的脚本（路径和摘要）、主机和目录，我据此出放行 [N01]。阈值在预演里用合成值，并在产物里标明不是 Delta_MTR [N01]。
3. 第 0 步：我上面每条理由若有文件或原始输出与之相反，指出并停下 [N01]。

## 6 07 训完后那条链怎么压

- **现状的账：** 两张 4090、证书 8 进程时，三颗种子的开发集前向在最后一颗训完后约 8 到 10 小时做完，接标签再晚 2.1 到 6.3 天（执行方 12-12 的估算）[C11][C12]。07 若 12-20 到 12-22 训完，接标签落在 12-22 到 12-29 之间，慢的一端压线 [N01]。08 因为让卡，也会到 12-20 前后才训完 [N01]。
- **压的办法** [N01]：
  1. 06 的打分和整链预演现在做，工程问题不留到 12-20 以后。
  2. 三颗种子的打分放行件一次写好，07、08 只填检查点身份，训完不等把关。
  3. 07、08 训完当天各占 118 一张卡并行做前向；12-19 起请 DenseTNT 噪声在分片边界让出两张卡。
  4. 留出集的证书账本要不要做，登记留到 7b 定；不做可省一天以上。这是科学范围的决定，到 7b 时请负责人定。
  5. 仍然来不及时按第 3 节的写法报，不改登记。
- **我没有做的：** 没有按今天的情况重跑执行方的估算脚本；2.1 到 6.3 天里各步各占多少，我没有拆 [N01]。

## 7 读了什么，没读什么

- 读了：已签登记第 1 到 148 行、第 161 到 258 行、第 355 到 431 行；两份签字记录全文；MTR 设计页里阈值的三行；执行方 12-12 的准备项交付正文；估算输出全文 [N01]。
- 没读：已签登记的 WOMD 附录（第 259 到 354 行）；Wayformer 计划第 5 节；打分程序；最终复核记录 [N01]。

```access
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
```

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C02 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_A_NUPLAN.md | 8 | contains "291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"
C03 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_B_WOMD.md | 8 | contains "The owner signs Annex W"
C04 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 167 | contains "calculate and lock that scale before computing or seeing any formal or certificate policy gain"
C05 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 169 | contains "Do not replace it with the mean of two passing seeds, a single-seed value"
C06 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 177 | contains "It remains behind that lock"
C07 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 257 | contains "Its usability alone cannot supply missing native inputs for the three-fit scale"
C08 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 287 | contains "0.01 times the mean over MTR's three registered seeds"
C09 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 365 | contains "Three eligible development systems"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\DELIVERY_CL1017_20_PREP_ITEMS_20261212.md | 53 | contains "开发集整程彩排"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_05_out.txt | 10 | contains "118 two 4090, certificate 8 processes"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_05_out.txt | 12 | contains "slow: MTR08 trained 12-18 12:19, MTR07 trained 12-20 00:11"
N01 | nocode | 统筹的判断、建议、估计、要求、未核说明与对执行方报告的转述
N02 | nocode | 负责人原话，抄自 2026-12-13T12:12:55Z 的跨会话通知中服务器附带的引用；通知本身不在 T5 内
```
