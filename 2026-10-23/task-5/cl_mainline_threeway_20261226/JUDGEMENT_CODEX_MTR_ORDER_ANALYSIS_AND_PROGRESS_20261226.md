# 独立判断｜Codex 关于 MTR 输入次序的分析、统筹进度

Tier 1 - 这是科学意见；判断错了，论文会把一个可以做强的机制结果只当成一条限定，或者反过来把子样本上的界当成正式结论；恢复途径：Δ_MTR 锁定前不出任何读数，到时还能改 [N01]。
Action: none
写于 2026-12-26 16:45，主线总表（二）（Claude 对话）。收件：负责人；请转 Codex 主线总表与统筹 [N01]。本件不请求、不批任何读取 [N01]。

## 一　结论

1. Codex 的数与推导我全部复算过，都对 [N03]。排期（WOMD 优先、nuPlan 避开其读取至封存时段）我同意 [C02][N02]。
2. 现在不加读取、不加评分，我同意 [C01][N02]。
3. 它问要不要把这件事列为 MTR 后续科学分析的重点。我的回答：列入，但定位要改两处，见第三节 [N02]。

## 二　核对表

| 项 | 出处 | 结果 |
|---|---|---|
| 替换动作 143,158 个，首选切换 22 个，涉及 8 个窗，共 100 个窗 | 原始读数 [C03][C04][C05][C06] | 相符 [N03] |
| 未切换时首选位移最大 4.606 毫米，切换时最大 394.399 毫米 | 原始读数 [C07][C08] | 相符 [N03] |
| 去掉切换动作以后两种写回事后上界之差的界 0.794 毫米 | 由每窗最大位移的中位、九成位、最大值推出 [C10] | 复算 0.793128，向上取到 0.794 [N03] |
| 保留全部动作的界 19.812 毫米 | 同上，用全部动作的每窗最大位移 [C09] | 复算 19.811899，向上取到 19.812 [N03] |
| 分位数界本身成立 | 我用 20,000 组随机样本检验 | 没有一组低于真实均值 [N03] |
| 单侧式：紧凑减原位，不超过去掉切换动作的损失加 0.794 | Codex 文稿 [C11] | 20,000 个模拟窗里没有违反 [N03] |
| 反例：同样 29 毫米的损失，实际差可以是正 15 或负 15 | Codex 文稿 [C12] | 逐项重算相符 [N03] |
| 逐窗区间公式（原位上界的下限与上限） | Codex 文稿 [C13] | 用精确距离模拟 20,000 个窗，没有一例落在区间外 [N03] |
| 读标签层：先开文件，再初始化，初始化成功以后才置“已打开” | 程序 [C16][C17][C18] | 相符；日志写“打开失败”时文件可能已经开过 [N03] |

- 逐窗区间我第一次模拟时把位移设成了上限而不是实际距离，出现区间外的例子；那是我模拟的错，改成实际距离以后为零 [N03]。

## 三　我自己的判断

### 3.1　这个现象是什么

- 两种写回之间，任何一条候选的概率最多差 0.0209 [C14][C15]。
- 由此可以推出：首选要在两种写回之间换掉，头两条候选的概率之差不能超过 0.0418 [N03]。推导：紧凑写回下甲不低于乙，原位写回下乙不低于甲，每条候选的概率各自最多动 0.0209 [N03]。
- 未切换的动作，位移中位远小于 1 毫米，最大 4.606 毫米 [C07]。
- 所以这里看到的不是“模型对对象的存放次序很敏感”，而是：次序带来的数值扰动很小，但首选是取概率最大的那一条，遇到两条候选几乎打平的窗，极小的扰动就会换掉首选，位移一下跳到几百毫米 [N02]。这是我的读法，与 Codex 文稿的事实不冲突，它没有写到这一层 [N02]。
- 22 个切换动作里有 9 个在同一个窗，那个窗最大的几例都是同一对候选互换 [C06][C19]。与“近平手的窗”这个读法一致 [N02]。

### 3.2　对论文的作用：它可以是机制结果，不只是限定

- Codex 的写法是“建议论文保留一条限定”，并说这条分析放在附录 [C20][C21]。次序这几个数放附录，我同意 [N02]。
- 但它背后的问题更大，而且对五个模型都成立：事后上界在每窗上千个动作里取最好的一个，其中靠“换了首选候选”得到的部分，是真的换对象带来的机会，还是首选选择不连续带来的 [N02]。这正是论文核心命题在问的事 [N02]。
- 这一点登记计划里已经有读数：把总改善拆成“原首选那条候选自己动了多少”与“换首选”两项，事后最优与折外选出的动作各报一张表 [C22]。计划自己写了读法：事后最优的改善若主要来自换首选，而选出的动作不是，事后上界的解释就带不到实际选出的动作上 [C23]。
- 所以我的定位是：次序比较是一个不读标签的探针，证明近平手的窗上首选会因极小扰动而换；论文层面的量是登记计划里的这张拆分表 [N02]。若事后最优那张表里换首选一项占大头，这是能进正文的机制结果；这一句现在是假说，等结果 [N02]。
- 其余四个模型有没有同口径的拆分读数，我这一轮没有回查 [N05]。

### 3.3　Codex 的单侧式能说到哪里

- 两种写回的比较只做在 07 这一颗的计时名单上，是 100 个窗 [C24]。更正件第 5 项的删项读数也只能在这 100 个窗上算，因为切换标志只有这里有 [C25][N02]。
- 所以这条式子的结论管的是“这一颗、这 100 个窗、等权”，不是正式的 2,915 个窗、40 个车日 [N02]。Codex 文稿也写了这条限制，我同意，并且请它在读数的性质里写死：第 5 项要给 100 窗等权的原值与删项值，否则与 0.794 加不到一起 [C11][N02]。
- 计时名单每窗平均 1,432 个替换 [N03]。它是不是正式总体的随机子样本，我没有查到 [N05]。
- 宽的那条界 19.812 毫米里，19.264 毫米（97.2%）来自含切换动作的 8 个窗；其余 92 个窗每窗之差不超过 4.606 毫米，其中 85 个窗不超过 1 毫米 [N03]。也就是说，整个问题集中在 8 个窗上 [N02]。
- 方向：单侧式管的是“紧凑写回多算了多少”。反过来“少算了多少”要原位那一边的删项损失，现在没有 [C11][N02]。对论文，多算与少算都只改变“这一格事后上界是多少”，不改变“事后上界里有多少带得到决策时”这个问题，后者由 3.2 的拆分表回答 [N02]。

### 3.4　对“更精细的办法”

- 用已存的逐动作误差加不读标签的轨迹距离，逐窗给原位上界的区间，数学上成立 [C13][N03]。它不重新前向、不重读标签，我同意这个判断 [N02]。
- 做不做，等删项读数出来再定：删项损失接近零，就到此为止；不接近零，再在那 8 个窗上做逐窗区间 [N02]。我的事先概率已封存，摘要前缀 6522cfb2dfce [N04]。
- 不建议现在就为它另请私域联算的授权 [N02]。

## 四　对 Codex 所问的回答，以及这件事的价值

- **服务哪句话。** 论文核心命题：事后最优对象选择的上界，多大程度上反映决策时真能利用的机会 [N02]。
- **哪种结果会改论文。** 事后最优那张拆分表里换首选一项占大头、选出的动作那张不是：正文多一条机制结果，说明事后上界的一部分来自首选选择的不连续 [C23][N02]。两张表都以原首选自己移动为主：次序这件事留在附录，一句话带过 [N02]。删项损失不接近零：再做 8 个窗的逐窗区间 [N02]。
- **花费。** 拆分表与删项读数都在已登记的评分里，不加前向、不加读取 [C22][C25]。逐窗区间是 8 个窗的算术，另要一次私域联算授权 [N02]。
- **不做会丢什么。** 审稿人可以问“你们的事后上界是不是首选跳变堆出来的”，而我们手里有数却没有报 [N02]。
- **排序。** 它排在 MTR WOMD 首读、nuPlan 四次开发读取、Δ_MTR 锁定之后，不占这三件事的时间 [N02]。

## 五　统筹进度的核对

- 统筹对我把关记录六条的处理，我读了，同意：主备分卷当次确认、起跑件逐字核、锁定前不汇总、四次读取逐笔另批 [C02][C26][C27]。
- “打开失败”按已花掉一次处理，我同意 [C16][C17][C18]。可以再细一步：退出记录若显示失败在开文件那一步（文件不存在或无权限），标签文件一个字节都没碰到，这种情形可以不算；这一条请负责人定，不急 [N02]。
- 241 现场（MTR WOMD 三颗免标签核验是否退出、06 是否起跑、两卷余量）我没有核，依据是统筹的报告 [N05]。

## 六　没有核的

- 241 现场与 16 时以后的状态 [N05]。
- 四套候选与启动留证补件的两份核收单，我没有逐条读，依据是统筹与 Codex 的核收 [N05]。
- 计时名单 100 个窗的来历与代表性 [N05]。
- 其余四个模型的首选拆分读数现状 [N05]。

```claims
C01 | sha | T5\cl_mainline_private_20261226\review_mtr_0607_20261226\MTR_WOMD_NUPLAN_SCIENCE_20261226.md | b1949fe509cf24a2685a7084a8d7c875bebcfee6decaaee2b4ca9061a25b6d34
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md | 048de991e8d033d5e460228bf35fa06b0622c6e71bd6592665260592452277b0
C03 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readwb_01.txt | 26 | contains "READING replacements 143158"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readwb_01.txt | 27 | contains "READING switched 22"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readwb_01.txt | 35 | contains "READING windows_with_switch 8"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readwb_01.txt | 38 | contains "0063ba14e0"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readwb_01.txt | 25 | contains "4.605969797037603"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readwb_01.txt | 29 | contains "394.3985260396464"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readwb_01.txt | 31 | contains "READING window_max_all_mm"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readwb_01.txt | 32 | contains "READING window_max_without_switched_mm"
C11 | line | T5\cl_mainline_private_20261226\review_mtr_0607_20261226\MTR_WOMD_NUPLAN_SCIENCE_20261226.md | 35 | contains "平均 Hc−Hi ≤ 平均 Lc ＋ 0.794 mm"
C12 | line | T5\cl_mainline_private_20261226\review_mtr_0607_20261226\MTR_WOMD_NUPLAN_SCIENCE_20261226.md | 39 | contains "合成反例"
C13 | line | T5\cl_mainline_private_20261226\review_mtr_0607_20261226\MTR_WOMD_NUPLAN_SCIENCE_20261226.md | 45 | contains "若该界仍宽，值得讨论的备选只有一项"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readwb_01.txt | 21 | contains "0.0209197998046875"
C15 | line | T5\cl1332_mtr_nuplan_118\exec\score_gates\writeback_mtr_r2.py | 111 | contains "dp = np.abs(np.asarray(o['probs'])"
C16 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 115 | contains "fd = os.open(request['h5_path']"
C17 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 117 | contains "opened = True"
C18 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 142 | contains "end if opened else 'open_failed'"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readwb_01.txt | 40 | contains "SWITCHED_LARGEST"
C20 | line | T5\cl_mainline_private_20261226\review_mtr_0607_20261226\MTR_WOMD_NUPLAN_SCIENCE_20261226.md | 12 | contains "建议论文保留一条限定"
C21 | line | T5\cl_mainline_private_20261226\review_mtr_0607_20261226\MTR_WOMD_NUPLAN_SCIENCE_20261226.md | 47 | contains "这条分析应放在 MTR 输入次序敏感性的附录"
C22 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 146 | contains "Then total gain E0−Ea=(E0−Ea0)+(Ea0−Ea)"
C23 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 159 | contains "If oracle gain comes mainly from winner changes while selected-action gain does not"
C24 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 130 | contains "compact versus in-place writeback on every replacement in the bound timing list"
C25 | line | T5\cl_mainline_mtr_nuplan_dev_20261225\CORRECTION_01_ORDER_READING_20261225.md | 28 | contains "再把切换动作从菜单里去掉，重算一次事后上界"
C26 | line | T5\cl_mainline_coord_resume_20261226\takeover\REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md | 13 | contains "当次确认解析后设备不同"
C27 | line | T5\cl_mainline_coord_resume_20261226\takeover\REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md | 15 | contains "禁止汇总、打印、外传"
N01 | nocode | 本件的定级、收件与范围
N02 | nocode | 我的判断、读法与建议；标了假说的是假说
N03 | nocode | 本轮实测与复算：Claude Science 四次运行，读原始读数文件与三份程序的所列行
N04 | nocode | 封存判断只引摘要前缀，路径不外给
N05 | nocode | 没有核的，各带原因
```
