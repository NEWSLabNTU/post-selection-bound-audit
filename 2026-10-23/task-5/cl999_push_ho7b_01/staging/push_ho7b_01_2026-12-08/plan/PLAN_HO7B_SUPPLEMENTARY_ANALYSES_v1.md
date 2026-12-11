# 补充分析计划 v1：AutoBot nuPlan 留出集第二轮，在接标签那一次里、登记输出封存之后做的描述性分析 [C05]

Tier 3 - 判错的代价是接标签那次只有一次：计划漏写、写错或写在看过结果之后，补充分析就失去预先写定的身份；恢复途径：本计划在接标签之前随推送加外部时间戳，由负责人签放行单时一并批准；接标签之后不改。
Action: none
写于 2026-12-08 14:44，会话「留出线7b」。依据负责人 12-07 13:03 的安排 [C01]。本计划不改冻结登记的任何字节 [C02]，不新增前向，不新增读取次数。它在套用正式运行（派发 CL999F）发出之前写好，所以写的时候没有任何留出结果，包括标签前的合并位 [C03]。[N01]

## 0 负责人的安排（原话所在行）

1. 先写带时间戳的补充分析计划，与读取程序一起交统筹把关，由负责人签放行单时一并批准；不改登记 [C04]。[N01]
2. 登记要求的全部输出先写出、算摘要、封存；之后在同一进程里跑补充分析，不另开第二次接标签；任何一项出错只跳过该项并记下 [C05]。[N01]
3. 只作描述：报点值与登记里同样的两条名义带，不对 0 或 Δ 下结论 [C06]。内容 (a)(b)(c) [C07][C08][C09]。[N01]
4. 先核 7b 第 8 项的账本保留项目，缺哪项所需字段就删哪项并写明原因，不为它新增前向 [C10]。[N01]

## 1 第 4 条的核对：所需字段都在，三项都保留

| 分析 | 需要的东西 | 7b 第 8 项保留的 | 结论 |
|---|---|---|---|
| (a) 供体比值 | 每个窗口所有合法换对象动作与 S0 的 6 个原生模态的轨迹与概率；全部窗口的真值未来；P3 速度层 | 第 4 项：三个系统的无标签账本，保留到读后证书与论文定稿 [C11]；账本为全量存储，每个动作 6 个模态、60 帧、概率 [C12][C13]；第 2 项：留出 H5（真值），同样保留 [C14] | 都在，保留 [N01] |
| (b) 三种次要误差的版本 | 各臂的 Top-1 轨迹（封存包里）；各臂的 6 模态版本所需的 S0 与所选动作的 6 模态与概率（账本）；各臂的平移量（封存包里的 C-med 修正与 N6 步长）；真值 | 第 4、6 项：账本与标签前封存包 [C11][C15]；第 2 项真值 [C14] | 都在，保留 [N01] |
| (c) 投影—符号的 L | 删除动作（账本里每个窗口都有，类型为删除）[C16]；删除动作的 6 模态轨迹；真值 | 第 4 项账本 [C11]；第 2 项真值 [C14] | 都在，保留 [N01] |

- 第 7 项只规定读后保留的逐动作评分不留逐帧与末帧误差 [C17]。这管的是读完之后存什么，不管同一进程里算什么，所以不影响 (b) 的末帧误差。[N01]
- 结论：(a)(b)(c) 都不删。三项都不需要新的前向。[N01]

## 2 执行次序与出错处置

1. 接标签程序先按登记写出全部登记输出，算摘要，封存（写出封存清单）。这一步与补充分析无关，补充分析的任何代码都不在它之前运行。[N01]
2. 之后在同一进程里依次跑 (a)、(b)、(c)。每一项包在各自的异常处理里：出错就跳过这一项，记下异常类名与出错位置，不重跑、不改代码再试，接着做下一项。[N01]
3. 补充分析的输出写进同一私有根的独立子目录，另算摘要；它们不覆盖、不改动任何登记输出。[N01]
4. 全部做完后，补充分析的摘要清单随登记结果一起推送。[N01]

## 3 三项分析的定义

### (a) 真值安慰剂的供体比值，两个动作集

- **绑定条文是已冻结的 WOMD 补充说明 04 第 12a 项** [C18]（该项注明构造源自开发集的安慰剂真值规格 CL240），本计划只取其中的供体安慰剂：[N01]
  - 动作集两个：换对象 H，在可替换窗口上算，其余窗口记 0；S0 的 6 个原生模态 H_nat，在全部进入评分的窗口上算 [C18]。[N01]
  - 供体：同一 P3 速度层、J(S0) > 0、按 J(S0) 名次最近的 20 个构成供体池；抽取与取平均照 `cl253_core.donor_draw`，缩放到本窗的 J(S0) [C18]。该函数在已绑定的代码清单里 [C19]。[N01]
  - 比值 = H̄′ ÷ H̄，两者都按登记的三级等权（留出集每车日一段录制，即车日等权）：H̄ 为各有效车日内全部窗口 H 的均值再按车日等权平均，H̄′ 为各有效车日内安慰剂有定义的窗口 H′ 的均值再按车日等权平均；点值即第 3.4 节冻结函数在该车日行上的 θ，带以同一点值为中心 [C26][C36]。这是相对第 12a 项窗口（场景）等权写法的改动 [C18]。供体池为空的窗口不进 H̄′，个数逐系统、逐动作集照报。H̄ − H̄′ 同样按车日等权。[N01]
- **相对第 12a 项的两处改动（nuPlan 上的取法，统筹已接受，负责人签放行单时一并批准）：** [N01]
  - 供体须来自不同车日。WOMD 的条文写“不同场景”；nuPlan 留出集 243 段录制对应 243 个车日 [C20][C25]，每个车日只有一段录制，取不同车日即保证不同录制。这是相对第 12a 项“不同场景”的改动。[N01]
  - 随机流：`Generator(PCG64(SeedSequence([20261208, 7, 系统序号, 窗口序号])))`，系统序号 20261006、20261007、20261008 依次为 0、1、2；窗口序号为 4817 个窗口键按 UTF-8 字节序升序的位置。这是相对第 12a 项种子序列的改动；新序列与第 12a 项和 nuPlan 开发集的都不同，在接标签之前写定。[N01]
- **报什么**（负责人原话第 3 条“报点值与登记里同样的两条名义带”适用于本项 [C06]；带的构造见第 3.4 节）：[N01]
  - 每个系统、每个动作集：供体比值 H̄′ ÷ H̄（比值型），以及须用到真实未来的部分 H̄ − H̄′（mm，均值型），H̄′ 为供体安慰剂下的 H̄；各附两条带。[N01]
  - 三系统：照第 12a 项报三系统比值的算术平均，只报点值 [C18]；另报三系统逐日平均的 D 与 B 之比（比值型），附两条带，并写明这条带对应均值之比，不是比值平均；H̄ − H̄′ 的三系统数照登记的均值型做法，附两条带。[N01]
- 只报供体比值，不报反号与旋转两种安慰剂（负责人只要求供体比值）[C07]。[N01]

### (b) 三种次要误差下的 N6 − C-med、S − N6 与事后空间 H

- 三种误差，都在 3 s（30 帧）上算：[N01]
  - 概率加权 ADE：6 个模态各自对真值的 ADE，按该动作的 6 个概率加权；[N01]
  - minADE@6：6 个模态中 ADE 最小者；[N01]
  - 3 s Top-1 FDE：概率最大的模态在第 30 帧对真值的位置误差。[N01]
- 各臂的轨迹：[N01]
  - Top-1 FDE 直接用封存包里各臂的单条输出 [C21]；[N01]
  - 概率加权 ADE 与 minADE@6 要 6 个模态。各臂对 S0 Top-1 的改动都是对整条轨迹的平移：C-med 减去速度层修正，N6 再减去出手时的步长，S 换成所选动作的 Top-1 再减去同一修正 [C22]。本计划把同一平移施加到所在动作的全部 6 个模态上：C-med 与 N6 用 S0 的 6 个模态与概率，S 用所选动作的 6 个模态与概率。这是本计划的构造选择，不是登记的定义，送统筹把关与负责人批准。[N01]
- 事后空间 H：在登记的同一合法换对象动作集上，用每个动作的 6 个模态分别算三种误差，H = 最大的（S0 误差 − 动作误差）与 0 的较大者，与登记 H 的取法相同，只换误差。开发集上概率加权 ADE 与 minADE@6 的 H 已有登记（Stage-2 B4），FDE 版本无先例；本计划照登记 H 的取法类推，不另设参数。[N01]
- 聚合与带：与登记主表相同的三级权重；带用登记的两条名义 98.75% 带（城市分层日级与双向聚类）[C23][C24]，均值型，构造见第 3.4 节；由登记的带代码计算。[N01]

### (c) 投影—符号的 L（删除动作）

- 留出账本每个窗口都含删除动作 [C16]，所以本项执行。[N01]
- 定义照开发集 CL490 v0.10 冻结版：在删除动作上，以 6 模态最小误差计收益 D 与投影 g；L = 有害删除（D < −1 mm）中 g < 0 的比例。确切代码与条文由接标签程序的 WALK 绑定后执行；开发集 CL490 的冻结代码我这次没有打开核对。[N01]
- 逐系统报 L（比值型）并附两条带，同时照报计数（有害删除数、其中 g < 0 的数），计数不附带；构造见第 3.4 节。三系统：三个系统比例的算术平均只报点值；另报三系统逐日平均的 D 与 B 之比，附两条带，并写明它对应合并之比 [C06]。[N01]

### 3.4 两条带的构造（三项共用）

- **冻结的日级带函数是比值估计量。** `analyze_effect` 以每有效车日一行 (B, D) 为输入，点值为 Σ w·mean(D) ÷ Σ w·mean(B)，w 为城市层的日数占比 [C26]，学生化残差为 d − θb [C27]。登记的新增对比用薄调用层构造车日行，B≡1、D 为该日配对贡献 [C28]。[N01]
- **均值型（B≡1，照登记）：** H̄ − H̄′ 与 (b) 的各项。每有效车日一行，B≡1，D 为该日的配对贡献（mm）；三系统数先在共同支持上平均当日三份贡献 [C28]。[N01]
- **比值型（B≠1，相对登记的新用法）：** 供体比值与 L。这是在登记的新增对比调用层（B≡1）之外，对同一冻结函数的比值用法，不改冻结代码。[N01]
  - 供体比值：逐系统、逐动作集各调用一次。每有效车日一行，B 为该日真实 H（该日全部窗口的均值），D 为该日供体安慰剂 H′（该日安慰剂有定义的窗口的均值）。某有效车日没有任何安慰剂有定义的窗口时，该日 D 无定义；按登记，行 D 非有限是完整性错误，该系统该动作集的比值及其带记 NA 并列原因，不丢弃该日 [C29]。[N01]
  - L：每有效车日一行，B 为该日有害删除数，D 为其中 g < 0 的数。该日没有有害删除时 B = D = 0，照样入行。[N01]
  - 三系统的比值型：每个共同支持车日一行，B、D 各取当日三个系统的平均。[N01]
- **日级带：** 期望城市层取登记的五层，重抽次数 10000，种子 20261021，分位位置照登记 [C30][C31]。补充分析的效应另起一批：新建一个 PCG64(20261021) 随机流，按 4.2 的同一程序为补充效应的车日签名分配索引束（签名去重、按 repr 排序、依序生成、同签名共用一束）[C32]。补充批不占用、不改动登记批的目录与索引束。[N01]
- **日级带不可用的处置照冻结代码：** 任一次重抽分母 ≤ 0、SE* 非有限或 ≤ 0、或 t* 非有限，整条日级带判不可用并记原因与无效重抽数 [C33][C34]；不丢弃重抽，不改代码。缺期望层、某层只有一日、原 SE ≤ 0 等同样不可用 [C34]。[N01]
- **双向聚类带：** 均值型照登记 4.3 [C35]。比值型用线性化的逐日贡献 (D − θ̂·B) ÷ B̄ 代入 4.3 的同一公式（有效日、自由度、三项修正分量与不可用条件都照 4.3），B̄ 为点值的分母；这与冻结日级带 `ratio_and_se` 的线性化一致 [C27]，是对 4.3 的扩展。不满足 4.3 的条件即不可用并记原因。[N01]
## 4 读法与措辞

- 全部是描述性的补充结果，不进登记的终点表，不改变登记结论的任何措辞。每个数旁注明“补充分析，非登记终点”。[N01]
- 只写点值与带的端点，不说相对 0 或 Δ 的位置，不写“显著”“确认”“支持”。[N01]
- 某项因出错被跳过，表中该项记“未得（出错跳过）”与原因类别，不补算。[N01]

## 5 不做的事

- 不新增前向，不新增标签读取，不改登记输出，不因补充结果回头改任何登记分析。[N01]
- 不报反号、旋转安慰剂（不在负责人要求之内）。[N01]
- 不在接标签之前读任何留出结果来调整本计划。[N01]

## 6 时间戳与批准

本计划随下次推送加外部时间戳，推送时刻必须早于套用正式运行的启动。之后与接标签程序一起交统筹把关，负责人签放行单时一并批准。批准前若改，改动写成新版本并另加时间戳。[N01]

```claims
C01 | ruling | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-07_1303.txt | 3 | contains "我决定不改冻结的登记，但在同一次接标签里补做几项分析"
C02 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C03 | line | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999F_APPLY_FORMAL_RUN.md | 5 | contains "补充分析计划已带时间戳交出"
C04 | ruling | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-07_1303.txt | 4 | contains "先写一份带时间戳的补充分析计划，与读取程序一起交统筹把关、由我签放行单时一并批准"
C05 | ruling | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-07_1303.txt | 5 | contains "登记要求的全部输出先写出、算摘要、封存；之后在同一进程里跑补充分析，不另开第二次接标签"
C06 | ruling | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-07_1303.txt | 6 | contains "只作描述，报点值与登记里同样的两条名义带，不对 0 或 Δ 下结论"
C07 | ruling | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-07_1303.txt | 7 | contains "真值安慰剂供体比值，换对象与原生模态两种"
C08 | ruling | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-07_1303.txt | 8 | contains "N6 − C-med、S − N6 与事后空间 H 的概率加权 ADE、minADE@6、三秒 Top-1 FDE 版本"
C09 | ruling | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-07_1303.txt | 9 | contains "若留出账本含删除动作，加投影—符号的 L"
C10 | ruling | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-07_1303.txt | 10 | contains "缺哪项所需字段，就把那一项从计划里删掉并写明原因，不为它新增前向"
C11 | line | T5\cl997_heldout7b_approval_package\CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_FINAL_v2.md | 22 | contains "三个系统的无标签动作账本"
C12 | line | T5\cl999_heldout_protected_build_prep\exec_glue\load_heldout.py | 193 | contains "lh['store'] == 'full'"
C13 | line | T5\cl999_heldout_protected_build_prep\exec_glue\load_heldout.py | 242 | contains "traj.shape == (na, 6, 60, 5)"
C14 | line | T5\cl997_heldout7b_approval_package\CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_FINAL_v2.md | 20 | contains "留出 H5"
C15 | line | T5\cl997_heldout7b_approval_package\CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_FINAL_v2.md | 24 | contains "标签前封存包"
C16 | line | T5\cl999_heldout_protected_build_prep\exec_glue\load_heldout.py | 253 | contains "de = o[kind == C.A_DEL]"
C17 | line | T5\cl997_heldout7b_approval_package\CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_FINAL_v2.md | 29 | contains "第 7 项只留原生 Top-1 ADE 与模态序号，不留逐帧与末帧误差"
C18 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 318 | contains "**12a 安慰剂真值**"
C19 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 80 | contains "frozen/cl259/cl253_core.py"
C20 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\st_e_02.txt | 49 | contains "vehicle days in daily_flags 243"
C25 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\e1_243_walk_console.txt | 19 | contains "data rows 243"
C21 | line | T5\cl965_heldout7b_apply_entry\exec\actions.py | 211 | contains "'S': {'score': s_gate, 'ungated_row': best_swap, 'acted': s_acts, 'output': s_output}"
C22 | line | T5\cl965_heldout7b_apply_entry\exec\actions.py | 136 | contains "baseline = native - correction"
C23 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 86 | contains "Two nominal 98.75% bands"
C24 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 101 | contains "N6 − C-med、S − N6、S − C-med 各并列城市分层的日级"
C26 | line | T5\cl162_policy_pipeline_code\code\inputs\stat_inference.py | 160 | contains "numerator += w * float(np.mean(d))"
C27 | line | T5\cl162_policy_pipeline_code\code\inputs\stat_inference.py | 171 | contains "residual = d - theta * b"
C28 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 103 | contains "每有效车日恰一行，B≡1、D 为该日配对贡献（mm）"
C29 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 109 | contains "行 B／D 非有限"
C30 | line | T5\cl162_policy_pipeline_code\code\inputs\stat_inference.py | 28 | contains "EXPECTED_CITIES = ("
C31 | line | T5\cl162_policy_pipeline_code\code\inputs\stat_inference.py | 25 | contains "BOOTSTRAP_SEED = 20261021"
C32 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 105 | contains "签名去重后按 Python `repr` 排序"
C33 | line | T5\cl162_policy_pipeline_code\code\inputs\stat_inference.py | 244 | contains "invalid = (~np.isfinite(t_star))"
C34 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 107 | contains "即整条日级带不可用"
C35 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 111 | contains "**4.3　双向聚类计算**"
C36 | line | T5\cl162_policy_pipeline_code\code\inputs\stat_inference.py | 260 | contains "theta - q * se"
N01 | nocode | supplementary analysis plan: retention check, execution order, definitions, reading, exclusions and timestamp path
```
