# 派发 CL1025：Wayformer nuPlan 第一轮拟合之后的三段，现在就写、就演练（D2、暴露普查的核对、盲终拟合替身）；都不用卡，都不读真值

Tier 1 - 判错的代价：拟合退出以后这条主线停下来现写程序，留出读数往后拖；恢复途径：本件只放行无标签的程序编写与替身演练，改了可以重演，不动标签表、正式打分表和留出数据 [N01]。
Action: run ssh_log.py [C02]

写于 2026-12-12 19:05，会话「科研（8）」（统筹，接替科研（7）），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。本件取代同目录没有发出的前两稿 `DISPATCH_CL1025_WF_NUPLAN_POSTFIT_THREE_SEGMENTS.md` 与 `DISPATCH_CL1025_WF_NUPLAN_POSTFIT_THREE_SEGMENTS_r2.md`：两稿过门被拒，只差标注，实质没有改 [N01]。
收件：交付 `T5\wayformer_posttraining_ports\policy31\cl1015_convert\REPORT_CL1015_WF31_CONVERT_r2.md` 的会话（Wayformer nuPlan 执行）[C01]。你在放行 CL1019 下对拟合的看守照旧，本件不改拟合的任何东西 [N01]。

- **转发即可执行。** 本件不含读真值、占卡、读留出的任何授权 [N01]。
- **支撑的论文句：** Wayformer 次要复现在留出集上的那一次读，主终点是 N6 − C-med [C33]。
- **允许用子代理和工作流：** 代理的结论要由保存下来的脚本重新推出，才能写进交付；交付附代理工具调用的范围记录 [N01]。
- **检查纪律 v4：** `T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md`，从 `---` 一行读到末尾 [C30]。

## 0 第 0 步

- 本件旁边要有 CLAIMS 文件，末行是 RESULT: PASS，记录的摘要等于你收到的字节；否则停下 [N01]。
- 下面三条是我的判断。有文件或原始输出与之矛盾的，指出来（文件与行）：
  1. **D2 要在拟合产物之外再开一次开发标签表。** AutoBot 的 D2 程序是自己打开标签表重算日级量的 [C35]。如果 Wayformer 的拟合产物里其实留了日级表，D2 就不用再读，请告诉我 [N01]。
  2. **Wayformer 的训练名单与 AutoBot 是同一批录制**，计划是这样写的 [C12]。
  3. **三段都不需要 GPU** [N01]。

## 1 先后

| 次序 | 段 | 什么时候要 |
|---|---|---|
| 1 | 甲 D2 的 A 段（替身演练）与 B 段输入清单 | 拟合退出之前。主聊天转述拟合最早 12-13 07:30 退出，我没有核 [N01] |
| 2 | 丙 盲终拟合替身 | 甲之后 [N01] |
| 3 | 乙 暴露普查的两项核对 | 与丙并行或其后，不占 241 [N01] |
| 4 | 丁 L 切点的搜查 | 最后，可以晚 [N01] |

三段可以分开交，先好先交 [N01]。

## 2 甲：D2（倒排表第 3 项 [C29]）

- **登记：** D2 在训练后、7b 前完成并审定 [C04]。
- **底本：** `T5\cl966_heldout7b_d2_dev_dependence\exec\code`，整包清单 [C09]。
- **本件只做 A 段：** 移植到 Wayformer，在替身标签表上演练。B 段是真读一次标签表，要设计页、走查、证据清单和负责人签字，由我来备；A 段交付后我就写 [N01]。

要成立的性质（核对办法由你定，写进验收计划）：

| 性质 | 保护什么 | 必须失败的情形 [C40] |
|---|---|---|
| D-1 重算的日级量与策略报告对账，在登记容差内才写日级表。底本的容差在启动脚本里 [C06] | 读一次拿到的确实是 θ 的分解 [N02] | 替身表上改一个车日的权重 [N02] |
| D-2 Δ 取自 Δ_WF 锁定件 [C11]，由程序读，不手抄。底本同一行写死的是 AutoBot 的 Δ [C06] | 留出读法用的是 Wayformer 自己的 Δ [N02] | 传入底本那个值时被判出 [N02] |
| D-3 所有路径指向 Wayformer 的拟合产物。底本写死了 AutoBot 的目录 [C07] | 不读到别的模型的动作表 [N02] | 任一路径仍指向 AutoBot 目录时拒绝 [N02] |
| D-4 动作身份按 31 槽重建 | 配对不错位 [N02] | 换一个槽位编号 [N02] |
| D-5 输出目录已存在就拒绝，底本已有 [C08] | 不会悄悄读第二次 [N02] | 对已有目录再起一次 [N02] |
| D-6 日等权这一层要有一条能失败的检查。AutoBot 那次原变体不可判，改在车日这一层 [C10] | 日等权没有做错 [N02] | 车日按窗口数加权 [N02] |

另交两样 [N01]：
- **B 段输入清单：** 每项写路径和摘要；拟合退出后才有的，写“待拟合退出”和写出它的代码行。
- **标签入口对 D2 这个用途要什么：** 预留、授权、解锁各一句，带文件与行。

拟合的 EXIT.json 返回码为 0 之后，你可以不等我，把 own 模式的动作表、选择表、策略报告的路径、大小、摘要填进 B 段输入清单。只列，不打开内容 [N01]。

## 3 乙：暴露普查（倒排表第 4 项）

我读到的事实：
- AutoBot 的留出普查是在 7b 签署之后做的 [C14]，窗口全集取自受保护构建的属性文件 [C13]。
- 它的开发侧正对照：训练锚点 69,149 个，开发锚点 2,915 个 [C15]。
- 普查用的 m0 是 564 段录制 [C16]。

所以 7b 之前能做的是核对，不是重跑：

| 性质 | 保护什么 | 必须失败的情形 [C40] |
|---|---|---|
| E-1 Wayformer 三颗实际训练用的录制集合，与普查用的 m0 逐项相同 | 训练侧普查可以沿用 [N02] | 名单里换掉一段录制 [N02] |
| E-2 Wayformer 的开发窗口全集，与普查开发侧用的窗口逐项相同 | 开发侧产物可以沿用 [N02] | 去掉一个窗口 [N02] |
| E-3 两条都成立时，开发侧普查产物按摘要绑定，不重跑；任一条不成立就列出差异停下 | 不在不同的名单上沿用结论 [N02] | 无 [N02] |

- **留出普查现在不跑。** 请列出普查副本 [C17] 对 Wayformer 留出窗口需要哪些输入（字段、来源、哪一步产生），供 7b 用 [N01]。
- **名单从哪里取：** 先用 PC 上的训练记录 `T5\cl471_wayformer_training`。PC 上不够时，把要读的 142 路径告诉我，我补访问范围；本件不放行 142 [N01]。

## 4 丙：盲终拟合替身（倒排表第 5 项）

- **登记：** 40 天不重开开发集比较 [C21]。
- **底本：** MTR 线的 31 槽移植 r3 [C18]。它相对 CL449 只换了四处 [C19]。CL449 的回报见 [C36]。
- **要当心的一处：** MTR 版的模型输出特征是“64 条里取 6 条”的做法 [C20]。Wayformer 原生就是六模态 [C22]。照搬就错。Wayformer 的 F0 定义在冻结计划哪一行，我没有读到；请你按计划原文定，交付里给行号 [N01]。

| 性质 | 保护什么 | 必须失败的情形 [C40] |
|---|---|---|
| B-1 差异清单之外的文件，逐字节等于 CL449 已部署的版本 | 已审过的拟合不被改动 [N02] | 底本摘要不符 [N02] |
| B-2 无标签输入读 Wayformer 的账本、历史缓存索引、31 槽特征表；三方的窗口、槽位、候选、动作次序一致 | 配对不错位 [N02] | 换一个候选；把 MTR 的账本当输入 [N02] |
| B-3 模型输出特征按 Wayformer 计划取值 | 特征定义 [N02] | 用 MTR 版的取法 [N02] |
| B-4 完整入口（监督、工人、封存、回执）用替身标签跑两遍，封存摘要相同 | 能真跑，且可重复 [N02] | 绑定文件改一个摘要 [N02] |
| B-5 没有放行件时不构造真值读取器；正式身份没填全时拒绝 | 真值只在放行后打开 [N02] | 身份表留空 [N02] |

- **再要一组数：** 用 Wayformer 真实的无标签输入（2,915 窗，三颗）配替身标签，在 241 的 CPU 上每颗跑一遍完整入口，报墙钟用时和内存峰值 [N01]。
  - 用途：定正式盲终拟合放 CPU 还是放卡。241 GPU1 排得很满，CPU 上用时可以接受就不占卡 [N01]。
  - 数字拿到我再定，这里不写门槛 [N01]。
  - 替身在哪种设备上通过，正式就绑哪种设备；换设备要重演 [N01]。

## 5 丁：L 切点（可以晚做）

- 套用入口的底本把 26、52 写死在程序里 [C23]。计划要求留出表用 Wayformer 的开发切点 [C24]。
- Wayformer 的开发切点是 19、44，三档 655、636、624 窗 [C25][C26]。用 26、52 分，三档是 851、548、516 [C27]。
- MTR 线已经在它的套用入口里改了 [C37]，差异文件见 [C28]。
- **现在只要一件事：** 在你这次移植的全部文件里（所有文件类型）搜这两个常数，列出命中 [N01]。
- 套用入口本身的移植排在三段之后。到时的性质是：切点由程序从切点文件读；必须失败的情形是用 26、52 时三档窗数对不上 [C41]。

## 6 卡与主机

- **241 GPU1：** 拟合退出后由 Wayformer WOMD 的等待程序接手 [C34]。那是别的线，不要碰。GPU0 归多对象线 [N01]。
- **241 CPU：** nice 19，不超过 4 线程，三颗串行。开跑前读一次负载和可用内存记下；写盘前看 /home 的可用空间 [N01]。
- **241 上的读写范围：** 见文末 access 块。Wayformer 正式账本、特征表、缓存索引的路径我没有逐个查。请在第 1 步从本线已有记录里列出（路径、摘要）；它们是无标签输入，列出后就可以读，不用等我 [N01]。
- 标签表、正式打分表、fits 里的内容不在可读之列 [N01]。

## 7 科学约束（不可改）

1. 不读开发集真值、标签表、正式打分表；不读留出、confirmation、sealed；不列留出清单 [N03]。
2. 登记的量、容差、种子、切点算法不改 [N03]。
3. 底本的数值运算不改。移植中碰到数值运算的地方，在差异清单里单列 [N03]。

## 8 验收计划与交付

- **验收计划：** 上面每条性质一行，写核对脚本（路径、摘要）、期望值及出处、一个必须过的例子、一个必须失败的单字段改动 [N04]。计划的摘要记在第一次运行之前。可以加至多三行“没列出的性质”，各写它防的是什么损失 [N01]。
- **交付位置：** `T5\wayformer_posttraining_ports\policy31\cl1025_postfit\` [N01]。
- **每份交付**带 claims 块并通过 commit_gate。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。
- 交付后停下 [N01]。

## 9 授权

- **工程问题自行处理**，事后记录。你自己的工具或替身环境出的毛病，按纪律自行修好重跑，保留各版 [N01]。
- **只读脚本：** 在 access 块的范围内可以新写只读脚本，摘要记在运行之前，交付里列出 [N01]。
- 先看 nvidia-smi；不动别人的进程；不用 sudo [N01]。
- 拿不准是否碰到停止类，就停下来问 [N01]。

## 10 我没有读全的

- D2 底本的三个程序文件：只看了入参、常数行和启动脚本全文 [N01]。
- CL449 的回报与代码、MTR r3 的差异文件：没有读 [N01]。
- AutoBot 普查回报：只读了筛出的行 [N01]。
- 冻结计划：只读了筛出的行；暴露设计与留出登记的原文没有重读 [N01]。

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，不是取代关系

```access
READ   | pc  | T5\cl1025_wf_nuplan_postfit_three_segments
READ   | pc  | T5\cl966_heldout7b_d2_dev_dependence
READ   | pc  | T5\cl449_heldout_blind_fit_entry
READ   | pc  | T5\cl965_heldout7b_apply_entry
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec\mtr_blindfit_20261212
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212
READ   | pc  | T5\cl999_heldout_protected_build_prep\exec_build\cl999e
READ   | pc  | T5\cl443_wayformer_plan_v0_3\out
READ   | pc  | T5\cl1001_wayformer_s07_s08_f3_scoring_prep
READ   | pc  | T5\cl471_wayformer_training
READ   | pc  | T5\cl704_wayformer_line_roadmap
READ   | pc  | T5\cl1019_wf31_fit_release
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\wayformer_posttraining_ports
WRITE  | pc  | T5\wayformer_posttraining_ports\policy31\cl1025_postfit
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015
READ   | 241 | /home/thsxw/cl788/full01_20261130_s05/full/cache
READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_fit_cl1019_a01
CHECK  | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/fits
WRITE  | 241 | /home/thsxw/cl788/wayformer_nuplan_postfit_cl1025
FORBID | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/labels
FORBID | 142 | *
FORBID | 243 | *
FORBID | 118 | *
```

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1015_convert\REPORT_CL1015_WF31_CONVERT_r2.md | d39631652ba1587a22698593348757c8dff561ccfefeaf9b48c80e9e730fa635
C02 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C04 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 77 | contains "训练后、7b 前完成并审定"
C06 | line | T5\cl966_heldout7b_d2_dev_dependence\exec\code\run_d2.sh | 39 | contains "--delta 3.1852250056378315 --tol 1e-9"
C07 | line | T5\cl966_heldout7b_d2_dev_dependence\exec\code\run_d2.sh | 12 | contains "policy_real_cl231/runs/own/actions"
C08 | line | T5\cl966_heldout7b_d2_dev_dependence\exec\code\run_d2.sh | 32 | contains "refused: $OUT exists"
C09 | sha | T5\cl966_heldout7b_d2_dev_dependence\exec\code\SHA256SUMS.bundle | eaaaaaf0c643cbc6e1759814baabd541a77cd1c221a905cec656ae8f51017caf
C10 | line | T5\cl966_heldout7b_d2_dev_dependence\SUPPLEMENT_02_CL966_STEP2_SEGMENT_B.md | 15 | contains "应失败情形上移一层"
C11 | sha | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\DELIVERY_CL1001_DELTA_WF_LOCK_r3.md | f308c6365e7bb822eba09fa673de367a6de80775c03d6e5ab63bb64c284581cb
C12 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 231 | contains "m0 用 Wayformer 实际训练名单"
C13 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\REPORT_CL999E.md | 31 | contains "窗口取 4817 个留出窗口"
C14 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\REPORT_CL999E.md | 32 | contains "7b 签署批准的摘要"
C15 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\REPORT_CL999E.md | 46 | contains "训练锚点 69149，开发锚点 2915"
C16 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\REPORT_CL999E.md | 74 | contains "P1 索引 m0 的录制 564 个"
C17 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\code\ho7b_db_anchor_census.py | e951c6d7275befed28f0ac5007d6760c2ed7a7d46c69ab80010dba29cd6b6cfb
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_blindfit_20261212\r3\SHA256SUMS.txt | 681dc7efcd35c90aea42c31207939f7e771e13d79e33d2f13ad8bd14cc2e5eb9
C19 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_blindfit_20261212\ACCEPTANCE_PLAN_BLINDFIT_MTR.md | 5 | contains "只换四处"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_blindfit_20261212\ACCEPTANCE_PLAN_BLINDFIT_MTR.md | 10 | contains "64 条里最大减次大"
C21 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 330 | contains "40 天不重开 dev 比较"
C22 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 110 | contains "用本系统六模态算"
C23 | line | T5\cl965_heldout7b_apply_entry\exec\actions.py | 91 | contains "np.searchsorted([26, 52], excess"
C24 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 199 | contains "Wayformer 开发切点"
C25 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\l_contract.py | 2 | contains "CUTS=(19, 44)"
C26 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\l_contract.py | 3 | contains "COUNTS=(655, 636, 624)"
C27 | line | T5\cl1021_handoff_keyan_8\LEDGER_SNAPSHOT_20261211_1530_20261212_1739.txt | 15 | contains "851/548/516"
C28 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\DIFF_vs_cl965.diff | ab44d79fa1d8fa8c630a3a5d07163351d6cdb7a187c3aebd6d6909a36c44ecf8
C29 | line | T5\cl704_wayformer_line_roadmap\WAYFORMER_NUPLAN_SERVER_CHECKLIST_TO_20261229.md | 25 | contains "D2 日级依赖检查与审定"
C30 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C33 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 160 | contains "主终点"
C34 | line | T5\cl1021_handoff_keyan_8\HANDOFF_CL1021_KEYAN_8.md | 86 | contains "P7 第一段挂在第一版等待程序"
C35 | line | T5\cl966_heldout7b_d2_dev_dependence\exec\code\d2_dayseries.py | 105 | contains "LB.open_label_table(a.labels, a.features"
C36 | sha | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 1a9b2dba1f995b681dda8bb07ec7a00fd932aa25e65a45697128e4e096e36085
C37 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\DELIVERY_CL1017_20_PREP_ITEMS_20261212.md | 10 | contains "改成了 19 / 44"
C40 | plan | CL1025.D-1:D-6.E-1:E-3.B-1:B-5
C41 | plan | CL1025.L-cuts
N04 | nonacceptance | 此句描述验收计划的格式要求
N01 | nocode | 统筹的安排、要求、判断与未读清单
N02 | nocode | 验收性质与应失败情形，由执行方的验收计划落实
N03 | nocode | 科学约束：对执行方的要求
```
