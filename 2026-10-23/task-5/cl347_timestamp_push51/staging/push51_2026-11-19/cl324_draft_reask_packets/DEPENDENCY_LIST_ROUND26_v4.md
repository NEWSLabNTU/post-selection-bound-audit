# Round 26 v4 dependency list · internal review only

Paths start at the task root. Line numbers refer to the originals in the accompanying SHA-256 manifest. Quotations below preserve source language. The decision notes explain which options consume each excerpt.

## W1 · S0, C-train or C-eval

S0 asks about selection on uncorrected errors. C-train tests selection after external calibration, leaving evaluation-population mismatch in the residual. C-eval tests selection after local cross-fitted calibration, requiring labelled other folds. Changing the fit can change the predictions, gate and winner; the difference is not a constant baseline offset. No measured ordering between these alternative W1s is known. The P6 target is specifically C-eval and P7 targets W3. The reviewer initially proposed C-train with both gates, the lead agreed then approved C-eval before CL259 results. Later reviews tightened empty-cell handling. Record the authorship of the rule only to date its estimand.

`cl267_external_view_round16/PACKET_ROUND16_v1.md:49-59`

> ## 4. Open choices
> 
> **A. Baseline of the selection endpoint W1 on dataset 2** (the residual that the regression predicts is defined relative to the same baseline):
> - A1: the unmodified output.
> - A2: the output after the stratified median correction fitted on the other evaluation folds.
> - A3: the output after the stratified median correction fitted on training ego records of dataset 2.
> 
> **B. How the correction arm treats windows of a kind the training set does not contain** (ego at or near standstill throughout):
> - B1: apply the training-fitted table to every window.
> - B2: apply it only where v0 is at least a threshold written down in advance (0.5 m/s is the lower boundary of the three speed strata in the table of section 2).
> - B3: set the rule from a label-free property of dataset 2's training records, written down in advance.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_2_SKELETON.md:35-54`

> ## 5. 第 13 项：修正臂（一次前向）
> 
> - **C-train（主修正臂）**：偏差表在 WOMD 训练集的自车记录上拟合，不用任何评估真值。
>   - 每颗种子用自己的模型在训练记录上的误差 e。
>   - 只用 v0 ≥ 0.5 m/s 的训练记录；按这些记录 v0 的十分位分层；每层的修正为 e 的逐时刻逐分量中位数（窗口等权）。
>   - 用到评估窗口：v0 ≥ 0.5 m/s 的窗口减去所在层的修正；**v0 < 0.5 m/s 的窗口不修正**。
>   - 理由（nuPlan，CL254，开发集分析）：训练集的中心对象都经过 `trajectory_filter`，整段不动的自车不进训练集；训练集的静止层表用在不动的评估窗口上有害。WOMD 训练与 nuPlan 用同一个过滤器（补充说明 01）。
> - **C-eval（参照）**：nuPlan 开发集上的做法，偏差表在评估窗口的其他折上拟合（P10，全部速度层，嵌套五折）。只作并列参照。
> - 折：按场景分五折，折号 = SHA256("womd-fold-v1|" + scenario_id) 的整数值对 5 取余。不读真值即可生成，冻结前写出折表并取 SHA。
> - 收益一律是 Top-1 ADE 的减少（mm），场景等权；不出手的窗口记 0。
> 
> ## 6. 第 14 项：选择臂与它的对照
> 
> 基线：C-train 修正后的预测；残差 r = e − ẽ，ẽ 为 C-train 的修正（静止层为 0）。**［待裁定 1］** 基线用 C-train 还是 C-eval。审查方建议 C-train：它不用评估真值，整条链上只有岭回归与调参用到评估折。
> 
> - **特征集 F0**（一次前向，36 列）：定义照 nuPlan（CL245 R-learn-rep / CL248 规格第 1 节）。WOMD 上的特征移植须先完成、冻结并取 SHA，移植只读历史帧与 S0 输出。
> - **S(F0)**：照 CL253 规格第 3 节的修复调参原样执行：α ∈ {0.1, 10, 1e3, 1e5, 1e7}，λ ∈ {0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0}，τ 取 P6 的 12 点网格；按自己的内层留出收益联合选；并列规则照 `cl253_core.select_joint3`。动作集为登记的单次替换。
> - **CG(F0)、C(F0)**：照 CL253 规格第 3 节，各自调参。
> - **一次前向的对照 ［待填］**：CL259 规格 v1.2 的 N1–N6 与 S_donor。原则：全部原样搬过来，不按 nuPlan 上的结果删减；CL259 的结果只用来指定下面终点 W2 里的"主对照"是哪一个，指定规则如下，冻结时把结果填进来。
>   - 若 CL259 中恰有一个对照使 K_j 的带上端 < Δ，主对照就是它；有多个时取其中对 C-med 增量最大的一个；一个都没有时，主对照取 N1–N6 中对 C-med 增量最大的一个。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_3_SKELETON.md:46-63`

> - **C-train（主修正臂）**：偏差表在 WOMD 训练集的自车记录上拟合，不用任何评估真值。
>   - 每颗种子用自己的模型在训练记录上的误差 e。
>   - 只用 v0 ≥ 0.5 m/s 的训练记录；按这些记录 v0 的十分位分层；每层的修正为 e 的逐时刻逐分量中位数（窗口等权）。
>   - 用到评估窗口：v0 ≥ 0.5 m/s 的窗口减去所在层的修正；**v0 < 0.5 m/s 的窗口不修正**。
>   - 理由（nuPlan，CL254，开发集分析）：训练集的中心对象都经过 `trajectory_filter`，整段不动的自车不进训练集；训练集的静止层表用在不动的评估窗口上有害。WOMD 训练与 nuPlan 用同一个过滤器（补充说明 01）。
> - **C-eval**：nuPlan 开发集上的做法，偏差表在评估窗口的其他折上拟合（P10，全部速度层，嵌套五折）。它是第 14 项选择臂的基线；C-eval − C-train 的配对差与区间作描述量报告（训练集的表与评估总体自己的表差多少）。
> - 折：按场景分五折，折号 = SHA256("womd-fold-v1|" + scenario_id) 的整数值对 5 取余。不读真值即可生成，冻结前写出折表并取 SHA。
> - 收益一律是 Top-1 ADE 的减少（mm），场景等权；不出手的窗口记 0。
> 
> ## 6. 第 14 项：选择臂与它的对照
> 
> 基线：C-eval 修正后的预测；残差 r = e − ẽ，ẽ 为 C-eval 的修正，折的嵌套方式与 CL253 相同。**［待裁定 1］** v0.2 写的是 C-train，用户 11:46 同意；审查方在第 16 轮之后改为建议 C-eval，理由两条。其一，nuPlan 上的 +7.62 是相对开发集折拟合的 C-med 量的，基线换成 C-train 就不是同一个被估量，WOMD 不再是那条结果的重复。其二，训练集的表在 WOMD 评估总体上若校准得不好，剩下的速度层偏差会留在残差里，F0 含 v0，岭回归加选择会把它拿回来，W1 就把"校准"算成了"选择"。C-train 作基线唯一的好处是少用一处评估真值，而选择臂的岭回归与调参本来就要用其他折的真值。
> 
> - **特征集 F0**（一次前向，36 列）：定义照 nuPlan（CL245 R-learn-rep / CL248 规格第 1 节）。WOMD 上的特征移植须先完成、冻结并取 SHA，移植只读历史帧与 S0 输出。
> - **S(F0)**：照 CL253 规格第 3 节的修复调参原样执行：α ∈ {0.1, 10, 1e3, 1e5, 1e7}，λ ∈ {0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0}，τ 取 P6 的 12 点网格；按自己的内层留出收益联合选；并列规则照 `cl253_core.select_joint3`。动作集为登记的单次替换。
> - **CG(F0)、C(F0)**：照 CL253 规格第 3 节，各自调参。
> - **一次前向的对照 ［待填］**：CL259 规格 v1.2 的 N1–N6 与 S_donor。原则：全部原样搬过来，不按 nuPlan 上的结果删减；CL259 的结果只用来指定下面终点 W2 里的"主对照"是哪一个，指定规则如下，冻结时把结果填进来。
>   - 主对照 = CL259 的 N1–N6 中，三系统平均对 C-med 的增量最大的一个；相差不超过 1e-6 mm 视为并列，取编号小的。不看带，也不看它与 S(F0) 的差。（v0.2 的规则分三种情况、要看带；改成一条是为了让主对照总是最强的那个一次前向对照，规则里没有可以事后解释的余地。）

`cl265_womd_addendum04/RULINGS_2026-11-18_1146_addendum04_four_items.md:7-17`

> > 我建议，选择臂的基线和区间水平以及第 9、10 项的扰动幅度按照你的建议来。同时也可以去问询一下codex（当然不能透露我们的想法，不能引导它）。
> > 同意推迟，我们要做的是把我们的工作做扎实，把逻辑做严密，把论文结论做强，而不是一味地赶时间赶进度。
> 
> ## 记录
> 
> 1. 选择臂的基线：用训练集拟合的修正（C-train）。
> 2. 终点 W1–W3 的区间水平：98.33%。
> 3. 冻结前的准备来不及时：推迟第一次 WOMD 评估真值读取，不缩小第 13–14 项的范围。真值读取没有截止日期。
> 4. 第 9、10 项的扰动幅度：与 nuPlan 取同一组。
> 
> 第 1、2、4 项在冻结前另向 Codex 做一次不带倾向的问询（第 16 轮，`T5\cl267_external_view_round16\`）。材料包不写审查方与用户的选择。回答只作参考；若审查方据此建议改动，须再经用户裁定。

`cl265_womd_addendum04/RULINGS_2026-11-18_1202_baseline_and_sealing.md:7-16`

> > 同意，确认。
> 
> ## 记录
> 
> 1. 选择臂（W1）的基线：评估折拟合的修正（C-eval）。替代 11:46 记录的第 1 项（C-train）。C-train 仍是修正臂 W3 的对象；另报描述量 C-eval − C-train。
> 2. 训练集一侧的误差与位移数字在补充说明 04 冻结前封存：执行方只回报记录数、v0 的分布与文件 SHA；审查方冻结之后才读。
> 
> ## 状态
> 
> 写本记录时：第 31 次推送已完成（提交 449a4a89d4c29d7b831d0f3c63273cf3a061fb73，12:00:57）；WOMD 评估真值读取 0 次；CL259 的结果审查方尚未收到。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:151-169`

> ## 5. 第 13 项：修正臂（一次前向）
> 
> - **C-train（主修正臂）**：偏差表在 WOMD 训练集的自车记录上拟合，不用任何评估真值。
>   - 每颗种子用自己的模型在训练记录上的误差 e。
>   - 只用 v0 ≥ 0.5 m/s 的训练记录。切点：这些记录 v0 的九个十分位点（`numpy.quantile` 线性插值）；层号 = 不大于 v0 的切点个数（`cl243_core.decile_cuts`、`stratum_p10`）。每层的修正为 e 的逐时刻逐分量中位数（记录等权）。
>   - 用到评估窗口：v0 ≥ 0.5 m/s 的窗口减去所在层的修正；**v0 < 0.5 m/s 的窗口不修正**。
>   - 表里任何一层的训练记录不足 5 条（含没有记录）、或有非有限值：停止并报告，不当作零修正（与 CL279 的外部表接口 `CorrectionTable` 的检查一致）。偏差表是封存的模型参数，不是对外报告的格子汇总；第 7 节的小格子规则管的是报告。
>   - 理由（nuPlan，CL254，开发集分析）：训练集的中心对象都经过 `trajectory_filter`，整段不动的自车不进训练集；训练集的静止层表用在不动的评估窗口上有害。WOMD 训练与 nuPlan 用同一个过滤器（补充说明 01）。
> - **C-eval**：nuPlan 开发集上的做法，照 CL253 定义备忘（`cl282_codex_definition_memo_cl253\DEFINITION_MEMO_CL253_F0.md`，`08a7952389460b127dbbcc46b84dbcdf0b567b3d187305b47a3cdf404f98f2d7`）。对排除集 K（一至三个折），偏差表只在折号不在 K 里的**可替换**窗口上拟合（P10 速度十分位，逐时刻逐分量中位数；某个窗口所在的 P10 层为空时退回同一训练集的 P3 层），用到全部窗口。窗口 w 在外层折 a 下用排除集 {a} 的表；内层留出与训练残差的排除集照 `cl245_core.resid_key` 与 `model_key`。**P10 与 P3 两层都空**：对任何排除集、任何窗口（含最终不出手的窗口），表值非有限即停止并报告，不当作零修正（CL279 在 WOMD 路径上实现的 `strict_tables`）。C-eval 是第 14 项各臂的基线；C-eval − C-train 的配对差与带作描述量报告。
> - 折：按场景分五折，折号 = SHA256("womd-fold-v1|" + scenario_id) 的整数值对 5 取余。折表已由 CL279 写出（241 上 `FOLDS_WOMD.csv`，`400fcf4769ed723feec129e0d8dc5e03de3024de320c1d0481bd93a2d104a064`；五折依次 1,158、1,261、1,121、1,154、1,164 窗）。
> - 收益一律是 Top-1 ADE 的减少（mm），场景等权。C-train 与 C-eval 的收益相对不修正的 S0。
> 
> ## 6. 第 14 项：一次前向的修正臂、选择臂与对照
> 
> **基线与记号**。基线是 C-eval 修正后的预测 ŷ_c；残差 r = e − ẽ，ẽ 为 C-eval 的修正（用户 12:02 裁定）。r̂ 为岭回归对 r 的预测。g(·) = 逐帧范数的均值，单位 mm（`cl248_core.gate_score`）。各臂的"增量"都相对 C-eval：有门槛的臂在不出手的窗口上增量为 0，总收益等于基线的收益（`cl245_core.total_with_action`）；全部臂在不可替换的窗口上等于基线。C(F0) 没有门槛，对每个可替换窗口都施加修正。
> 
> **特征集 F0**（一次前向，36 列）：定义照 nuPlan。WOMD 上的特征表已由 CL279 生成并在 nuPlan 上核对过（18 个 ctx 列、v0 与 15 列 S0 摘要的最大差为 0）。
> 
> **调参**（嵌套为场景五折；内层留出收益 U 是外层折之外全部场景的等权均值，不出手与不可替换的场景记 0）：

`cl282_codex_definition_memo_cl253/DEFINITION_MEMO_CL253_F0.md:7-25`

> **B　基线。** 每窗取首个 S0 行，按存储概率取首个最大模态的前 30 帧 xy，得 y₀。实跑要求真值前 30 帧掩码全真，取对应 xy，令 e=y₀−y。记 M(x) 为 30 帧二维欧氏范数的均值，H(x,c)=1000[M(x)−M(x−c)]，单位 mm。（cl253_run.py:177–183,203–210；cl240_core.py:15–17,39–46；cl244_core.py:14–19）
> 
> 每个 K 在 elig 窗上等窗权取 v0 的九个线性十分位点，全窗按“小于等于 v0 的切点数”分层。层表 T_K 对训练窗的 e 逐帧、逐分量取中位数。遇空 P10 层，改取同一 elig 集同一 P3 层的中位数；P3 按 v0<0.5、0.5≤v0<5、v0≥5 m/s 分层。P3 也空时函数返回 None，写入浮点表为 NaN，无下一级回退。每个外折 a 的全部窗（含不可替换窗）均用 T_{a}，基线轨迹为 y₀−T_{a}，收益 Gc=H(e,T_{a})。（cl243_core.py:12–26,43–61；cl240_core.py:18,34–36；cl244_core.py:14–25；cl253_run.py:220–236,239–244）
> 
> **C　残差。** 折号为 g 的窗在模型键 K 下用 r_K=e−T_{K∪{g}}。外层模型 K={a}：测试窗用 T_{a}，训练折 g 用 T_{a,g}。内层留出 b≠a 时 K={a,b}：留出窗用 T_{a,b}，训练折 g 用 T_{a,b,g}。三元键只需建中位数表；残差数组只建到二元键。（cl245_core.py:17–31；cl253_run.py:239–244,262–270,379–393）
> 
> **D　岭回归。** F0 依序为 36 列：可替换窗在 x_o 的第 14×widx 行按 CTX_NAMES 顺序取 18 个 ctx，接 N/100、L/100、v0、S0 摘要。摘要依序为六个原序概率、最大与次大概率差、Top-1 第 10/20/30 帧的 xy、六模态末帧 x 和 y 各自的总体标准差。ctx 全部列名及其上游定义：not determinable from the files given（缺 features_v1.py）。（cl245_run.py:69–88；cl240_core.py:15；cl244_core.py:10,46–56；cl253_run.py:116–119,180–183,255–257）
> 
> 每个 (K,α) 只取 elig[K]，每窗一行，目标 Y 为 r_K 顺序展平的 60 维向量。X 用训练列均值和总体标准差标准化成 Z；训练标准差为零的列在训练与预测时均置零。截距为训练目标均值 Ȳ，β 解 (ZᵀZ+αI)β=Zᵀ(Y−Ȳ)，仅斜率受罚。预测为 Ȳ+Zβ，恢复 30×2；内层用 {a,b} 模型预测 b，外层用 {a} 模型预测 a。（cl244_core.py:59–81；cl253_run.py:262–270,381–393）
> 
> **E　三臂调参。** 各臂、各外折独立选参。共同 α∈{0.1,10,10³,10⁵,10⁷}；Λ={0.1,0.2,0.3,0.5,0.7,1,1.5,2}。令 p=λr̂，r 取 C 节对应的留出残差。内层合并四折留出预测；U 在 a 折以外所有 vehicle-day 的全部窗上聚合增量，未出手及不可替换窗填零。先录制内窗等权，再日内录制等权，最后日等权，各级用 fsum/个数，跳过空组。CG、S 的 rate 对 0/1 出手标志同法计算。（cl253_core.py:17–21；cl253_run.py:273–274,379–411,480–496,534–536；cl245_core.py:42–53；core.py:50–52,165–196）
> 
> - **C** 用 Λ∪{0}。每个可替换窗都算出手，包括 λ=0；增量 H(r,p)。选 U 最大，精确同分依次取小 λ、大 α。外折用所选参数计算同式，修正后轨迹为 y₀−T_{a}−p。（cl253_run.py:394–396,402–405,525–529；cl253_core.py:125–127；cl244_core.py:14–19,84–86）
> - **CG** 用 Λ。分数 s=1000M(p)，仅 s 有限且 s>τ 时出手，增量 H(r,p)。内层按下述规则联合选 α、λ、τ；外折用所选模型与 λ 重算 s，沿用所选数值 τ。（cl253_run.py:397–401,408–411；cl253_core.py:130–135；cl248_core.py:42–51）
> - **S** 用 Λ。对账本全部 14L 个替换 j，以各自存储的 Top-1 轨迹 Yⱼ 和替身真值 z=y₀−p 算 dⱼ=ADE(y₀,z)−ADE(Yⱼ,z)；ADE 为每帧欧氏距离之和乘 1000 再除以 30。取首个最大者 j*（槽 1…14、槽内 i=0…L−1 的顺序），存分数 s=dⱼ*、全局行号 row_offset+j* 及实际增量。实际增量用同一 j* 和 z′=y₀−r 重算 ADE 差。内层以该增量调参；外折重选该窗最佳替换，s 有限且 s>所选 τ 才兑现实际增量。（cl240_core.py:15–17,39–61；cl243_core.py:64–75；cl253_run.py:191–197,439–470,480–497,534–537）
> 
> CG、S 各自对每个 (α,λ) 的内层有限分数建 12 点网格，按编号为 +∞、升序窗等权 type-7 分位数（概率依序 .99,.98,.95,.90,.85,.75,.65,.50,.25）、−∞、0；空集全为 +∞。保留 Umax−U≤10⁻⁶ mm 的候选，依次取小 λ、大 α、低 rate、小网格编号。（core.py:20–22,202–224；cl245_core.py:42–53；cl253_core.py:116–121；cl253_run.py:398–401,408,486–494,534–535）
> 
> **F　逐窗总量。** C、CG 记 Gc+增量；S 先复制 Gc，仅在出手窗加实际增量。未出手或不可替换窗保留 Gc，增量为零。逐窗记录 fold、replaceable、基线与三臂总量，以及 CG、S 的整数出手标志；C 的出手标志就是 repl。（cl253_run.py:375–376,404–410,481–495,515–517,525–546；cl245_core.py:61–65）

`cl300_codex_review_cl298_and_addendum04/REVIEW_CODEX_ADDENDUM04_v0_4.md:15-21`

> 5. **MUST-FIX — Define the population when seeds fail usability.** Draft §§1–3 lines 37–42 and §7 lines 90–92, 108–109. With only A and B usable, T_B in Noise requires *two* incoming ratios. Only A→B is eligible. Its three-seed readings and Fable’s three-seed prediction cannot be scored as registered. With zero or one usable seed, the four-endpoint policy also lacks an explicit rule for Δ and the main reading. State before freeze which results are descriptive or NA. A minimal conservative rule is to retain the registered two-/three-seed W analysis, give no primary W state below two, and mark a three-seed noise reading or prediction inapplicable when a required seed or pair is missing. Do not silently replace a two-source mean by one source. Evidence: Base:65–71, Noise:82,86–101,112–114 and Noise-01:38–43.
> 
> 6. **MUST-FIX — C-eval double-empty lookup.** Draft §5 line 68 assigns zero correction. The fitted lookup returns an absent value, which becomes NaN. The WOMD rule stops for a nonfinite table value at any window for any exclusion set, including a window outside the eventual acted set. Replace “P3 also empty: no correction” with that stop rule. N6’s missing-axis gate is a separate rule. Evidence: DEFINITION_MEMO_CL253_F0.md:9–11, analysis_core.py:50–65, PROMPT_CL279_SUPPLEMENT_01.md:11–12 and RULINGS_BY_REVIEWER_CL298_v0_1.md:7.
> 
> 7. **MUST-FIX — Restore N6 units and forced-off cases.** Draft §6 lines 74, 77–78. Use a dimensionless axis with mean frame norm 1, m_k in mm, and c=(κm_k/1000) sign(ip) v_k in metres. For example, m_k=100 mm and κ=0.5 gives a 0.05 m step. State that missing training layers and ip=0 are forced off with a NaN score *before* grid construction. With ip=0 and τ=−∞ the printed inequality alone would act and change rate or ties. M1 uses the ratio of two mm magnitudes with no further conversion. Evidence: cl248_core.py:42–51, cl259_core.py:84–130, SPEC_CL259_v1_2.md:43–45,52–57 and RULINGS_BY_REVIEWER_CL298_v0_1.md:10.
> 
> 8. **MUST-FIX — Scope zero extension and tuning by arm.** Draft §§5–6 lines 68–70,74,77–84. If baseline gain is 4 and S stays off, total gain is 4 and the S increment is 0. Line 70 can zero the total. C(F0) includes λ=0, treats each replaceable window as acted, has no τ, and uses exact U ties. M1/M2 inherit all parameters and N6-1se changes only τ. Replace the two universal statements with these exceptions and apply P6 only to gated searches. Evidence: DEFINITION_MEMO_CL253_F0.md:17–25, analysis_core.py:162–163,172–207 and cl290_run.py:780–803.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:249-254`

> | W4 | 主正面终点 | N6 − C-eval | +5.12 [2.44, 7.80]（CL259；N6 是六个一次前向对照里事后最好的一个） |
> | W2 | 关键次要终点 | S(F0) − N6 | +2.50 [0.63, 4.37]，乙（CL259）。另：CL290 的 E1 = T2 − T1 = +1.36 [−0.03, 2.76]，丁，是另一个构造（在 N6 加偏移库之上叠加本窗口替换）的量，不是 W2；CL290 设计里 E1 的对照取 T1 与 N6 中点值较大者，实现的结果是 T1 |
> | W1 | 次要终点 | S(F0) − C-eval | +7.62 [4.74, 10.50]（CL253） |
> | W3 | 次要终点 | C-train − S0（不修正） | 训练集的表在通过过滤的窗口上 +14.48；静止层不修正时合计 13.95（CL254，事后算术） |
> 
> 在同一批场景上 W1 = W2 + W4。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:258-268`

> W4、W1、W3 各是"某个策略相对它的参照的收益"：W4 是 N6（按速度层定步长、沿残差预测在层主轴上所指一侧走一步的一次前向修正）相对 C-eval；W1 是完整的 S(F0) 策略（方向先验、打分、门槛与本窗口的替换菜单合在一起，不单独识别其中任何一个成分）相对 C-eval；W3 是 C-train（训练集拟合的偏差表，v0 < 0.5 m/s 不修正）相对不修正。三者共用：
> 
> | 状态 | 写法 |
> |---|---|
> | 甲 | 收益为正（带不含 0），点值达到 Δ_W。带下端可以低于 Δ_W，不写成"收益至少 Δ_W" |
> | 乙 | 收益为正，点值低于 Δ_W；带不排除 ≥ Δ_W |
> | 丙 | 收益为正，带上端低于 Δ_W：有收益，但小于 Δ_W |
> | 丁 | 带含 0 或整个带在 0 以下，带上端低于 Δ_W：没有显示出收益，≥ Δ_W 的收益被排除。整个带在 0 以下时另写"该策略比它的参照差" |
> | 戊 | 分辨不了 |
> 
> W1 为甲时可以加一句"方向先验的选择策略相对评估折修正的收益在 WOMD 上再次出现"；W4 为甲时可以加一句"一次前向的定步长修正的收益在 WOMD 上再次出现"。别的状态不用"复现"一词。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:303-311`

> | P1 | 审查方，11:57（v0.3） | CL259 的真实结果之前 | W1 为甲，W1 = S(F0) − C-eval | 98.33% | 0.50 |
> | P1′ | 审查方，11:41（v0.2） | 同上 | 历史记录，不判分：同一个数字 0.50 最初是对基线为 C-train 的 W1 给的；那个量在 WOMD 上不算 | 98.33% | 0.50 |
> | P2 | 审查方，11:41 | CL259 之前 | W3 为甲 | 98.33% | 0.60 |
> | P3 | 审查方，11:41 | CL259 之前 | ≥ 5 m/s 层的偏差同向且训练集达到一半以上。当时没有写跨种子怎么判；按上面"偏差的方向"里"Ē > 0、T̄ > 0 且 T̄ ÷ Ē ≥ 0.5"一条判（恰为 0.5 算命中），受种子与格子可用性规则约束；判法写于 v0.5 | 不涉及带 | 0.70 |
> | P4 | 审查方，11:41 | CL259 之前 | 换对象动作集的供体比值在 0.6–0.9。当时没有写跨种子怎么判；按通过的种子的算术平均判，含端点，判法写于 v0.5 | 点值 | 0.75 |
> | P5 | 审查方，11:41 | CL259 之前 | 原生模态动作集的供体比值在 0.6–0.9；判法同 P4 | 点值 | 0.75 |
> | P6 | Codex 第 16 轮，11:55 | CL259 之前 | 选择在评估折修正之上再多 ≥ Δ_W（W1 的点值 ≥ Δ_W） | 点值 | 0.65 |
> | P7 | Codex 第 16 轮 | CL259 之前 | 训练集的表按 0.5 m/s 规则修正，收益 ≥ Δ_W（W3 的点值 ≥ Δ_W） | 点值 | 0.80 |
> | P8 | Codex 第 16 轮 | CL259 之前 | 换对象的供体比值在 0.6–0.9；判法同 P4 | 点值 | 0.70 |

## W1 evidence and W3 dependency

CL254's all-speed training table and all-speed development-fold table were measured. Pass/exempt rows are zero-extended contributions. Removing low-speed contributions from the first table leaves the arithmetic reference. A new restricted fit changes deciles and medians. Post-result arithmetic lacks a paired band for W3. The underlying effect of fit population is unresolved. Changing the W1 baseline also changes the current identity with W2 and W4 unless their policies and references are reconciled.

`cl254_training_split_bias/SPEC_CL254_v1_1.md:19-38`

> **训练 ego 记录（总体 TR）。** 判定规则与 `cl131/cache_build.py`（`b3d4303c…`）`build_window` 第 168–186 行相同：记录的 `center_objects_id` 等于该场景的 `sdc_id`。
> - 规则先在 dev H5 上验证：dev H5（CL248 `config_real.json` 的 `h5`）中，`center_objects_id` 等于缓存记录的 `sdc_id` 的记录恰为 2,915 条，且这些记录的 `center_objects_id` 是同一个固定取值（预期为 `ego`，见 `cl133_dev_to_241_and_783/evidence/step2/a3_783.csv` 的 `sdc_id` 列）。验证通过后，训练 H5 用"`center_objects_id` 等于该固定取值"判定 ego；验证不通过就停下报告。
> - 入选条件：评分用的 30 帧（第 21–50 帧，即未来的前 30 帧）全部有效；第 19、20 两个历史帧有效（dev 的全部窗口都满足这一条，见 CL247 实现细节第 19 条）。不满足的记录逐条件计数后排除。
> - 训练集里移动不足 2 m 的车辆（含 ego）不会成为中心对象（CL179 第 1 节）。所以 TR 里没有"几乎不动的 ego"。
> 
> **dev 总体。** 2,915 个窗口，分两类：
> - DEV-exempt：`a3_783.csv`（`b40aafc4dd72ec5abfb251dd8af8aeb876dc87c73397596c396a940b2691070d`）列出的 783 个场景，按 `scenario_id` 对应；
> - DEV-pass：其余 2,132 个（与训练集同样通过了过滤）。
> - 两类计数必须是 783 与 2,132，否则停。
> - 这个分类用到整段轨迹的累计位移，决策时拿不到。它只用于分解与比较，不用于任何修正。
> 
> **量的定义（训练集与 dev 用同一段代码）。**
> - 坐标：记录的输出坐标系（锚点帧位置为原点，+x 为锚点帧航向）。
> - v0：`cache_build.ego_features` 的 `ego_speed_t0_mps`（中心对象行）。在 dev 上重算的 v0 与特征表的 `dev.v0` 最大绝对差 > 1e-6 就停。
> - 速度层：P3 用 `cl240_core.speed_tier`（0.5、5 m/s）；P10 用 `cl243_core.decile_cuts` / `stratum_p10`。
> - 常速度外推 ŷ_CV：`cl247_core.cv_pred`；初始加速度与分档：`cl247_core.a0_est` / `a0_tier`。a0 不可估的记录（第 10–20 帧有任一帧无效，`a0_tier` 返回 −1）保留在总体与 P3 层的全部统计里，只从 P3 × a0 三档的统计中排除，并按总体计数。
> - 真值 y：未来前 30 帧的 x、y。dev 的真值只通过 `cl131/scoring.py` 的 `H5Truth`（`check_split`）读取；训练 H5 的未来字段用同样的字段名与取帧、有效位逻辑读取。不得绕过 `check_split` 直接读 dev H5 的未来字段。
> - 模型输出：S0 一次前向，`cl131/model_adapter.py`（`24348af8…`）的 `load_checkpoint_model` 与 `LabelFreeAutoBot.forward`，`matmul_precision='highest'`，checkpoint 路径与 SHA 取自各种子账本头部（CL248 `config_real.json` 的 `seeds[*].ledger` 下的 `HEADER.json`）。Top-1 与 ŷ_mix 的定义照 `cl240_core.top1_xy`、`cl247_core.y_mix`。
> - dev 的模型输出直接取账本里已存的 S0 行，不重新前向。
> - 误差：e = ŷ_0 − y；e_mix = ŷ_mix − y；位移残差 u = y − ŷ_CV（所以常速度外推的误差是 −u）。

`cl254_training_split_bias/SPEC_CL254_v1_1.md:63-75`

> ## 4. T3：训练集拟合的偏差表用到 dev
> 
> 每颗种子用自己的模型在 TR 上的 e：
> 
> - 表 T10：切点 = `decile_cuts`（TR 的 v0）；每层的修正 = 该层 TR 记录的 e 的逐时刻逐分量中位数（窗口等权，`cl244_core.stratum_median`）。
> - 表 T3：同法，层换成 P3。
> - 用到 dev 的全部 2,915 个窗口：G_T10(w) = `corr_gain(e_w, 表 T10[层(v0_w)])`，G_T3 同理。
> - 对照 G_dev10：CL244 的嵌套 C-med P10（dev 折拟合）。在本任务中照 `cl248_run.py` 的代码路径重算，必须与 CL244 的 `gain|C-med|P10` 逐位相同。
> 
> 报告（每个系统与三系统平均）：
> 
> - U(G_T10)、U(G_T3)、U(G_dev10)（三级均值与带）；
> - 配对差 G_T10 − G_dev10、G_T3 − G_dev10；

`cl254_training_split_bias/REPORT_CL254.md:12-17`

> - 规格第 1 节写"TR 里没有几乎不动的 ego"。TR 中 v0 < 0.5 m/s（静止层）的记录有 4,585 条（见第 3 节）。这里只报告计数，没有据此改动任何层或表。
> - T1 里有四个窗口数 ≤ 4 的 dev 格子，其分位数可以反解出逐窗的 u_x。本报告没有列出它们；真值运行写出的 `SUMMARY_DEV.json` 里原本有，已按用户 11-18 的答复删去；自动保存的 SSH 日志里的一份副本也按用户随后的指示抹去（见 2.1 开头）。本报告是此后重新渲染的第三版，前两版为 `734ed6da…a72b`、`94b37a69…8c61`，表格与数值三版相同。
> 
> ## 1. 汇总
> 
> 单位：收益 U 与 ADE 为 mm，位移与误差为 m。带为 `rep.mean_q` 的名义 98.75% 日级带。三个系统即三颗种子 20261006、20261007、20261008。TR = 51,814 条训练 ego 记录；dev = 2,915 个窗口（DEV-pass 2,132，DEV-exempt 783）。

`cl254_training_split_bias/REPORT_CL254.md:21-52`

> | 量 | 数值 [名义 98.75% 日级带] |
> |---|---|
> | E_T = U(G_T10)，三系统平均（mm） | -18.34 [-26.03, -10.66] |
> | T_half（mm） | 6.83 |
> | 6.1 的情形 | 乙 |
> | U(G_T3)，三系统平均（mm） | -20.14 [-27.76, -12.52] |
> | U(G_dev10)，三系统平均（mm） | 13.66 [7.29, 20.02] |
> | G_T10 − G_dev10（mm） | -32.00 [-36.87, -27.13] |
> | G_T3 − G_dev10（mm） | -33.79 [-39.06, -28.53] |
> 
> 规格 6.1 的条件：甲 = 带下端 > 0 且点值 ≥ 6.83；乙 = 带上端 < 6.83；丙 = 其余。
> 
> 三个 U 的 6 格零扩展贡献（P3 层 × {DEV-pass, DEV-exempt}，三系统平均）：
> 
> | 格（三系统平均，mm） | G_T10 | G_T3 | G_dev10 |
> |---|---|---|---|
> | 静止 × DEV-pass | 0.46 | 0.46 | 0.63 |
> | 静止 × DEV-exempt | -32.75 | -32.53 | -0.42 |
> | 中速 × DEV-pass | 3.02 | 1.48 | 2.84 |
> | 中速 × DEV-exempt | -0.07 | 0.03 | -0.04 |
> | 高速 × DEV-pass | 11.00 | 10.42 | 10.65 |
> | 高速 × DEV-exempt | 0.00 | 0.00 | 0.00 |
> | 6 格之和 | -18.34 | -20.14 | 13.66 |
> | 总量 U | -18.34 | -20.14 | 13.66 |
> 
> 规格 6.1 要求单独写明 DEV-exempt 格子的份额：
> 
> | 量（三系统平均，mm） | G_T10 | G_T3 | G_dev10 |
> |---|---|---|---|
> | DEV-pass 三格之和 | 14.48 | 12.36 | 14.12 |
> | DEV-exempt 三格之和 | -32.82 | -32.50 | -0.46 |
> | 其中 静止 × DEV-exempt | -32.75 | -32.53 | -0.42 |

`cl254_training_split_bias/REPORT_CL254.md:58-65`

> | 量 | 数值 |
> |---|---|
> | TR 高速层 Top-1 ADE 均值，三系统平均（mm） | 403.72 |
> | DEV-pass 高速层 Top-1 ADE 均值，三系统平均（mm，窗口等权） | 435.30 |
> | A = 两个三系统平均之比 | 0.9274 |
> | 各系统的比值（20261006 / 20261007 / 20261008） | 0.9316 / 0.9157 / 0.9355 |
> | 三个比值的平均 | 0.9276 |
> | A < 0.7？ | 否 → 不记"训练内误差明显更小" |

`cl254_training_split_bias/REPORT_CL254.md:124-129`

> | 总体 | 窗口数 | 静止 | 中速 | 高速 | 静止×减 | 静止×平 | 静止×加 | 中速×减 | 中速×平 | 中速×加 | 高速×减 | 高速×平 | 高速×加 | a0 不可估 |
> |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
> | TR | 51,814 | 4,585 | 16,725 | 30,504 | 662 | 3,887 | 36 | 4,747 | 7,453 | 4,525 | 2,990 | 22,533 | 4,981 | 0 |
> | DEV-pass | 2,132 | 185 | 696 | 1,251 | 30 | 151 | 4 | 193 | 313 | 190 | 124 | 906 | 221 | 0 |
> | DEV-exempt | 783 | 781 | 2 | 0 | 9 | 772 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 |
> | DEV-all | 2,915 | 966 | 698 | 1,251 | 39 | 923 | 4 | 193 | 313 | 192 | 124 | 906 | 221 | 0 |

`cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_01.md:7`

> 冻结版第 0、2.1 节定义训练目标为"通过冻结 `trajectory_filter` 的对象"。WOMD 转换后的场景元数据带官方 `tracks_to_predict`，而原生 `base_dataset.py`（c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3）第 324–335 行只在该字段不存在时才调用 `trajectory_filter`。nuPlan 场景没有该字段，训练走的是 `trajectory_filter` 分支。为使 WOMD 训练按定义走同一分支：**在训练用转换场景的元数据里不写入 `tracks_to_predict`（转换时去掉该键）**，其余转换与原生预处理代码不改。评估集（以自车为唯一目标，`only_train_on_ego=True`）不受影响，照 CL196 的做法。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_2_SKELETON.md:64-68`

> | 终点 | 定义 | 对应的 nuPlan 开发集结果 |
> |---|---|---|
> | W1 | S(F0) − 基线 | +7.62 [4.74, 10.50]（CL253，基线为 C-med） |
> | W2 | S(F0) − 主对照 | ［待填：CL259 的 K_j］ |
> | W3 | C-train − S0（不修正） | 训练集的表在通过过滤的窗口上 +14.48；静止层不修正时合计 13.95（CL254，事后算术） |

`cl253_swap_information_final_and_cg_f1/REPORT_CL253.md:11-16`

> - 记号照规格。三个系统为种子 20261006 / 20261007 / 20261008；"三系统平均"的点值是三个系统点值的算术平均，带由三个系统逐日平均的序列算出（v1.2 `Reporter.average`，同 CL244–CL248）。除另有说明，量的单位为 mm，增量是相对修正基线 C-med(P10) 的三级零扩展均值（全部 2,915 个窗口、日等权）。
> - 本任务全部量属事后追加（规格首段）。
> 
> ## 1. 摘要表
> 
> Δ = 3.18523 mm。带为名义 98.75% 日级带。全部窗口 2915 个，可替换窗口 2455 个。状态按规格 6.1 的表：甲（带下端 > 0，点值 ≥ Δ）、乙（带下端 > 0，点值 < Δ，带上端 ≥ Δ）、丙（带下端 > 0，带上端 < Δ）、丁（带下端 ≤ 0，带上端 < Δ）、戊（带下端 ≤ 0，带上端 ≥ Δ）。主判定只用三系统平均；各系统一列只作描述。

`cl253_swap_information_final_and_cg_f1/REPORT_CL253.md:392-399`

> | S(F0) - C-med(P10) | +7.620 [+4.740, +10.500] | +8.026 [+5.153, +10.900] | +8.717 [+5.776, +11.659] | +6.116 [+1.711, +10.522] |
> | S(F0) - CG(F0) | +5.916 [+3.452, +8.381] | +5.686 [+3.115, +8.257] | +6.456 [+3.167, +9.745] | +5.608 [+1.578, +9.637] |
> | S(F0) - CL248 S(F0) | +7.573 [+4.686, +10.460] | +7.807 [+4.952, +10.663] | +8.816 [+6.075, +11.558] | +6.095 [+1.422, +10.768] |
> | S(F1) - C-med(P10) | +5.243 [+1.950, +8.535] | +4.682 [+1.149, +8.215] | +5.135 [+0.436, +9.834] | +5.911 [+2.181, +9.640] |
> | S(F1) - CG(F1) | +2.723 [+0.279, +5.167] | +3.363 [+0.086, +6.641] | +2.704 [-0.916, +6.323] | +2.103 [-1.608, +5.813] |
> | S(F1) - CL248 S(F1) | +3.762 [+1.351, +6.173] | +3.353 [+0.337, +6.370] | +4.275 [+0.424, +8.127] | +3.657 [+0.502, +6.811] |
> | S(F1) - S(F0) | -2.377 [-4.938, +0.183] | -3.344 [-6.783, +0.095] | -3.583 [-8.046, +0.880] | -0.206 [-3.847, +3.436] |
> | S(F3) - C-med(P10) | +3.122 [+0.796, +5.448] | +1.845 [-1.059, +4.749] | +3.086 [+0.152, +6.021] | +4.434 [+0.037, +8.832] |

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:243-254`

> 点值或带缺失、非有限：该终点记 NA，它的读法记"无法判定"，其余终点照报。
> 
> **终点**
> 
> | 终点 | 角色 | 定义 | 对应的 nuPlan 开发集结果（开发集分析） |
> |---|---|---|---|
> | W4 | 主正面终点 | N6 − C-eval | +5.12 [2.44, 7.80]（CL259；N6 是六个一次前向对照里事后最好的一个） |
> | W2 | 关键次要终点 | S(F0) − N6 | +2.50 [0.63, 4.37]，乙（CL259）。另：CL290 的 E1 = T2 − T1 = +1.36 [−0.03, 2.76]，丁，是另一个构造（在 N6 加偏移库之上叠加本窗口替换）的量，不是 W2；CL290 设计里 E1 的对照取 T1 与 N6 中点值较大者，实现的结果是 T1 |
> | W1 | 次要终点 | S(F0) − C-eval | +7.62 [4.74, 10.50]（CL253） |
> | W3 | 次要终点 | C-train − S0（不修正） | 训练集的表在通过过滤的窗口上 +14.48；静止层不修正时合计 13.95（CL254，事后算术） |
> 
> 在同一批场景上 W1 = W2 + W4。

## WOMD hierarchy · W4 first, W2 first, W1 first or other explicit order

These alternatives give prominence to single-forward correction, the extra gain of the full selector over the strongest control, or the entire selector over evaluation calibration. W3 addresses training-only calibration. No joint success trigger; ranking conveys priority and scope. Comparator identity was chosen by a prespecified designation rule on observed development points, not by advance naming. The lead adopted a common hierarchy after results and after outside questions on held-out design and WOMD probabilities. Keep those roles distinct in the packet. The delta and passing-seed rules affect all choices.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_2_SKELETON.md:50-55`

> - **特征集 F0**（一次前向，36 列）：定义照 nuPlan（CL245 R-learn-rep / CL248 规格第 1 节）。WOMD 上的特征移植须先完成、冻结并取 SHA，移植只读历史帧与 S0 输出。
> - **S(F0)**：照 CL253 规格第 3 节的修复调参原样执行：α ∈ {0.1, 10, 1e3, 1e5, 1e7}，λ ∈ {0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0}，τ 取 P6 的 12 点网格；按自己的内层留出收益联合选；并列规则照 `cl253_core.select_joint3`。动作集为登记的单次替换。
> - **CG(F0)、C(F0)**：照 CL253 规格第 3 节，各自调参。
> - **一次前向的对照 ［待填］**：CL259 规格 v1.2 的 N1–N6 与 S_donor。原则：全部原样搬过来，不按 nuPlan 上的结果删减；CL259 的结果只用来指定下面终点 W2 里的"主对照"是哪一个，指定规则如下，冻结时把结果填进来。
>   - 若 CL259 中恰有一个对照使 K_j 的带上端 < Δ，主对照就是它；有多个时取其中对 C-med 增量最大的一个；一个都没有时，主对照取 N1–N6 中对 C-med 增量最大的一个。
> - **纯方向档与便宜动作集 ［待填］**：是否搬过来，取决于 CL259 规格 6.3 的结果；搬过来的只作描述量。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_3_SKELETON.md:60-64`

> - **S(F0)**：照 CL253 规格第 3 节的修复调参原样执行：α ∈ {0.1, 10, 1e3, 1e5, 1e7}，λ ∈ {0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0}，τ 取 P6 的 12 点网格；按自己的内层留出收益联合选；并列规则照 `cl253_core.select_joint3`。动作集为登记的单次替换。
> - **CG(F0)、C(F0)**：照 CL253 规格第 3 节，各自调参。
> - **一次前向的对照 ［待填］**：CL259 规格 v1.2 的 N1–N6 与 S_donor。原则：全部原样搬过来，不按 nuPlan 上的结果删减；CL259 的结果只用来指定下面终点 W2 里的"主对照"是哪一个，指定规则如下，冻结时把结果填进来。
>   - 主对照 = CL259 的 N1–N6 中，三系统平均对 C-med 的增量最大的一个；相差不超过 1e-6 mm 视为并列，取编号小的。不看带，也不看它与 S(F0) 的差。（v0.2 的规则分三种情况、要看带；改成一条是为了让主对照总是最强的那个一次前向对照，规则里没有可以事后解释的余地。）
> - **纯方向档与便宜动作集 ［待填］**：是否搬过来，取决于 CL259 规格 6.3 的结果；搬过来的只作描述量。

`cl259_direction_prior_selection_controls/REPORT_CL259.md:21-49`

> |---|---|---|---|---|---|---|---|---|---|
> | K1 | S(F0) − N1(F0) | +5.532 [+2.910, +8.154] | 甲 | +5.794 [+2.923, +8.665] | 甲 | +5.965 [+2.549, +9.381] | 甲 | +4.838 [+0.673, +9.003] | 甲 |
> | K2 | S(F0) − N2(F0) | +5.531 [+2.909, +8.154] | 甲 | +5.794 [+2.923, +8.665] | 甲 | +5.962 [+2.549, +9.374] | 甲 | +4.838 [+0.673, +9.003] | 甲 |
> | K3 | S(F0) − N3(F0) | +5.612 [+2.935, +8.289] | 甲 | +5.809 [+2.931, +8.687] | 甲 | +5.985 [+2.598, +9.371] | 甲 | +5.043 [+0.696, +9.390] | 甲 |
> | K4 | S(F0) − N4(F0) | +5.608 [+2.947, +8.269] | 甲 | +5.745 [+2.835, +8.655] | 甲 | +5.927 [+2.549, +9.306] | 甲 | +5.152 [+1.054, +9.250] | 甲 |
> | K5 | S(F0) − N5(F0) | +5.505 [+3.011, +7.999] | 甲 | +5.083 [+2.028, +8.138] | 甲 | +6.429 [+3.245, +9.612] | 甲 | +5.005 [+0.968, +9.041] | 甲 |
> | K6 | S(F0) − N6(F0) | +2.501 [+0.630, +4.373] | 乙 | +2.744 [-0.051, +5.538] | 戊 | +3.016 [+0.601, +5.432] | 乙 | +1.744 [-1.026, +4.515] | 戊 |
> | E7 | S(F0) − S_donor(F0) | +3.239 [+0.856, +5.622] | 甲 | +3.697 [+1.256, +6.138] | 甲 | +4.204 [+1.058, +7.349] | 甲 | +1.815 [-1.836, +5.466] | 戊 |
> 
> ### 1.2 按规格 6.2 归入的情形（三系统平均）
> 
> - 七个终点全部为甲：否。
> - K1–K6 中带上端 < Δ（丙或丁）的终点：无。
> - E7 的带上端 < Δ（丙或丁）：否。
> - 对应规格 6.2 的：**第四条（其余情形：没有任何终点的带上端 < Δ，且不是七个全部为甲）**。
> 
> ### 1.3 每个臂对 C-med(P10) 的增量与状态（mm）
> 
> | 臂 | 三系统平均 | 状态 | 20261006 | 状态 | 20261007 | 状态 | 20261008 | 状态 |
> |---|---|---|---|---|---|---|---|---|
> | C(F0)（CL253 复现） | +0.334 [-0.286, +0.955] | 丁 | +0.399 [-0.246, +1.044] | 丁 | +0.545 [-0.203, +1.293] | 丁 | +0.059 [-0.635, +0.753] | 丁 |
> | CG(F0)（CL253 复现） | +1.703 [-0.454, +3.861] | 戊 | +2.340 [+0.017, +4.663] | 乙 | +2.262 [-0.479, +5.002] | 戊 | +0.509 [-1.982, +2.999] | 丁 |
> | S(F0)（CL253 复现；终点所用的 S） | +7.620 [+4.740, +10.500] | 甲 | +8.026 [+5.153, +10.900] | 甲 | +8.717 [+5.776, +11.659] | 甲 | +6.116 [+1.711, +10.522] | 甲 |
> | N1(F0) 定步长 | +2.088 [+0.163, +4.012] | 乙 | +2.232 [-0.110, +4.574] | 戊 | +2.753 [-0.092, +5.597] | 戊 | +1.278 [-0.352, +2.908] | 丁 |
> | N2(F0) 限幅 | +2.089 [+0.165, +4.013] | 乙 | +2.232 [-0.110, +4.574] | 戊 | +2.756 [-0.088, +5.600] | 戊 | +1.278 [-0.352, +2.908] | 丁 |
> | N3(F0) 平滑基 | +2.008 [+0.006, +4.009] | 乙 | +2.217 [-0.139, +4.574] | 戊 | +2.733 [-0.087, +5.552] | 戊 | +1.073 [-1.168, +3.315] | 戊 |
> | N4(F0) 原生模态 | +2.012 [+0.074, +3.949] | 乙 | +2.281 [-0.101, +4.664] | 戊 | +2.790 [-0.013, +5.594] | 戊 | +0.964 [-0.658, +2.586] | 丁 |
> | N5(F0) 纵向限幅 | +2.115 [+0.341, +3.889] | 乙 | +2.944 [+0.645, +5.242] | 乙 | +2.289 [-0.048, +4.625] | 戊 | +1.112 [-0.639, +2.862] | 丁 |
> | N6(F0) 主轴符号步 | +5.118 [+2.440, +7.797] | 甲 | +5.282 [+2.389, +8.176] | 甲 | +5.701 [+2.430, +8.972] | 甲 | +4.372 [+0.615, +8.129] | 甲 |

`cl253_swap_information_final_and_cg_f1/REPORT_CL253.md:316-322`

> | S(F0) | 21.276 [13.765, 28.787] | +7.620 [+4.740, +10.500] | 53.2% | 43.8% | 39.8% | 52.1% | 63.973 | +14.507 | +49.466 | 566.4 / 435.0 |
> | C(F1) | 14.849 [8.275, 21.423] | +1.193 [+0.124, +2.261] | 84.2% | 56.0% | 41.6% | 35.6% | 20.034 | +1.315 | +18.719 | 1.0 / 1.0 |
> | CG(F1) | 16.176 [8.615, 23.736] | +2.519 [-0.576, +5.614] | 11.6% | 47.2% | 46.8% | 52.3% | 260.674 | +30.294 | +230.380 | 1.0 / 1.0 |
> | S(F1) | 18.899 [11.350, 26.448] | +5.243 [+1.950, +8.535] | 39.6% | 46.3% | 44.4% | 51.6% | 89.823 | +13.545 | +76.278 | 566.4 / 435.0 |
> | C(F3) | 14.646 [8.186, 21.107] | +0.990 [-0.099, +2.079] | 84.2% | 56.4% | 43.4% | 35.7% | 23.236 | +1.035 | +22.201 | 566.4 / 435.0 |
> | CG(F3) | 16.058 [8.536, 23.580] | +2.402 [-0.485, +5.289] | 8.4% | 46.4% | 46.3% | 52.9% | 314.362 | +48.290 | +266.072 | 566.4 / 435.0 |
> | S(F3) | 16.778 [9.711, 23.845] | +3.122 [+0.796, +5.448] | 49.2% | 45.5% | 40.8% | 49.8% | 63.967 | +7.859 | +56.107 | 566.4 / 435.0 |

`cl297_external_view_round21/PACKET_ROUND21_v1.md:92-98`

> 1. **What is and is not established** about what the window's own swap forward passes add beyond one forward pass? Reconcile S − N6 = +2.50 [0.63, 4.37] with E1 = +1.36 [−0.03, 2.76] and say which is the better estimate of which quantity. Name the most tempting overclaim in each direction.
> 2. **Why is T2 below S** (−0.98, band contains 0) although T2 can output what S outputs wherever its own-swap stage fires? Give the one explanation you consider most likely, the fact in section 5 that points to it, and whether a differently built combination of N6 and own swaps should be expected to exceed S, with a number.
> 3. **Mechanism of the one-forward gain.** M1 is indistinguishable from N6; N1 uses the same direction as M1 and gains +2.09; M2 loses 6.74; the top 3% of windows carry 4.85 of N6's 5.12 while 33 of 40 days are positive. State in one paragraph what the one-forward rule is doing, which earlier account this supports or refutes ("r̂ gives a usable direction but not a usable step"; "the usable information is one sign along a population axis"), and what it implies for how fragile the +5.1 is on new data.
> 4. **The simplest rule.** Given M1 ≈ N6, specify the one-forward rule you would carry forward as the method (direction, step, gate, what is tuned), and say what you would change, if anything, to make it less dependent on a few percent of windows.
> 5. **Stop or continue on this development set.** About twenty-one analyses have now been run on these 40 days. Either name the single further development-set experiment that is worth its cost (arms, endpoint, reading, your prediction), or argue that the next step should be the one-shot held-out test and say exactly which arms and which primary endpoint it should have.
> 6. **The paper.** The strongest constructive claim and the strongest negative claim that sections 2–5 support as they stand, each in one or two sentences, and the claim that would be overreach.
> 7. **Probabilities.** (a) Held-out days of this dataset, everything fixed in advance: N6 − C-med in state A; M1 − C-med in state A; S − N6 in state A; S − N6 with u < Δ; S − C-med in state A. (b) A second dataset (same architecture retrained on the Waymo Open Motion Dataset, about 5,900 evaluation windows, labels unread, Δ = 1% of native error there, 98.33% scenario-level intervals): three probabilities summing to 1 for S − N6 (state A; C or D; anything else); N6 − baseline in state A; S − baseline in state A.

`cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:14-19`

> - 依据：CL290 第 1 部分报告（`16dcb2a1b88653cb1c08fe5bf0ae41d5e31c96b6daaedac099f0e63e49c9ffa0`）；第 21 轮问询（材料包 `96ca4e48e80b07da2994022819e28002cfd45cd71ed3bd0fde33c9aac4082a73`；Codex `29ddbad8095d063fe124b9603bc812ea4caa9b032fd43b1a6bca66cced88cc20`；Fable 5.2 `4567ca5dc09f8b12c680bd9957d562b1866f5a561850c04dbea3eddaf8de61ea`）。
> - 第 1 条：选择与一次前向修正这条线，在 nuPlan 开发集上不再做新实验。噪声对照（CL286）是已冻结登记的执行，不在此列。
> - 第 2 条：nuPlan 留出集与 WOMD 上，主正面终点为"一次前向规则对基线"（N6 − 基线，N6 照开发集上拟合的做法原样）；关键次要终点为"选择 − N6"。这替代了此前以"选择 − 基线"为首的排法；Codex 第 21 轮提的"留出集上以 E1 为主终点、带 T1、T2"不采用，理由是它与 CL290 设计里事先写下的规则（E1 为丙或丁即不带 T2）相违。
> - 第 3 条：WOMD 补充说明 04 的终点为四个：W1 = S(F0) − C-eval，W2 = S(F0) − N6，W3 = C-train − S0，W4 = N6 − C-eval；每个终点的区间水平为 98.75%（替代用户 2026-11-18 11:46 裁定的 98.33%）。这一改动发生在看到 nuPlan 开发集的 CL259、CL290 结果之后、任何 WOMD 评估真值读取之前。
> - 第 4 条：描述臂（不进入判定）为 M1（N6 的出手窗口与步长，方向取 r̂ 的完整方向）、M2（N6 的参数冻结，r̂ 取别的窗口的）、N6 的"一个标准误门槛"版（门槛向不出手一侧取；具体定义写进补充说明 04 与第二轮登记，写定后不在 nuPlan 开发集上验证）。T1、T2 与偏移库不带。
> - 主对照仍是 N6：按第 31 次推送（`449a4a89d4c29d7b831d0f3c63273cf3a061fb73`，早于 CL259 的结果）留档的规则定出，不因 M1 与它分不出而更换。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:182-203`

> **N6（主一次前向臂）**：照 CL259 规格 v1.2 第 2 节，以 `cl259_core.n6_fit`、`n6_lookup`、`n6_inner`、`n6_corr`、`gate_nan` 为准。
> - 对一个排除集，训练窗口按 P10 速度层 k 分组。主轴 v_k：该层未中心化残差矩阵（每行 60 维）的第一右奇异向量，写成 30 × 2，符号取 x 分量之和 ≥ 0，缩放到逐帧范数的均值为 1；它没有量纲。步长基准 m_k：该层训练窗口 g(r) 的中位数，单位 mm。
> - 修正 c = (κ · m_k ÷ 1000) · sign(⟨r̂, v_k⟩) · v_k，单位 m；κ ∈ {0.05, 0.1, 0.2, 0.3, 0.5, 0.75, 1.0}。例：m_k = 100 mm、κ = 0.5 时，修正的逐帧范数均值为 0.05 m。
> - 门槛分数为 |⟨r̂, v_k⟩|，分数 > τ 才出手。两种窗口强制不出手：所在层没有训练窗口的；⟨r̂, v_k⟩ = 0 的。它们的分数在构造门槛网格之前就置为 NaN，既不出手，也不进入网格的分位点。
> - 它是 v0.3 留档规则指定的 W2 的对照（CL259 中 N1–N6 里对 C-med 增量最大者：N6 +5.118，其余五个在 +2.0 至 +2.1）。
> 
> **S(F0)（选择臂）**：照 CL253 规格第 3 节，以 `cl243_core.dhat` 与 `best_first` 为准。先验 p = λ r̂。对本窗口每个登记的单次替换，伪目标取 S0 的输出减 p，分数 = S0 输出对伪目标的 ADE − 该替换的输出对伪目标的 ADE（mm）；取首个最大者（并列按账本顺序）；分数 > τ 才出手。出手后的增量用本窗口的残差算（目标取 S0 的输出减本窗口的残差，`cl240_core.gains`；CL259 的写法是 `cl259_core.window_realized`）。分数与赢家只由先验与账本输出决定，本窗口的残差只用于兑现。（"g(p) − g(p + δ)"是这个分数的代数写法，数值路径以上述函数为准。）
> 
> **CG(F0)、C(F0)、N1–N5、S_donor**：照 CL253 规格第 3 节与 CL259 规格 v1.2，各自调参，只作描述；全部搬过来（用户 22:50 裁定）。S_donor：用本窗口的先验 p 在**供体窗口**的账本输出上打分并取首个最大者（`cl259_core.pick_dhat`），兑现时把供体的 S0 输出减本窗口的残差当作目标、在供体的输出上算（`window_realized`），等价于把供体那个替换相对供体 S0 的偏移加到本窗口上。供体由 `cl259_core.first_donor` 定：可替换窗口中，同 P3 速度层、别的场景（nuPlan 上是别的车日）、按排序键 1 + |v0| 的名次最近者；不用任何真值；没有供体的窗口不出手。
> 
> **三个描述臂**（用户 21:52 裁定；都不进入判定）：
> - **M1**：只在 N6 实际出手的窗口上，把修正换成 κ* · (m_k ÷ g(r̂)) · r̂。m_k 与 g(r̂) 都以 mm 计，比值无量纲，r̂ 以 m 计，不再做别的换算。κ*、r̂ 都取 N6 选出的那一组；g(r̂) = 0 的窗口保留 N6 的修正。不调参。
> - **M2**：N6 的 α*、κ*、数值 τ* 全部冻结。外层折 a 下的窗口 w，供体 d 同 S_donor。把 r̂ 换成供体的预测：供体窗口在同一外层折 a、同一 α* 下的预测，模型的排除集为 {a, d 所在的折}（d 在折 a 时为 {a}）。v_k、m_k 取 w 自己那一层、排除集 {a} 的。用这个内积重新判门槛。没有供体、所在层没有训练窗口、或内积为 0 的窗口不出手。出手窗口可以与 N6 不同。不调参。（以 `cl290_run.py` 第 777–803 行的外层块为准。）
> - **N6-1se**：α、κ 取 N6 选出的值不变，门槛改选（用户 22:50 确认）。
>   - 候选：同一 (α*, κ*) 的 12 个门槛行，含"全不出手"的 +∞ 行。
>   - U* 与 SE 都取 N6 选中的那一行（α*, κ*, τ*）的：U* 是它的内层留出收益；SE 是它的内层留出场景的逐场景增量（相对 C-eval；不出手、强制不出手与不可替换的场景都记 0，全部留在样本里）的样本标准差（除以 n − 1）再除以场景数的平方根。SE 不取各候选行自己的。
>   - 在 U ≥ U* − SE 的行里取出手率最低的；出手率相同取网格号小的。不另加容差。
>   - 内层留出的场景少于两个时 SE 无定义：停止并报告。
>   - 例（合成数字）：四个场景，分数 1、2、3、4，过门后的增量 0、0、0、4 mm。N6 选中只放行第四个场景的行，U* = 1，SE = 2 ÷ √4 = 1；全不出手的行 U = 0 ≥ U* − SE = 0，出手率最低，N6-1se 选它。
>   - 这个定义写于 21:58，没有在 nuPlan 开发集上试过，写定后也不在那里验证。
> 
> **不搬的**：CL290 的 T1、T2 与偏移库（CL290 设计里事先写下的规则：E1 为丙或丁即不带 T2；E2 的带下端 > 0 才把一次前向臂换成 T1；实测两者都为丁）；CL259 的 S⁺、S_dir、S⁺_cheap、S_perm、S_rand58。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:210-218`

> - 主判定用通过可用性门（冻结版第 4 节第 2 项）的种子的平均：先在每个场景上对这些种子取平均，再做场景重抽。各颗种子自己的数只作描述。
> - Δ_W = 0.01 × 通过可用性门的各颗种子 S0 的 Top-1 ADE 在最终评估窗口集上的场景等权均值的平均（与 nuPlan 的 Δ 同一规则）。它在全部种子的读取完成之后、任何终点的带与状态算出之前算出并记录，之后不改。它由同一批窗口算出，按固定参照使用，带不含它的抽样误差。
> - 三颗都通过：用三颗。只有两颗通过：用这两颗，并在每处写明"三颗登记种子中两颗通过"。
> - **只有一颗通过**：Δ_W 与合并的量记 NA；W1–W4 不判状态（记"无法判定"）；本节的描述读法（描述臂、偏差的方向、12a）也都不套用。只报这一颗的数值。
> - **没有一颗通过**：报三颗的可用性门结果；Δ_W、合并的量与全部读法记 NA。
> - 没通过的种子：它的误差类量照冻结版存档、不解读；缺失的种子对逐一列出。
> - 第 9、10 项的读法每条都要求三颗种子（噪声对照登记第 5 节）。有任何一颗没有通过可用性门：这些读法记"不适用"，只报通过的种子的数值。N2 的 T_B 是进入种子 B 的两条定向迁移比的平均；缺一条时 T_B 与 S_B 记 NA，不用剩下的一条代替。第 7、11 项照冻结版只对两颗都通过的种子对作解读。
> - 缺数：任何读法所需的量缺失、所在格子为空或分母为零，该读法记 NA 并报缺失的个数，不落入别的分支。噪声对照登记第 5 节的规则照原来的顺序判（含 N2 的第 0 步）：一个谓词所需的输入有缺时，若已有的输入足以在逻辑上判定它（"任一颗"型的已有一颗满足；"三颗都"型的已有一颗不满足），照判；否则该谓词无法判定，判读到此为止，只报数值。
> - 预测表里的 P1–P15 逐条都没有写明按几颗种子判（P1、P2 所在的早期草稿另有一句"只有两颗通过时用通过的种子"）。v0.6 起一律按通过的种子的平均判，至少要两颗通过；只有两颗时照判并注明；少于两颗记"不适用"。终点或所需的量为 NA 时，相关预测记"不适用"，不算作"其余"一档的命中。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:220-231`

> **带**
> - **重抽**。本稿定义的量（第 9、10、12 项与第 13–15 项）用一张 20,000 行的场景重抽索引矩阵，百分位区间（`numpy.quantile` 线性插值）。生成办法：建一个 `Generator(PCG64(20261115))`，先调用 `integers(0, n, size=(2000, n))` 得到第 1–2,000 行，这就是冻结版第 4 节的矩阵（已核：调用形式照 CL197 `statistics_core.py` 第 106–107 行，探针阶段的种子为 20261114，正式评估按冻结版第 78 行为 20261115；CL279 `stand_in.py` 第 157 行同此）；不重建生成器，接着调用 `integers(0, n, size=(18000, n))` 得到第 2,001–20,000 行；n 为最终评估窗口集的场景数，行内的位置对应最终窗口集的序号。程序里断言前 2,000 行与冻结版的矩阵逐元素相同。各颗种子、各个配对差、各个子总体与各个水平都用这同一张矩阵，所以每一次重抽里 W1 = W2 + W4 都成立。冻结版第 1–8 项只用前 2,000 行，做法不变。
> - 增到 20,000 次的理由：状态是把带的两端与 0、Δ_W 相比的门槛式读数，端点的蒙特卡罗抖动本身就能改变状态。2,000 次时 95% 带每一端靠约 50 次抽取，20,000 次时约 500 次；给早先的预测判分用的 98.33% 带每一端由约 17 次增到约 167 次。
> - 区间类型取百分位区间，依据一次不读真值的核对（`cl314_interval_coverage_check\coverage_check.py` `d72dc7ee2cacfd1ad5ed4ee2135cd6a1e82d4f9fd1941109850c42e4aaad2aac`，结果 `COVERAGE_CHECK.json` `4a4efa4f673d07d102cb4be6eb9342f55ad8e6597d3b3630d917cfc0782b0b10`；判据先于运行写进假设与推理台账，取自 Fable 第 23 轮回答里的改选条件）：把 nuPlan 开发集上三颗种子平均的逐窗对比（N6 − 基线、S − N6、S − 基线，2,915 窗）当作总体，独立抽 5,858 个作为一个数据集，做 2,000 次重抽的 95% 百分位区间，重复 2,000 个数据集。总体均值落在区间之外的比例，两侧分别为 2.95% / 3.2%、2.8% / 2.35%、3.15% / 3.05%（名义各 2.5%，蒙特卡罗标准误约 0.35%），覆盖率 93.8%–94.9%；没有一侧超过事先定的 4%，不改用 BCa。局限：总体是 nuPlan 开发集的经验分布（其中最大的 3% 窗口占了均值的九成以上），WOMD 上的尾部可能不同；只核了独立抽样下的覆盖。
> - 本稿定义的量：任何一次所需的重抽无定义，该量的带报 NA。冻结版第 1–8 项照 CL197 的做法（见第 9、10 项第 1 条）。
> - **W1–W4 各用 95%**（两端 0.025 与 0.975），每张表的表头写明水平。理由（第 23 轮两份回答一致）：对多个终点做 Bonferroni 保护的是把它们合起来的结论（"至少一个成立"之类），本稿没有这样的结论，每个终点各有各的读法；在甲–戊的状态表下把带加宽并不更稳妥，它让"下端 > 0"与"上端 < Δ_W"同时变难，把结果从甲、乙、丙与丁都推向唯一没有信息的戊；98.75% 的带比 95% 宽约 27%，相当于丢掉约 38% 的场景；nuPlan 上的 98.75% 来自那边登记的四个确认性参数与 40 个日簇的重抽，名义数字相同不等于覆盖相同；冻结版自己的分析与可用性门用的是 95%。代价：nuPlan 一栏（名义 98.75% 的日级带）与 WOMD 一栏的同一个状态字母建立在不同的水平上，并列时须写明；nuPlan 上按 98.75% 判为甲的对比按 95% 判也是甲。此前各版写的是 98.75%（用户 21:52 裁定，替代 11:46 的 98.33%）。
> - 本稿的描述量的带用 95%（写成固定的数字，以后终点的水平若再改动，它不跟着变），标为描述性的：各描述臂与描述对照相对 C-eval 的增量，以及 N6 − M1、M2 − C-eval、N6 − M2、N6-1se − N6、C-eval − C-train（每颗种子的与合并的都给）；第 12a 项每颗种子的比值；第 12b 项评估窗口上每颗种子的均值。
> - 第 9、10 项每颗种子的量用 98.75%（见第 9、10 项第 1 条；用户 12:22 确认）：均值类的量（P̄、平均收益、最坏损失、原生误差的变化、窗内 Spearman 的均值及其排除计数、两个账本最优替换相同的窗口占比、候选数对齐版的均值）与比值（ρ、ρ_b、R、T、S）。
> - 只报点值的：第 9、10 项跨窗口的 Spearman（P 对 H、H 对 H′）；第 9、10 项三颗种子的算术平均（噪声对照补充说明 01 第 5 项）；并列的 U32（照冻结版第 5 项交付的区间规则，不另算）；第 12a 项各颗比值的算术平均；训练集一侧的全部汇总量（场景重抽的索引不适用于训练记录）；第 12b 项的中位数与半样本众数；第 11 项。冻结版原有各项照旧。
> - 小格子：对外报告的任何格子（评估窗口或训练记录），单位数 ≤ 4 时不写它的分位数（含中位数与半样本众数），只报个数；这条规则优先于本稿别处对该格子的报告要求。偏差方向的读法里，单位数 ≤ 4 的格子视同为空（见下）。冻结版第 1–8 项原有的报告规则不变。
> - 点值与带分开记：带缺失只使依赖带的读法与预测不可用，点值照报、依赖点值的预测照判。
> - 带只含以这几颗 checkpoint 为条件的场景抽样误差，不含重新训练的差异。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:233-280`

> **状态**（以 `cl253_core.state` 为准，按下面的顺序判；Δ 换成 Δ_W）
> 
> | 状态 | 条件 |
> |---|---|
> | 甲 | 带下端 > 0，点值 ≥ Δ_W |
> | 乙 | 带下端 > 0，点值 < Δ_W，带上端 ≥ Δ_W |
> | 丙 | 带下端 > 0，带上端 < Δ_W |
> | 丁 | 带下端 ≤ 0，带上端 < Δ_W |
> | 戊 | 带下端 ≤ 0，带上端 ≥ Δ_W |
> 
> 点值或带缺失、非有限：该终点记 NA，它的读法记"无法判定"，其余终点照报。
> 
> **终点**
> 
> | 终点 | 角色 | 定义 | 对应的 nuPlan 开发集结果（开发集分析） |
> |---|---|---|---|
> | W4 | 主正面终点 | N6 − C-eval | +5.12 [2.44, 7.80]（CL259；N6 是六个一次前向对照里事后最好的一个） |
> | W2 | 关键次要终点 | S(F0) − N6 | +2.50 [0.63, 4.37]，乙（CL259）。另：CL290 的 E1 = T2 − T1 = +1.36 [−0.03, 2.76]，丁，是另一个构造（在 N6 加偏移库之上叠加本窗口替换）的量，不是 W2；CL290 设计里 E1 的对照取 T1 与 N6 中点值较大者，实现的结果是 T1 |
> | W1 | 次要终点 | S(F0) − C-eval | +7.62 [4.74, 10.50]（CL253） |
> | W3 | 次要终点 | C-train − S0（不修正） | 训练集的表在通过过滤的窗口上 +14.48；静止层不修正时合计 13.95（CL254，事后算术） |
> 
> 在同一批场景上 W1 = W2 + W4。
> 
> **读法（事先写定）。每个状态只写它的判据支持的话。**
> 
> W4、W1、W3 各是"某个策略相对它的参照的收益"：W4 是 N6（按速度层定步长、沿残差预测在层主轴上所指一侧走一步的一次前向修正）相对 C-eval；W1 是完整的 S(F0) 策略（方向先验、打分、门槛与本窗口的替换菜单合在一起，不单独识别其中任何一个成分）相对 C-eval；W3 是 C-train（训练集拟合的偏差表，v0 < 0.5 m/s 不修正）相对不修正。三者共用：
> 
> | 状态 | 写法 |
> |---|---|
> | 甲 | 收益为正（带不含 0），点值达到 Δ_W。带下端可以低于 Δ_W，不写成"收益至少 Δ_W" |
> | 乙 | 收益为正，点值低于 Δ_W；带不排除 ≥ Δ_W |
> | 丙 | 收益为正，带上端低于 Δ_W：有收益，但小于 Δ_W |
> | 丁 | 带含 0 或整个带在 0 以下，带上端低于 Δ_W：没有显示出收益，≥ Δ_W 的收益被排除。整个带在 0 以下时另写"该策略比它的参照差" |
> | 戊 | 分辨不了 |
> 
> W1 为甲时可以加一句"方向先验的选择策略相对评估折修正的收益在 WOMD 上再次出现"；W4 为甲时可以加一句"一次前向的定步长修正的收益在 WOMD 上再次出现"。别的状态不用"复现"一词。
> 
> W2 = S(F0) − N6：
> 
> | 状态 | 写法 |
> |---|---|
> | 甲 | S 高于 N6（带不含 0），点值达到 Δ_W |
> | 乙 | S 高于 N6，点值低于 Δ_W；≥ Δ_W 的优势没有排除 |
> | 丙 | S 高于 N6，但优势的上界低于 Δ_W |
> | 丁 | S 相对 N6 的优势的上界低于 Δ_W。这包括 N6 高于 S 的情形，无论高多少；整个带在 0 以下时另写"N6 高于 S" |
> | 戊 | 分辨不了 |
> 
> W2 的结论只对 S(F0) 与 N6 这两个各自调参的策略成立，不外推到任何别的换对象的用法，也不说明差别来自哪种机制。

`cl265_womd_addendum04/RULINGS_2026-11-19_1142_endpoint_level_and_gpu_rule.md:12-14`

> ## 裁定的内容
> 
> 1. **W1–W4 各用 95% 的带**（两端 0.025 与 0.975）。这一条替代用户 2026-11-18 21:52 裁定里的 98.75%（记录 `RULINGS_2026-11-18_2152_endpoints_after_cl290.md`）。写法见补充说明 04 草稿 v0.9（`WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_9.md`，`57dbba9aefe1d073a9970bd1ac68c98c78681eff7bcdd041dac6b30d93f518b1`）第 7 节"带"。依据是第 23 轮问询的两份回答（Codex `579ac66bf0d1e05b9a5b3f7f8b705a2e6e7b5afc4ae3ff1147dcf91838a05cd5`，Fable 5.2 `cf660f6899bf3d27c2a0ca4ff35568692376907a11511d73913cf1b39f92f845`）与审查方的处理（`cl315_rulings_after_round23\RULINGS_BY_REVIEWER_2026-11-19_round23.md`，`7e0dc0ea7440e8784ad334fad4fa1ba70ade69a1c3cc354d92041592a3f974cf`）。

`cl300_codex_review_cl298_and_addendum04/REVIEW_CODEX_ADDENDUM04_v0_4.md:7-9`

> 1. **MUST-FIX — Positive endpoint readings exceed the state criterion.** Draft §7 lines 92, 103–106. At Δ=3, a point of 3.2 with band [0.1,6] is 甲 for any W endpoint. The interval supports positive gain and admits gain below 3. At 2 [1,2.8], W1 is 丙 despite positive gain. For W1/W3/W4 say “the point reaches Δ and the band excludes zero”, or “the upper end falls below Δ”, as applicable. For W1 name the complete S(F0) policy. The contrast does not isolate the direction prior. For W2, −8 [−9,−7] is 丁. Replace “within Δ of S” with “the upper bound on S’s advantage over N6 is below Δ”. This also covers an N6 advantage of any size. Evidence: SPEC_CL259_v1_2.md:88–105 and cl253_core.py:193–201.
> 
> 2. **MUST-FIX — M2 does not identify a mechanism.** Draft §7 line 107. Suppose M2−C-eval is −2 [−3,−1] and N6−C-eval is −4. Donor substitution lost, yet the own-window policy did worse. Conversely, M2 at +2 [1,3] with N6 at 0 is compatible with a useful matched donor policy and no net N6 gain. M2 changes the inner product, sign and acted set and may use a different model key. Write only “the donor-prediction policy improves/worsens ADE relative to C-eval” or “the band includes zero”. Mark this as a WOMD-specific reading chosen after CL290. The original own-information reading also required a paired N6−M2 contrast under a different condition. Evidence: DESIGN_CL290_v0_1.md:59–60,81 and cl290_run.py:793–803,883–890.

## Historical forecast events · shared by W1–W4

W1 changes must not silently redefine the recorded C-eval forecasts. P7 uses the original point threshold, not the A-state decision. P11/P12 have three components including a pre-designation N6 contrast. Both were elicited at 98.33%; label later two-passer scoring separately. Historical forecast and origin inclusions are needed only to preserve the events. No request to repeat votes or forecasts.

`cl267_external_view_round16/PACKET_ROUND16_v1.md:78-82`

> 5. Name the one element which, if left out of the pre-specification, would most weaken dataset 2 as an independent test of items 1 to 4 of section 2.
> 6. Give probabilities for dataset 2 (three-seed mean, point estimates):
>    (a) the training-fitted correction, applied as in your answer to question 2, reduces ADE by at least Δ_W;
>    (b) selection reduces ADE by at least Δ_W beyond the baseline you chose in question 1;
>    (c) the placebo-truth ratio for swaps lies between 0.6 and 0.9.

`cl267_external_view_round16/response_codex/RESPONSE_ROUND16.md:11-15`

> 6. **My probabilities for the WOMD three-seed point estimates**
> 
>    - **(a) 80% that correction gains at least Δ_W.** The B2 gain on dataset 1 was 13.95/318.5 = 4.38%. Retaining a quarter of that relative gain would clear 1% on WOMD. How well the training ego records cover WOMD evaluation speeds is the main uncertainty.
>    - **(b) 65% that selection gains at least Δ_W beyond A2.** The incremental gain was 7.62/318.5 = 2.39%, so WOMD must retain about 42% of that relative gain. This requires the predicted residual to align with an available swap in enough scenarios after the speed bias has been corrected.
>    - **(c) 70% that the placebo-truth ratio lies between 0.6 and 0.9.** The observed 0.78 has room to fall by 0.18 or rise by 0.12. Maximizing over the same swap menu with either future gives a reason to expect substantial placebo gain again. Closer matches between futures on WOMD could push the ratio across the nearer upper boundary.

`cl297_external_view_round21/PACKET_ROUND21_v1.md:98`

> 7. **Probabilities.** (a) Held-out days of this dataset, everything fixed in advance: N6 − C-med in state A; M1 − C-med in state A; S − N6 in state A; S − N6 with u < Δ; S − C-med in state A. (b) A second dataset (same architecture retrained on the Waymo Open Motion Dataset, about 5,900 evaluation windows, labels unread, Δ = 1% of native error there, 98.33% scenario-level intervals): three probabilities summing to 1 for S − N6 (state A; C or D; anything else); N6 − baseline in state A; S − baseline in state A.

`cl297_external_view_round21/response_codex/RESPONSE_ROUND21.md:47-55`

> For Waymo I use its own 1% threshold and 98.33% scenario-level bands. My starting points are the development gains as fractions of native error. For N6, S and S − N6, respectively, (5.12, 7.62, 2.50)/318 ≈ (1.61%, 2.40%, 0.79%). I allow more uncertainty about those gain sizes after retraining on a second dataset.
> 
> | (b) Waymo event | Probability |
> |---|---:|
> | S − N6 in A | 18% |
> | S − N6 in C or D | 50% |
> | S − N6 in any other state | 32% |
> | N6 − baseline in A | 55% |
> | S − baseline in A | 72% |

`cl297_external_view_round21/response_fable52/RESPONSE_ROUND21.md:83-87`

> **(b) Waymo.** In units of native error, the development effects are N6 1.61%, S 2.40% and S − N6 0.79%, against Δ = 1%. Scenario-level bands on about 5,900 windows will be tight, so the point value decides the state. A model evaluated in-distribution probably leaves less predictable residual, so I shrink the effects.
> 
> - S − N6: state A 0.12; C or D 0.55; anything else 0.33.
> - N6 − baseline in state A: 0.40.
> - S − baseline in state A: 0.50.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:218`

> - 预测表里的 P1–P15 逐条都没有写明按几颗种子判（P1、P2 所在的早期草稿另有一句"只有两颗通过时用通过的种子"）。v0.6 起一律按通过的种子的平均判，至少要两颗通过；只有两颗时照判并注明；少于两颗记"不适用"。终点或所需的量为 NA 时，相关预测记"不适用"，不算作"其余"一档的命中。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:299-315`

> 每条预测按它原问的事件判分。只判命中或不中，不算适当评分。原问的区间水平是 98.33% 的，判分时用同一张 20,000 行的矩阵另取一条 98.33% 的带（即 1 − 0.05 ÷ 3；两端 0.05 ÷ 6 与 1 − 0.05 ÷ 6），只用于给这些预测判分，不用于任何终点的状态或读法。按点值问的按点值判。"水平"一栏写"推定"的，是预测当时没有随它记下水平、按当时生效的规则推定的；这样的判分标为事后判分。P10–P12 各含三项，逐项判、逐项记不适用。P13、P14 写成时没有记录水平，当时生效的规则也没有给描述对比规定水平：水平记"没有记录"；在 95%（实际报告的带）与 98.75%（同一张 20,000 行的矩阵另取、只用于判分的带）下各判一次，两者一致才记命中或不中，不一致记"取决于水平，不判分"（P13：95% 的带含 0 为命中，98.75% 的带不含 0 为不中；P14：98.75% 的带上端 < 0 为命中，95% 的带上端 ≥ 0 为不中；端点恰为 0 算含 0）。这条规则依据第 24 轮 Fable 5.2 的回答，用户 2026-11-19 12:22 裁定；Codex 的回答是不判分。两份独立复审此前要求水平没有记录的预测不判分或标为事后判分（v0.4 复审第 9 条，v0.5 复审第 5 条）。P13、P14 依赖带；P15 只依赖点值，点值与 Δ_W 有限且至少两颗种子通过即判。
> 
> | 编号 | 谁，何时 | 相对 nuPlan 结果 | 原问的事件 | 水平 | 概率 |
> |---|---|---|---|---|---|
> | P1 | 审查方，11:57（v0.3） | CL259 的真实结果之前 | W1 为甲，W1 = S(F0) − C-eval | 98.33% | 0.50 |
> | P1′ | 审查方，11:41（v0.2） | 同上 | 历史记录，不判分：同一个数字 0.50 最初是对基线为 C-train 的 W1 给的；那个量在 WOMD 上不算 | 98.33% | 0.50 |
> | P2 | 审查方，11:41 | CL259 之前 | W3 为甲 | 98.33% | 0.60 |
> | P3 | 审查方，11:41 | CL259 之前 | ≥ 5 m/s 层的偏差同向且训练集达到一半以上。当时没有写跨种子怎么判；按上面"偏差的方向"里"Ē > 0、T̄ > 0 且 T̄ ÷ Ē ≥ 0.5"一条判（恰为 0.5 算命中），受种子与格子可用性规则约束；判法写于 v0.5 | 不涉及带 | 0.70 |
> | P4 | 审查方，11:41 | CL259 之前 | 换对象动作集的供体比值在 0.6–0.9。当时没有写跨种子怎么判；按通过的种子的算术平均判，含端点，判法写于 v0.5 | 点值 | 0.75 |
> | P5 | 审查方，11:41 | CL259 之前 | 原生模态动作集的供体比值在 0.6–0.9；判法同 P4 | 点值 | 0.75 |
> | P6 | Codex 第 16 轮，11:55 | CL259 之前 | 选择在评估折修正之上再多 ≥ Δ_W（W1 的点值 ≥ Δ_W） | 点值 | 0.65 |
> | P7 | Codex 第 16 轮 | CL259 之前 | 训练集的表按 0.5 m/s 规则修正，收益 ≥ Δ_W（W3 的点值 ≥ Δ_W） | 点值 | 0.80 |
> | P8 | Codex 第 16 轮 | CL259 之前 | 换对象的供体比值在 0.6–0.9；判法同 P4 | 点值 | 0.70 |
> | P9 | 审查方，CL259 交付（15:31）与第 19 轮回答之间 | CL259 之后，CL290 之前 | W2 为甲 / 丙或丁 / 其余 | 推定 98.33%（当时 W1–W3 的规则；预测本身没有另记水平） | 0.25 / 0.30 / 0.45 |
> | P10 | 审查方，21:41 | CL290 之后，第 21 轮回答之前 | W2 为甲 / 丙或丁 / 其余；N6 − 基线为甲；S − 基线为甲 | 推定 98.33%（台账该条没有写水平；当时的规则只覆盖 W1–W3，"N6 − 基线"当时还不是终点） | 0.15 / 0.40 / 0.45；0.40；0.45 |
> | P11 | Codex 第 21 轮，21:46 交付 | CL290 之后 | 同 P10 的三项（材料包原文："S − N6 (state A; C or D; anything else); N6 − baseline in state A; S − baseline in state A"，"98.33% scenario-level intervals"） | 98.33% | 0.18 / 0.50 / 0.32；0.55；0.72 |
> | P12 | Fable 5.2 第 21 轮，21:46 交付 | CL290 之后 | 同 P11 | 98.33% | 0.12 / 0.55 / 0.33；0.40；0.50 |

`cl300_codex_review_cl298_and_addendum04/REVIEW_CODEX_ADDENDUM04_v0_4.md:23`

> 9. **MUST-FIX — The forecast table combines different events.** Draft §7 lines 111–123. Round 16’s 0.65 and 0.80 concern point estimates. For example 3.2 [−1,6] at Δ=3 meets the point forecast and is 戊. The reviewer’s 11:57 W1/W3 forecasts were for 98.33% bands. A positive lower end at 98.33% can cross zero at 98.75%. The 15:3x W2 forecast likewise predates adoption of four endpoints. Even the 21:41 column predates the recorded 21:52 ruling. Put the event, band level and baseline as originally asked beside each probability. Where the level is undocumented, mark it unknown and leave retrospective hit scoring blank. Preserve all probability values. Evidence: v0.3 skeleton:57,69–71,87–98, 12:02 rulings:9–12 and 21:52 rulings:14–19.

`cl302_codex_review_addendum04_v0_5/REVIEW_CODEX_ADDENDUM04_v0_5.md:15`

> 5. **MUST-FIX — Forecast scores still assign unverified events or interval levels.** §7, lines 152, 224–244. P1 at 11:41 used a C-train-based selection policy. At 11:57 it used a C-eval-based policy with the same probability. At Δ=3, gains 2 [1,4] and 4 [1,6] respectively give different hits. For P10 the contemporary three-endpoint rule covered W1–W3, while the forecast also asked about N6 minus baseline. Question 7 establishes the external P11–12 level. It cannot authenticate the separate reviewer's entry. P13–14 were written when v0.4 expressly limited 98.75% to the four endpoints and noise. A band [0.1,2] at one level and [−0.1,2.2] at another reverses P13. P15's original “between” also leaves an exact boundary open. **Edit:** Date the scored P1 to 11:57 and retain the 11:41 event as a separate historical entry. For each row give the original population and level or mark the convention as inferred. Leave an undocumented hit unscored or label it as retrospective. For P9 distinguish the then-current W2 rule from a level recorded with the forecast. Distinguish P13–15's later band and endpoint conventions. Record an unavailable state as NA rather than a hit for “anything else”. Evidence: v0.2:48,60–66,80–87, v0.3:57,69–75,89–98, v0.4:91,113–123, PACKET_ROUND21_v1.md:98, Decision 2152:14–18.

## Held-out hierarchy · competing comparisons and scope

The priority of N6 minus calibration or S minus N6, alternatively S minus calibration or the earlier challenger contrast, changes the question on which the paper leads. The unchanged N6 and surviving S are different full policies. Neither result isolates own-window information. Frozen population restrictions apply independently of chosen priority. The historic two-band display is authorized only for the four original contrasts; inheritance by a new family must be made explicit. Counts cannot establish effective precision, nor can an unknown eligible count be filled by 243. The 00:31 lead ruling confirms unlock after development exposure work. It supersedes the pending marker in the exposure draft quoted below.

`cl234_prereg_drafts_before_cl231_results/EXPOSURE_TEST_DESIGN_v0_1_DRAFT.md:15-28`

> ## 1. 事实（已核；来源：split_registration_v2 的切分 CSV 与 10-21 的 dependency_audit）
> 
> | | vehicle-day | 车辆编号 | 日期 |
> |---|---:|---:|---:|
> | 训练集 | 139 | 28 | 60 |
> | dev | 40 | 14 | 34 |
> | confirmation | 243 | 27 | 86 |
> 
> - dev 的 14 个车辆编号**全部**出现在训练集。dev 的 34 个日期里 13 个出现在训练集（涉及 14 个 vehicle-day）；其中同城同日的只有 8 个 vehicle-day。
> - confirmation 的 27 个编号里，26 个在训练集，14 个在 dev；86 个日期里，44 个在训练集，29 个在 dev。
> - 车辆编号按城市分组：训练集里，已认证城市之间没有共用的编号（拉斯维加斯 13 个，波士顿、匹兹堡、新加坡各 5 个）。
> - 由此得到两个推论：
>   1. 在 dev 上，"车辆是否见过"没有自然差异（全都见过）。**按暴露分层的观察性比较在 dev 上做不了，只能靠干预**（改训练集重训）。
>   2. 在 confirmation 上，预测器没见过的编号只有 1 个，没法分层；选择器没见过的编号有 13 个，可以分层。

`cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:140-150`

> ## 7. 第四层：confirmation 上预先登记的分层报告（写进 7b 的冻结内容）
> 
> - 主结论仍然是登记的全部 confirmation 上的量，不改。
> - 追加：把 confirmation 的 vehicle-day 按四个二值标签分层——编号是否在 dev、日期是否在 dev、日期是否在训练集（同城）、编号是否在训练集——报告 U、H̄、J(S0) 的分层值，以及"未见过 − 见过"的差和名义区间。信息量最大的是"编号是否在 dev"（13 个未见，14 个见过）。
> - 解锁后再对 confirmation 做第一层的共同观测普查（它用到 confirmation 的 ego 位置，解锁前不读），并给出去掉命中窗口后的敏感性数值。
> - 这些是观察性的比较（不同层的城市和路线构成不同），与第二、三层的干预结果并列解读，不单独下因果结论。
> 
> ## 8. 能说什么，不能说什么
> 
> - 能说：在拉斯维加斯、AutoBot、以车辆编号与日期定义的暴露下，暴露对 J(S0)、H、U 的影响是多少（带区间），以及 confirmation 上的分层是否与之一致。
> - 不能说：跨城市的泛化；车辆编号一定对应同一辆物理车（只有登记的编号，按城市分组与此相符，但没有独立证明）；其他城市或其他预测器上的暴露效应；同一路网带来的影响。

`cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:156-163`

> - 建议 confirmation 的解锁排在第二、三层完成之后：这样第四层的分层规则能在解锁前连同判读线一起冻结。
> 
> ## 10. 待裁定
> 
> 0. **已定（00:21、00:26）**：四层与安慰剂校准全部做，第二层重训 2 次；现有 checkpoint 不得丢失（第 5.8 节），备份到 243 与 GitHub。
> 1. 范围：只做拉斯维加斯的交叉（建议）。[待确认]
> 2. 种子：先做一对、按 5.7 第 3 条的精度规则决定是否追加（建议）。[待确认]
> 3. confirmation 解锁排在本检验的 dev 部分之后（建议）。[待确认]

`cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:70`

> | θ1–θ4 | 现时确认，替换原 STAT 的四个比率参数。四项都是 vehicle-day 等权的 Top-1 ADE 收益，单位 mm，无分母：θ1 = U_Pdel；θ2 = Del_sel − Del_rand（gate 匹配的均匀随机删除）；θ3 = F_excess_Gdirect；θ4 = F_Gdirect。相对量只作辅助报告 | 11-02 14:40；`F1_SPEC_v1.md` §1 |

`cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:198-203`

> - F2（11-01 16:14）："本轮开门路线、方法规格及验证计划仍须在训练前冻结……未完成就保持默认关闭。"训练已于 11-08 开始，开门路线没有在训练前冻结，所以**正式总体推断保持关闭**。门 4（11-03 16:40）要求的"F1 与 D-dev 方法在首次查看 dev 模型结果前冻结"已由 A0 的绑定满足。
> - **关闭版是主结果**，照下面的写法呈现（第三轮外部问询两家一致；用户 11-13 10:15 批准）：
>   - 报告只开一次、事先冻结的 confirmation 测量的点估计；与 0、Δ 的比较写成"超过／未超过"，不写"显著"，不叫置信区间，不给 p 值；
>   - 登记的日级重抽区间如果展示，称为"名义的重抽带"，写明在所需假设之外覆盖率没有依据；不用它排除 0 或 Δ 来当统计确认；
>   - 留一影响范围是敏感性摘要，不是区间。
> - **有界的开门尝试**（不阻塞主线）：在本机用 confirmation 的车辆–日期元数据（只读切分清单，不碰任何结果）做覆盖率验证，范围见 A13 第 5 点；通过标准与失败后果在运行前固定；过不了就继续关闭。**是否正式申请开放，在 7b 前由用户另行裁定**；若开放，称为"结果查看前预先指定的修订"，不称原登记分析，关闭版仍并列报告。

`cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:212-229`

>   - 不申请开放。正式总体推断保持关闭；在现行规则下（开门方法不得在 D2 之后选定，而现在没有一个通过验证的方法），这对本次确认性分析是最终状态。不确定性这个科学问题本身仍然开着，留给以后单独设计的分析。
>   - "超过／未超过"只描述观测到的点估计与 0、Δ 的大小关系，不表示未知的目标量已被证明超过某个界。
>   - 展示名义的重抽带时，在补充材料里附下面这段说明（Codex 的措辞，原样采用），正文里不缩写成"对 5% 的同日相关稳健"或"同标识相关低于 2% 时安全"：
>     > In a pre-specified simulation using the observed 243-day incidence structure, the registered procedure's estimated family non-coverage was below the pre-set 0.0646 review line in all six tested independent-residual scenarios. In the h = 0, normal-residual date-only series, estimates were 0.0610 at rho_date = 0.05 and 0.0755 at 0.10, with larger values at 0.20 and 0.40. Thus 0.05 was the largest tested date-only correlation that met the review rule. In the corresponding token-only series, the smallest positive correlation tested, 0.02, already exceeded the line, with estimated non-coverage 0.0940. These findings describe tested scenarios, not established correlation thresholds or a validated joint tolerance region. The dependence model used additive Gaussian shared date and token components, giving equal pairwise residual covariance to days sharing each grouping factor, with the specified idiosyncratic error distributions. The h = 0 scenarios removed fixed-mean heterogeneity as a potential source of interval inflation; they served as the intended worst-case benchmark, but were not proved least favorable beyond the modeled scenarios. Each estimate used 2,000 simulated datasets; its Monte Carlo standard error is about 0.005 near non-coverage 0.05 and depends on the estimated rate. The review line allows simulation tolerance above 0.05. Passing it neither establishes 95% family coverage nor validates the model for the observed gains. These results do not authorize formal inference.
>   - **第二条名义带（双向聚类带）**〔v0.9〕** [已裁定 11-13 11:18]**：四个参数的主结果表里，登记的重抽带与双向聚类带**并列**展示，两条都标"名义"，都不叫置信区间。
>     - 放正文的理由：CL139 显示登记的带在同标识残差相关为 0.02 时家族未覆盖率已到 0.0940，而它成立所需的独立性无法验证；双向聚类带在 20 格里为 0.0000–0.0765。从日收益分不清车辆、日期层面的聚集是固定效应还是残差相关（A13 第 6 点），两条带分别对应这两种解释：聚集是固定效应时登记的带合适且偏宽，是残差相关时双向聚类带大体合适。读者要同时看到两条，才能判断结论是否依赖那个无法验证的假设。243 天只来自 27 个标识，这也是最容易被问到的一点。
>     - 计算照 CL139 派发文本第 5 节，不作调整（该文本已于 11-13 10:30 做外部时间戳）：V = V_token + V_date − V_day，各乘 G/(G − 1)；不分层的日等权均值，与登记方法的点估计相同；t 分布的 0.99375 分位数，自由度 = min(标识数, 日期数) − 1；都在有效日上算；V ≤ 0 时取三项中最大的一项，并报告发生次数。
>     - **文字结论以较宽的一条为准。** 正文与摘要里关于改善与 0、与 Δ 的关系，只描述 0（或 Δ）相对两条带的位置，按下面四种情况写，不用"显著"，不称统计确认：
>       - 在两条带之外且同侧：写观测到的改善相对两条名义带都偏离 0（或 Δ），可以写"在按车辆标识与日期双向聚类的名义带下仍然如此"。
>       - 在登记的带之外、双向聚类带之内：写观测到的改善为 X，它与 0（或 Δ）的差别没有超出车辆与日期层面的波动；较窄的带给出的图景依赖无法验证的独立性假设。不写成改善已经确立。
>       - 在两条带之内：写观测到的改善为 X，相对两条名义带都不能与 0（或 Δ）区分。
>       - 在双向聚类带之外、登记的带之内：两条如实并列，写明这是双向聚类方差小于日级方差的情况，不据此加强结论。
>     - 同时写明它的局限：它不是对象 B 的置信区间；它在模拟的三个独立情景格里略超复核线（0.0660、0.0765、0.0665）；27 个标识未经核实；它只处理加性的标识与日期分量，不处理别的依赖（如相邻日期之间的相关）。补充材料给出 CL139 的全表。
>     - 范围：只用于 confirmation 上四个确认性参数。dev 只有 14 个标识，没有做对应的验证，dev 的描述量不加这条带。
>     - 与既有登记的关系：F1 规格（11-02）写明"本轮不为 2A、2B 另外生成置信区间"，那里按标识、按日期的整簇重抽只给方差比，照旧报告。本条是看到 CL139 的结果之后新增的展示，早于任何结果与 D2，随冻结版做外部时间戳。它不是开门：不主张任何一条带的错误率，关闭版的其余呈现规则不变。
> - F2 的另一条仍然有效，这里明写（11-01 16:14 原文："结果"包括 D2／D-dev 诊断结果，"不得看完 D2 再选择能让门通过的方法"）：开门所用的方法、阈值与验证设计，必须在查看任何 D2／D-dev 结果之前固定。CL139 的方法与判读规则已于 11-13 写定并做了外部时间戳（提交 a5b4c51），早于 D2。D2 执行之后不得再更换开门方法；届时若没有一个在 D2 之前固定的方法可用，就保持关闭。
> - 采纳的配套项：登记文件做外部时间戳（私有仓库 `YatmingLuk/agent-selection-audit-registrations`，第 1 次推送提交 `a5b4c5155af24c015ef56466e823332054ac925d`，2026-11-13 10:30:09 +08:00；冻结版另推一次）；论文附带日期的偏离时间表；confirmation 结果按"该日期是否在训练集或 dev 中出现过"拆开报告（27 个车辆标识中 26 个在训练集出现过，按标识拆分无信息）。
> - 不做：用 nuPlan 数据库核实车辆身份（要读 confirmation 的数据库元数据，协议目前不授权）。

`cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:233-239`

> 1. **对象关系不变，只把它写准。**
>    - A：confirmation 中**有合格窗口的** vehicle-day 上的实现均值（三级聚合、日等权）。直接观测到的结果，是一个确定的数。
>    - B（即对象 (ii)，区间所针对的对象）：固定预测器、策略、车辆–日期–城市构成以及这些构成带来的系统性效应，假想重复的是"每个 vehicle-day 里录到了哪些场景"。记第 d 天的观测收益 Y_d = μ_d + ε_d，μ_d 是该天的期望收益（车辆、日期、城市及其交互都吸收在内），ε_d 是残差；目标是 (1/n_eff)·Σ_{d∈有效日} μ_d——以观测到的有效日集合为条件，在这个集合上取日等权均值，与 A 的分析集相同（**〔v0.8〕** v0.7 这里还留着固定除以 243 的旧式，与下面"有效日数"一条矛盾，两份收口复审都指出了）。定义 B 不需要车辆效应与日期效应可加。
>    - C（超总体）：不主张。
>    - 有效日数：整日无合格窗口的 vehicle-day 记 NA 并报告数量，不记 0（V1.2 第 210 行，A0）。A、B 的分母都是有效日数 n_eff，不是固定的 243；文中出现的 243 指切分里的天数。某个城市层的有效日数 ≤ 1 时，登记代码判该区间不可用，如实报告，不合并层、不填零。
> 2. **论文主句先报 A**（"在 confirmation 集上观测到的改善为 X mm"），B 的区间只有在正式推断开放后才作为带条件的陈述跟在后面；关闭期间按 A12 的呈现规则，只有点估计与"名义的重抽带"。措辞区分"留出的 recording"与"没见过的车辆或日期"，现有切分只支持前者；摘要、表题、局限性三处都写明范围。
> 3. **B 的假设清单**：(i) E[ε_d] = 0，属于定义；(ii) 各天残差互不相关——**无法验证**；(iii) 残差方差有限、没有个别天主导（尾部条件）；(iv) 条件化包含冻结模型与策略的拟合历史。在 (ii)(iii) 下有恒等式 E[s²/n] = Var(Ȳ) + Σ(μ_d − μ̄)²/[n(n−1)]，日级方差估计量在期望上偏高。这个恒等式是不分层样本方差的形式；登记代码用的是城市分层方差，对应的上偏项是 Σ_h (n_h/n)²·Σ_{d∈h}(μ_d − μ̄_h)²/[n_h(n_h − 1)]（各层 n_h > 1），即只有层内的 μ 异质性进入上偏项。**这个恒等式不等于区间覆盖有保证**：学生化自助区间的渐近有效性需要另外的条件与论证，本稿不声称已证明。**〔v0.8〕** 恒等式只说明方差估计在期望上偏高；在 (ii)(iii) 之外还要加上日均值的中心极限条件（Lindeberg 型）和方差估计的相合性，正态近似的区间才是渐近保守的——10/27 三层登记里的"正则条件"指的就是这些。凡报告区间，一律标明"以上述假设为条件"。

`cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:425-442`

> | 种子 1、3 的 T3 补充测试（B10；种子 2 已做，逐位不变） | 各自 dev 打分之前 |
> | ego 的训练与评估预处理是否一致（11-10 13:06 获批的核实要求，v0.5 漏列）。现状 [已核，`REPORT_CL132.md` §2–3]：共享的写入器代码能确认坐标与输入规则，AutoBot 的前向只读 xy 与掩码；但 dev 场景的速度调用链、场景转换配置与实际评估接线在本机无法确认。CL133 的 ego 过滤豁免验收不能代替这项核实 | 另派一次只读核对（dev 场景转换的代码与配置对照训练侧），完成并绑定证据之前，论文不写"训练与评估的 ego 预处理一致" |
> | D2 的执行与审定 | 训练后，7b 及 confirmation 开放前 |
> | 次要的非 ego 分析 | AutoBot 主线之后，启封前另行补登记 |
> | K+Δ 重训 | 搁置，主结果出来后再定 |
> | confirmation 的账本保留内容、预算与其余安排 | 7b |
> 
> ---
> 
> # 丁部：冻结前后各能做什么
> 
> | 时点 | 可以做 |
> |---|---|
> | 现在（冻结前） | 全量输入缓存（新 dev H5）；label-free 动作账本；T1–T5、置换与批次翻转；7b-T 正式测速；403 条对照；A5 的 7a 对账与名单生成；A1 的两种语义直接等价测试（都不读未来真值） |
> | 冻结后（跨模型族复审已做，用户最终确认） | 解锁 dev 打分；T6 自检；先算最低可用性门（V1.2 §3.3，development matched），通过才进入 headroom 的各量（乙部）；Δ 的数值在三颗种子到齐后固定；之后才是策略拟合 |
> | 始终不做 | 读取或列出 sealed；在 7b 获批之前读取或列出 confirmation 的数据与结果（已获批的例外只有切分清单这类元数据，见 A12、A13 第 5 点）；看到结果后修改乙部的定义、切点、种子或网格 |
> 
> dev 是开发数据：策略的设计与调参可以使用 dev 标签，这是 V1.2 的既有设计，独立性由只开一次的 confirmation 保证。本稿预先固定的是**描述性分析的定义**，目的是让论文里报告的 dev 描述量不是事后挑出来的。

`cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:45-55`

> - 学习器：与第一轮相同的网络、优化与预算网格；出手阈值照第一轮的 12 点网格与嵌套选择程序。容量不作为调参对象。
> - R2-D 用到的"偏移的可加性"（向量层面）先用已存的输出核对；不成立就改用全部动作的偏移，并如实报告前向数等于 oracle。
> - 每个选择器都报告第一轮 P7 的同一组量，另加每窗前向数与延迟。
> - **阳性对照（第二轮）**：R2-A 至 R2-D 中至少一个，三系统平均的嵌套 U 的点值 > Δ。R2-E 与第 0 步不计。
> 
> ## 4. 带到 confirmation 的内容
> 
> - dev 上嵌套 U 最大的一个第二轮选择器（并列取前向数少的）作为**挑战者**；第一轮的 H_cv、G_direct、P_del 作为登记的参照。
> - confirmation 上的主量：挑战者三系统平均的 U 对 Δ（点值，名义带并列）；次量：挑战者减 G_direct 的配对差。
> - 第二轮阳性对照没有通过时，仍把 dev 上最好的一个带到 confirmation 运行一次，作为独立样本上的阴性结果。
> - confirmation 的解锁仍排在训练暴露检验 dev 部分之后；按车辆编号、日期是否在 dev 与训练集出现的分层报告照暴露检验设计第 7 节。

`cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:66-72`

> ## 7. 待裁定
> 
> 1. 第二轮选择器的清单（R2-A 至 R2-E）是否增减。
> 2. 地图特征（F2、R2-C）：先核能否从现有缓存取出；取不出时是否值得重做特征链。
> 3. 挑战者的选法（dev 嵌套 U 最大的一个）与"阳性对照没过也跑一次 confirmation"。
> 4. 原信息上界实验（B，含未来信息的 L3、L4）并入本稿作为诊断，还是单独保留。
> 5. 冻结前送跨家族复审（建议）。

`cl240_placebo_truth_and_round2/RULINGS_2026-11-17_1037_1040_round2_start.md:17`

> 3. 已定：两条线同时启动——(一) 安慰剂真值检验与账面核对；(二) 第二轮策略族（更强的选择器），dev 上开发、冻结后在 confirmation 上测一次。原 C 项由"暂不做"改为"现在做"。

`cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:15-19`

> - 第 1 条：选择与一次前向修正这条线，在 nuPlan 开发集上不再做新实验。噪声对照（CL286）是已冻结登记的执行，不在此列。
> - 第 2 条：nuPlan 留出集与 WOMD 上，主正面终点为"一次前向规则对基线"（N6 − 基线，N6 照开发集上拟合的做法原样）；关键次要终点为"选择 − N6"。这替代了此前以"选择 − 基线"为首的排法；Codex 第 21 轮提的"留出集上以 E1 为主终点、带 T1、T2"不采用，理由是它与 CL290 设计里事先写下的规则（E1 为丙或丁即不带 T2）相违。
> - 第 3 条：WOMD 补充说明 04 的终点为四个：W1 = S(F0) − C-eval，W2 = S(F0) − N6，W3 = C-train − S0，W4 = N6 − C-eval；每个终点的区间水平为 98.75%（替代用户 2026-11-18 11:46 裁定的 98.33%）。这一改动发生在看到 nuPlan 开发集的 CL259、CL290 结果之后、任何 WOMD 评估真值读取之前。
> - 第 4 条：描述臂（不进入判定）为 M1（N6 的出手窗口与步长，方向取 r̂ 的完整方向）、M2（N6 的参数冻结，r̂ 取别的窗口的）、N6 的"一个标准误门槛"版（门槛向不出手一侧取；具体定义写进补充说明 04 与第二轮登记，写定后不在 nuPlan 开发集上验证）。T1、T2 与偏移库不带。
> - 主对照仍是 N6：按第 31 次推送（`449a4a89d4c29d7b831d0f3c63273cf3a061fb73`，早于 CL259 的结果）留档的规则定出，不因 M1 与它分不出而更换。

## Held-out carry · selected comparator fixed through resampling

The CL290 rule was written before the new experiment. N6 always travelled, T1 could replace its one-forward role, T2 could travel only in specified E1 states. The library size and adverse E2 caveats bound any magnitude reading. Both endpoints landed in D, so neither T variant nor the tuned override library travelled. The S_donor display still uses stored donor shifts. No alternative hierarchy in this re-ask reopens that decision. The lead’s approval postdates the outcome. New-family references and rank supersede the earlier draft where inconsistent, without conferring permission to unlock.

`cl290_own_swap_override/DESIGN_CL290_v0_1.md:45-55`

> 第二阶段规则 R(M; α, λ, τ, 模式)：M 是一组偏移，p = λ · r̂(α)。
> - 模式 a：分数 g(p) − g(p + δ)；输出 ŷ_c − c_6 + δ*。
> - 模式 b：q = p − c_6，分数 g(q) − g(q + δ)；输出 ŷ_c − c_6 + δ*。
> - 模式 c：分数 g(p) − g(p + δ)；输出 ŷ_c + δ*（即 S 的输出形式，不保留 N6 的修正）。
> 取分数最大的偏移 δ*，分数 > τ 才"生效"。网格：α ∈ {0.1, 10, 1e3, 1e5, 1e7}；λ ∈ {0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0}；τ 为 P6 的 12 点网格（含全不生效与全部生效），建在该设定下内层留出窗口的最大分数上。
> 
> - **T1（一次前向）**：R(D_K(w); θ1) 生效则取它的输出，否则取 N6 的输出。D_K(w) = 窗口 w 的前 K 个供体的全部替换偏移，供体取 `cl240_core.donor_pools` 返回的池的前 K 个，调用方式与 CL259 的 S_donor 完全相同（P3 速度层、别的 vehicle-day、排序键 1 + |v0|，不用任何真值），K ∈ {1, 4, 16}；K = 1 时的供体就是 S_donor 的供体。θ1 = (α, λ, τ, 模式, K) 按 T1 自己的内层留出总收益联合选。
> - **T2（加本窗口的前向）**：R(O(w); θ2) 生效则取它的输出，否则取 T1 的输出（θ1 冻结为该折该种子已选出的值）。O(w) = 本窗口自己的 14·L_w 个替换偏移。θ2 = (α, λ, τ, 模式) 按 T2 自己的内层留出总收益联合选。本窗口的替换生效时，库里选中的偏移不再使用。
> - 调参先后：N6 的参数（照 CL259）→ θ1 → θ2。三者都只用内层留出预测。
> - 并列（总收益与最大值相差不超过 `PC.SEL_TOL_MM`）：先取该阶段生效率较低的（所以"全不生效"在并列时胜出），再取较小的 K，再按模式 a、c、b 的先后，其余照 `cl253_core.select_joint3`。
> - 构造上 T1 包含 N6（第二阶段全不生效），T2 包含 T1；两类候选不放进同一个取最大值的池子，各有各的 λ 与门槛。理由（两份第 20 轮回答一致）：S 的打分不能原样重现 N6（门槛、步长、符号三处都不同）；替换偏移约 19 mm 而符号步为几十到上百 mm，共用一个门槛对两类候选不公平。

`cl290_own_swap_override/DESIGN_CL290_v0_1.md:64-83`

> 主判定只用三系统平均；带为名义 98.75% 的日级带，与 CL259 相同的 `Reporter`。
> 
> - **E1（唯一的主终点）= T2 − 对照**，对照取 T1 与 N6 两者中三系统平均增量（点值）较大的一个。
> - **E2（有效性）= T1 − N6**。它决定 E1 的对照，也说明偏移库有没有在 N6 之上加东西。
> 
> | E1 的状态 | 读法（范围：AutoBot、nuPlan 开发集、这个库、这种打分） |
> |---|---|
> | 甲 | 本窗口的换对象前向在"N6 + 偏移库"之上有 ≥ Δ 的增量 |
> | 乙 | 有增量，是否 ≥ Δ 未定 |
> | 丙 | 有增量，但小于 Δ |
> | 丁 | 没有 ≥ Δ 的增量；S 相对 N6 多出的部分可由预存的偏移拿到。不读作"换对象前向不含信息"（它在这里只被当作菜单） |
> | 戊 | 开发集分辨不了 |
> 
> 库是否够大的两个标志（任一成立，E1 标为上界，状态甲按乙读）：θ1 在 15 个折 × 种子里有 ≥ 8 个选 K = 16；或 T1[16] − T1[4] 的三系统平均点值 > 0.5 mm。库只按速度配对、来自 40 天，远小于实际可以预存的量；库弱则 E1 偏高。
> 
> E2 的带整体在 0 以下：第二阶段的调参在这个样本量下不可靠，E1 不给量级结论。
> 
> 描述量：T2 − N6、T2 − S、S − T1、T1 − S_donor、T1[K] 曲线、各阶段生效率、每折选出的模式与 K、各颗种子的状态。M1：N6 − M1 带下端 > 0 → 在相同的出手窗口与步长下，层主轴的方向好于 r̂ 的完整方向；带上端 < 0 → 完整方向更好；带含 0 → 未分出。M2：M2 − C-med 带下端 > 0 → N6 有一部分是层级的修正，C-med 作为基线偏弱，各增量偏高；带含 0 且 N6 − M2 带下端 > 0 → N6 需要本窗口自己的特征。
> 
> 带到留出集的默认规则（最终以第二轮登记 v0.2 与 WOMD 补充说明 04 为准，这里先写下以免事后挑）：N6 一定带（它是六个对照里事后最好的，+5.12 需要确认）；E2 带下端 > 0 时一次前向臂换成 T1；E1 为甲、乙或戊时带 T2，为丙或丁时不带。

`cl290_own_swap_override/SUPPLEMENT_01_CL290_PART1.md:16-20`

> 4. **供体。** 照草案，以"与 CL259 的 S_donor 完全相同"为准：`donor_pools` 的秩近邻（设计里写的"速度最近"是不严格的说法，以代码为准），不加同折或训练折的限制；池短用现有前缀，池空则 T1 回到 N6；跨供体同分取池序靠前者。
> 5. **数值路径。** 照草案：按来源窗调用原 `pick_dhat`；模式 a、b 生效时的实现增量为 `corr_gain(r, c_6 − δ)`；模式 c 沿用 S / S_donor 的兑现路径；T2 生效时的基底只由模式决定，不叠加库里选中的偏移；不生效时直接复制回退臂的总收益。
> 6. **内层总收益与并列。** 照草案：供选择的 U 是完整策略（含不生效时的回退）在 keep 上的三级聚合；P6 建在该候选每窗的最大分数上；并列先取全搜索域的容差集，再依次按本阶段生效率最小、K 最小（仅 T1）、模式 a、c、b，其余原样交给 `select_joint3`。
> 7. **M1、M2。** 照草案：M1 用 m_k ÷ g(r̂) 的比值（无额外的 1000）；M2 取供体在同一 (a, α*) 下的 `BASEB` 元素，重新过 N6 的门，只做外折；没有供体的窗口不出手。
> 8. **E1 的对照与生效率。** T1 与 N6 的三系统平均点值完全相等时取 N6；各阶段生效率报全部窗口上的日等权率。库标志成立时照设计：E1 标为上界，状态甲按乙读，报告里同时给出原状态与按此读出的状态。E2 的带整体在 0 以下时，保留 E1 的原状态但不给量级结论。两者并存时都写明。

`cl290_own_swap_override/part1/REPORT_CL290_PART1.md:34-64`

> | 量 | 点值与带（mm） |
> |---|---|
> | N6 − C-med | +5.12 [+2.44, +7.80] |
> | T1 − C-med | +5.27 [+1.63, +8.91] |
> | T2 − C-med | +6.64 [+2.26, +11.01] |
> 
> E1 的对照：T1（三系统平均增量 T1 5.273457865495611，N6 5.118462728001043；只有 T1 严格更大才取 T1，完全相等取 N6）。
> 
> | 终点 | 配对 | 点值 | 带 | 原状态 |
> |---|---|---|---|---|
> | E1 | T2 - T1 | +1.36 | [-0.03, +2.76] | 丁 |
> | E2 | T1 - N6 | +0.15 | [-1.18, +1.49] | 丁 |
> 
> 各种子（描述，不判定）：
> 
> | 种子 | E1 点值 [带] 状态 | E2 点值 [带] 状态 |
> |---|---|---|
> | 20261006 | +1.16 [-0.86, +3.18] 丁 | +0.55 [-1.76, +2.87] 丁 |
> | 20261007 | +1.30 [-0.54, +3.14] 丁 | -0.42 [-1.91, +1.08] 丁 |
> | 20261008 | +1.63 [-1.48, +4.73] 戊 | +0.33 [-0.99, +1.65] 丁 |
> 
> 库是否够大的两个标志：
> 
> | 标志 | 数值 | 成立 |
> |---|---|---|
> | θ1 在 15 个折 × 种子里选 K = 16 的个数 ≥ 8 | 5 | 否 |
> | T1[16] − T1[4] 三系统平均点值 > 0.5 mm | +0.080 | 否 |
> 
> - E1 原状态：丁；库标志不成立，E1 不标上界；按此读出的状态：丁。
> - E2 的带整体在 0 以下：否。
> - 带到留出集的默认规则（设计第 3 节，机械套用）：N6 带；一次前向臂换成 T1（条件：E2 带下端 > 0）：否；带 T2（条件：E1 按读出的状态为甲、乙或戊）：否。

`cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:14-19`

> - 依据：CL290 第 1 部分报告（`16dcb2a1b88653cb1c08fe5bf0ae41d5e31c96b6daaedac099f0e63e49c9ffa0`）；第 21 轮问询（材料包 `96ca4e48e80b07da2994022819e28002cfd45cd71ed3bd0fde33c9aac4082a73`；Codex `29ddbad8095d063fe124b9603bc812ea4caa9b032fd43b1a6bca66cced88cc20`；Fable 5.2 `4567ca5dc09f8b12c680bd9957d562b1866f5a561850c04dbea3eddaf8de61ea`）。
> - 第 1 条：选择与一次前向修正这条线，在 nuPlan 开发集上不再做新实验。噪声对照（CL286）是已冻结登记的执行，不在此列。
> - 第 2 条：nuPlan 留出集与 WOMD 上，主正面终点为"一次前向规则对基线"（N6 − 基线，N6 照开发集上拟合的做法原样）；关键次要终点为"选择 − N6"。这替代了此前以"选择 − 基线"为首的排法；Codex 第 21 轮提的"留出集上以 E1 为主终点、带 T1、T2"不采用，理由是它与 CL290 设计里事先写下的规则（E1 为丙或丁即不带 T2）相违。
> - 第 3 条：WOMD 补充说明 04 的终点为四个：W1 = S(F0) − C-eval，W2 = S(F0) − N6，W3 = C-train − S0，W4 = N6 − C-eval；每个终点的区间水平为 98.75%（替代用户 2026-11-18 11:46 裁定的 98.33%）。这一改动发生在看到 nuPlan 开发集的 CL259、CL290 结果之后、任何 WOMD 评估真值读取之前。
> - 第 4 条：描述臂（不进入判定）为 M1（N6 的出手窗口与步长，方向取 r̂ 的完整方向）、M2（N6 的参数冻结，r̂ 取别的窗口的）、N6 的"一个标准误门槛"版（门槛向不出手一侧取；具体定义写进补充说明 04 与第二轮登记，写定后不在 nuPlan 开发集上验证）。T1、T2 与偏移库不带。
> - 主对照仍是 N6：按第 31 次推送（`449a4a89d4c29d7b831d0f3c63273cf3a061fb73`，早于 CL259 的结果）留档的规则定出，不因 M1 与它分不出而更换。

`cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:50-55`

> ## 4. 带到 confirmation 的内容
> 
> - dev 上嵌套 U 最大的一个第二轮选择器（并列取前向数少的）作为**挑战者**；第一轮的 H_cv、G_direct、P_del 作为登记的参照。
> - confirmation 上的主量：挑战者三系统平均的 U 对 Δ（点值，名义带并列）；次量：挑战者减 G_direct 的配对差。
> - 第二轮阳性对照没有通过时，仍把 dev 上最好的一个带到 confirmation 运行一次，作为独立样本上的阴性结果。
> - confirmation 的解锁仍排在训练暴露检验 dev 部分之后；按车辆编号、日期是否在 dev 与训练集出现的分层报告照暴露检验设计第 7 节。

## WOMD descriptive levels · 95%, 98.75%, different levels or another specified convention

N6−M1 isolates the direction at fixed membership and length. M2−C-eval assesses the donor policy, with a recomputed gate and sometimes a different residual predictor. A wider finite percentile band makes a directional claim harder and an unresolved zero reading easier. The endpoints continue to use their own states. The chosen arm list and obligation to report do not depend on observed gain. The CL290 two-branch donor reading never covered the observed negative band. The revised WOMD reading was written after that outcome. Missing means NA, not unresolved. Uncertainty about both coverage and effective sample support remains.

`cl290_own_swap_override/DESIGN_CL290_v0_1.md:57-60`

> 描述臂（都不进入判定）：
> - T1[K]：K 固定为 1、4、16 各调一次，给出 T1 的收益随 K 的曲线。
> - M1（方向的对照，Codex 提出）：只在 N6 实际出手的窗口上，把修正换成 κ* · m_k · r̂ ÷ g(r̂)（r̂ 取 N6 用的那个）；g(r̂) = 0 的窗口保留 N6 的修正。出手窗口与步长都与 N6 相同，只有方向不同。不调参。
> - M2（负对照，Fable 提出，配对规则由审查方定）：N6 的参数全部冻结，把 r̂ 换成供体窗口 d(w) 的 r̂（d(w) 为 S_donor 的那个供体：同 P3 速度层、别的天、速度最近；同一 (a, α*) 设定下取），v_k、m_k 仍取 w 自己那一层的。不调参。

`cl290_own_swap_override/DESIGN_CL290_v0_1.md:79-83`

> E2 的带整体在 0 以下：第二阶段的调参在这个样本量下不可靠，E1 不给量级结论。
> 
> 描述量：T2 − N6、T2 − S、S − T1、T1 − S_donor、T1[K] 曲线、各阶段生效率、每折选出的模式与 K、各颗种子的状态。M1：N6 − M1 带下端 > 0 → 在相同的出手窗口与步长下，层主轴的方向好于 r̂ 的完整方向；带上端 < 0 → 完整方向更好；带含 0 → 未分出。M2：M2 − C-med 带下端 > 0 → N6 有一部分是层级的修正，C-med 作为基线偏弱，各增量偏高；带含 0 且 N6 − M2 带下端 > 0 → N6 需要本窗口自己的特征。
> 
> 带到留出集的默认规则（最终以第二轮登记 v0.2 与 WOMD 补充说明 04 为准，这里先写下以免事后挑）：N6 一定带（它是六个对照里事后最好的，+5.12 需要确认）；E2 带下端 > 0 时一次前向臂换成 T1；E1 为甲、乙或戊时带 T2，为丙或丁时不带。

`cl290_own_swap_override/part1/REPORT_CL290_PART1.md:74-86`

> | T1[16] − T1[4] | +0.08 [-1.18, +1.34] |
> | N6 − M1 | -0.27 [-0.82, +0.29] |
> | N6 − M2 | +11.86 [+7.96, +15.76] |
> | T1[1] − C-med | +5.33 [+1.94, +8.72] |
> | T1[4] − C-med | +5.41 [+2.25, +8.57] |
> | T1[16] − C-med | +5.49 [+1.62, +9.36] |
> | M2 − C-med | -6.74 [-10.20, -3.28] |
> | M1 − C-med | +5.38 [+2.73, +8.04] |
> | S − C-med | +7.62 [+4.74, +10.50] |
> | S_donor − C-med | +4.38 [+1.81, +6.95] |
> 
> - M1（N6 − M1）：带含 0：未分出。
> - M2：两条规定读法都不适用。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:103-109`

> - W4 为甲：按速度层定步长、沿残差预测所指一侧走一步的一次前向修正，在 WOMD 上给出 ≥ Δ_W 的收益。丙或丁：没有。乙、戊：不确定。
> - W2：甲 → 相对 N6，选择保有 ≥ Δ_W 的优势；丙或丁 → 一次前向内可以达到与选择相差不到 Δ_W 的收益；其余 → 不确定。W2 的结论只对 S(F0) 与 N6 这两个各自调参的策略成立，不外推到任何换对象的用法。
> - W1 为甲：方向先验的选择在 WOMD 上复现。丙或丁：没有复现。乙、戊：不确定。
> - W3 为甲：训练集拟合的偏差表（静止层不修正）在 WOMD 上给出 ≥ Δ_W 的收益。丙或丁：没有。其余：不确定。
> - 描述臂：N6 − M1 的带下端 > 0 → 相同出手窗口与步长下层主轴的方向好于 r̂ 的完整方向；带上端 < 0 → 完整方向更好；带含 0 → 未分出。M2 − C-eval 的带上端 < 0 → 用别的窗口的预测照走一步是亏的，N6 用的是本窗口特有的信息；带下端 > 0 → N6 有一部分是层级的修正，基线偏弱；带含 0 → 两者都不能说。N6-1se − N6 只报点值与带。
> - 偏差的方向（描述）：评估窗口上，≥ 5 m/s 层 Top-1 的 e_x(3 s) 均值为正、训练集同层为正且两者之比 ≥ 0.5 → 与 nuPlan 的发现同向。
> - 12a（描述）：两个动作集的供体比值 ≥ 0.5 → "事后空间主要不特定于真实未来"在 WOMD 上重复出现。

`cl300_codex_review_cl298_and_addendum04/REVIEW_CODEX_ADDENDUM04_v0_4.md:7-9`

> 1. **MUST-FIX — Positive endpoint readings exceed the state criterion.** Draft §7 lines 92, 103–106. At Δ=3, a point of 3.2 with band [0.1,6] is 甲 for any W endpoint. The interval supports positive gain and admits gain below 3. At 2 [1,2.8], W1 is 丙 despite positive gain. For W1/W3/W4 say “the point reaches Δ and the band excludes zero”, or “the upper end falls below Δ”, as applicable. For W1 name the complete S(F0) policy. The contrast does not isolate the direction prior. For W2, −8 [−9,−7] is 丁. Replace “within Δ of S” with “the upper bound on S’s advantage over N6 is below Δ”. This also covers an N6 advantage of any size. Evidence: SPEC_CL259_v1_2.md:88–105 and cl253_core.py:193–201.
> 
> 2. **MUST-FIX — M2 does not identify a mechanism.** Draft §7 line 107. Suppose M2−C-eval is −2 [−3,−1] and N6−C-eval is −4. Donor substitution lost, yet the own-window policy did worse. Conversely, M2 at +2 [1,3] with N6 at 0 is compatible with a useful matched donor policy and no net N6 gain. M2 changes the inner product, sign and acted set and may use a different model key. Write only “the donor-prediction policy improves/worsens ADE relative to C-eval” or “the band includes zero”. Mark this as a WOMD-specific reading chosen after CL290. The original own-information reading also required a paired N6−M2 contrast under a different condition. Evidence: DESIGN_CL290_v0_1.md:59–60,81 and cl290_run.py:793–803,883–890.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_8.md:259-263`

> 描述臂（带的端点恰为 0 算含 0；带有限时下面三种情形互斥且穷尽）：
> - N6 − M1：带下端 > 0 → 在相同的出手窗口与步长下，层主轴方向的收益高于 r̂ 的完整方向；带上端 < 0 → 完整方向的收益更高；带含 0 → 未分出。
> - M2 − C-eval：带上端 < 0 → 用供体窗口的预测照 N6 的规则走，相对 C-eval 是亏的；带下端 > 0 → 这个供体预测的策略相对 C-eval 有收益；带含 0 → 未分出。这条读法只说 M2 这个策略本身，不说 N6 的收益来自哪里：M2 换掉的是输入的预测；出手的窗口与所用的模型也可能跟着不同（供体与本窗口同折时模型相同，门槛的判定也可能相同）。N6 − M2 的配对差与带一并报告，不设读法。这条读法是看到 CL290 之后为 WOMD 重写的，与 CL290 设计里的写法不同。
> - N6-1se − N6：只报点值与带。
> - 上面任何一个配对差的带缺失或非有限：依赖带的读法记 NA；点值有限时照报。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:192-203`

> **三个描述臂**（用户 21:52 裁定；都不进入判定）：
> - **M1**：只在 N6 实际出手的窗口上，把修正换成 κ* · (m_k ÷ g(r̂)) · r̂。m_k 与 g(r̂) 都以 mm 计，比值无量纲，r̂ 以 m 计，不再做别的换算。κ*、r̂ 都取 N6 选出的那一组；g(r̂) = 0 的窗口保留 N6 的修正。不调参。
> - **M2**：N6 的 α*、κ*、数值 τ* 全部冻结。外层折 a 下的窗口 w，供体 d 同 S_donor。把 r̂ 换成供体的预测：供体窗口在同一外层折 a、同一 α* 下的预测，模型的排除集为 {a, d 所在的折}（d 在折 a 时为 {a}）。v_k、m_k 取 w 自己那一层、排除集 {a} 的。用这个内积重新判门槛。没有供体、所在层没有训练窗口、或内积为 0 的窗口不出手。出手窗口可以与 N6 不同。不调参。（以 `cl290_run.py` 第 777–803 行的外层块为准。）
> - **N6-1se**：α、κ 取 N6 选出的值不变，门槛改选（用户 22:50 确认）。
>   - 候选：同一 (α*, κ*) 的 12 个门槛行，含"全不出手"的 +∞ 行。
>   - U* 与 SE 都取 N6 选中的那一行（α*, κ*, τ*）的：U* 是它的内层留出收益；SE 是它的内层留出场景的逐场景增量（相对 C-eval；不出手、强制不出手与不可替换的场景都记 0，全部留在样本里）的样本标准差（除以 n − 1）再除以场景数的平方根。SE 不取各候选行自己的。
>   - 在 U ≥ U* − SE 的行里取出手率最低的；出手率相同取网格号小的。不另加容差。
>   - 内层留出的场景少于两个时 SE 无定义：停止并报告。
>   - 例（合成数字）：四个场景，分数 1、2、3、4，过门后的增量 0、0、0、4 mm。N6 选中只放行第四个场景的行，U* = 1，SE = 2 ÷ √4 = 1；全不出手的行 U = 0 ≥ U* − SE = 0，出手率最低，N6-1se 选它。
>   - 这个定义写于 21:58，没有在 nuPlan 开发集上试过，写定后也不在那里验证。
> 
> **不搬的**：CL290 的 T1、T2 与偏移库（CL290 设计里事先写下的规则：E1 为丙或丁即不带 T2；E2 的带下端 > 0 才把一次前向臂换成 T1；实测两者都为丁）；CL259 的 S⁺、S_dir、S⁺_cheap、S_perm、S_rand58。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:213-217`

> - **只有一颗通过**：Δ_W 与合并的量记 NA；W1–W4 不判状态（记"无法判定"）；本节的描述读法（描述臂、偏差的方向、12a）也都不套用。只报这一颗的数值。
> - **没有一颗通过**：报三颗的可用性门结果；Δ_W、合并的量与全部读法记 NA。
> - 没通过的种子：它的误差类量照冻结版存档、不解读；缺失的种子对逐一列出。
> - 第 9、10 项的读法每条都要求三颗种子（噪声对照登记第 5 节）。有任何一颗没有通过可用性门：这些读法记"不适用"，只报通过的种子的数值。N2 的 T_B 是进入种子 B 的两条定向迁移比的平均；缺一条时 T_B 与 S_B 记 NA，不用剩下的一条代替。第 7、11 项照冻结版只对两颗都通过的种子对作解读。
> - 缺数：任何读法所需的量缺失、所在格子为空或分母为零，该读法记 NA 并报缺失的个数，不落入别的分支。噪声对照登记第 5 节的规则照原来的顺序判（含 N2 的第 0 步）：一个谓词所需的输入有缺时，若已有的输入足以在逻辑上判定它（"任一颗"型的已有一颗满足；"三颗都"型的已有一颗不满足），照判；否则该谓词无法判定，判读到此为止，只报数值。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:224-230`

> - 本稿定义的量：任何一次所需的重抽无定义，该量的带报 NA。冻结版第 1–8 项照 CL197 的做法（见第 9、10 项第 1 条）。
> - **W1–W4 各用 95%**（两端 0.025 与 0.975），每张表的表头写明水平。理由（第 23 轮两份回答一致）：对多个终点做 Bonferroni 保护的是把它们合起来的结论（"至少一个成立"之类），本稿没有这样的结论，每个终点各有各的读法；在甲–戊的状态表下把带加宽并不更稳妥，它让"下端 > 0"与"上端 < Δ_W"同时变难，把结果从甲、乙、丙与丁都推向唯一没有信息的戊；98.75% 的带比 95% 宽约 27%，相当于丢掉约 38% 的场景；nuPlan 上的 98.75% 来自那边登记的四个确认性参数与 40 个日簇的重抽，名义数字相同不等于覆盖相同；冻结版自己的分析与可用性门用的是 95%。代价：nuPlan 一栏（名义 98.75% 的日级带）与 WOMD 一栏的同一个状态字母建立在不同的水平上，并列时须写明；nuPlan 上按 98.75% 判为甲的对比按 95% 判也是甲。此前各版写的是 98.75%（用户 21:52 裁定，替代 11:46 的 98.33%）。
> - 本稿的描述量的带用 95%（写成固定的数字，以后终点的水平若再改动，它不跟着变），标为描述性的：各描述臂与描述对照相对 C-eval 的增量，以及 N6 − M1、M2 − C-eval、N6 − M2、N6-1se − N6、C-eval − C-train（每颗种子的与合并的都给）；第 12a 项每颗种子的比值；第 12b 项评估窗口上每颗种子的均值。
> - 第 9、10 项每颗种子的量用 98.75%（见第 9、10 项第 1 条；用户 12:22 确认）：均值类的量（P̄、平均收益、最坏损失、原生误差的变化、窗内 Spearman 的均值及其排除计数、两个账本最优替换相同的窗口占比、候选数对齐版的均值）与比值（ρ、ρ_b、R、T、S）。
> - 只报点值的：第 9、10 项跨窗口的 Spearman（P 对 H、H 对 H′）；第 9、10 项三颗种子的算术平均（噪声对照补充说明 01 第 5 项）；并列的 U32（照冻结版第 5 项交付的区间规则，不另算）；第 12a 项各颗比值的算术平均；训练集一侧的全部汇总量（场景重抽的索引不适用于训练记录）；第 12b 项的中位数与半样本众数；第 11 项。冻结版原有各项照旧。
> - 小格子：对外报告的任何格子（评估窗口或训练记录），单位数 ≤ 4 时不写它的分位数（含中位数与半样本众数），只报个数；这条规则优先于本稿别处对该格子的报告要求。偏差方向的读法里，单位数 ≤ 4 的格子视同为空（见下）。冻结版第 1–8 项原有的报告规则不变。
> - 点值与带分开记：带缺失只使依赖带的读法与预测不可用，点值照报、依赖点值的预测照判。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:282-286`

> 描述臂（带的端点恰为 0 算含 0；带有限时下面三种情形互斥且穷尽）：
> - N6 − M1：带下端 > 0 → 在相同的出手窗口与步长下，层主轴方向的收益高于 r̂ 的完整方向；带上端 < 0 → 完整方向的收益更高；带含 0 → 未分出。
> - M2 − C-eval：带上端 < 0 → 用供体窗口的预测照 N6 的规则走，相对 C-eval 是亏的；带下端 > 0 → 这个供体预测的策略相对 C-eval 有收益；带含 0 → 未分出。这条读法只说 M2 这个策略本身，不说 N6 的收益来自哪里：M2 换掉的是输入的预测；出手的窗口与所用的模型也可能跟着不同（供体与本窗口同折时模型相同，门槛的判定也可能相同）。N6 − M2 的配对差与带一并报告，不设读法。这条读法是看到 CL290 之后为 WOMD 重写的，与 CL290 设计里的写法不同。
> - N6-1se − N6：只报点值与带。
> - 上面任何一个配对差的带缺失或非有限：依赖带的读法记 NA；点值有限时照报。

## Level history, precedents and scoring independence

The original forecast entry specified events without a level. A later descriptive-band convention was retrospective as a scoring rule. Independent reviews identified the ambiguity and the need to preserve finite point events. The reviewer took silence as acceptance of 95% for other descriptives. The lead explicitly adopted a dual-level score later. This is a different decision from the reporting level. Wider bands can turn P13 into a hit and P14 into a miss. Unresolved or inapplicable carries no hit or miss. Fixed arm list includes precision displays, endpoint state bands and separate noise readings as adjacent conventions.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:90-92`

> - **Δ_W** = 0.01 × 三颗种子 S0 的 Top-1 ADE 在最终评估窗口集上的场景等权均值（与 nuPlan 的 Δ 同一规则）。在第一次真值读取时最先算出并记录，之后不改。只有两颗种子通过可用性门时，用通过的种子。
> - 区间：冻结版第 4 节的场景重抽（2,000 次，`PCG64(20261115)`，三颗种子共用重抽索引）。区间水平：W1–W4 各用 98.75%（四个终点的 Bonferroni；用户 21:52 裁定，替代 11:46 的 98.33%）；只适用于这四个终点及第 9、10 项，冻结版原有各项照旧。区间只含以三颗 checkpoint 为条件的场景抽样误差，不含重新训练的差异；Δ_W 由同一批窗口算出，按固定参照使用，区间不含它的抽样误差。
> - 主判定用通过可用性门的种子的平均；各种子只作描述。状态表照 CL253 规格 6.1（甲–戊），Δ 换成 Δ_W。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:123`

> 第 21 轮材料包 `96ca4e48e80b07da2994022819e28002cfd45cd71ed3bd0fde33c9aac4082a73`（不含审查方的预测），回答 Codex `29ddbad8095d063fe124b9603bc812ea4caa9b032fd43b1a6bca66cced88cc20`、Fable 5.2 `4567ca5dc09f8b12c680bd9957d562b1866f5a561850c04dbea3eddaf8de61ea`。"15:3x"一列的时间没有当场看钟，依据是它写于 CL259 交付（15:31）之后、第 19 轮回答之前。Codex 第 16 轮的概率是对点值问的，与"为甲"不完全是同一个事件。描述臂的预测（审查方，21:58，CL290 之后）：N6 − M1 的带含 0，概率 0.70；M2 − C-eval 的带上端 < 0，概率 0.65；N6-1se − N6 的点值在 −1.0 × Δ_W 到 +0.5 × Δ_W 之间，概率 0.70。

`cl300_codex_review_cl298_and_addendum04/REVIEW_CODEX_ADDENDUM04_v0_4.md:23`

> 9. **MUST-FIX — The forecast table combines different events.** Draft §7 lines 111–123. Round 16’s 0.65 and 0.80 concern point estimates. For example 3.2 [−1,6] at Δ=3 meets the point forecast and is 戊. The reviewer’s 11:57 W1/W3 forecasts were for 98.33% bands. A positive lower end at 98.33% can cross zero at 98.75%. The 15:3x W2 forecast likewise predates adoption of four endpoints. Even the 21:41 column predates the recorded 21:52 ruling. Put the event, band level and baseline as originally asked beside each probability. Where the level is undocumented, mark it unknown and leave retrospective hit scoring blank. Preserve all probability values. Evidence: v0.3 skeleton:57,69–71,87–98, 12:02 rulings:9–12 and 21:52 rulings:14–19.

`cl302_codex_review_addendum04_v0_5/REVIEW_CODEX_ADDENDUM04_v0_5.md:15`

> 5. **MUST-FIX — Forecast scores still assign unverified events or interval levels.** §7, lines 152, 224–244. P1 at 11:41 used a C-train-based selection policy. At 11:57 it used a C-eval-based policy with the same probability. At Δ=3, gains 2 [1,4] and 4 [1,6] respectively give different hits. For P10 the contemporary three-endpoint rule covered W1–W3, while the forecast also asked about N6 minus baseline. Question 7 establishes the external P11–12 level. It cannot authenticate the separate reviewer's entry. P13–14 were written when v0.4 expressly limited 98.75% to the four endpoints and noise. A band [0.1,2] at one level and [−0.1,2.2] at another reverses P13. P15's original “between” also leaves an exact boundary open. **Edit:** Date the scored P1 to 11:57 and retain the 11:41 event as a separate historical entry. For each row give the original population and level or mark the convention as inferred. Leave an undocumented hit unscored or label it as retrospective. For P9 distinguish the then-current W2 rule from a level recorded with the forecast. Distinguish P13–15's later band and endpoint conventions. Record an unavailable state as NA rather than a hit for “anything else”. Evidence: v0.2:48,60–66,80–87, v0.3:57,69–75,89–98, v0.4:91,113–123, PACKET_ROUND21_v1.md:98, Decision 2152:14–18.

`cl303_codex_review_addendum04_v0_6/REVIEW_CODEX_ADDENDUM04_v0_6.md:13`

> 4. **MUST-FIX · Draft · A missing descriptive band can erase the point used by P15.** §7, lines 173–174, 235–236, 249, 268. With finite Δ and a finite N6-1se − N6 point but a missing band, line 236 marks the contrast NA. P15 asks only where its point falls. P13 and P14 actually require their bands. **Edit:** “Record point and band availability separately. A missing band disables that band-based reading or forecast. Score P15 when its point and Δ_W are finite and at least two seeds pass.” Keep the explicit endpoint-NA override for W forecasts. Apply it per component in P10–P12. Evidence: v0.4:107,123, PACKET_ROUND21_v1.md:98.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_8.md:202-207`

> - 冻结版第 4 节的场景重抽（2,000 次，`PCG64(20261115)`，各颗种子与各个配对差共用同一批索引），百分位区间。
> - 本稿定义的量：任何一次所需的重抽无定义，该量的带报 NA。冻结版第 1–8 项照 CL197 的做法（见第 9、10 项第 1 条）。
> - W1–W4 各用 98.75%（四个终点的 Bonferroni；用户 21:52 裁定，替代 11:46 的 98.33%）。
> - 本稿的描述量用 98.75%，标为名义的、描述性的。有带的：各描述臂与描述对照相对 C-eval 的增量，以及 N6 − M1、M2 − C-eval、N6 − M2、N6-1se − N6、C-eval − C-train（每颗种子的与合并的都给）；第 9、10 项每颗种子的均值类的量（P̄、平均收益、最坏损失、原生误差的变化、窗内 Spearman 的均值及其排除计数、两个账本最优替换相同的窗口占比、候选数对齐版的均值）与比值（ρ、ρ_b、R、T、S）；第 12a 项每颗种子的比值；第 12b 项评估窗口上每颗种子的均值。只报点值的：第 9、10 项跨窗口的 Spearman（P 对 H、H 对 H′）；第 9、10 项三颗种子的算术平均（噪声对照补充说明 01 第 5 项）；并列的 U32（照冻结版第 5 项交付的区间规则，不另算）；第 12a 项各颗比值的算术平均；训练集一侧的全部汇总量（场景重抽的索引不适用于训练记录）；第 12b 项的中位数与半样本众数；第 11 项。冻结版原有各项照旧。
> - 小格子：对外报告的任何格子（评估窗口或训练记录），单位数 ≤ 4 时不写它的分位数（含中位数与半样本众数），只报个数；这条规则优先于本稿别处对该格子的报告要求。偏差方向的读法里，单位数 ≤ 4 的格子视同为空（见下）。冻结版第 1–8 项原有的报告规则不变。
> - 点值与带分开记：带缺失只使依赖带的读法与预测不可用，点值照报、依赖点值的预测照判。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_8.md:293-295`

> | P13 | 审查方，21:58（v0.4） | CL290 与 21:52 裁定之后 | N6 − M1 的带含 0 | 98.75%（事后约定：预测写成时描述量的带还没有规定水平，22:20 之后才定） | 0.70 |
> | P14 | 审查方，21:58 | 同上 | M2 − C-eval 的带上端 < 0 | 98.75%（同 P13） | 0.65 |
> | P15 | 审查方，21:58 | 同上 | N6-1se − N6 的点值在 −1.0 × Δ_W 到 +0.5 × Δ_W 之间（原文为"之间"；含端点是 v0.5 补的） | 点值 | 0.70 |

`cl313_external_view_round23/PACKET_ROUND23_v1.md:24-38`

> - The frozen registration of this dataset prescribes, for its own analyses: scenario-level resampling, 2,000 resamples, percentile intervals, generator `PCG64(20261115)`, one matrix of resampling indices shared by all seeds and all paired contrasts. It states no interval level; where it refers to an earlier probe for definitions, that probe used 95%. Its usability gate, as implemented in that probe's code, passes a seed when the upper end of a 95% band of (model error − constant-velocity error) is below zero.
> - The four endpoints belong to a later addendum, not to the frozen registration. The addendum currently reuses the frozen resampling paragraph for them. Being unfrozen, it may specify for its own quantities a different level, a different number of resamples or a different interval type, provided this is written before labels are read.
> - With 2,000 resamples, the percentile endpoints of a 95% interval rest on about 50 resamples in each tail; of a 98.75% interval on about 12.5.
> - On the first dataset, bands were reported as "nominal 98.75%" (1 − 0.05/4, from four confirmatory parameters of that registration), computed by a different, day-level resampling routine with 40 clusters. On WOMD the unit is the scenario.
> - On the first dataset (development set), the per-window gain of the N6 rule was heavy-tailed: the 3% of windows with the largest contributions carried about 95% of the mean gain, the rest roughly cancelling. Whether WOMD gains are similar is unknown.
> - Some earlier forecasts about these endpoints were stated against 98.33% bands (three endpoints at the time). They will be scored with bands at the level at which they were asked, whatever is chosen here.
> - The addendum also reports descriptive quantities with bands: increments of descriptive arms, a few descriptive contrasts, per-seed noise-control quantities. None has a reading that combines with the endpoints.
> 
> ## 4. Questions
> 
> **Question 1. Interval level for W1–W4.** Candidates: 95% for each; 98.75% for each (Bonferroni over four); different levels by role (say which); any other. Choose one.
> 
> **Question 2. Resampling for W1–W4, given your level.** Keep 2,000 percentile resamples; or more resamples (how many, and how to generate them so that one index matrix stays shared by all seeds and contrasts); or another interval type (name it). Choose one.
> 
> **Question 3. Level for the addendum's descriptive bands.** The same as the endpoints; 95%; any other. Choose one.

`cl265_womd_addendum04/RULINGS_2026-11-19_1142_endpoint_level_and_gpu_rule.md:14-23`

> 1. **W1–W4 各用 95% 的带**（两端 0.025 与 0.975）。这一条替代用户 2026-11-18 21:52 裁定里的 98.75%（记录 `RULINGS_2026-11-18_2152_endpoints_after_cl290.md`）。写法见补充说明 04 草稿 v0.9（`WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_9.md`，`57dbba9aefe1d073a9970bd1ac68c98c78681eff7bcdd041dac6b30d93f518b1`）第 7 节"带"。依据是第 23 轮问询的两份回答（Codex `579ac66bf0d1e05b9a5b3f7f8b705a2e6e7b5afc4ae3ff1147dcf91838a05cd5`，Fable 5.2 `cf660f6899bf3d27c2a0ca4ff35568692376907a11511d73913cf1b39f92f845`）与审查方的处理（`cl315_rulings_after_round23\RULINGS_BY_REVIEWER_2026-11-19_round23.md`，`7e0dc0ea7440e8784ad334fad4fa1ba70ade69a1c3cc354d92041592a3f974cf`）。
> 2. **CL308 的显卡规则**：先用空闲的卡；没有空闲卡时可以与训练共用一张卡，条件是每次启动前剩余显存 ≥ 8,192 MiB，并且 CL286B 已经离开这张卡。这就是审查方处理记录第四节第 2 项与执行派发 `PROMPT_CL308_DISPATCH.md`（`2bd47c1828712293f2977f07999adef9f034ae4bd046faeddf1478af6ff115af`）第 2 条的写法，派发不用改。
> 
> ## 这份裁定没有覆盖的
> 
> 用户的消息只提到上面两项。草稿 v0.9 里同一轮定下的另外几处，仍是审查方照两份回答写的，留到冻结时由用户过目：
> 
> - 本稿定义的量的重抽由 2,000 次增到 20,000 次（前 2,000 行为冻结的矩阵）；
> - 本稿的描述量的带用 95%，第 9、10 项保持 98.75%；
> - 此前的预测按当初问的水平判分。

`cl318_rulings_resampling_round24_cl307/RULINGS_2026-11-19_1151_resampling_round24_cl307.md:7-23`

> > 那重抽增到 20,000 次就先定下来，然后描述量的第9、10项的水平我建议再去问询一下，材料包要完整，不要有缺漏，我发现你前面几次问询都出现"材料包不完整"的毛病，建议带上冻结读法里的门槛（≤ 0.20、> 0.50、≥ 0.80）一起问。
> > 第 3 项里 P13 和 P14 的判分水平也要问一下。
> > 材料包一定要完整，你想问什么，你就必须给它们准备好背景和前提条件，而不是让它们盲选。
> 
> 1. **重抽次数定为 20,000 行**：前 2,000 行为冻结版的 `PCG64(20261115)` 矩阵，其余由同一个生成器接着抽；冻结版第 1–8 项只用前 2,000 行。写法见补充说明 04 草稿 v0.9 第 7 节"带"（`57dbba9aefe1d073a9970bd1ac68c98c78681eff7bcdd041dac6b30d93f518b1`）。
> 2. **第 9、10 项的区间水平、P13 与 P14 的判分水平**：送第 24 轮问询（`cl317_external_view_round24\`），回答回来之前不定。
> 3. 用户没有对"本稿其余描述量用 95%"提出复问，审查方按已接受处理；如有不同，请用户指出。
> 
> ## 二、审查方 11:45 的一句话不对
> 
> 审查方 11:45 对用户说："P13、P14 按 98.75% 判分是我定的事后约定，没有外部意见。"后半句不对。补全材料包时回到原文核出（已核）：
> 
> - 独立 Codex 会话对草稿 v0.4 的复审第 9 条（必须改）："Where the level is undocumented, mark it unknown and leave retrospective hit scoring blank."
> - 独立 Codex 会话对草稿 v0.5 的复审第 5 条（必须改）专门点了这两条："P13–14 were written when v0.4 expressly limited 98.75% to the four endpoints and noise. A band [0.1,2] at one level and [−0.1,2.2] at another reverses P13." 改法："Leave an undocumented hit unscored or label it as retrospective."
> - 审查方在 v0.5 的处理记录（`e27d39b9…`）里选了"标为事后约定"，即两种改法中的后一种。
> 
> 外部意见是有的，而且原本的建议是不判分。前半句（98.75% 是审查方定的）成立。

`cl320_rulings_round24/RULINGS_2026-11-19_1222_items9_10_level_and_P13_P14.md:7-13`

> > 第 9、10 项在 WOMD 上用 98.75%，p13、p14 用 fable 的那个。另外，你的材料包几乎次次都有疏漏，而我们每一次问询都至关重要，你需要严肃反思，以后实验设计或者说选择上出现了问题肯定要追溯到你的材料包的。
> 
> ## 裁定
> 
> 1. **第 9、10 项在 WOMD 上的每颗种子的带用 98.75%**，标签："名义；冻结文本没有规定 WOMD 的水平，在此规定；用于把冻结的读法与 nuPlan 对齐；不是 WOMD 上的多重比较校正"。行数用 20,000 行；补充说明明写这是对冻结的噪声对照登记第 7 节"2,000 次"的改动。
> 2. **P13、P14 的判分照第 24 轮 Fable 5.2 的规则**：水平记"没有记录"。在 95%（实际报告的带）与 98.75%（只用于判分的带）下各判一次，两者一致才记命中或不中，不一致记"取决于水平，不判分"。
> 3. 写进补充说明 04 草稿 v0.10（`WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md`，SHA 见第 50 次推送的清单）。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:221-228`

> - **重抽**。本稿定义的量（第 9、10、12 项与第 13–15 项）用一张 20,000 行的场景重抽索引矩阵，百分位区间（`numpy.quantile` 线性插值）。生成办法：建一个 `Generator(PCG64(20261115))`，先调用 `integers(0, n, size=(2000, n))` 得到第 1–2,000 行，这就是冻结版第 4 节的矩阵（已核：调用形式照 CL197 `statistics_core.py` 第 106–107 行，探针阶段的种子为 20261114，正式评估按冻结版第 78 行为 20261115；CL279 `stand_in.py` 第 157 行同此）；不重建生成器，接着调用 `integers(0, n, size=(18000, n))` 得到第 2,001–20,000 行；n 为最终评估窗口集的场景数，行内的位置对应最终窗口集的序号。程序里断言前 2,000 行与冻结版的矩阵逐元素相同。各颗种子、各个配对差、各个子总体与各个水平都用这同一张矩阵，所以每一次重抽里 W1 = W2 + W4 都成立。冻结版第 1–8 项只用前 2,000 行，做法不变。
> - 增到 20,000 次的理由：状态是把带的两端与 0、Δ_W 相比的门槛式读数，端点的蒙特卡罗抖动本身就能改变状态。2,000 次时 95% 带每一端靠约 50 次抽取，20,000 次时约 500 次；给早先的预测判分用的 98.33% 带每一端由约 17 次增到约 167 次。
> - 区间类型取百分位区间，依据一次不读真值的核对（`cl314_interval_coverage_check\coverage_check.py` `d72dc7ee2cacfd1ad5ed4ee2135cd6a1e82d4f9fd1941109850c42e4aaad2aac`，结果 `COVERAGE_CHECK.json` `4a4efa4f673d07d102cb4be6eb9342f55ad8e6597d3b3630d917cfc0782b0b10`；判据先于运行写进假设与推理台账，取自 Fable 第 23 轮回答里的改选条件）：把 nuPlan 开发集上三颗种子平均的逐窗对比（N6 − 基线、S − N6、S − 基线，2,915 窗）当作总体，独立抽 5,858 个作为一个数据集，做 2,000 次重抽的 95% 百分位区间，重复 2,000 个数据集。总体均值落在区间之外的比例，两侧分别为 2.95% / 3.2%、2.8% / 2.35%、3.15% / 3.05%（名义各 2.5%，蒙特卡罗标准误约 0.35%），覆盖率 93.8%–94.9%；没有一侧超过事先定的 4%，不改用 BCa。局限：总体是 nuPlan 开发集的经验分布（其中最大的 3% 窗口占了均值的九成以上），WOMD 上的尾部可能不同；只核了独立抽样下的覆盖。
> - 本稿定义的量：任何一次所需的重抽无定义，该量的带报 NA。冻结版第 1–8 项照 CL197 的做法（见第 9、10 项第 1 条）。
> - **W1–W4 各用 95%**（两端 0.025 与 0.975），每张表的表头写明水平。理由（第 23 轮两份回答一致）：对多个终点做 Bonferroni 保护的是把它们合起来的结论（"至少一个成立"之类），本稿没有这样的结论，每个终点各有各的读法；在甲–戊的状态表下把带加宽并不更稳妥，它让"下端 > 0"与"上端 < Δ_W"同时变难，把结果从甲、乙、丙与丁都推向唯一没有信息的戊；98.75% 的带比 95% 宽约 27%，相当于丢掉约 38% 的场景；nuPlan 上的 98.75% 来自那边登记的四个确认性参数与 40 个日簇的重抽，名义数字相同不等于覆盖相同；冻结版自己的分析与可用性门用的是 95%。代价：nuPlan 一栏（名义 98.75% 的日级带）与 WOMD 一栏的同一个状态字母建立在不同的水平上，并列时须写明；nuPlan 上按 98.75% 判为甲的对比按 95% 判也是甲。此前各版写的是 98.75%（用户 21:52 裁定，替代 11:46 的 98.33%）。
> - 本稿的描述量的带用 95%（写成固定的数字，以后终点的水平若再改动，它不跟着变），标为描述性的：各描述臂与描述对照相对 C-eval 的增量，以及 N6 − M1、M2 − C-eval、N6 − M2、N6-1se − N6、C-eval − C-train（每颗种子的与合并的都给）；第 12a 项每颗种子的比值；第 12b 项评估窗口上每颗种子的均值。
> - 第 9、10 项每颗种子的量用 98.75%（见第 9、10 项第 1 条；用户 12:22 确认）：均值类的量（P̄、平均收益、最坏损失、原生误差的变化、窗内 Spearman 的均值及其排除计数、两个账本最优替换相同的窗口占比、候选数对齐版的均值）与比值（ρ、ρ_b、R、T、S）。
> - 只报点值的：第 9、10 项跨窗口的 Spearman（P 对 H、H 对 H′）；第 9、10 项三颗种子的算术平均（噪声对照补充说明 01 第 5 项）；并列的 U32（照冻结版第 5 项交付的区间规则，不另算）；第 12a 项各颗比值的算术平均；训练集一侧的全部汇总量（场景重抽的索引不适用于训练记录）；第 12b 项的中位数与半样本众数；第 11 项。冻结版原有各项照旧。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:282-286`

> 描述臂（带的端点恰为 0 算含 0；带有限时下面三种情形互斥且穷尽）：
> - N6 − M1：带下端 > 0 → 在相同的出手窗口与步长下，层主轴方向的收益高于 r̂ 的完整方向；带上端 < 0 → 完整方向的收益更高；带含 0 → 未分出。
> - M2 − C-eval：带上端 < 0 → 用供体窗口的预测照 N6 的规则走，相对 C-eval 是亏的；带下端 > 0 → 这个供体预测的策略相对 C-eval 有收益；带含 0 → 未分出。这条读法只说 M2 这个策略本身，不说 N6 的收益来自哪里：M2 换掉的是输入的预测；出手的窗口与所用的模型也可能跟着不同（供体与本窗口同折时模型相同，门槛的判定也可能相同）。N6 − M2 的配对差与带一并报告，不设读法。这条读法是看到 CL290 之后为 WOMD 重写的，与 CL290 设计里的写法不同。
> - N6-1se − N6：只报点值与带。
> - 上面任何一个配对差的带缺失或非有限：依赖带的读法记 NA；点值有限时照报。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:299`

> 每条预测按它原问的事件判分。只判命中或不中，不算适当评分。原问的区间水平是 98.33% 的，判分时用同一张 20,000 行的矩阵另取一条 98.33% 的带（即 1 − 0.05 ÷ 3；两端 0.05 ÷ 6 与 1 − 0.05 ÷ 6），只用于给这些预测判分，不用于任何终点的状态或读法。按点值问的按点值判。"水平"一栏写"推定"的，是预测当时没有随它记下水平、按当时生效的规则推定的；这样的判分标为事后判分。P10–P12 各含三项，逐项判、逐项记不适用。P13、P14 写成时没有记录水平，当时生效的规则也没有给描述对比规定水平：水平记"没有记录"；在 95%（实际报告的带）与 98.75%（同一张 20,000 行的矩阵另取、只用于判分的带）下各判一次，两者一致才记命中或不中，不一致记"取决于水平，不判分"（P13：95% 的带含 0 为命中，98.75% 的带不含 0 为不中；P14：98.75% 的带上端 < 0 为命中，95% 的带上端 ≥ 0 为不中；端点恰为 0 算含 0）。这条规则依据第 24 轮 Fable 5.2 的回答，用户 2026-11-19 12:22 裁定；Codex 的回答是不判分。两份独立复审此前要求水平没有记录的预测不判分或标为事后判分（v0.4 复审第 9 条，v0.5 复审第 5 条）。P13、P14 依赖带；P15 只依赖点值，点值与 Δ_W 有限且至少两颗种子通过即判。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:316-318`

> | P13 | 审查方，21:58（v0.4） | CL290 与 21:52 裁定之后 | N6 − M1 的带含 0 | 没有记录；按上面的规则在 95% 与 98.75% 下各判，一致才判（v0.5–v0.9 写的"98.75% 事后约定"作废） | 0.70 |
> | P14 | 审查方，21:58 | 同上 | M2 − C-eval 的带上端 < 0 | 没有记录；同 P13 | 0.65 |
> | P15 | 审查方，21:58 | 同上 | N6-1se − N6 的点值在 −1.0 × Δ_W 到 +0.5 × Δ_W 之间（原文为"之间"；含端点是 v0.5 补的） | 点值 | 0.70 |

## W1 cell support and weights

In low/middle/high order the pass counts are 185, 696, 1,251 and exempt counts are 781, 2, 0. A counts-based pooled window weight would change the estimand. Apply the zero-extended indicator to the same window→recording→day weights as for the measured total. The published aggregate provides the cell contributions and counts rather than numerical cell masses.

`cl254_training_split_bias/REPORT_CL254.md:33-52`

> 三个 U 的 6 格零扩展贡献（P3 层 × {DEV-pass, DEV-exempt}，三系统平均）：
> 
> | 格（三系统平均，mm） | G_T10 | G_T3 | G_dev10 |
> |---|---|---|---|
> | 静止 × DEV-pass | 0.46 | 0.46 | 0.63 |
> | 静止 × DEV-exempt | -32.75 | -32.53 | -0.42 |
> | 中速 × DEV-pass | 3.02 | 1.48 | 2.84 |
> | 中速 × DEV-exempt | -0.07 | 0.03 | -0.04 |
> | 高速 × DEV-pass | 11.00 | 10.42 | 10.65 |
> | 高速 × DEV-exempt | 0.00 | 0.00 | 0.00 |
> | 6 格之和 | -18.34 | -20.14 | 13.66 |
> | 总量 U | -18.34 | -20.14 | 13.66 |
> 
> 规格 6.1 要求单独写明 DEV-exempt 格子的份额：
> 
> | 量（三系统平均，mm） | G_T10 | G_T3 | G_dev10 |
> |---|---|---|---|
> | DEV-pass 三格之和 | 14.48 | 12.36 | 14.12 |
> | DEV-exempt 三格之和 | -32.82 | -32.50 | -0.46 |
> | 其中 静止 × DEV-exempt | -32.75 | -32.53 | -0.42 |

`cl254_training_split_bias/REPORT_CL254.md:124-129`

> | 总体 | 窗口数 | 静止 | 中速 | 高速 | 静止×减 | 静止×平 | 静止×加 | 中速×减 | 中速×平 | 中速×加 | 高速×减 | 高速×平 | 高速×加 | a0 不可估 |
> |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
> | TR | 51,814 | 4,585 | 16,725 | 30,504 | 662 | 3,887 | 36 | 4,747 | 7,453 | 4,525 | 2,990 | 22,533 | 4,981 | 0 |
> | DEV-pass | 2,132 | 185 | 696 | 1,251 | 30 | 151 | 4 | 193 | 313 | 190 | 124 | 906 | 221 | 0 |
> | DEV-exempt | 783 | 781 | 2 | 0 | 9 | 772 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 |
> | DEV-all | 2,915 | 966 | 698 | 1,251 | 39 | 923 | 4 | 193 | 313 | 192 | 124 | 906 | 221 | 0 |

`cl254_training_split_bias/SPEC_CL254_v1_1.md:72-76`

> 报告（每个系统与三系统平均）：
> 
> - U(G_T10)、U(G_T3)、U(G_dev10)（三级均值与带）；
> - 配对差 G_T10 − G_dev10、G_T3 − G_dev10；
> - 上面三个 U 各自按"P3 层 × {DEV-pass, DEV-exempt}"的 6 格零扩展贡献（6 格之和等于总量）；

`cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:71`

> | 聚合 | 窗口差值先在 recording 内平均 → 同一 vehicle-day 的 recording 均值再平均 → vehicle-day 等权 | `F1_SPEC_v1.md` §1（协议第 227–229 行） |

## Held-out scope and the three authorities

The lead confirmed unlock after the development exposure stage at 00:31. The outstanding-status mark in the exposure draft is superseded on that point. The earlier challenger hierarchy is a proposal; the existing policy procedure specifies a development-only refit and freeze. The two-way display has an explicit four-parameter scope. Probe design on disjoint shards provides no held-out precision calculation.

`cl236_followup_registration_drafts/RULINGS_2026-11-17_0031_backup_repo_and_three_items.md:1-10`

> # 用户裁定原文（2026-11-17 00:31 UTC+08:00）
> 
> > 存到我们之前创建的`agent-selection-audit-registrations`这个库不行吗？这样就不需要新开一个库了，而且这个库也是私有的。中间的checkpoints可以放243，这样子完整一点。
> > 这三项我都确认。
> 
> ## 审查方的读法
> 
> 1. GitHub 备份放进已有的登记仓库 `agent-selection-audit-registrations`（用户说明它是私有的），不新建仓库。
> 2. 三颗种子各 100 个中间 checkpoint 也备份到 243。
> 3. "这三项"指审查方 00:26 之后列出的三项，全部确认：交叉重训只在拉斯维加斯做；先做一对种子、按精度规则决定是否追加；confirmation 的解锁排在暴露检验 dev 部分之后。

`cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:140-145`

> ## 7. 第四层：confirmation 上预先登记的分层报告（写进 7b 的冻结内容）
> 
> - 主结论仍然是登记的全部 confirmation 上的量，不改。
> - 追加：把 confirmation 的 vehicle-day 按四个二值标签分层——编号是否在 dev、日期是否在 dev、日期是否在训练集（同城）、编号是否在训练集——报告 U、H̄、J(S0) 的分层值，以及"未见过 − 见过"的差和名义区间。信息量最大的是"编号是否在 dev"（13 个未见，14 个见过）。
> - 解锁后再对 confirmation 做第一层的共同观测普查（它用到 confirmation 的 ego 位置，解锁前不读），并给出去掉命中窗口后的敏感性数值。
> - 这些是观察性的比较（不同层的城市和路线构成不同），与第二、三层的干预结果并列解读，不单独下因果结论。

`cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:154-163`

> - 2 次 AutoBot 训练（每次约 2 天，凭记忆，需核）；2 次 dev 账本与打分；策略流程若干次（单独在 CPU 上跑一次约 13 分钟，CL175 实测）。
> - 241 的两张卡被 WOMD 训练占到 11-21 前后；139 有训练数据的主副本。日历时间约 5–8 天。
> - 建议 confirmation 的解锁排在第二、三层完成之后：这样第四层的分层规则能在解锁前连同判读线一起冻结。
> 
> ## 10. 待裁定
> 
> 0. **已定（00:21、00:26）**：四层与安慰剂校准全部做，第二层重训 2 次；现有 checkpoint 不得丢失（第 5.8 节），备份到 243 与 GitHub。
> 1. 范围：只做拉斯维加斯的交叉（建议）。[待确认]
> 2. 种子：先做一对、按 5.7 第 3 条的精度规则决定是否追加（建议）。[待确认]
> 3. confirmation 解锁排在本检验的 dev 部分之后（建议）。[待确认]

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:43`

> - B 线：最终策略在 dev 全部 40 天上拟合后冻结，confirmation 只评估。[已登记：`STAT_INFERENCE_REGISTRATION_V1.md` §4.1]

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:164`

> **最终策略（B 线，交给 7b）**：同一程序用在全部 40 天上——五折留出分数选 (T*, τ*)，再在 40 天上拟合，数值 τ* 原样带到 confirmation。

`cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:10`

> - 流程：全部开发只在 dev 上做（嵌套 OOF，分折照第一轮的折表）；选定的策略连同权重、阈值、分析代码冻结并打时间戳；然后在从未打开的 confirmation 上运行一次。不在 confirmation 上做任何选择。

`cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:50-55`

> ## 4. 带到 confirmation 的内容
> 
> - dev 上嵌套 U 最大的一个第二轮选择器（并列取前向数少的）作为**挑战者**；第一轮的 H_cv、G_direct、P_del 作为登记的参照。
> - confirmation 上的主量：挑战者三系统平均的 U 对 Δ（点值，名义带并列）；次量：挑战者减 G_direct 的配对差。
> - 第二轮阳性对照没有通过时，仍把 dev 上最好的一个带到 confirmation 运行一次，作为独立样本上的阴性结果。
> - confirmation 的解锁仍排在训练暴露检验 dev 部分之后；按车辆编号、日期是否在 dev 与训练集出现的分层报告照暴露检验设计第 7 节。

`cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:216-225`

>   - **第二条名义带（双向聚类带）**〔v0.9〕** [已裁定 11-13 11:18]**：四个参数的主结果表里，登记的重抽带与双向聚类带**并列**展示，两条都标"名义"，都不叫置信区间。
>     - 放正文的理由：CL139 显示登记的带在同标识残差相关为 0.02 时家族未覆盖率已到 0.0940，而它成立所需的独立性无法验证；双向聚类带在 20 格里为 0.0000–0.0765。从日收益分不清车辆、日期层面的聚集是固定效应还是残差相关（A13 第 6 点），两条带分别对应这两种解释：聚集是固定效应时登记的带合适且偏宽，是残差相关时双向聚类带大体合适。读者要同时看到两条，才能判断结论是否依赖那个无法验证的假设。243 天只来自 27 个标识，这也是最容易被问到的一点。
>     - 计算照 CL139 派发文本第 5 节，不作调整（该文本已于 11-13 10:30 做外部时间戳）：V = V_token + V_date − V_day，各乘 G/(G − 1)；不分层的日等权均值，与登记方法的点估计相同；t 分布的 0.99375 分位数，自由度 = min(标识数, 日期数) − 1；都在有效日上算；V ≤ 0 时取三项中最大的一项，并报告发生次数。
>     - **文字结论以较宽的一条为准。** 正文与摘要里关于改善与 0、与 Δ 的关系，只描述 0（或 Δ）相对两条带的位置，按下面四种情况写，不用"显著"，不称统计确认：
>       - 在两条带之外且同侧：写观测到的改善相对两条名义带都偏离 0（或 Δ），可以写"在按车辆标识与日期双向聚类的名义带下仍然如此"。
>       - 在登记的带之外、双向聚类带之内：写观测到的改善为 X，它与 0（或 Δ）的差别没有超出车辆与日期层面的波动；较窄的带给出的图景依赖无法验证的独立性假设。不写成改善已经确立。
>       - 在两条带之内：写观测到的改善为 X，相对两条名义带都不能与 0（或 Δ）区分。
>       - 在双向聚类带之外、登记的带之内：两条如实并列，写明这是双向聚类方差小于日级方差的情况，不据此加强结论。
>     - 同时写明它的局限：它不是对象 B 的置信区间；它在模拟的三个独立情景格里略超复核线（0.0660、0.0765、0.0665）；27 个标识未经核实；它只处理加性的标识与日期分量，不处理别的依赖（如相邻日期之间的相关）。补充材料给出 CL139 的全表。
>     - 范围：只用于 confirmation 上四个确认性参数。dev 只有 14 个标识，没有做对应的验证，dev 的描述量不加这条带。

`cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md:9`

> - 本研究的确认性结论只由 nuPlan 上的 AutoBot（K = 14，三颗种子）承担。WOMD 线是**跨数据集复现**：在 WOMD 上从头训练同一 AutoBot、用同一套定义重做 oracle 层的量与 CausalAgents 标注对照。不做策略阶段，不设 sealed 的确认集，不与官方榜单比较（2026-11-14 裁定）。

`cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md:48`

> - 评估分片：WOMD v1.1 验证集 150 个分片中，排除 20 个探路分片（`PROBE_SHARDS_v1.txt` 3654dad4…839d）后，按 SHA256("womd-eval-v1|" + 五位序号) 取最小的 20 个：**0, 3, 5, 16, 19, 26, 40, 49, 53, 57, 71, 74, 78, 81, 98, 124, 128, 133, 135, 143**。与探路分片无交集（已核）。

## Library scope, M-arm chronology and forecast levels

Only the tuned CL290 override library was dropped; S_donor retains its own borrowed menu and records a marginal forward cost. M1 and M2 constructions predate the run. The WOMD M2 reading and the N6-1se specification postdate it. Round 23's statement about 98.33% concerned endpoint forecasts. P13 and P14 receive the separately adjudicated agreement score.

`cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:65`

> - **S_donor(F0)**（别的窗口的菜单）：每个可替换窗口 w 不用自己的替换输出，改用供体窗口 d(w) 的全部替换偏移 {δ_{d,a}}。d(w) 为 `cl240_core.donor_pools`（只在可替换窗口之间配对；tiers 为 P3 速度层，days 为日序号，窗口号为 window_id；排序键 J 一律取 1 + |v0|，不用任何真值）返回的池中的第一个；池为空的窗口不出手并计数。供体的 Top-1 轨迹以 float64 原值保存。打分为 `cl243_core.dhat(Y_d, s0_d, 先验)`（先验是 w 自己的），实现增量为 `cl240_core.gains(Y_d, s0_d, Y_d[s0_d] − r)` 在所选动作上的值（r 是 w 的残差，按第 0 节的规则取）。λ 网格同 CL253 的 S，联合选 (α, λ, τ)。每窗前向数记 1（已有供体库时本窗的边际成本）。

`cl290_own_swap_override/DESIGN_CL290_v0_1.md:3-5`

> 写于 2026-11-18 16:40（UTC+08:00），审查方。本文件只定被估量、各臂、终点、读法与事先的预测；绑定脚本的执行规格另写（第 1 部分由 Codex 读脚本后起草，审查方审）。写本文时 CL290 没有任何代码，没有运行过。
> 
> 性质：开发集分析，属 CL259 结果之后的事后设计，是这个开发集上第二十来个分析。它的结论不作确认性结论；确认只在 nuPlan 留出集的一次检验与 WOMD 上事先写定的预测。

`cl290_own_swap_override/DESIGN_CL290_v0_1.md:51-60`

> - **T1（一次前向）**：R(D_K(w); θ1) 生效则取它的输出，否则取 N6 的输出。D_K(w) = 窗口 w 的前 K 个供体的全部替换偏移，供体取 `cl240_core.donor_pools` 返回的池的前 K 个，调用方式与 CL259 的 S_donor 完全相同（P3 速度层、别的 vehicle-day、排序键 1 + |v0|，不用任何真值），K ∈ {1, 4, 16}；K = 1 时的供体就是 S_donor 的供体。θ1 = (α, λ, τ, 模式, K) 按 T1 自己的内层留出总收益联合选。
> - **T2（加本窗口的前向）**：R(O(w); θ2) 生效则取它的输出，否则取 T1 的输出（θ1 冻结为该折该种子已选出的值）。O(w) = 本窗口自己的 14·L_w 个替换偏移。θ2 = (α, λ, τ, 模式) 按 T2 自己的内层留出总收益联合选。本窗口的替换生效时，库里选中的偏移不再使用。
> - 调参先后：N6 的参数（照 CL259）→ θ1 → θ2。三者都只用内层留出预测。
> - 并列（总收益与最大值相差不超过 `PC.SEL_TOL_MM`）：先取该阶段生效率较低的（所以"全不生效"在并列时胜出），再取较小的 K，再按模式 a、c、b 的先后，其余照 `cl253_core.select_joint3`。
> - 构造上 T1 包含 N6（第二阶段全不生效），T2 包含 T1；两类候选不放进同一个取最大值的池子，各有各的 λ 与门槛。理由（两份第 20 轮回答一致）：S 的打分不能原样重现 N6（门槛、步长、符号三处都不同）；替换偏移约 19 mm 而符号步为几十到上百 mm，共用一个门槛对两类候选不公平。
> 
> 描述臂（都不进入判定）：
> - T1[K]：K 固定为 1、4、16 各调一次，给出 T1 的收益随 K 的曲线。
> - M1（方向的对照，Codex 提出）：只在 N6 实际出手的窗口上，把修正换成 κ* · m_k · r̂ ÷ g(r̂)（r̂ 取 N6 用的那个）；g(r̂) = 0 的窗口保留 N6 的修正。出手窗口与步长都与 N6 相同，只有方向不同。不调参。
> - M2（负对照，Fable 提出，配对规则由审查方定）：N6 的参数全部冻结，把 r̂ 换成供体窗口 d(w) 的 r̂（d(w) 为 S_donor 的那个供体：同 P3 速度层、别的天、速度最近；同一 (a, α*) 设定下取），v_k、m_k 仍取 w 自己那一层的。不调参。

`cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:16-19`

> - 第 2 条：nuPlan 留出集与 WOMD 上，主正面终点为"一次前向规则对基线"（N6 − 基线，N6 照开发集上拟合的做法原样）；关键次要终点为"选择 − N6"。这替代了此前以"选择 − 基线"为首的排法；Codex 第 21 轮提的"留出集上以 E1 为主终点、带 T1、T2"不采用，理由是它与 CL290 设计里事先写下的规则（E1 为丙或丁即不带 T2）相违。
> - 第 3 条：WOMD 补充说明 04 的终点为四个：W1 = S(F0) − C-eval，W2 = S(F0) − N6，W3 = C-train − S0，W4 = N6 − C-eval；每个终点的区间水平为 98.75%（替代用户 2026-11-18 11:46 裁定的 98.33%）。这一改动发生在看到 nuPlan 开发集的 CL259、CL290 结果之后、任何 WOMD 评估真值读取之前。
> - 第 4 条：描述臂（不进入判定）为 M1（N6 的出手窗口与步长，方向取 r̂ 的完整方向）、M2（N6 的参数冻结，r̂ 取别的窗口的）、N6 的"一个标准误门槛"版（门槛向不出手一侧取；具体定义写进补充说明 04 与第二轮登记，写定后不在 nuPlan 开发集上验证）。T1、T2 与偏移库不带。
> - 主对照仍是 N6：按第 31 次推送（`449a4a89d4c29d7b831d0f3c63273cf3a061fb73`，早于 CL259 的结果）留档的规则定出，不因 M1 与它分不出而更换。

`cl265_womd_addendum04/RULINGS_2026-11-18_2250_three_confirmations.md:18-20`

> 1. N6-1se：α、κ 取 N6 选出的值不变；在同一 (α*, κ*) 的 12 个门槛里，取内层留出收益 U ≥ U* − SE 的那些当中出手率最低的一个（含全不出手）；SE 是 N6 选中设定下内层留出场景的逐场景增量的样本标准差除以场景数的平方根；出手率相同取网格号小的（v0.4 第 6 节）。
> 2. 第 9、10 项在 WOMD 上的五处改动（v0.4 第 1–3 节）：聚合单位为场景、场景重抽带；窗口序号按最终评估窗口集编号；账本格式 xy30、闸 R 比较前 30 帧；候选数对齐版在 WOMD 上不并列；跨种子比较的外层聚合为场景等权。
> 3. N1–N5 与 S_donor 全部搬到 WOMD，只作描述。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:90-101`

> **哪些内容是看到 nuPlan 开发集结果之后定的**（都早于任何 WOMD 评估真值的读取）
> 
> - C-train 的 0.5 m/s 界线与"选择臂的基线用 C-eval"：来自 CL254、CL253 的开发集结果（v0.2、v0.3）。
> - W2 的对照是 N6：由 v0.3 留档的规则定出（N1–N6 中对 C-med 增量最大者，并列在 1e-6 mm 内取编号小的），规则早于 CL259 的结果。这条规则只为 W2 指定对照，没有事先把 W4 定为主终点。
> - W4 = N6 − C-eval 作为主正面终点、四个终点的排法、区间水平 98.75%、描述臂的清单：CL259、CL290 之后（v0.4，用户 21:52 裁定）。区间水平在 v0.9 改为 95%，重抽次数改为 20,000，描述量的水平定为 95%：都定于第 23 轮问询之后，也在各方给出预测之后；预测仍按当初问的水平判分。
> - 不搬 CL259 的 S⁺、S_dir、S⁺_cheap、S_perm、S_rand58：CL259 之后定的；v0.3 写的是"是否搬取决于 CL259 第 6.3 节的结果"。
> - M1、M2 的构造与供体规则：CL290 设计 v0.1（16:40，第 40 次推送）写定，早于 CL290 第 1 部分的运行。M2 在 WOMD 上的读法、N6-1se 的参照设定与并列规则：CL290 之后。
> - v0.5 重写的读法、有种子不可用时的规则、偏差方向与安慰剂真值两条预测的判法：写于各方给出预测之后。
> - 把安慰剂真值（CL240、CL253）与高速层 3 s 处 Top-1 的偏差（CL247、CL254）这两项分析搬到 WOMD，本身就用到了开发集上的发现；0.5 的读法线与 0.6–0.9 的预测区间在 v0.2 里已有，判分的细则是后来补的。CL253 对原生模态安慰剂两种跨种子汇总都算了，它的 0.5 读法用的是均值之比，两个总体都报；WOMD 上取各颗种子比值的算术平均、全部窗口的总体、两个动作集各写各的，这些是 v0.5 定的。
> - W2 的对照规则在 v0.3 由"分三种情况、要看带"改为"按点值取最大者"，改动早于 CL259 的结果。"复现"一词只留给状态甲，是 v0.5 定的。
> - N1b 与噪声对照的读法是在更早的事后上界结果、小模型结果与第 17 轮问询之后定的；定的时候主模型的噪声对照没有读过真值。
> - CL290 设计里"E1 为丙或丁即不带 T2"是事先写下的默认规则；照它执行由用户在看到结果之后（21:52）确认。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:190-201`

> **CG(F0)、C(F0)、N1–N5、S_donor**：照 CL253 规格第 3 节与 CL259 规格 v1.2，各自调参，只作描述；全部搬过来（用户 22:50 裁定）。S_donor：用本窗口的先验 p 在**供体窗口**的账本输出上打分并取首个最大者（`cl259_core.pick_dhat`），兑现时把供体的 S0 输出减本窗口的残差当作目标、在供体的输出上算（`window_realized`），等价于把供体那个替换相对供体 S0 的偏移加到本窗口上。供体由 `cl259_core.first_donor` 定：可替换窗口中，同 P3 速度层、别的场景（nuPlan 上是别的车日）、按排序键 1 + |v0| 的名次最近者；不用任何真值；没有供体的窗口不出手。
> 
> **三个描述臂**（用户 21:52 裁定；都不进入判定）：
> - **M1**：只在 N6 实际出手的窗口上，把修正换成 κ* · (m_k ÷ g(r̂)) · r̂。m_k 与 g(r̂) 都以 mm 计，比值无量纲，r̂ 以 m 计，不再做别的换算。κ*、r̂ 都取 N6 选出的那一组；g(r̂) = 0 的窗口保留 N6 的修正。不调参。
> - **M2**：N6 的 α*、κ*、数值 τ* 全部冻结。外层折 a 下的窗口 w，供体 d 同 S_donor。把 r̂ 换成供体的预测：供体窗口在同一外层折 a、同一 α* 下的预测，模型的排除集为 {a, d 所在的折}（d 在折 a 时为 {a}）。v_k、m_k 取 w 自己那一层、排除集 {a} 的。用这个内积重新判门槛。没有供体、所在层没有训练窗口、或内积为 0 的窗口不出手。出手窗口可以与 N6 不同。不调参。（以 `cl290_run.py` 第 777–803 行的外层块为准。）
> - **N6-1se**：α、κ 取 N6 选出的值不变，门槛改选（用户 22:50 确认）。
>   - 候选：同一 (α*, κ*) 的 12 个门槛行，含"全不出手"的 +∞ 行。
>   - U* 与 SE 都取 N6 选中的那一行（α*, κ*, τ*）的：U* 是它的内层留出收益；SE 是它的内层留出场景的逐场景增量（相对 C-eval；不出手、强制不出手与不可替换的场景都记 0，全部留在样本里）的样本标准差（除以 n − 1）再除以场景数的平方根。SE 不取各候选行自己的。
>   - 在 U ≥ U* − SE 的行里取出手率最低的；出手率相同取网格号小的。不另加容差。
>   - 内层留出的场景少于两个时 SE 无定义：停止并报告。
>   - 例（合成数字）：四个场景，分数 1、2、3、4，过门后的增量 0、0、0、4 mm。N6 选中只放行第四个场景的行，U* = 1，SE = 2 ÷ √4 = 1；全不出手的行 U = 0 ≥ U* − SE = 0，出手率最低，N6-1se 选它。
>   - 这个定义写于 21:58，没有在 nuPlan 开发集上试过，写定后也不在那里验证。

`cl313_external_view_round23/PACKET_ROUND23_v1.md:29`

> - Some earlier forecasts about these endpoints were stated against 98.33% bands (three endpoints at the time). They will be scored with bands at the level at which they were asked, whatever is chosen here.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:91`

> - 区间：冻结版第 4 节的场景重抽（2,000 次，`PCG64(20261115)`，三颗种子共用重抽索引）。区间水平：W1–W4 各用 98.75%（四个终点的 Bonferroni；用户 21:52 裁定，替代 11:46 的 98.33%）；只适用于这四个终点及第 9、10 项，冻结版原有各项照旧。区间只含以三颗 checkpoint 为条件的场景抽样误差，不含重新训练的差异；Δ_W 由同一批窗口算出，按固定参照使用，区间不含它的抽样误差。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:123`

> 第 21 轮材料包 `96ca4e48e80b07da2994022819e28002cfd45cd71ed3bd0fde33c9aac4082a73`（不含审查方的预测），回答 Codex `29ddbad8095d063fe124b9603bc812ea4caa9b032fd43b1a6bca66cced88cc20`、Fable 5.2 `4567ca5dc09f8b12c680bd9957d562b1866f5a561850c04dbea3eddaf8de61ea`。"15:3x"一列的时间没有当场看钟，依据是它写于 CL259 交付（15:31）之后、第 19 轮回答之前。Codex 第 16 轮的概率是对点值问的，与"为甲"不完全是同一个事件。描述臂的预测（审查方，21:58，CL290 之后）：N6 − M1 的带含 0，概率 0.70；M2 − C-eval 的带上端 < 0，概率 0.65；N6-1se − N6 的点值在 −1.0 × Δ_W 到 +0.5 × Δ_W 之间，概率 0.70。

`cl320_rulings_round24/RULINGS_2026-11-19_1222_items9_10_level_and_P13_P14.md:12`

> 2. **P13、P14 的判分照第 24 轮 Fable 5.2 的规则**：水平记"没有记录"。在 95%（实际报告的带）与 98.75%（只用于判分的带）下各判一次，两者一致才记命中或不中，不一致记"取决于水平，不判分"。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:299`

> 每条预测按它原问的事件判分。只判命中或不中，不算适当评分。原问的区间水平是 98.33% 的，判分时用同一张 20,000 行的矩阵另取一条 98.33% 的带（即 1 − 0.05 ÷ 3；两端 0.05 ÷ 6 与 1 − 0.05 ÷ 6），只用于给这些预测判分，不用于任何终点的状态或读法。按点值问的按点值判。"水平"一栏写"推定"的，是预测当时没有随它记下水平、按当时生效的规则推定的；这样的判分标为事后判分。P10–P12 各含三项，逐项判、逐项记不适用。P13、P14 写成时没有记录水平，当时生效的规则也没有给描述对比规定水平：水平记"没有记录"；在 95%（实际报告的带）与 98.75%（同一张 20,000 行的矩阵另取、只用于判分的带）下各判一次，两者一致才记命中或不中，不一致记"取决于水平，不判分"（P13：95% 的带含 0 为命中，98.75% 的带不含 0 为不中；P14：98.75% 的带上端 < 0 为命中，95% 的带上端 ≥ 0 为不中；端点恰为 0 算含 0）。这条规则依据第 24 轮 Fable 5.2 的回答，用户 2026-11-19 12:22 裁定；Codex 的回答是不判分。两份独立复审此前要求水平没有记录的预测不判分或标为事后判分（v0.4 复审第 9 条，v0.5 复审第 5 条）。P13、P14 依赖带；P15 只依赖点值，点值与 Δ_W 有限且至少两颗种子通过即判。

## Concentration and precision

CL290 day-weights each window and sorts by its contribution among nonzero windows. It zeroes 67 of 2,206 without changing the aggregation denominator. CL314 sorts the equally weighted three-seed N6 contrast over all 2,915 windows. The top 3% sum share, 0.9554 rounded, is specific to the CL314 empirical distribution.

`cl290_own_swap_override/part0/REPORT_CL290_PART0.md:16-20`

> - A = `total|N6|F0` − `total|baseline`，B = `total|S|F0` − `total|N6|F0`；逐窗、逐种子相减后对三颗种子逐窗取算术平均。
> - 聚合：窗口在 recording 内平均 → recording 在 vehicle-day 内平均 → 40 天等权；全部 2,915 个窗口参加。总均值 = 40 个 d_i 的平均。
> - 去两天比值 = 去掉 d_i 最大的两天后 38 天的均值 ÷ 40 天的均值；最大一天占比 = max d_i ÷ Σ d_i。
> - 十分位切点：可替换窗口 v0 的 `numpy.quantile`（线性插值）于 0.1,…,0.9；格为左闭右开，最后一格含右端（`numpy.searchsorted(cuts, v0, side="right")`）。C_k = 第 k 格以外窗口置 0 后的总均值。
> - 去掉贡献最大的 3%（只对 A）：贡献 = 三级聚合权重 × 值；在值不为 0 的窗口中按贡献从大到小取前 ceil(0.03 × 个数) 个，置 0 后重算总均值；排序并列时按输入次序（切点处并列：无）。

`cl290_own_swap_override/part0/REPORT_CL290_PART0.md:39-53`

> | 正的天数 | 33 | < 26 | 不成立 | 27 | < 24 | 不成立 |
> | 去掉最大两天后的均值 ÷ 全部均值 | 0.8795 | < 0.60 | 不成立 | 0.7735 | < 0.50 | 不成立 |
> | 最大一天 ÷ Σ d_i | 0.0833 | > 0.20 | 不成立 | 0.1440 | > 0.25 | 不成立 |
> | C_k > 0 的十分位数 | 7 | < 7 | 不成立 | 7 | < 6 | 不成立 |
> | 最大 C_k ÷ Σ C_k | 0.3178 | > 0.35 | 不成立 | 0.2804 | > 0.40 | 不成立 |
> | 最大两个 C_k 之和 ÷ Σ C_k | 0.5237 | > 0.55 | 不成立 | 0.4492 | > 0.60 | 不成立 |
> | 去掉贡献最大的 3% 窗口后的总均值 | +0.264282 | ≤ 0 | 不成立 | — | 不适用 | — |
> 
> | | A：N6 − C-med | B：S − N6 |
> |---|---|---|
> | 总均值（mm） | +5.118463 | +2.501494 |
> | 去掉最大两天后 38 天的均值（mm） | +4.501925 | +1.935003 |
> | 判定 | 不折扣 | 不折扣 |
> 
> A 的去 3%：值不为 0 的窗口 2206 个，去掉 67 个。

`cl314_interval_coverage_check/coverage_check.py:20-25`

> ids = sorted(tabs[0]); assert all(sorted(t) == ids for t in tabs)
> A = np.mean([[t[w] for w in ids] for t in tabs], axis=0)          # (2915, 3) three-seed mean per window
> pop = np.stack([A[:, 1] - A[:, 0], A[:, 2] - A[:, 1], A[:, 2] - A[:, 0]], axis=1)   # N6-base, S-N6, S-base
> names = ('N6 - baseline', 'S - N6', 'S - baseline')
> mu = pop.mean(axis=0)
> idx = np.random.Generator(np.random.PCG64(20261115)).integers(0, N, size=(B, N))

`cl314_interval_coverage_check/coverage_check.py:39-43`

> for j, nm in enumerate(names):
>     x = pop[:, j]; k = max(1, int(round(0.03 * len(x)))); top = np.sort(x)[::-1][:k].sum() / x.sum()
>     sd = x.std(ddof=1); skew = float(((x - x.mean()) ** 3).mean() / x.std() ** 3)
>     out['contrasts'][nm] = {'population_mean_mm': float(mu[j]), 'population_sd_mm': float(sd), 'skewness': skew,
>         'share_of_sum_in_top_3pct_windows': float(top),

`cl314_interval_coverage_check/COVERAGE_CHECK.json:13-22`

>  "contrasts": {
>   "N6 - baseline": {
>    "population_mean_mm": 4.586552928477553,
>    "population_sd_mm": 53.03759879740001,
>    "skewness": 0.15046354806769255,
>    "share_of_sum_in_top_3pct_windows": 0.9553725446361911,
>    "rate_truth_below_interval": 0.0295,
>    "rate_truth_above_interval": 0.032,
>    "coverage": 0.9385,
>    "mean_interval_width_mm": 2.7081652207000166

## Dependencies clarified after the v2 pre-check

### 26.1 · Correct the inventory, eligibility and passer definition

The pre-native count is 5,867, with nine failures before future eligibility is assessed. The 1% failure cap uses otherwise future-valid scenarios before native exclusion. The gate requires a defined strictly negative 95% upper bound. The probe used nuPlan-trained checkpoints on disjoint shards.

`cl250_womd_eval_ledger_forward/REPORT_CL250.md:9-17` · `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:18-20` · `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:89` · `cl197_womd_probe_stage1/score_and_analyze.py:98` · `cl197_womd_probe_stage1/score_and_analyze.py:118-121` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:210-218` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:330` · `cl197_womd_probe_stage1/statistics_core.py:106-118` · `cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md:48-49` · `cl197_womd_probe_stage1/REPORT_CL197.md:7` · `cl197_womd_probe_stage1/REPORT_CL197.md:136-140` · `cl197_womd_probe_stage1/PROMPT_CL197_womd_probe_stage1.md:1` · `cl197_womd_probe_stage1/PROMPT_CL197_womd_probe_stage1.md:9`

From `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:19`

> Stop if F > floor((C+F)/100). Equality passes this cap.

### 26.2 · Identify the training populations

CL254’s training column represents the all-speed decile correction fitted per seed. CL254 also studied three tiers. The WOMD inventory counted ego identities before the fit requirements, so it provides no qualifying per-decile counts.

`cl254_training_split_bias/SPEC_CL254_v1_1.md:65-70` · `cl268_womd_training_ego_bias/REPORT_CL268_STAGE1.md:45-53` · `cl268_womd_training_ego_bias/SPEC_CL268_v1_1.md:31-33` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:153-159` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:328` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:342` · `cl254_training_split_bias/REPORT_CL254.md:22-27` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:153-157`

From `cl268_womd_training_ego_bias/REPORT_CL268_STAGE1.md:51`

> 自车记录 36,854 条；没有任何场景的自车记录数 ≥ 2

### 26.3 · Define the selector’s action set and score

S0 sets the pseudo-target and reference ADE. Only swaps compete. A negative best score can exceed a lower tuned threshold. Realized gain uses the actual residual after the action has been chosen.

`cl282_codex_definition_memo_cl253/DEFINITION_MEMO_CL253_F0.md:21-23` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:188`

From `cl282_codex_definition_memo_cl253/DEFINITION_MEMO_CL253_F0.md:21`

> 取首个最大者 j*（槽 1…14、槽内 i=0…L−1 的顺序）

### 26.4 · Describe the reference policies and distinguish the two primary comparisons

The three first-round gains are rounded in the policy order shown and the first-round positive control failed. The second-round challenger primary compared total gain over native against Δ. The current primary compares N6 with calibration. The respondent specifies which earlier provisions to keep.

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:102-111` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:115-119` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:194` · `cl231_policy_stage_real_run/REPORT_CL231.md:87` · `cl231_policy_stage_real_run/REPORT_CL231.md:111` · `cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:7-11` · `cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:48-55` · `cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:15-19` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:102-107`

From `cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:53`

> 挑战者三系统平均的 U 对 Δ（点值，名义带并列）；次量：挑战者减 G_direct 的配对差。

### 26.5 · Report the scope and limitations of both nominal bands

The two-way band exceeded the review line in three independent-residual cases and addresses additive ID/date dependence. The registered conditional argument also requires finite variance and no dominant day. The tested family was the original four parameters.

`cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:205-210` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:216-225` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:235-239` · `cl139_b_coverage_validation/REPORT_CL139.md:52-68`

From `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:224`

> 它只处理加性的标识与日期分量，不处理别的依赖（如相邻日期之间的相关）。

### 26.6 · Describe the donor pool and what each resample reweights

M2 uses the first eligible speed-rank donor outside the recipient scenario. Candidate eligibility has no training-fold restriction. Model fits, gates and donor choices stay fixed across resamples. CL314 sampled fixed nuPlan contrasts and did not test the effects of overlapping fits or donor reuse on M1/M2 coverage.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:159-160` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:169` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:190-194` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:221-226` · `cl259_direction_prior_selection_controls/code/cl240_core.py:101-117` · `cl290_own_swap_override/SUPPLEMENT_01_CL290_PART1.md:16` · `cl290_own_swap_override/SUPPLEMENT_01_CL290_PART1.md:19` · `cl314_interval_coverage_check/coverage_check.py:20-35` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:210-211` · `cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:65`

From `cl290_own_swap_override/SUPPLEMENT_01_CL290_PART1.md:16`

> 不加同折或训练折的限制

### 26.7 · Specify the work before and after confirmation unlock

The lead confirmed development work first. The exposure design freezes strata and readings in 7b and specifies the full-set and exposure reports, followed by the post-unlock census and exclusion sensitivity.

`cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:140-145` · `cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:156` · `cl236_followup_registration_drafts/RULINGS_2026-11-17_0031_backup_repo_and_three_items.md:4-10` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:427` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:440`

From `cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:144`

> 并给出去掉命中窗口后的敏感性数值。

### 26.8 · Preserve the original forecast events and the Choice 4 policies

Round 16 described an application gate without stating a training-fit gate. The respondent used the +13.95 mm sum of retained cells as the application-gated development gain. Round 21 said “anything else”. The later scoring rule excludes inapplicable outcomes. A changed W1 requires a named claim. Choice 4 always refers to the original C-eval-fitted N6, M1 and M2.

`cl267_external_view_round16/PACKET_ROUND16_v1.md:51-59` · `cl267_external_view_round16/PACKET_ROUND16_v1.md:79-82` · `cl267_external_view_round16/response_codex/RESPONSE_ROUND16.md:3` · `cl267_external_view_round16/response_codex/RESPONSE_ROUND16.md:13` · `cl297_external_view_round21/PACKET_ROUND21_v1.md:98` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:192-194` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:218` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:268` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:282-286` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:299` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:309-315` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:159` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:188` · `cl328_gate_after_precheck/GATE_RECORD_AFTER_PRECHECK.md:24-25` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:226`

From `cl297_external_view_round21/PACKET_ROUND21_v1.md:98`

> state A; C or D; anything else

### 26.9 · Clarify donor cost and the direction of interval changes

The stored donor library makes recipient cost one native forward total. Widening on the same rows can create zero inclusion or remove strict negativity. Both events can stay unchanged. The existing agreement rule still leaves disagreement unscored.

`cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:65` · `cl259_direction_prior_selection_controls/REPORT_CL259.md:177` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:221` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:282-286` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:299`

From `cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:65`

> 每窗前向数记 1（已有供体库时本窗的边际成本）。

### 26.10 · Disambiguate local notation and allow short replies

Round 25 identifies the noise arms and retention statistic. Round 26 identifies the selection policy and correction arms. Respondents may cite unchanged numbered rules and answer “none” to either standing question when appropriate.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:113` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:165-176` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:188-190` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:39-46` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:93` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:38-44` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:51` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:44`

From `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:93`

> S_B = (R_B(0.1 m) − T_B) ÷ (1 − T_B)

## v4 dependencies

### Forecast attribution

Both single-respondent round identifiers are removed. The original point-forecast request predates CL259. Events, probabilities and scoring targets are preserved.

`cl321_audit_consultation_packets/DISPATCH_CODEX_AUDIT_CONSULTATION_PACKETS_R16_R23.md:25` · `cl267_external_view_round16/PACKET_ROUND16_v1.md:79-82` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:309-311` · `cl267_external_view_round16/PACKET_ROUND16_v1.md:56-59` · `cl330_resolution_check_round25_26/RESOLUTION_CHECK_REASK_PACKETS_v3.md:42` · `cl331_gate_after_resolution_check/GATE_RECORD_AFTER_RESOLUTION_CHECK.md:38`

### P7 evidence

The answer sums the retained cell contributions and uses +13.95 mm in assigning 0.80 to the application-gated event. The question left the training-fit gate unstated. CL254 did not measure a doubly gated fit in that comparison.

`cl267_external_view_round16/response_codex/RESPONSE_ROUND16.md:3` · `cl267_external_view_round16/response_codex/RESPONSE_ROUND16.md:13` · `cl267_external_view_round16/PACKET_ROUND16_v1.md:56-59` · `cl267_external_view_round16/PACKET_ROUND16_v1.md:79-82` · `cl254_training_split_bias/REPORT_CL254.md:22-27` · `cl254_training_split_bias/REPORT_CL254.md:35-43` · `cl330_resolution_check_round25_26/RESOLUTION_CHECK_REASK_PACKETS_v3.md:44` · `cl331_gate_after_resolution_check/GATE_RECORD_AFTER_RESOLUTION_CHECK.md:40`

### Fixed checkpoints

The bands condition on the trained motion-predictor checkpoints as well as the fitted policies and donor selections. Retraining the motion predictors would add variation outside these bands.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:231` · `cl324_draft_reask_packets/PACKET_ROUND26_v2.md:42` · `cl324_draft_reask_packets/CHANGES_ROUND26_v2_to_v3.md:12` · `cl330_resolution_check_round25_26/RESOLUTION_CHECK_REASK_PACKETS_v3.md:46` · `cl331_gate_after_resolution_check/GATE_RECORD_AFTER_RESOLUTION_CHECK.md:42`

### Conditional challenger run

The second-round draft called for one held-out run of the selected challenger even if no designated selector passed its strict three-seed U > Δ development criterion. This conditional provision is separate from the observed first-round failure.

`cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:48-55` · `cl324_draft_reask_packets/PACKET_ROUND26_v2.md:85` · `cl330_resolution_check_round25_26/RESOLUTION_CHECK_REASK_PACKETS_v3.md:48` · `cl331_gate_after_resolution_check/GATE_RECORD_AFTER_RESOLUTION_CHECK.md:44`

### Training-side production and embargo

CL268 completed the inventory. The production stage still awaited the third checkpoint at the status cutoff. The embargo governs training-side error and displacement values once produced and lasts until addendum freeze.

`cl268_womd_training_ego_bias/REPORT_CL268_STAGE1.md:3` · `cl268_womd_training_ego_bias/REPORT_CL268_STAGE1.md:185-187` · `cl268_womd_training_ego_bias/SPEC_CL268_v1_1.md:7-16` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:328` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:342-343` · `cl308_womd_noise_controls_presealing/REPORT_CL308_WAVE1.md:103-110` · `cl330_resolution_check_round25_26/RESOLUTION_CHECK_REASK_PACKETS_v3.md:50` · `cl331_gate_after_resolution_check/GATE_RECORD_AFTER_RESOLUTION_CHECK.md:46`

### Verbatim questions

Restored the v2 question text. The reply instructions now give the permission to answer “none”. The new-claim reminder and the original C-eval scope now precede Choices 1 and 4, respectively.

`cl324_draft_reask_packets/PACKET_ROUND26_v2.md:36` · `cl328_gate_after_precheck/GATE_RECORD_AFTER_PRECHECK.md:24` · `cl324_draft_reask_packets/PACKET_ROUND26_v2.md:116` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:192-194` · `cl324_draft_reask_packets/PACKET_ROUND26_v2.md:126-129` · `cl324_draft_reask_packets/PACKET_ROUND26_v2.md:128-129` · `cl330_resolution_check_round25_26/RESOLUTION_CHECK_REASK_PACKETS_v3.md:54-56` · `cl331_gate_after_resolution_check/GATE_RECORD_AFTER_RESOLUTION_CHECK.md:48-56` · `cl324_draft_reask_packets/PACKET_ROUND26_v2.md:69` · `cl324_draft_reask_packets/PACKET_ROUND26_v2.md:95`
