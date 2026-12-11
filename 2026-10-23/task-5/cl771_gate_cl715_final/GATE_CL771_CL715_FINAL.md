# CL771 把关：CL715 最终报告（AutoBot 开发集装批检查），以及报告留给负责人的三件事的决定

级别 1 - 写错的代价是两颗没过读法 CL716 那条线的种子被当成过了线来读，或两颗本可用的种子被丢掉，论文里“读数不受装批影响”一句的范围写错；恢复途径是两份账本、已存评分与本机副本都在，可重算，负责人裁定之前没有任何东西冻结。
Action: none
写于 2026-11-29 19:26，审查方（读交接 CL769 [G03] 的新审查会话），skills 发布 `T5\cl635_skills_release_active`。输入：最终报告 [G01] 与 SHA 清单 [G02]、交接第 2 节列的原件。写入目标：本文件；重算脚本与输出 [G04][G05]。下游：负责人裁定第 3 节；之后我写裁定记录发给交付 [G01] 的执行会话。可能的花费：无。

## 0 服务的句子

论文 AutoBot 方法部分：“开发集上每个登记读数在正式装批（批 128）与逐动作单行前向之间的差有上限 b，相对 0 与 Δ 的读法不变；可替换窗口里日等权 99.29%–99.43% 的窗口，最佳动作在两种装批下必然相同。”本次把关决定这句能不能写、范围写到哪里，以及种子 20261006、20261008 能否进入它。

## 1 结论

- **接受交付 [G01]。** 清单 158 行在设备上 `sha256sum -c` 全部 OK；五份计划与脚本摘要（24 行）与首次运行前的记录相同，没有运行后改检查脚本；K3 的 27 行与三系统 8 行我用本机副本重算全部相符 [G04][G05]；跨种子九个已存值都取自裁定点名的三份本机表。
- **报告要更正两处，都不改变任何读法：**
  1. 第 1 节第 5 条写“离 0 或 Δ 最近的一端是种子 20261006 的 θ2，52 倍 b” [G12]。不对：最近的是种子 20261008 的 U(R_swap)，带上端 0.06203，b 为 0.0030，约 20.7 倍 b [G13][G05]。
  2. 范围补一句：策略类读数（U(H_cv)、U(G_direct)、U(P_del)、θ1–θ4）的 b 是在“各窗选中的动作取已存值”下算的 [G18]。策略特征不读账本 [G36]，但 G_direct、P_del 的拟合目标与 H_cv 的阈值来自正式账本上的已存收益；换成单行前向账本重拟合，选择是否会变，没有测（测要新的标签访问）。H 与 U(R_swap) 不受影响：取最大与取均值对逐动作的变化都是 1-Lipschitz。这是读法 CL716 第 2 节没写到的地方，属审查方一侧，执行方照读法算是对的。
- **三件事的决定见第 3 节**，另有一条给 Wayformer 与 MTR 两条线的建议（第 3.4 节）。

## 2 核对表

| # | 项 | 源 | 结果 |
|---|---|---|---|
| 1 | 交付文件摘要 | 设备重算 [G01][G02]；清单 `sha256sum -c` | 相符；158 行 OK，首行说明被判为格式不符 |
| 2 | 计划摘要先于首次运行，脚本没改 | 五份 `plan_and_script_shas_before_*.txt` 对现文件 `sha256sum -c` | 24 行全过；增补 02 记于 21:04:08，K0b 输出 21:11:50 |
| 3 | 已登记的换批检查本身 | CODE_FREEZE_CL286 闸 R [G10] | 三颗各 1,647,996 行原始输入内容，Top-1 不同 0，最大 0.349 mm，按登记通过 |
| 4 | “不进入科学判读”出自哪里 | Stage 2 修订 A4 [G08]；v0.70 §4 [G09]；读法 CL716 [G06][G07]；负责人 15:26 确认读法 [G32] | A4 与 v0.70 管的是已登记的检查，它已过 [G08][G10]；把同一条线推广到“全部动作、对照单行前向”并写“不进入科学判读”的是读法 CL716，负责人确认过 [G06][G32]。v0.70 的原话是“先修工程，不作科学判断” [G09] |
| 5 | K0b：两个翻转的原因 | s19、s22b 的原始 JSON [G33][G34] | 20261006 动作 215：正式边距 2.98e-8、单行 0 [G33]；20261008 动作 495：正式边距 0、单行 2.98e-8 [G34]；两者都“可及”，同序号轨迹差 ≤ 0.004 mm，e 为 224.31 与 236.22 mm [G33][G34] |
| 6 | “可及”的推导与代码 | cl715_b_top1diff.py [G19] | 翻转要求 \|dp[t_n]\|+\|dp[t_f]\| ≥ 边距，故边距 ≤ 2×概率最大差是必要条件；代码与此一致；存的 Top-1 与“取最大、并列取序号小”的重算不一致 0 |
| 7 | 动作序号与批内位置 | 报告第 6 节 | 128+87=215，3×128+111=495，均相符 |
| 8 | K1 与 B 的计数衔接 | 报告第 5、7 节 | >0.01 mm：12,682+1、29,169+1；>0.1 mm：2+1；即翻转动作计入 K1 |
| 9 | K5 分组之和 | 报告第 7 节 | 1,524,864+164,058、11,913+1,677,009、2,915+38,011+1,647,996 都等于 1,688,922；1,524,864/128=11,913 |
| 10 | K3 已存点值与带 | 本机 P7 [G27] 与三份 T1_B1（摘要前缀与报告第 9 节的 241 摘要相同）[G04] | 27 行全部相符（容差 6e-6） |
| 11 | K3 放宽与读法 | 同上，Δ=3.18523 mm 取自 P7 `delta_mm` [G05] | 放宽算术与两列“不变”全部相符 |
| 12 | K3 b 的数值本身 | 241 上 per_window.npz | 执行方读数，本机没有账本，未重算；定义由 REPRO（九个点值由已存逐动作收益重现，相对 1e-9）间接核过 |
| 13 | Δ 本身随装批的变化 | 推导 | Δ=0.01×S0 损失日等权均值，S0 的 e 最大 0.0787 mm（K5），Δ 至多动 0.0008 mm；九个读数各带端（逐系统与三系统）离 Δ 最近的是 20261008 的 U(H_cv) 上端，相距 0.262 mm（我的脚本，同一本机副本），Δ 的移动够不着 |
| 14 | X3 三系统 8 行 | 本机 P7 [G05] | 全部相符；H 无三系统带，三颗点值均值 63.899 我重算相同 |
| 15 | 跨种子已存值只取自九个点名文件 | X_TABLE_run1.json 的 stored_files_sha256；我对三份 T3、三份 T2 逐值比对 | 六个迁移值在 T3 第 3 表、三个 Spearman 在 T2 第 2 表，方向对得上；九个文件摘要与 CL742 [G31] 一致 |
| 16 | 迁移的“自加部分” | 增补 03 计划 | 读法没写，执行方事先写定并给备选；只用规则部分时读法同样不变；接受 |
| 17 | 第 11 节更正 1 | 阶段清单首行 18:15:04、报告文件时间 18:14:43 | 相符 |
| 18 | 第 11 节更正 2 与 s21 定性 | CL742 第 2 节与第 3 节第 3 项 | 一致 |
| 19 | 01:45:09 那一窗是否真在共卡时写成 | s29 [G15]；s26 [G35]；s27 [G17] | 是：续建启动时对方的 775485 在 GPU0 [G35]；交付前那次探查时对方的 4184769 已运行 2 小时 11 分，起点约在 1 点 05 分 [G17] |
| 20 | 翻转那一窗写于共卡之前 | s29 [G16] | 是，早于对方进程上卡 [G16] |
| 21 | 续建与链用同一设置 | s26 脚本全文；新头比较 | 检查点摘要 2fc343be… 与第 1 步正式头相同；头比较各字段为真 |
| 22 | 241 上 8.30 GB、无本任务进程 | s30（#149） | 8,300,927,392 B，8,902 个文件；执行方读数 |
| 23 | 破坏性命令扫描 | s31b 汇总 | 327 次调用标 164 次（重定向 69、自写 101，一次调用可有两类）；无删除、无信号 |
| 24 | 共卡裁定的原话 | 报告开头转述 | 只在执行方报告里，文件里没有负责人原文；未核，负责人本人可确认 |

## 3 决定（待负责人裁定）

### 3.1 两颗种子是否进入科学判读

**决定：两颗都进入，标为偏离读法 CL716 第 4 节末行并照实披露；20261008 以第 3.3 节结果为准。**

方法：
- 标注第三句改为“负责人 <时间> 裁定进入科学判读：已登记的换批检查通过 [G10]；读法 CL716 推广到单行前向对照后，两颗各有 1 个动作（共 1,688,922 个）Top-1 改变，前两名概率差都在一个 float32 单位内；界 b 已包含这两个动作，读法不变。这是看到比较结果之后定的，照偏离披露。”
- 论文的披露句（英文，进 AutoBot 节，随该节的最终跨家族复审）：“The registered changed-batch checks passed on all three seeds. A later reference comparison against per-action single-sample forwarding, whose pre-written reading sent any Top-1 change to investigation before scientific reading, found one changed action in each of two seeds (1 of 1,688,922), both at top-two probability margins within one float32 unit. The per-reading bounds include these actions and leave every registered reading unchanged; both seeds were admitted after this comparison was seen.”
- 论文的范围：只比了这两种装批；策略类读数的界是在拟合好的策略与其选择固定时（第 1 节更正 2）。

理由：
- 已冻结的登记（A4，v0.70 §4）管的检查三颗都过了 [G10]；没过的是读法 CL716 把同一条线推广后的那一项。
- 原因已查明，且没有可修的工程：两条不同的浮点路径在精确并列或差一个末位时，argmax 可以落在不同模态，这不是代码缺陷，换任何一种参照装批都可能发生。v0.70 要的“先修工程”在这里没有对象。
- 这条线要保护的是“科学读数不被数值伪影左右”。证书直接量出了这一点：b 的逐窗界包含 e 为 224 与 236 mm 的两个动作，九个读数三颗全部读法不变，最近的也有约 20 倍 b 的余量。这是测量，不是推断。
- 两颗都不进，AutoBot 开发集只剩一颗种子，P7 的三系统读数不能用，而没有任何证据说明这两颗的读数是伪影。

主要风险与会改变决定的证据：审稿人把“看到结果后改判”读成挑结果。应对是照实披露、数值一个不改、Wayformer 与 MTR 在数据之前登记并列条款（第 3.4 节）。会改变决定的：第 3.3 节出现情形 (c)；或将来能测时，重拟合后策略选择的变化足以移动某个读数。

不选的做法：不披露，理由是“登记的检查过了”。不选，因为读法 CL716 第 4 节末行是负责人确认过、专为这项对照事先写的，不写就是把范围说大了。

### 3.2 20261008 是否照 20261006 的写法标注

**决定：照写 [G29]。** CL742 第 3 节第 2 项只点名 20261006 [G11]，是因为写裁定时 20261008 的链尚未完成（CL742 第 4 节）[G31]，不是有意区别对待。那三句是我方（审查会话）写的约束，不是负责人原话；推广到同样情形的种子是机械的。第三句按第 3.1 节改。

### 3.3 20261008 最大差那一窗建于共卡期间

**决定：用测量代替推断，范围比旧主会话的建议大一些。** 报告自己写明“这是推理，我没有另做实验核对” [G37]。共卡期间写成的分片不止那一窗（2,915 个里 1,792 个在 22:33:54 之后），所以只重建一窗不够说明 1,792 个。

方法（执行会话做，241，派发由我在裁定后写）：
- 第 1 步只读：`nvidia-smi`，找一张上面没有任何人计算进程的卡；没有就每 10 分钟只读地看一次，6 小时内等不到就停下报告。重建前、中、后各记一次卡上进程，期间有别人的进程上卡，这次作废，空出来后重做一次。
- 重建的窗口（规则在看结果之前定）：0.862 mm 那一窗；两个共卡之前写成的窗作对照（翻转那一窗、5 月 13 日那一窗）；再加共卡之后写成的分片里窗口编号 SHA-256 最小的 20 个。共 23 窗。
- 用同一已部署工具、与续建相同的命令行（批 1，xy30，highest，确定性），写进新目录；逐窗把数组（轨迹、概率、Top-1、动作身份）与 `b/s20261008/ledger` 里已存的分片逐位比较。不读标签、不打分。
- 花费：23 窗，按约 150 个动作/秒估计几分钟卡时，加等卡时间。

各结果之后（事先写定）：

| 结果 | 论文可以写 | 下一步 | 我的概率 |
|---|---|---|---|
| (a) 23 窗全部逐位相同 | “共卡期间写成的分片在无他人进程的卡上逐位重现（按固定规则取 23 窗）” | 20261008 照第 3.1 节进入 | 0.85 |
| (b) 两个对照相同，有共卡期分片不同 | 共卡改变了单行前向的数值 | 在独占的卡上重建全部 1,792 个共卡期分片（约 2 小时，估计），重做 20261008 的 B、K、K0、K0b 与跨种子，再判 | 0.08 |
| (c) 有对照不同 | 无 | 停下：单行前向本身在同卡上不可重现，三颗的 B 都要重查 | 0.07 |

不选的做法：只重建 0.862 mm 那一窗。它说明不了另外 1,791 个共卡期分片，而这些分片的 e 都进了 b。

### 3.4 审查方补充（待确认）：给 Wayformer 与 MTR 两条线

- Wayformer 计划签字的通过条件是“at most 1 mm with identical Top-1” [G20]；MTR 设计页 r9 写“不过时的补救是评估改单样本前向” [G21]。K0b 说明单行前向治不了这种翻转：任何两条浮点路径在并列处都可能翻。
- 建议两条线在各自账本建好、看到任何比较之前登记一条并列条款：Top-1 改变的动作逐个报出它在正式账本里的前两名边距与是否“可及”（边距不超过该动作概率最大差的 2 倍）；可及的改变计数、计入 e 与证书的界，不自动判不通过；不可及的改变仍判不通过；坐标线不变。条款由管那两条线设计页的会话写，随各自已有的最终跨家族复审，不另开一轮。
- 留出集：读法第 4 节表第一行的下一步 [G38]（留出集沿用批 128；7b 里另加一份留出集单行前向账本）负责人当时没有裁，到 7b 那一步再提。

## 4 越界、偏离与我方的错（原因与机制）

- **同一原因第二次出现。** s21 的越界（CL742 第 2 节）之前，阶段报告第 11 节第 6 条已有一次：执行方为找正式账本在 241 上的位置，读了没点名的本机报告并在 cl165 里做了按名递归查找 [G25]。起因都是审查方要一个位置或值而不点名文件：派发第 1 节写“位置……我没有读数，列在第 1 步” [G24]。没有读真值或标签。TALLY 记第 2 次。按 research-core 第 8 节，这一步改成模板：派发模板加一张“任务目录之外的输入”表，每行写全路径；写不出路径的，写“执行方第 1 步停下问”，不让执行方自己找。模板改动由负责人在下一次 skills 发布时定。
- **我方派发写错的必须失败用例。** 派发 A2 写“把批的行数改掉须报出不同” [G23]；实测满批 128→127 时被考察的首行逐位相同 [G26]。这是写这条用例前没对已存输出跑过（2026-11-23 那组错误的第 1 类）[G23][G26]，TALLY +1。执行方照计划报为读数，并用另两项判定比较函数有效，处理正确。
- **执行方把一次裁定写成了普遍规则。** 报告说已写进记忆“以后不再因别人的进程上卡而停下” [G22]。负责人的话是对这次运行说的；以后的派发若把独占卡当作约束（例如要测吞吐），这条记忆会让执行方越过它。裁定记录里请执行方把这条记忆的范围改为“本任务；以后以派发为准”。共卡还使 20261008 的吞吐读数不能用于排卡（20261007、20261006 的约 150–156 个动作/秒可用）。
- **报告摘要的错**：第 1 节两处更正。

## 5 读了什么

- **全文：** 最终报告 [G01]、阶段报告、派发、补充 01、读法 [G30]、15:26 裁定原话 [G32]、CL742 [G31]、两份停下记录、交接 [G03]、`cl715_cert.py` [G28]、`cl715_k_run.py` 的 main 及其上全部、增补 03 计划、s19、s22b、s23、s26、s27、s29、s00_step0_claims_cl742_run1、s24、s25；Stage 2 修订 A4 与 v0.70 §4；CODE_FREEZE_CL286 的闸 R 与闸 V 两节；Wayformer 计划签字表里 NC3 18.4 那一行 [G20]；MTR r9 中两级线相关各行；`features_v1.py` 开头 60 行与 CL162 冻结记录 v1.1。
- **部分：** `cl715_b_top1diff.py`（文档字符串与逐窗判定函数）[G19]；s30（汇总与第 3 层目录）；s31b（汇总）；X_TABLE_run1.json（检查、方向、文件摘要各键）；台账 11-28 14:24 起与 CL715、CL716、CL742 相关的条目及 11-29 10:10 之后的全部条目。
- **没读：** 其余 `code\` 文件（a_checks、a_tables、b_compare、b_locate、lib、make_lists、report_tables、selftest、k_selftest、x_run、x_table）、主计划、补充计划与增补 01、02 的正文、其余 records 输出、扫描底单全文、部署包；GPT 一侧的复审文件。这些支撑的是 A1–A3 与已在阶段把关时点名过的工程细节，第 3 节的决定不靠它们；按规则这里照实列出，负责人要求时我读完再报。
- **241 上的原始输出**（per_window.npz、e_mm.npy、K_SUMMARY.json 全文）：本机没有，b 的数值本身是执行方读数。

```claims
G01 | sha | T5\cl715_autobot_single_sample_ledger\REPORT_CL715_FINAL_20261129.md | 42ce58e5d1bb6f46fe9582f1bd6aa41b0767ecb71cda67a2e7cfbc5193c293f9
G02 | sha | T5\cl715_autobot_single_sample_ledger\records\SHA256SUMS_CL715_FINAL.txt | cfd88d5e868bd6e700f07f04b087b7a05a50f92c95d70eea30c524055ac90f7d
G03 | sha | T5\cl769_cl715_final_gate_handoff\HANDOFF_CL769_CL715_FINAL_GATE.md | da9ca1c1f85c1be6fffabe6a3abcfcf013da980c9c953c94e88a1dfd3542243f
G04 | sha | T5\cl771_gate_cl715_final\recompute_k3_cl771.py | 21d66c4e3edd1ab5a18c36bc24d7828e0f195a320e2d0c953e1cfde0efb12257
G05 | sha | T5\cl771_gate_cl715_final\recompute_k3_cl771_run1.txt | 1d4af961a47130164f3fb3514096f95dc4f68451ee4dda95c43b5aeaf7ab39bd
G06 | line | T5\cl716_batch_position_answers_gate\READING_RULE_CL716_PACKING_CERTIFICATE.md | 24 | contains "按登记不进入科学判读，先查原因"
G07 | line | T5\cl716_batch_position_answers_gate\READING_RULE_CL716_PACKING_CERTIFICATE.md | 37 | contains "按登记先查原因，不进入科学判读"
G08 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 141 | contains "任一项超出 → 先查原因，不进入科学判读"
G09 | line | T5\cl70_stage2_protocol\STAGE2_PROTOCOL_OF_RECORD_v0_70_DRAFT.md | 37 | contains "任一失败 → 先修工程，不作科学判断"
G10 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 177 | contains "Top-1 全同，数值门通过"
G11 | line | T5\cl742_cl715_s21_stop_ruling\RULING_CL742_CL715_S21_SCOPE_AND_THREE_ITEMS.md | 35 | contains "种子 20261006 的 K 结果照常交付"
G12 | line | T5\cl715_autobot_single_sample_ledger\REPORT_CL715_FINAL_20261129.md | 77 | contains "离 0 或 Δ 最近的一端是种子 20261006 的 θ2"
G13 | line | T5\cl715_autobot_single_sample_ledger\REPORT_CL715_FINAL_20261129.md | 282 | contains "[-2.47120, 0.06203]"
G15 | line | T5\cl715_autobot_single_sample_ledger\records\s29_shard_times_s20261008_out.txt | 2 | contains "written=2026-11-29 01:45:09"
G16 | line | T5\cl715_autobot_single_sample_ledger\records\s29_shard_times_s20261008_out.txt | 1 | contains "written=2026-11-28 21:33:08"
G17 | line | T5\cl715_autobot_single_sample_ledger\records\s27_wait_resume_s20261008_out.txt | 29 | contains "02:11:01"
G18 | line | T5\cl715_autobot_single_sample_ledger\code\cl715_k_run.py | 130 | contains "act, o, i = pol[p][wid]"
G19 | line | T5\cl715_autobot_single_sample_ledger\code\cl715_b_top1diff.py | 74 | contains "reach = margin <= 2.0 * maxdp"
G20 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 500 | contains "The changed-batch pass criterion remains at most 1 mm with identical Top-1"
G21 | line | T5\cl695_design_r9\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r9.md | 131 | contains "不过时的补救是评估改单样本前向"
G22 | line | T5\cl715_autobot_single_sample_ledger\REPORT_CL715_FINAL_20261129.md | 487 | contains "我把这条记进了记忆"
G23 | line | T5\cl715_autobot_single_sample_ledger\DISPATCH_CL715_AUTOBOT_BATCH_SHAPE_CHECKS_241.md | 35 | contains "把批的行数改掉（例如去掉一行）时须报出不同"
G24 | line | T5\cl715_autobot_single_sample_ledger\DISPATCH_CL715_AUTOBOT_BATCH_SHAPE_CHECKS_241.md | 22 | contains "我没有读数，列在第 1 步"
G25 | line | T5\cl715_autobot_single_sample_ledger\REPORT_CL715_STAGE_20261128.md | 438 | contains "搜索范围（纪律 D）"
G26 | line | T5\cl715_autobot_single_sample_ledger\REPORT_CL715_STAGE_20261128.md | 410 | contains "没有报不同"
G27 | sha | T5\cl231_policy_stage_real_run\results\runs\own\report_P7.json | e6ab9d689eeaa9ac9c6090aafe93f607a910ec9cef93114b6423c978b37385e3
G28 | sha | T5\cl715_autobot_single_sample_ledger\code\cl715_cert.py | fa15a5e7924d0460f22226492ce723c772bca13f5648a7843ab9a9b616f419a2
G29 | line | T5\cl715_autobot_single_sample_ledger\REPORT_CL715_FINAL_20261129.md | 100 | contains "裁定 CL742 第 3 节第 2 项只点名了种子 20261006"
G30 | sha | T5\cl716_batch_position_answers_gate\READING_RULE_CL716_PACKING_CERTIFICATE.md | a0d1b29aea0ddd00822f5c08453a7be8c27d34dcb5dd035f4199fa5490375b83
G31 | sha | T5\cl742_cl715_s21_stop_ruling\RULING_CL742_CL715_S21_SCOPE_AND_THREE_ITEMS.md | 9c3920a6973e5f0488ac5aed06b2ac7cdce8018498c6e0be2af5ab9c6a087141
G32 | sha | T5\cl716_batch_position_answers_gate\RULINGS_2026-11-28_1526_packing_certificate.md | c8c433fc22a2a1cc16d30fc51866e55675abbc38a1824c1800ce7f0d5441478f
G33 | output | T5\cl715_autobot_single_sample_ledger\records\s19_top1diff_out.txt | regex margin_formal.:2\.9802322387695312e-08,.margin_new.:0\.0, | exactly 1
G34 | output | T5\cl715_autobot_single_sample_ledger\records\s22b_k_locate_top1diff_s20261008_out.txt | regex margin_formal.:0\.0,.margin_new.:2\.9802322387695312e-08 | exactly 1
G35 | line | T5\cl715_autobot_single_sample_ledger\records\s26_resume_b_s20261008_out.txt | 42 | contains "775485 waynech+"
G36 | line | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | 5 | contains "It never opens a ledger, truth or scoring"
G38 | line | T5\cl716_batch_position_answers_gate\READING_RULE_CL716_PACKING_CERTIFICATE.md | 34 | contains "7b 里另加一份留出集的单行前向账本"
G37 | line | T5\cl715_autobot_single_sample_ledger\REPORT_CL715_FINAL_20261129.md | 177 | contains "这是推理，我没有另做实验核对"
```
