# Round 25 v4 dependency list · internal review only

Paths start at the task root. Line numbers refer to the originals in the accompanying SHA-256 manifest. Quotations below preserve source language. The decision notes explain which options consume each excerpt.

## Decision and timing

The project lead is asking whether to retain each sentence and its threshold at the specified nominal level, revise either, distinguish datasets, or give only numbers. The nuPlan registration remains frozen pending any new addendum. The WOMD port remains a draft. Record the level vote as context, not a vote on the re-asked thresholds.

`cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:29-33`

>   - current WOMD addendum draft `cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md` — `3f1734a8e25c109a8b6d1f30fb71beb7b438cced6a836a10a00ae8a95b00daa9`, its earlier drafts and the rulings in that folder
>   - frozen WOMD registration `cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md` — `9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313` and its addenda
>   - frozen nuPlan Stage 2 amendment `cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md` — `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`; held-out split facts `cl234_prereg_drafts_before_cl231_results\EXPOSURE_TEST_DESIGN_v0_1_DRAFT.md` — `f4a3908fa4690dc9e52209519b877e5ab683015a444878654d21be92e9c1054b` and later versions in `cl236_followup_registration_drafts\`; round-2 draft `cl240_placebo_truth_and_round2\ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md` — `5638c20f3db291cffae8ea4db19c905bffbdc0b65fe7e953cf63b4d36e76e5bf`
>   - the CL253, CL254, CL259 and CL290 specifications, designs and reports, for nuPlan development results and arm definitions
> 

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:9-13`

> v0.4 修订于 2026-11-18 14:1x，依据 Codex 第二次复审（`cl277_codex_review_noise_controls_v0_3\REVIEW_CODEX_NOISE_CONTROLS_v0_3.md`，`e3c75e6503d5e7e9567293e04734f37482dabb667b1451cf6a6edece78945580`，14 条）与用户 13:22 的裁定（加入 N1b、读法门槛同意）；改动见 `AMENDMENT_02_NOISE_CONTROLS.md`。门槛数值没有改，只改了规则的先后、边界与措辞。修订时两个实验都没有做过。
> 
> **冻结于 2026-11-18 13:54（UTC+08:00）**，依据用户 13:52 的裁定（`RULINGS_2026-11-18_1352_noise_controls_freeze.md`）。与草稿 v0.4（`0d68de0685308d408a40dd1246c7b8ee362ac133350df02028a333d589173462`，第 36 次推送）相比只有三处文字改动，不涉及任何定义、数值或读法：标题与本段；第 2 节「0.1 m」量级说明里的待核标记换成出处说明；第 6 节的成本补上 N1b。冻结时两个实验都没有做过，没有代码。冻结之后的改动一律以补充说明的形式追加，不改本文件。
> 
> 时间更正：上文「v0.3 修订于 13:3x」「v0.4 修订于 14:1x」是审查方没有看钟写下的估计，都写晚了。v0.3 实际写于 13:20 前后（第 34 次推送的提交时间是 13:27:19），v0.4 实际写于 13:40 前后（第 36 次推送的提交时间是 13:42:46）。先后顺序以各次推送的提交时间为准。

`cl320_rulings_round24/RULINGS_2026-11-19_1222_items9_10_level_and_P13_P14.md:7-13`

> > 第 9、10 项在 WOMD 上用 98.75%，p13、p14 用 fable 的那个。另外，你的材料包几乎次次都有疏漏，而我们每一次问询都至关重要，你需要严肃反思，以后实验设计或者说选择上出现了问题肯定要追溯到你的材料包的。
> 
> ## 裁定
> 
> 1. **第 9、10 项在 WOMD 上的每颗种子的带用 98.75%**，标签："名义；冻结文本没有规定 WOMD 的水平，在此规定；用于把冻结的读法与 nuPlan 对齐；不是 WOMD 上的多重比较校正"。行数用 20,000 行；补充说明明写这是对冻结的噪声对照登记第 7 节"2,000 次"的改动。
> 2. **P13、P14 的判分照第 24 轮 Fable 5.2 的规则**：水平记"没有记录"。在 95%（实际报告的带）与 98.75%（只用于判分的带）下各判一次，两者一致才记命中或不中，不一致记"取决于水平，不判分"。
> 3. 写进补充说明 04 草稿 v0.10（`WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md`，SHA 见第 50 次推送的清单）。

## N1 and N1b · computation and reading

Both options consume the original H on the identical population. The equal-count experiment holds displacement per object fixed. For the high claim, raising the lower cutoff makes either-method qualification harder. For the small-share claim, lowering the upper cutoff makes both-method qualification harder. A point threshold disregards interval width. Retaining only the curve removes categorical claims.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:28-33`

> 1. **扰动作用的位置**：与账本的替换、删除相同的阶段，即 `semantics.build_actions` 用到的逐对象张量（`AGENT_FIELDS`：`obj_trajs`、`obj_trajs_mask`、`obj_trajs_pos`、`obj_trajs_last_pos`）。平移一个对象 = 把它全部有效历史帧的 `obj_trajs[..., 0:2]`、对应帧的 `obj_trajs_pos` 的 x、y、以及 `obj_trajs_last_pos` 的 x、y 加上同一个平面向量；速度、朝向、尺寸、类型、时间编码、有效位与无效帧一律不动。预测器只读 `obj_trajs` 与 `obj_trajs_mask`（`ledger.py` 第 93–95 行），另两个字段同步改是为了张量自洽。缓存里的 `feat_dist_t0_m` 本实验不使用。ego 不扰动（它是坐标原点，也是被评分的对象）。不改槽位，不压紧，不改有效掩码。
> 2. **平移向量**：模长为给定的幅度，方向角在 [0, 2π) 上均匀，取自登记的随机流。同一窗口、同一次抽取的平移向量对三颗种子相同（配对）。
> 3. **随机流**：`Generator(PCG64(SeedSequence([20261117, 实验号, 幅度序号, 窗口序号])))`，实验号 N1 = 1、N2 = 2。窗口序号：全部评估窗口按 `window_id` 的字节序升序，从 0 编号（不依赖账本运行时传入的顺序，`ledger.run_ledger` 两种顺序都可能）；幅度序号按本登记列出的顺序从 0 编号。每个窗口、每个幅度重建一次流，方向角依次取 2π × `random()`。N1 的抽取顺序：非 ego 占用槽位按槽号升序，每个槽位内按抽次 0 … L_w − 1。N2 的抽取顺序：先非 ego 占用槽位按槽号升序，再截断外候选按 `cand_ids` 的顺序；每个对象一个角，在该窗口该幅度的全部动作里复用，三颗种子相同。
> 4. **数值设置**：与正式评估相同（最高精度的 float32 矩阵乘、确定性算法）。
> 5. **打分**：与正式账本相同的指标（ego Top-1 ADE，mm；评分帧不变）。N1：收益 = J_w(S0) − J_w(扰动后的输入)，S0 取该种子正式账本里的原生输出。N2：扰动后的账本照 `scoring.py` 第 93–99 行用它自己的 S0′ 算 D′ = J(S0′) − J(·)，不与正式账本的 S0 混用（混用会给每个动作多加同一个 J(S0) − J(S0′)，改变保留比）。
> 6. **聚合与区间**：登记的三级聚合（窗口 → recording → vehicle-day 等权）。搜索类的量（P、H、平均收益、最坏损失）在不可替换的窗口上记 0（零扩展）；原生误差的变化 |J_w(S0′) − J_w(S0)| 在全部可评分窗口上用实测值，不置零。均值的带：名义 98.75% 的城市分层日级学生化重抽带。比值（ρ、R）的带：用同一批重抽的日索引，在每次重抽内重算分子与分母再相除，取名义 98.75% 的百分位区间。全部只作描述。窗内 Spearman 只对有定义的窗口取平均（动作数不足 2 或一侧为常数的窗口排除并计数）。

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:39-49`

> - **窗口**：可替换窗口（L_w ≥ 1）。不可替换的窗口记 0，与 H 的处理相同。
> - **一次抽取**：选 S0 的一个非 ego 占用槽位 o（`semantics.enumerate_actions` 的 o = 1 … n_valid − 1），把该对象按第 1 节的规定平移幅度 δ。
> - **次数**：每个非 ego 占用槽位恰好 L_w 次，所以每个窗口的总次数 = n_occ × L_w = 该窗口的合法替换数（`enumerate_actions`：有候选时 n_valid = 15，替换数 = 14 × L_w）。
> - **幅度**：δ ∈ {0.1, 0.3, 1.0, 3.0} m。0.1 m 是定位与标注噪声的量级（审查方的量级判断，没有文献出处；第 17 轮的一份外部回答也把 0.1 m 称为跟踪噪声的量级）；3.0 m 已经是把对象挪开大半个车身，用来看曲线往上怎么走。
> - **N1b：全对象同时扰动（v0.3 新增；用户 2026-11-18 13:22 裁定加入）**。第 17 轮两份回答各自指出同一个偏向：N1 的 14 × L_w 次抽取只落在 14 个圆上（每次只动一个对象、半径固定），一个对象抽几次就接近它的最优方向，次数对齐只是名义上的，N1 会低估「同样多次任意小改动取最大值」能得到的量。N1b：每一次抽取把 14 个非 ego 占用槽位的对象全部平移，各自幅度 δ、各自独立的方向；每窗仍是 n_occ × L_w 次抽取。随机流的实验号取 3；每次抽取按槽号升序依次取 14 个角。幅度、打分、聚合、报告的量与 N1 相同，记 P̄_b(δ)、ρ_b(δ)。δ 指每个对象各自的平移幅度：同一 δ 下 N1b 的联合位移范数是 N1 的 √14 倍。N1b 与 H 只在搜索次数上对齐；ρ_b 高于 ρ 的部分不能全部归于搜索方向更多，也含位移总量更大。
> - **报告的量**（每颗种子、每个 δ；另报三颗的算术平均）：
>   1. P̄(δ)：每窗 max(0, 该窗口全部抽取的最大收益) 的日等权均值。与 H̄ 的定义逐项对应。
>   2. **ρ(δ) = P̄(δ) ÷ H̄**（均值之比）。
>   3. 先逐窗算全部抽取的有符号平均收益（对应均匀随机替换）与最坏损失 max(0, −min 收益)（对应 W），不可替换的窗口都记 0，再各自做三级聚合。不把各窗的抽取合成一池（那样会按 L_w 加权）。
>   4. 窗口级 P_w(δ) 与 H_w 的 Spearman（可替换窗口）。
>   5. 候选数对齐的版本（保留，用户 2026-11-18 12:42）：在 L_w ≥ 32 的窗口上，N1 每个非 ego 占用槽位只取抽次 0 … 31（共 14 × 32 次）；N1b 取该窗口抽取序列的前 448 次；各取窗内最大值并与 0 取大，与同一批窗口的 U32 并列（定义照 CL197 第 3 节 D）。

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:86-92`

> 带一律是第 1 节第 6 条的名义 98.75% 带。门槛已由用户 2026-11-18 13:22 同意。每条规则都要求三颗种子同时满足；按写出的顺序判，先满足者为准。
> 
> - **N1 与 N1b**（「方法」指 N1、N1b 两者；ρ(0.1 m) 的带记为 [l, u]）：
>   1. 有任一方法，三颗种子都有 l > 0.50：「H 的一半以上可以由 0.1 m 的平移取最大值得到」，写明是哪个方法（只动一个对象，或全部对象同时动），论文相应改写。
>   2. 否则，两个方法都是三颗种子 u ≤ 0.20：「0.1 m 的平移，无论只动一个对象还是全部对象同时动，在同样多次里取最大值都只能得到 H 的一小部分」。
>   3. 其余：只报两个方法的数值，不用上面任何一句。
>   - 句子必须带上幅度与扰动方式，不写成对「噪声」的一般结论。更大幅度的 ρ 只作曲线展示。

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:34-43`

> ## 4. 候选数对齐版所并列的 U32
> 
> 冻结版写"与同一批窗口的 U32 并列（定义照 CL197 第 3 节 D）"。CL197 是 WOMD 探路任务；nuPlan 三颗种子上已经交付的同类量是 CL182（及种子 2、3 的对应任务）B6 表里"common support (L_w ≥ 32) 的 H^(n)，n = 32"。并列的就是这个已交付的量，取同种子、同一批 L_w ≥ 32 的窗口，不重算。执行方只读核实它的定义（每窗抽多少次、每次抽几个候选、是否取平均），在报告里写明；与 CL197 第 3 节 D 的定义不同也照实写，不改用别的量。
> 
> ## 5. 比值的带与三颗种子的平均
> 
> - 日级重抽的索引：`stat_inference.make_index_bundle` 的默认参数（`BOOTSTRAP_SEED = 20261021`，10,000 次，按城市层、层内有放回、保持层内日数），日的排序与 `analyze_effect` 相同。ρ、ρ_b、R、T、S 都在这同一批索引上重算。
> - 百分位带：两端取 0.00625 与 0.99375，`numpy.quantile` 线性插值。
> - 任何一次重抽里分母为零，该量的带报 NA（冻结版对 S 已有此规定，这里推及 ρ、ρ_b、R）。
> - 三颗种子的算术平均只报点值，不另给带；读法只看各颗种子自己的带（冻结版第 5 节）。

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_02_ERRATUM.md:7-15`

> 补充说明 01 第 4 项把候选数对齐版所并列的 U32 的出处写成"CL182（及种子 2、3 的对应任务）B6 表"。表名写错了。CL182 报告的 B6 一节是另一项分析（照 CL178，按记录统计自车与非自车），不含这个量。
> 
> 正确的出处是 CL155 分析二"控制候选个数"的表 `T2_A2_candidate_count.csv`：
> 
> - 行键：`common support (L_w >= 32): H^(n)`，n = 32，指标 Top-1 ADE，统计量 day-equal mean，支撑 1,445 个窗口、40 天。
> - 三颗种子的交付物：20261007 为 CL155 原交付（`cl155_seed2_posthoc_analyses`）；20261008 为 CL169（`cl169_seed3_posthoc_replication`）；20261006 为 CL182 报告第 2b 节的 `cl155_A/T2_A2_candidate_count.csv`。
> - 定义（已核 CL155 派发第 24 行与报告第 81 行）：每个窗口从 L_w 个候选里均匀无放回抽 n 个，保留全部 14 个被替换对象，在这 14·n 个替换上取事后最优；每个窗口、每个 n 抽 200 次取平均。
> 
> 量本身没有变：补充说明 01 第 4 项写的行键、"取同种子、同一批 L_w ≥ 32 的窗口、不重算"、"执行方只读核实定义并写明"都照旧。变的只是它所在的表的名称。

## N2 · computation and reading

For tied positive maxima, the frozen wrapper’s ordered key takes precedence over the earlier prompt’s ledger-order description quoted below. Each branch consumes the two incoming ratios and same-seed retest, including negative transfers. Tightening the high or intermediate lower bound, lowering the weak upper cap, or requiring corroboration by more seeds can block a sentence. Negative-upper-bound and prerequisite branches take precedence. A different lower level can make exclusion easier while making zero inclusion harder. A fixed R cutoff depends on the target's T. The index is bookkeeping. A causal or invariant shared component is unidentified.

`cl168_cross_seed_s2_s3/PROMPT_CL168_cross_seed_s2_s3.md:13-31`

> 记 s = 20261007，s′ = 20261008；D 为 Top-1 ADE 收益（mm）；可替换窗口 = L_w ≥ 1 的 2,455 个；聚合按三级聚合、日等权；并列与弃权按乙部通用规定和补充说明 1（最大收益 ≤ 0 取弃权；并列取账本顺序最靠前者）。
> 
> ## 表 1：H 的窗口级一致性（B3 第 1 项）
> 
> H_w 在两颗种子之间的 Spearman（平均秩，窗口等权一次计算）：主报告用可替换窗口；另报全部 2,915 个窗口的值。并报有效窗口数。
> 
> ## 表 2：D 的窗内一致性（B3 第 2 项）
> 
> 对每个可替换窗口，两颗种子的 D_w(·) 在该窗口全部 14·L_w 个替换上的 Spearman；NA 的窗口（任一变量为常数）不进入汇总并计数；再按三级聚合日等权汇总，报告有效窗口数与有效日数。另给窗口分布（最小值、Q1、中位数、Q3、最大值）。
> 
> ## 表 3：oracle 动作的迁移（B3 第 3 项）
> 
> 两个方向都做。对方向 s → s′：a*_s 是种子 s 的最优替换（弃权时迁移收益为 0）；报告 D^{(s′)}_w(a*_s) 的日等权均值（全部窗口，口径 (ii)），以及它与 H̄^{(s′)} 之比（均值之比）。方向 s′ → s 同理。按登记，均值附名义重抽带，比值只报点值。
> 
> ## 表 4：补充（事后指定，标明"不在登记内"）
> 
> 只给下面这些，不加别的：
> 1. 两颗种子的最优替换是同一个动作的可替换窗口数；两者都弃权的窗口数。
> 2. 对每个方向，在 a*_s 不是弃权的窗口里：迁移收益 > m、在 ±m 之内、< −m 的窗口数（m = 3.2495481599264366），以及迁移收益的窗口分布。

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:53-61`

> - **扰动**：窗口里的每个非 ego 对象（S0 的占用槽位与全部截断外候选）各自独立平移幅度 ε，方向各自独立。每个窗口、每个 ε 只有一个固定的实现。
> - **幅度**：ε ∈ {0.01, 0.1} m。
> - **重算**：在扰动后的输入上重做该窗口的完整账本（原生、全部合法删除、全部合法替换），照正式流程打分并生成 CL152 格式的描述表（包装要读其中的 H̄ 与 H̄^del），得到 D′。
> - **报告的量**：把（原账本，扰动后的账本）当作一对来源，用冻结的跨种子包装 `wrap_cl168.py`（23967589…）计算，不改它的任何计算。包装拒绝两侧标识相同（第 119–120 行），所以两侧用不同的标识：原账本用种子号，扰动账本用「种子号-eps序号」；两侧各自绑定打分后的 actions / windows CSV、四份预期 SHA 与各自的 T1_B1。只取「原账本 → 扰动账本」这个方向。包装的其余必需参数照正式的跨种子运行：四份预期 SHA 是两侧各两份，按 `wrap_cl168.py` 第 60–79 行的写法传入；CL152 脚本、统计脚本、城市表、评分目录与 `m_mm` 沿用正式运行的取值；另指定 staging 与 out 目录。
>   1. **保留比 R(ε)** = 原账本的最优替换在扰动后账本里的收益 D′（保留符号；最优替换与并列、不动作的规则沿用 CL168）的日等权均值 ÷ 扰动后的 H̄′。与同一颗种子作为目标的定向跨种子迁移比同一个定义，可以直接并列。
>   2. 窗口级 H 与 H′ 的 Spearman：取 `cl168_cross.py` 表 1 的主行，只在 L_w ≥ 1 的窗口上等权算一次（对应跨种子的 0.82–0.85）。
>   3. 窗内各替换收益 D 与 D′ 的 Spearman 均值（对应跨种子的 0.18–0.28）。
>   4. 两个账本的最优替换是同一个动作的窗口占比：表 4 的 same_a 计数 ÷ 全部可替换窗口数；两侧都弃权的窗口只进分母（对应跨种子的 6.7–8.7%）。
>   5. 原生误差的变化 |J_w(S0′) − J_w(S0)|：按 `window_id` 配对，全部可评分窗口的日等权均值。

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:93-104`

> - **N2**：对每颗种子 B，T_B = 以 B 为目标的两个定向跨种子迁移比的平均；S_B = (R_B(0.1 m) − T_B) ÷ (1 − T_B)，即种子特有的那部分里在重测中保留下来的比例。
>   - S_B 的带：取 `cl168_cross.py` 写出的逐窗表（`window_cross.csv`），以窗口键配对；每次重抽共用同一批分层日索引与重复次数；定向迁移比 = 三级聚合的 mean(迁移收益) ÷ mean(目标侧的 H)，两条进入 B 的迁移比平均成 T_B，B → B′ 的那一条给 R_B，再算 S_B；取百分位区间 [l, u]。
>   - 分母为零（T_B = 1 或目标侧 H̄ = 0）时该点值或该次重抽记 NA；点值为 NA 就报 NA；任何一次所需的重抽为 NA，该带报 NA。带为 NA 的种子不满足下面任何一条。
>   - 第 0 步，前提：零幅核对逐位一致（第 1 节第 7 条）；每颗种子 R(0.01 m) 的点值 ≥ R(0.1 m) 的点值。不满足就停止判读，照实报告并查原因。
>   - 第 1 步：任一颗种子 u < 0：只报「该种子的 R 低于 T」并查原因，不用下面任何一句。（R 低于 T 意味着同一模型在 0.1 m 扰动后保留的收益还不如换一颗种子；N2 没有测跨种子的最优动作在扰动后账本上的收益，所以这里不对「共享部分」下结论。）
>   - 第 2 步：三颗种子都有 l ≥ 0.80：「按区间下限，三颗种子的种子特有部分在 0.1 m 的输入扰动下各至少保留 80%」。
>   - 第 3 步：三颗种子都有 l ≥ 0.50：「种子特有部分的大半在 0.1 m 的输入扰动下保持稳定」。
>   - 第 4 步：三颗种子都有 l ≤ 0 且 u ≤ 0.20：「种子特有的那部分与 0.1 m 输入扰动造成的变化不可区分」。
>   - 第 5 步：其余只报 S_B 的数值。
>   - 「数值上的偶然」这类说法只有 ε = 0.01 m 的结果才支持，不用于 0.1 m。
> - **三部分的记账**（只作描述，不称可加分解；逐种子）：对输入微小变化敏感的部分 ≈ 1 − R(ε)；跨种子共享的部分 ≈ T_B；该种子特有但稳定的部分 ≈ R(ε) − T_B。
> - 这些实验都不能证明被换入的对象「在因果上重要」，只回答 H 能否由无内容的小扰动复制。

## How the choices arose · origin exception

Required so the reader can distinguish a cutoff elicited without a level, a proposal conditional on 95%, and the later merger at 98.75%. The packet anonymizes the two threshold proposals. This internal list retains authorship and the specifications from the original replies. The forecast provenance is required to distinguish scoring populations. The earlier drafts specified descriptive thresholds, a different gate on the high N1 branch, and a fixed margin for N2. The lead asked about the ungrounded margin, accepted the combined rule and authorized freeze after review.

`cl236_followup_registration_drafts/NOISE_CONTROLS_REGISTRATION_v0_1_DRAFT.md:68-75`

> - **N1**：
>   - ρ(0.1 m) 的名义带上界 ≤ 0.25：写"噪声量级的扰动，在同样多次里取最大值，只能得到 H 的一小部分"。
>   - ρ(0.1 m) 的点值 ≥ 0.50：写"H 的一半以上可以由噪声量级的扰动取最大值得到"，论文相应改写。
>   - 介于两者之间：照实报告数值，不用上面任何一句。
>   - 更大幅度的 ρ 只作曲线展示，不单独下结论。
> - **N2**：R(ε) 给出"同一个模型对几乎相同的输入，是否还认同原来的最优替换"。R(0.1 m) 高而跨种子迁移比只有一半左右时，写"种子特有的那部分是该模型稳定的反应，不是数值上的偶然"；R(0.1 m) 也只有一半左右时，写"种子特有的那部分与输入的微小变化不可区分"。
> - **三部分的记账**（只作描述，不称可加分解）：对输入微小变化敏感的部分 ≈ 1 − R(ε)；跨种子共享的部分 ≈ 跨种子迁移比；该种子特有但稳定的部分 ≈ R(ε) − 跨种子迁移比。
> - 两个实验都不能证明被换入的对象"在因果上重要"，只回答 H 能否由无内容的小扰动复制。

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v0_2_DRAFT.md:24-25`

> 5. **打分**：与正式账本相同的指标（ego Top-1 ADE，mm；评分帧不变）。N1：收益 = J_w(S0) − J_w(扰动后的输入)，S0 取该种子正式账本里的原生输出。N2：扰动后的账本照 `scoring.py` 第 93–99 行用它自己的 S0′ 算 D′ = J(S0′) − J(·)，不与正式账本的 S0 混用（混用会给每个动作多加同一个 J(S0) − J(S0′)，改变保留比）。
> 6. **聚合与区间**：登记的三级聚合（窗口 → recording → vehicle-day 等权）。搜索类的量（P、H、平均收益、最坏损失）在不可替换的窗口上记 0（零扩展）；原生误差的变化 |J_w(S0′) − J_w(S0)| 在全部可评分窗口上用实测值，不置零。均值的带：名义 98.75% 的城市分层日级学生化重抽带。比值（ρ、R）的带：用同一批重抽的日索引，在每次重抽内重算分子与分母再相除，取名义 98.75% 的百分位区间。全部只作描述。窗内 Spearman 只对有定义的窗口取平均（动作数不足 2 或一侧为常数的窗口排除并计数）。

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v0_2_DRAFT.md:66-82`

> 依据只有旧 mini 模型的结果和量级估算，把握不大；写下来是为了事后能对照。命中与否照实报告，不改区间。每条预测逐种子判定；「ρ(δ) 随 δ 不减」指该种子四个幅度的点值依次不减。
> 
> ## 5. 读法（事先写定）
> 
> 每颗种子各判一次；论文里的句子只在三颗种子判定相同时使用，不同时只报三颗的数值。
> 
> - **N1**（按顺序判，先满足者为准）：
>   1. ρ(0.1 m) 的名义带上界 ≤ 0.25：「噪声量级的扰动，在同样多次里取最大值，只能得到 H 的一小部分」。
>   2. ρ(0.1 m) 的点值 ≥ 0.50：「H 的一半以上可以由噪声量级的扰动取最大值得到」，论文相应改写。
>   3. 其余：照实报告数值，不用上面任何一句。
>   - 更大幅度的 ρ 只作曲线展示，不单独下结论。
> - **N2**：记 T_s 为以该种子为目标的两个定向跨种子迁移比的平均（已有结果，约 0.50–0.58）。
>   1. R(0.1 m) ≥ 0.85：「种子特有的那部分是该模型稳定的反应，不是数值上的偶然」。
>   2. R(0.1 m) ≤ T_s + 0.10：「种子特有的那部分与输入的微小变化不可区分」。
>   3. 其余：只报数值。
> - **三部分的记账**（只作描述，不称可加分解；逐种子，用该种子的 T_s）：对输入微小变化敏感的部分 ≈ 1 − R(ε)；跨种子共享的部分 ≈ T_s；该种子特有但稳定的部分 ≈ R(ε) − T_s。
> - 两个实验都不能证明被换入的对象「在因果上重要」，只回答 H 能否由无内容的小扰动复制。

`cl276_external_view_round17/PACKET_ROUND17_v1.md:26-37`

> ## 4. What the readings are for
> 
> - N1 answers the objection that taking the maximum over hundreds of arbitrary small input changes yields a positive number anyway. The paper will carry one of two sentences, or neither: (a) "noise-scale perturbations, maximised over the same number of tries, obtain only a small part of H"; (b) "more than half of H can be obtained by maximising over noise-scale perturbations". The rule must say for which values of ρ(0.1 m) and its interval each sentence may be used.
> - N2 separates three parts of H: a part shared across seeds (about the transfer ratio T of item 1), a seed-specific part that is a stable response of that model, and a part that changes under imperceptible input changes. The paper will carry one of two sentences, or neither: (c) "the seed-specific part is a stable response of the model, not numerical accident"; (d) "the seed-specific part cannot be distinguished from sensitivity to tiny input changes". The rule must say for which values of R(0.1 m), possibly in relation to T, each sentence may be used.
> 
> ## 5. Questions
> 
> 1. Predict ρ(δ) for δ = 0.1, 0.3, 1.0 and 3.0 m on these models: a median and an 80% interval for each. Show the reasoning that sets the scale (for example from the size of H, the number of draws, the placebo ratio or the cross-seed numbers).
> 2. Predict R(ε) for ε = 0.01 and 0.1 m, the within-window Spearman correlation at ε = 0.1 m, and the share of windows with the same best swap at ε = 0.1 m: a median and an 80% interval for each.
> 3. Write the reading rule for N1: the exact conditions on ρ(0.1 m) (point value and/or interval end) for sentence (a), for sentence (b), and for neither. The conditions must not overlap and must cover every outcome.
> 4. Write the reading rule for N2 in the same way, for sentences (c) and (d). State whether the rule should use fixed values of R, values relative to T, or something else, and why. The rule must give a reading for every R, including R below T.
> 5. Name the one way in which N1 as defined could understate or overstate what noise alone obtains, relative to the swap search it is matched to, and the direction of the bias.

`cl276_external_view_round17/response_codex/RESPONSE_ROUND17.md:29-45`

> Let [l, u] be the reported interval for ρ at 0.1 m.
> 
> - Use **(a)** if u ≤ 0.20.
> - Use **(b)** if l > 0.50.
> - Use **neither** if u > 0.20 and l ≤ 0.50.
> 
> I define “small” as at most one fifth of headroom, about 13 mm at the middle seed. Exactly one half falls short of “more than half.” In each case the whole interval must support the wording.
> 
> ## 4. N2 reading rule
> 
> For each target seed, take T as the mean of its two incoming transfer ratios. Use S = (R − T)/(1 − T) at 0.1 m, and let [l, u] be the interval for S. S measures the fraction of the cross-seed shortfall recovered on retest.
> 
> - Use **(c)** if l ≥ 0.80.
> - Use **(d)** if u ≤ 0.20.
> - Use **neither** if l < 0.80 and u > 0.20.
> 
> These cutoffs require evidence that at least four fifths of the seed-specific margin survives, or that at most one fifth does. At T = 0.54 the corresponding R boundaries are 0.908 and 0.632. Scaling by 1 − T keeps the interpretation consistent across seeds. Retain negative S when R < T. Such a result gets (d) if u ≤ 0.20 and otherwise gets neither.

`cl276_external_view_round17/response_fable52/RESPONSE_ROUND17.md:35-62`

> ## Q3. Reading rule for N1
> 
> For each seed s, compute ρ_s(0.1 m) with a 95% percentile interval [lo_s, hi_s]. Use a bootstrap over days, with numerator and denominator resampled together.
> 
> - **(a)** if and only if hi_s ≤ 0.20 for all three seeds.
> - **(b)** if and only if lo_s > 0.50 for all three seeds.
> - **Neither** in every other case; report the numbers only.
> 
> The two conditions cannot both hold, and "neither" covers the rest. I chose 0.20 because it is well below both the transfer ratio (0.50) and the placebo share (0.78), and it leaves at least 80% of H unexplained by noise. The 0.50 threshold is the literal wording of (b). Either sentence must quote ρ and say "single-object 0.1 m shifts". My prediction puts (a) at about 95%.
> 
> ## Q4. Reading rule for N2
> 
> Use values relative to T, not fixed R. The seed-specific part has size 1 − T, so the quantity that matters is the stable fraction of it. With T at 0.50–0.58, a fixed threshold such as R ≥ 0.7 would correspond to anything from 29% to 40% of that part being stable.
> 
> For each seed B:
> - T_B is the mean of the two directed transfer ratios into B (same denominator as R_B).
> - S_B = (R_B(0.1 m) − T_B) / (1 − T_B).
> - [lo_B, hi_B] is the 95% interval from a paired day bootstrap, with R and T recomputed on the same resampled days.
> 
> The rule:
> - **(c)** if and only if lo_B ≥ 0.50 for all seeds. This is equivalent to R ≥ (1 + T)/2, about 0.75–0.79.
> - **(d)** if and only if lo_B ≤ 0 and hi_B ≤ 0.25 for all seeds. The estimate must be indistinguishable from T and also precise; a wide interval does not license (d).
> - **Neither** otherwise; report S as "x% of the seed-specific part is stable".
> - **R below T** gives S < 0. This falls under (d) if hi_B ≤ 0.25. If hi_B < 0 on any seed, the three-part split itself has failed, because the "shared" part does not survive 0.1 m either. In that case, withdraw the shared-part claim and check the pipeline for truncation, ordering or action-index misalignment.
> 
> Two gates apply before either sentence is used:
> - R(0) must equal 1.000 on a rerun.
> - R(0.01 m) must be at least R(0.1 m) within its interval.

`cl275_noise_controls_v0_2/RULINGS_2026-11-18_1242_1322_noise_controls.md:5-20`

> > 1.保留；
> > 2.事先预测的区间我也拿捏不准，可以问询一下codex和fable
> > 3.0.1这个余量既然没有依据的话，那也是拿捏不准的，我建议也一并问询codex和fable
> 
> （第 1 项指候选数对齐的版本；第 2、3 项即第 17 轮问询。）
> 
> ## 用户原文（13:22）
> 
> > 加入N1b，v0.3 的读法门槛同意。冻结前最好再送codex审一次。
> 
> ## 记录
> 
> 1. 候选数对齐的版本保留。
> 2. 加入 N1b（每次抽取同时平移全部 14 个非 ego 对象）。
> 3. v0.3（`NOISE_CONTROLS_REGISTRATION_v0_3_DRAFT.md`，`b9277b81bbbf0356fee99281c45f88738ea4be0684e336af8bb40afa2fddf6ae`）第 5 节的读法门槛同意：N1 为带上端 ≤ 0.20、带下端 > 0.50；N2 用 S = (R − T) ÷ (1 − T)，带下端 ≥ 0.80、≥ 0.50 两级，带含 0 且上端 ≤ 0.20 为不可区分。
> 4. 冻结前再送 Codex 复审一次。

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v0_3_DRAFT.md:79-94`

> 
> - **N1**（记 ρ(0.1 m) 的带为 [l, u]）：
>   1. 三颗种子都有 u ≤ 0.20：「0.1 m 的单对象平移，在同样多次里取最大值，只能得到 H 的一小部分」。加入 N1b 时，还须 ρ_b(0.1 m) 的带上端 ≤ 0.20，句子改为「0.1 m 的平移，无论只动一个对象还是全部对象同时动」；N1 满足而 N1b 不满足时，只报两者的数值。
>   2. 三颗种子都有 l > 0.50：「H 的一半以上可以由 0.1 m 的平移取最大值得到」，论文相应改写。N1b 单独满足这一条时同样适用，并写明是全对象扰动。
>   3. 其余：照实报告数值，不用上面任何一句。
>   - 0.20 与 0.50 两个门槛是 Codex 与 Fable 在不知道 v0.2 门槛（0.25、点值 0.50）的情况下各自给出的，两者相同。句子必须带上幅度与扰动方式，不写成对「噪声」的一般结论。
>   - 更大幅度的 ρ 只作曲线展示，不单独下结论。
> - **N2**：对每颗种子 B，T_B = 以 B 为目标的两个定向跨种子迁移比的平均；S_B = (R_B(0.1 m) − T_B) ÷ (1 − T_B)，即种子特有的那部分里在重测中保留下来的比例。S_B 的带：同一批重抽的日索引，每次重抽内 R 与 T 都重算。记带为 [l, u]。
>   - 前提：零幅核对逐位一致（第 1 节第 7 条）；每颗种子 R(0.01 m) 的点值 ≥ R(0.1 m) 的点值。前提不满足时不用任何一句，照实报告并查原因。
>   1. 三颗种子都有 l ≥ 0.80：「种子特有的那部分是该模型对输入的稳定反应，在传感器噪声量级的输入变化下保持不变」。
>   2. 不满足第 1 条、三颗种子都有 l ≥ 0.50：「种子特有的那部分的大半在传感器噪声量级的输入变化下保持稳定」。
>   3. 三颗种子都有 l ≤ 0 且 u ≤ 0.20：「种子特有的那部分与输入的微小变化不可区分」。
>   4. 其余：只报 S_B 的数值（「种子特有部分的 x% 保持稳定」）。
>   - 任一颗种子 u < 0（R 明显低于 T）：三部分的划分本身不成立（跨种子共享的部分也经不起 0.1 m 的扰动），撤回「共享部分」的说法并先查流程。
>   - 两份回答都主张用相对 T 的量而不是固定的 R；第 1 条的门槛 Codex 给 0.80，Fable 给 0.50，这里分成两句，措辞随证据强弱而不同。「数值上的偶然」这类说法只有 ε = 0.01 m 的结果才支持，不用于 0.1 m。
> - **三部分的记账**（只作描述，不称可加分解；逐种子）：对输入微小变化敏感的部分 ≈ 1 − R(ε)；跨种子共享的部分 ≈ T_B；该种子特有但稳定的部分 ≈ R(ε) − T_B。

`cl275_noise_controls_v0_2/RULINGS_2026-11-18_1352_noise_controls_freeze.md:5-13`

> > 噪声对照登记 v0.4如果经过反复核查没问题的话就可以冻结了。
> 
> ## 记录
> 
> - 核查经过：v0.1 经 Codex 复审（12 条，`7112b6dc…`）→ v0.2；第 17 轮外部问询（Codex、Fable 5.2）→ v0.3；Codex 第二次复审（14 条，`e3c75e65…`）→ v0.4（`0d68de0685308d408a40dd1246c7b8ee362ac133350df02028a333d589173462`）。两次复审的每一条都已落实，涉及脚本事实的由审查方对照脚本核过。冻结前审查方通读 v0.4，发现并改掉两处遗留的草稿标记（量级出处的待核标记、成本估计没有计入 N1b），不涉及定义。
> - 没有再做的核查：v0.4 对第二次复审 14 条的落实，没有再送第三方复审。
> - 冻结版：`NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md`，SHA-256 `b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79`。
> - 冻结时两个实验都没有做过，没有代码；nuPlan 开发集上与这两个实验有关的真值读取为 0 次。
> - 时间更正：v0.3、v0.4 草稿与 CL279 v1.1、它们的修订说明以及第 34、36 次推送的说明文件里，审查方写的「13:3x」「14:1x」「14:2x」等时间是没有看钟的估计，比实际晚了约半小时。实际先后以推送的提交时间为准（第 34 次 13:27:19，第 35 次 13:30:18，第 36 次 13:42:46，第 37 次 13:50:43）。已推送的文件不改，在此更正。

## What independent reviewers changed

The first review addressed the transported ratio and support. The second found branch collisions, a missing denominator rule, unequal displacement norm, ambiguous support and overstrong wording. Only boundaries, precedence and wording changed in the last revision. Interpretation after zero-amplitude failure remains blocked. Final checks distinguish changed-batch jitter tolerances from the unchanged bitwise N2 test.

`cl273_codex_review_noise_controls/REVIEW_CODEX_NOISE_CONTROLS_v0_1.md:3-23`

> 2. **(a) MUST-FIX**「用冻结的跨种子包装 `wrap_cl168.py`（23967589…）原样计算，只替换数据取值」。同种子 ID 在 119–120 行被拒，裸账本也缺 82–95、111–114 行必需的输入。改为「原版与 ε 版用不同版本 ID，绑定各自打分后的 actions/windows CSV、四份预期 SHA 及各自含 H、Hdel 的 T1_B1；取原→扰动方向，原生误差绝对差另按窗口 ID 配对计算。」
> 
> 3. **(b) MUST-FIX**「S0 取该种子正式账本里的原生输出。」用于 N2 会给每个动作多加 J(S0)−J(S0′)，改变 R。改为「N1 用正式 S0；N2 按 scoring.py 93–99 用各账本自己的 S0 算 D。源动作及并列、不动作规则沿用 CL168，目标收益保留符号，除以目标 H̄′。」scoring.py 122–128 在全负窗仍记录最佳替换。
> 
> 4. **(c) MUST-FIX**「幅度为 0 时与正式账本逐位一致」。N1 的每抽对应 S0，不能逐行对替换；若比 ADE，scoring.py 89–91 需读真值。改为「冻结前同批形核对无标签张量与预测：零幅 N1 对 S0，N2 对同键动作；冻结后才读 dev 真值评分。」
> 
> 5. **(d) MUST-FIX**「凡是由该对象位置派生的输入字段，都按平移后的位置重算。」只改位置副本会漏改实际前向输入。改为「有效帧 obj_trajs[...,0:2]、对应 pos 的 xy 及最后有效 last_pos 的 xy 同移；速度、朝向、无效帧不动。若使用 feat_dist_t0_m，按新锚点 xy 求模，锚点无效仍为 NaN。」见 cache_build.py 116–128、238–241，ledger.py 93–99。
> 
> 6. **(d) MUST-FIX**「窗口序号用账本的窗口顺序。抽取顺序在冻结的代码里写定。」ledger.py 128 可排序也可依外给顺序，同一对象会抽到不同角。改为「全体评估窗按 window_id 排序，窗口和所列幅度从 0 编号；每窗重建指定流，依次取 2π×random()。N1 按槽号再按抽次；N2 按槽号再按 cand_ids 顺序，每对象一角，跨动作及种子复用。」
> 
> 7. **(d) MUST-FIX**「每窗只取 14 × 32 次抽取」。按槽枚举时，整体前 448 抽可能集中于少数槽。改为「若保留，每个非 ego 槽取最先 32 抽，再取窗内最大值并与 0 比较。」
> 
> 8. **(d) MUST-FIX**「全部抽取的平均收益（对应均匀随机替换）与最坏损失（对应 W）。」合池会按 L_w 加权。改为「先逐窗算有符号均值及最坏损失 max(0,−min D)，空窗均记零，再各自作三级聚合。」
> 
> 9. **(d) MUST-FIX**「全部窗口零扩展」。若把无替换窗的原生误差变化也置零，会漏掉现有对象平移的影响。改为「无替换窗的搜索收益记零；原生误差绝对差用全部可评分窗的实测值。窗内 Spearman 仅平均有定义的窗口，空序列或常量序列排除。」
> 
> 10. **(e) MUST-FIX**「ρ(0.1 m) 的名义带上界 ≤ 0.25」「介于两者之间」。种子分歧时，总体与逐种子判词可相反。改为「配对重抽相同日，在每次重抽内重算 P̄/H̄；逐种子先判上界≤0.25，再判点值≥0.50，其余只报数。单调性及 ε=0.1 的秩相关预测亦逐种子判。」
> 
> 11. **(e) MUST-FIX**「R(0.1 m) 高」「也只有一半左右」「R(ε) − 跨种子迁移比」。例如 R=0.70 无判据，0.50–0.58 也不是可相减的单值。改为「逐种子 R≥0.85 用第一句，0.50≤R≤0.58 用第二句，其余只报数；差值逐一用该种子作目标的定向迁移比计算。」
> 
> 12. **(f) MUST-FIX**「用第 7 项绑定的 `wrap_cl168.py` 原样计算。」「聚合与区间同上。」真正的场景等权表过不了包装器 87–91 行的日均筛选，改标签仍不能实现指定重抽。改为「沿用 CL168 的窗内动作选择与对齐，外层按 WOMD 场景等权、同索引重抽 2,000 次；ρ 用同种子、同评估窗、同单位的场景等权 P̄ 除以第 3 项场景等权 H̄。」

`cl277_codex_review_noise_controls_v0_3/REVIEW_CODEX_NOISE_CONTROLS_v0_3.md:3-27`

> 2. **(a) MUST-FIX**「窗口级 H 与 H′ 的 Spearman」。cl168_cross.py 335–339 同时给全窗和可替换窗两值，前者含共同结构零。改为「取表 1 主行，仅在 L_w≥1 的窗上等权算一次。」
> 
> 3. **(a) MUST-FIX**「两个账本的最优替换是同一个动作的窗口占比」。cl168_cross.py 354–357、383–384 给计数，含双弃权另有一行。改为「表 4 的 same_a 计数除以全部可替换窗数；双弃权只入分母。」
> 
> 4. **(b) MUST-FIX**「各自幅度 δ、各自独立的方向」。同一 δ 下，N1b 的联合位移范数是 N1 的 √14 倍；在线性响应且多槽敏感时，更大的位移预算可抬高 ρ_b。改为「δ 指每对象幅度；N1b 只匹配搜索次数，ρ_b 的增大不能全归于搜索方向。」
> 
> 5. **(c) MUST-FIX**「全部代码（扰动、前向、打分、汇总）先在不读真值的核对上通过并冻结」。scoring.py 79–91 的评分路径必须有 gt、mask。改为「冻结前用构造的轨迹与掩码核对评分、汇总；dev 仅核对无标签输入与预测，冻结后解锁评分。」
> 
> 6. **(d) MUST-FIX**「预测须与该窗口的 S0 逐位一致」。ledger.py 88–96 按批形前向，末批可较短；同输入异批形可能误判。改为「零幅 N1、N1b 对正式 S0 复用相同批形、行位和存储精度，逐抽比对；N2 按正式分批对同键动作。」
> 
> 7. **(d) MUST-FIX**「每个非 ego 占用槽位只取抽次 0 … 31」。N1b 每抽含全部槽，照搬只得 32 个不同输入。改为「保留候选数对齐版；N1 每槽取前 32 抽，N1b 取实验号 3 的全窗序列前 448 抽，每抽按槽升序取角。」
> 
> 8. **(d) OPTIONAL**「每次重抽内 R 与 T 都重算」。表 3 只有汇总值，不能恢复日间变异。改为「取 cl168_cross.py 436–438、460 写出的 window_cross.csv，以窗键配对；每次共用分层日索引及重复次数，目标在 t 侧用均值(g_st)/均值(H_t)，在 s 侧用 g_ts、H_s。均值均按三级聚合；两条入 B 比值平均成 T，B→B′ 得 R，再算 S。」
> 
> 9. **(e) MUST-FIX**「N1 满足而 N1b 不满足时，只报两者的数值。」三种子均有 u₁≤0.20、l_b>0.50 时与第 2 条冲突。改为「先判任一已做方法三颗均高，指明方法；否则若所有已做方法三颗均低，用相应低值句；其余只报数。」
> 
> 10. **(e) MUST-FIX**「任一颗种子 u < 0」。三带均为 [−0.2,−0.1] 时与第 3 条重叠，仅一带全负时也可能与第 4 条重叠。改为「先判前提，失败即停止判读；通过后先判任一 u<0，只报该种子 R 低于 T 并查原因；否则依次判 1–4。」R 未测跨种子动作在 B′ 的收益。
> 
> 11. **(e) MUST-FIX**「S_B = (R_B(0.1 m) − T_B) ÷ (1 − T_B)」。T=1 或目标 H̄=0 时，点值或重抽值无定义（cl168_cross.py 325–326）。改为「分母为零则对应点值或该次重抽记 NA；点值未定义则报 NA；任一所需重抽未定义则该带报 NA，均不套阈值句。」
> 
> 12. **(e) MUST-FIX**「在传感器噪声量级的输入变化下保持不变」。三带均为 [0.81,0.89] 时第 1 条成立，却排除了完全保留。改为「按 S 的区间下限，三颗种子各至少保留 80%。」
> 
> 13. **(f) MUST-FIX**「Fable 按三颗平均」「逐种子判定」。均值落在预测带内而单颗越界会有两种命中结果。改为「审查方、Codex 逐种子，Fable 按三颗点值算术平均；区间命中含端点，中位数只报偏差，单颗上限另按实测三颗均值的 1.3 倍判。」
> 
> 14. **(g) MUST-FIX**「沿用 CL168 的窗内动作选择与对齐规则」。直接用 pair_window 仍索取 vehicle_day、recording_id（cl168_cross.py 220–228），场景表缺列即失败。改为「WOMD 以场景键配对，移植窗内动作键、并列和弃权规则；R 及两条入目标的迁移比均按场景等权，在同批场景索引内重算 S。」

`cl275_noise_controls_v0_2/AMENDMENT_02_NOISE_CONTROLS.md:7-21`

> | 1 | 包装的必需参数写全。 |
> | 2、3 | 窗口级 Spearman 取表 1 主行（L_w ≥ 1）；相同动作占比的分子分母写明。 |
> | 4 | 写明 N1b 的联合位移范数是 N1 的 √14 倍，N1b 只在搜索次数上对齐。 |
> | 5 | 冻结前打分代码用构造的轨迹核对；dev 上只核对无标签的输入与预测。 |
> | 6 | 零幅核对用与正式账本相同的批形、行位与存储精度。 |
> | 7 | 候选数对齐版在 N1b 上取前 448 次抽取。 |
> | 8 | S 的带的算法写明（逐窗表、同一批日索引、三级聚合的比值）。 |
> | 9 | N1 / N1b 的规则改为先判「任一方法三颗都高」，再判「两个方法三颗都低」，其余只报数；消除了两条同时成立的情形。 |
> | 10 | N2 的规则加上先后：前提 → 任一 u < 0 → 三级门槛 → 其余。 |
> | 11 | 分母为零时记 NA，不套门槛。 |
> | 12 | 第一句的措辞改为与区间下限一致的说法，不写「保持不变」。 |
> | 13 | 三方预测的命中判法分别写明。 |
> | 14 | WOMD 上 N2 的配对与聚合写明须移植，不能直接调用。 |
> 
> 没有改动：实验定义、幅度、随机流、三方预测的数值、读法的门槛数值（0.20、0.50；0.80、0.50、0.20）。

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v0_4_DRAFT.md:84-101`

> - **N1 与 N1b**（「方法」指 N1、N1b 两者；ρ(0.1 m) 的带记为 [l, u]）：
>   1. 有任一方法，三颗种子都有 l > 0.50：「H 的一半以上可以由 0.1 m 的平移取最大值得到」，写明是哪个方法（只动一个对象，或全部对象同时动），论文相应改写。
>   2. 否则，两个方法都是三颗种子 u ≤ 0.20：「0.1 m 的平移，无论只动一个对象还是全部对象同时动，在同样多次里取最大值都只能得到 H 的一小部分」。
>   3. 其余：只报两个方法的数值，不用上面任何一句。
>   - 句子必须带上幅度与扰动方式，不写成对「噪声」的一般结论。更大幅度的 ρ 只作曲线展示。
> - **N2**：对每颗种子 B，T_B = 以 B 为目标的两个定向跨种子迁移比的平均；S_B = (R_B(0.1 m) − T_B) ÷ (1 − T_B)，即种子特有的那部分里在重测中保留下来的比例。
>   - S_B 的带：取 `cl168_cross.py` 写出的逐窗表（`window_cross.csv`），以窗口键配对；每次重抽共用同一批分层日索引与重复次数；定向迁移比 = 三级聚合的 mean(迁移收益) ÷ mean(目标侧的 H)，两条进入 B 的迁移比平均成 T_B，B → B′ 的那一条给 R_B，再算 S_B；取百分位区间 [l, u]。
>   - 分母为零（T_B = 1 或目标侧 H̄ = 0）时该点值或该次重抽记 NA；点值为 NA 就报 NA；任何一次所需的重抽为 NA，该带报 NA。带为 NA 的种子不满足下面任何一条。
>   - 第 0 步，前提：零幅核对逐位一致（第 1 节第 7 条）；每颗种子 R(0.01 m) 的点值 ≥ R(0.1 m) 的点值。不满足就停止判读，照实报告并查原因。
>   - 第 1 步：任一颗种子 u < 0：只报「该种子的 R 低于 T」并查原因，不用下面任何一句。（R 低于 T 意味着同一模型在 0.1 m 扰动后保留的收益还不如换一颗种子；N2 没有测跨种子的最优动作在扰动后账本上的收益，所以这里不对「共享部分」下结论。）
>   - 第 2 步：三颗种子都有 l ≥ 0.80：「按区间下限，三颗种子的种子特有部分在 0.1 m 的输入扰动下各至少保留 80%」。
>   - 第 3 步：三颗种子都有 l ≥ 0.50：「种子特有部分的大半在 0.1 m 的输入扰动下保持稳定」。
>   - 第 4 步：三颗种子都有 l ≤ 0 且 u ≤ 0.20：「种子特有的那部分与 0.1 m 输入扰动造成的变化不可区分」。
>   - 第 5 步：其余只报 S_B 的数值。
>   - 「数值上的偶然」这类说法只有 ε = 0.01 m 的结果才支持，不用于 0.1 m。
> - **三部分的记账**（只作描述，不称可加分解；逐种子）：对输入微小变化敏感的部分 ≈ 1 − R(ε)；跨种子共享的部分 ≈ T_B；该种子特有但稳定的部分 ≈ R(ε) − T_B。
> - 这些实验都不能证明被换入的对象「在因果上重要」，只回答 H 能否由无内容的小扰动复制。
> 

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:15-24`

> - **P 零幅的输入逐字节相同（全部抽取，不前向）。** 幅度为 0 时，N1 与 N1b 每一次抽取构造出的四个逐对象字段，与该窗口缓存里的 S0 逐字节相同。
> - **T 非零幅的改动恰好是该改的（全部抽取与全部 N2 动作，每个登记的幅度，不前向）。** 对实际送进预测器的张量：不该动的位置（ego、无效帧、其余列、其余对象、地图、有效位）与未扰动的输入逐字节相同；该动的位置（指定对象有效帧的 x、y，两个位置字段）等于按第 3 项的算术独立算出的值，逐位相同。每个窗口开始与结束时各核对一次缓存 S0 的摘要与正式账本一致（防止在缓存上原地累加）。N2 的参照按对象身份构造：每个对象在该窗口只有一个位移，替换动作里放进去的候选是平移过的那一个。
> - **U 随机向量的独立重算（每个幅度）。** 按冻结版写的种子序列与抽取顺序另写一段独立的代码，重算每个窗口、每次抽取的对象与位移，与生产代码实际用的逐一比较。T 只能证明"向量被如实地加上去了"，U 证明"加的是登记的那个向量"。
> - **K 键的往返（不用模型）。** 给每个计划中的输入行一个唯一标记，经生产代码的装批、一个把标记原样返回的替身预测器、正常的存储，再读回；"键 → 标记"的完整映射与独立枚举的清单相同，含后面的批与不满的尾批。零幅前向查不出窗口内的行错位（各行相同），这一项补上。
> - **R 零幅的预测（N1 / N1b，全部批）。** 用正幅的生产路径（第 2 项的分批）在零幅下做全部抽取的前向，每一行与该种子正式账本的 S0 比较：6 个模态全部 60 帧 x、y 的最大绝对差 ≤ 1e-3 m，Top-1 相同（Stage 2 登记修订 A4 的"改批组成"容差）；模态概率的最大差照报。N1 与 N1b 的零幅输入相同，装批与存储走同一段代码时只做一遍。另记最大差；超过 1e-4 m 须在冻结前查明原因并写进报告。Top-1 不同即失败，即使轨迹都在容差内。
> - **V N2 不变。** 零幅时按正式账本的分批重做完整账本，每个动作与正式账本同键的动作逐位一致。
> - **打分代码的伪真值核对。** 把正式账本 S0 的 Top-1 轨迹当作真值送进打分代码：S0 的误差须为 0，任何动作的收益须 ≤ 0。另照冻结版用构造的轨迹核对。
> - **预测封存。** 读真值之前，对全部正幅预测的存储逐文件取 SHA 并写进冻结记录；读真值之后任何代码改动都作为偏离报告，两套结果并列。
> 
> 两处取舍：R 与"只查每窗第一批（或首尾两批）"之间，取全部批，代价是每颗种子多一次账本量级的前向；V 与"抽样重做加全量输入摘要比对"之间，保留 V，它是冻结版原文且做得了。零幅核对合计每颗种子约两次账本量级的前向，三颗共约 6 次，在正幅约 30 次之外。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:117-118`

> 3. **账本格式**。CL250 锁定的 xy30（前 30 帧的 x、y）。闸 R 的比较范围相应为 6 个模态前 30 帧的 x、y：最大绝对差 ≤ 1e-3 m 且 Top-1 相同，模态概率的最大差照报。闸 V 仍是逐位一致，范围是账本里存的 N2 动作字段。
> 4. **候选数对齐版**。照噪声对照登记第 2 节第 5 项原文：在 L_w ≥ 32 的窗口上，N1 每个槽位取抽次 0–31，N1b 取前 448 次，各取窗内最大值并与 0 取大，与同一颗种子、同一批窗口的 U32 并列。并列的 U32 就是冻结版第 4 节第 5 项按 CL197 第 3 节 D 算的那个量（每窗 100 次、每次无放回抽 32 个候选的最优替换的平均；取 CL197 写的"含弃权（下限 0）"的那一行），不另算，并限于同一批进入评分的窗口。下限加在每次抽取的最大值上还是加在平均之后，照第 5 项实际交付的做法，由执行规格只读核实并写明；N1、N1b 一侧是对窗内最大值取下限。它与 nuPlan 上并列的量结构相同（每次无放回抽 32 个候选、14 个被替换槽位全部保留、对各次抽取的最优值取平均）；已知的差别是每窗抽取次数（nuPlan 为 200 次）与聚合（nuPlan 为日等权，1,445 个窗口、40 天）；nuPlan 那个量的下限位置与随机流本稿没有核实（已核 CL197 派发第 44 行与噪声对照补充说明 02）。这一项没有登记的读法，只并列数值。执行规格须只读核实第 5 项实际交付的定义并写明。

## Dataset-specific level and missingness

The older WOMD instruction inherited the registration's shorter matrix and did not set the level. Later v0.8 wrote 98.75%, v0.9 extended the matrix, and v0.10 identifies the decision and amended text. Fixed nominal alignment does not equal common coverage. Lower levels narrow nested percentile bands on identical finite rows. Interpret the low-retention compound condition one inequality at a time. Other WOMD items provide both a marginal-level precedent and an auxiliary alignment precedent. Any unusable seed disables readings even where some numerical contrasts exist. The retained checkpoint perspective excludes retraining uncertainty.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:110-118`

> ## 7. 用于 WOMD 时的改动（写进 WOMD 补充说明 04 的第 9、10 项）
> 
> - 单位与聚合：场景等权；不可替换窗口的规则同第 1 节第 6 条。区间：冻结版登记的场景重抽（2,000 次，同一批索引），比值在每次重抽内重算。
> - ρ 的分母：同一颗种子、同一批评估窗口、同一单位的场景等权 H̄（登记第 3 项）。
> - N2：WOMD 以场景为键配对；`cl168_cross.pair_window` 要读 `vehicle_day`、`recording_id`，在 WOMD 上不能直接用，须把它的窗内动作键、并列与弃权规则移植过来。R 与两条进入目标种子的迁移比都按场景等权，在同一批场景重抽索引内重算 S。冻结版登记第 7 项（跨种子分析）同样用到这个包装，它在 WOMD 上的外层聚合须在补充说明 04 里一并写明。
> 
> ## 8. 裁定
> 
> 幅度的档位，WOMD 与 nuPlan 相同（用户 2026-11-18 11:46）；候选数对齐的版本保留（12:42）；加入 N1b、第 5 节的读法门槛（13:22）；冻结（13:52）。

`cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md:65-71`

> 1. 不读标签的核对：S0 与原生输出逐位一致；重复前向（容差 1e-5 m、1e-6、Top-1 一致）；写回往返；槽位与 Track.id 对应。
> 2. 最低可用性门：模型对常速度外推的配对比较（与 nuPlan 相同判据）。每颗登记的种子都报告该比较与是否通过；不通过的种子：其误差类量只存档、不解读。
> 3. oracle 层的量：E；H（仅替换，含不动作，补充 02）；Hdel；W；随机替换；边界替换；H/E；中位数与最高 5% 份额；Hcomb 并列（不进任何判读）。**H 的含义**：从 S0 出发、登记的单次替换算子（含压紧与放入最后占用槽的槽位变化）事后可得的收益上界；它不是任意固定名额选择规则（含多次替换）的上界。涉及"换了哪个对象"的解读须结合第 6 项顺序对照的结果。
> 4. 窗内可加性：全表 R²、留出 20% 单元格的预测 R²、交互残差、只含换出 / 换入项的误差（CL197 第 3 节 C）。
> 5. 候选数对齐：D、U1、U32、Uall 及相邻差（CL197 第 3 节 D）。
> 6. 顺序对照（CL197 第 3 节 A）。
> 7. 跨种子分析：只对两颗都通过第 2 项的种子对作解读，缺失的种子对明确列出；任何"复现"的表述都写明三颗登记种子中有几颗通过。种子对 (1,2)、(1,3)、(2,3)，用 nuPlan 上冻结的跨种子包装（CL189：`wrap_cl168.py` 2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301、`wrap_cl176.py` 73866feb3d791da302740d5d19af0adf165c57a78e8d34d688c072a647ce1dbf），只替换数据取值，不改计算。

`cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md:78-79`

> - 统计单位：场景，场景等权；区间：按场景重抽 2,000 次的百分位区间，`PCG64(20261115)`，三颗种子共用同一批重抽索引。区间只描述以三颗已训练 checkpoint 为条件、在场景独立假设下的场景重抽不确定性，不量化训练种子之间的不确定性；三颗种子不用来声称对训练分布的精确估计。
> - 与 nuPlan 的比较只并列报告，不设判读线；不做 WOMD 与 nuPlan 之间的显著性检验。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_8.md:96`

> 1. **聚合与带**。单位是场景（一个场景一个窗口），场景等权；零扩展的规则照噪声对照登记第 1 节第 6 条。带用冻结版第 4 节的场景重抽（2,000 次，`PCG64(20261115)`，三颗种子共用同一批索引），均值与比值都取百分位区间，水平 98.75%（两端 0.00625 与 0.99375，`numpy.quantile` 线性插值），不用 nuPlan 的日级学生化带。比值在每次重抽内重算分子与分母；任何一次重抽里分母为零，该量的带报 NA。全部只作描述。更一般地：每次重抽里，每个统计量按它自己的支撑（带重数）计算；所需的支撑在这次重抽里为空、或任何一个分量非有限，这次重抽对该统计量无定义；任何一次所需的重抽无定义，该量的带报 NA。点值用同一条支撑规则；点值有限时不因带缺失而作废。本条的"无定义即 NA"只管本稿定义的量（第 9、10、12 项与第 13–15 项）。冻结版第 1–8 项的带，包括第 2 项可用性门所用的那条带，照 CL197 的实现：每次重抽在有定义的场景上取均值，百分位用忽略缺失值的分位数（`statistics_core.bootstrap`）；本稿不改它们。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_9.md:217`

> - 第 9、10 项每颗种子的量用 98.75%（见第 9、10 项第 1 条）：均值类的量（P̄、平均收益、最坏损失、原生误差的变化、窗内 Spearman 的均值及其排除计数、两个账本最优替换相同的窗口占比、候选数对齐版的均值）与比值（ρ、ρ_b、R、T、S）。

`cl318_rulings_resampling_round24_cl307/RULINGS_2026-11-19_1151_resampling_round24_cl307.md:9-15`

> > 材料包一定要完整，你想问什么，你就必须给它们准备好背景和前提条件，而不是让它们盲选。
> 
> 1. **重抽次数定为 20,000 行**：前 2,000 行为冻结版的 `PCG64(20261115)` 矩阵，其余由同一个生成器接着抽；冻结版第 1–8 项只用前 2,000 行。写法见补充说明 04 草稿 v0.9 第 7 节"带"（`57dbba9aefe1d073a9970bd1ac68c98c78681eff7bcdd041dac6b30d93f518b1`）。
> 2. **第 9、10 项的区间水平、P13 与 P14 的判分水平**：送第 24 轮问询（`cl317_external_view_round24\`），回答回来之前不定。
> 3. 用户没有对"本稿其余描述量用 95%"提出复问，审查方按已接受处理；如有不同，请用户指出。
> 
> ## 二、审查方 11:45 的一句话不对

`cl320_rulings_round24/RULINGS_2026-11-19_1222_items9_10_level_and_P13_P14.md:9-13`

> ## 裁定
> 
> 1. **第 9、10 项在 WOMD 上的每颗种子的带用 98.75%**，标签："名义；冻结文本没有规定 WOMD 的水平，在此规定；用于把冻结的读法与 nuPlan 对齐；不是 WOMD 上的多重比较校正"。行数用 20,000 行；补充说明明写这是对冻结的噪声对照登记第 7 节"2,000 次"的改动。
> 2. **P13、P14 的判分照第 24 轮 Fable 5.2 的规则**：水平记"没有记录"。在 95%（实际报告的带）与 98.75%（只用于判分的带）下各判一次，两者一致才记命中或不中，不一致记"取决于水平，不判分"。
> 3. 写进补充说明 04 草稿 v0.10（`WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md`，SHA 见第 50 次推送的清单）。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:113-125`

> **第 9 项（等搜索次数的小扰动对照）与第 10 项（重测稳定性）**。定义、幅度、随机流、要报告的量与读法，照噪声对照登记 v1.0 冻结版（`cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md`，`b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79`）及其补充说明 01（`ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89`）、02（`9b1255ffa486ffefa44489c3d582890bfe3c806445f47fc6700a5d20f86a3820`），含 N1、N1b、N2 与读真值之前的八项核对。随机流的实验号照该登记（N1 = 1、N2 = 2、N1b = 3）；草稿 v0.1 写的 11、12 作废。被扰动的对象不分类型（车辆、行人、骑行者同样处理）。ρ 的分母是同一颗种子、同一批评估窗口的场景等权 H̄（冻结版第 3 项，仅替换，含不动作）。WOMD 上与 nuPlan 不同之处如下，共六条：
> 
> 1. **聚合与带**。单位是场景（一个场景一个窗口），场景等权；零扩展的规则照噪声对照登记第 1 节第 6 条。带用第 7 节规定的场景重抽（20,000 行的共用索引矩阵，前 2,000 行即冻结版第 4 节的矩阵），均值与比值都取百分位区间，水平 98.75%（两端 0.00625 与 0.99375，`numpy.quantile` 线性插值），每颗种子的每条带都用这个水平。标签："名义；冻结文本没有规定 WOMD 的水平，在此规定；用于把冻结的读法与 nuPlan 对齐；不是 WOMD 上的多重比较校正"。依据：冻结的噪声对照登记第 5 节的门槛是与名义 98.75% 一起经用户 2026-11-18 13:22 同意的，而它第 7 节（用于 WOMD 时的改动）没有写水平；第 24 轮两份回答一致选 98.75%，用户 2026-11-19 12:22 确认。名义水平相同不等于严格程度相同（nuPlan 为 40 个车日的日级带，WOMD 为场景重抽）。同一批行算出的百分位带是嵌套的：对 H 有利的句子（N1 第 2 条、N2 第 2、3 步）在 98.75% 下只会比 95% 更难成立，唯一变容易的条件是 N2 第 4 步的"l ≤ 0"。**行数**：冻结的噪声对照登记第 7 节为 WOMD 写的是"场景重抽（2,000 次，同一批索引）"；本稿用 20,000 行（前 2,000 行就是那 2,000 次），是对冻结文本里一个写明的数字的改动，在此写明。理由：98.75% 的每一端由约 12.5 行增到约 125 行（用户 2026-11-19 11:51 确认）。第 24 轮的一份回答把选 98.75% 写成以 20,000 行为条件（只用 2,000 行它会选 95%），不用 nuPlan 的日级学生化带。比值在每次重抽内重算分子与分母；任何一次重抽里分母为零，该量的带报 NA。全部只作描述。更一般地：每次重抽里，每个统计量按它自己的支撑（带重数）计算；所需的支撑在这次重抽里为空、或任何一个分量非有限，这次重抽对该统计量无定义；任何一次所需的重抽无定义，该量的带报 NA。点值用同一条支撑规则；点值有限时不因带缺失而作废。本条的"无定义即 NA"只管本稿定义的量（第 9、10、12 项与第 13–15 项）。冻结版第 1–8 项的带，包括第 2 项可用性门所用的那条带，照 CL197 的实现：每次重抽在有定义的场景上取均值，百分位用忽略缺失值的分位数（`statistics_core.bootstrap`）；本稿不改它们。
> 2. **随机流的窗口序号**。在不读标签的全集上编：241 上评估缓存的窗口清单 `cache/WINDOWS.jsonl`（`cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f`）里的 5,858 个窗口，按 scenario_id 的 UTF-8 字节序升序，从 0 编号。后来被资格过滤排除的窗口也占一个序号。这是噪声对照登记第 1 节第 3 条原文（"全部评估窗口按 `window_id` 的字节序升序"）用在全集上。这套全集编号只用于第 9、10 项与第 12a 项的随机流。读真值之后的资格过滤只决定哪些窗口进入评分。冻结版第 4 节第 4、5、8 项的随机流（CL197 第 3 节 C、D、E 里的"窗口序号"）是评分阶段的运算，不受本条影响：它们用资格过滤之后最终评估窗口集的序号（2026-11-17 23:26 裁定的"重新编号"）。最终窗口集的排序规则与场景重抽的行序，由执行规格照 CL197 与该裁定只读核实后写明，在冻结前绑定（第 9 节）；本稿不改它们。CL279 的移植按缓存里存的全集下标排序，那个顺序是不是 scenario_id 的字节序没有核实，第 9、10 项的编号须按字节序另排。
> 3. **账本格式**。CL250 锁定的 xy30（前 30 帧的 x、y）。闸 R 的比较范围相应为 6 个模态前 30 帧的 x、y：最大绝对差 ≤ 1e-3 m 且 Top-1 相同，模态概率的最大差照报。闸 V 仍是逐位一致，范围是账本里存的 N2 动作字段。
> 4. **候选数对齐版**。照噪声对照登记第 2 节第 5 项原文：在 L_w ≥ 32 的窗口上，N1 每个槽位取抽次 0–31，N1b 取前 448 次，各取窗内最大值并与 0 取大，与同一颗种子、同一批窗口的 U32 并列。并列的 U32 就是冻结版第 4 节第 5 项按 CL197 第 3 节 D 算的那个量（每窗 100 次、每次无放回抽 32 个候选的最优替换的平均；取 CL197 写的"含弃权（下限 0）"的那一行），不另算，并限于同一批进入评分的窗口。下限加在每次抽取的最大值上还是加在平均之后，照第 5 项实际交付的做法，由执行规格只读核实并写明；N1、N1b 一侧是对窗内最大值取下限。它与 nuPlan 上并列的量结构相同（每次无放回抽 32 个候选、14 个被替换槽位全部保留、对各次抽取的最优值取平均）；已知的差别是每窗抽取次数（nuPlan 为 200 次）与聚合（nuPlan 为日等权，1,445 个窗口、40 天）；nuPlan 那个量的下限位置与随机流本稿没有核实（已核 CL197 派发第 44 行与噪声对照补充说明 02）。这一项没有登记的读法，只并列数值。执行规格须只读核实第 5 项实际交付的定义并写明。
> 5. **跨种子比较与 N2 的包装**。nuPlan 上冻结的包装 `wrap_cl168.py` 按车日与录制聚合，并要读 `vehicle_day`、`recording_id`，在 WOMD 上不能原样用。WOMD 上以场景为键配对，把它的窗内动作键、并列与弃权规则、比值无定义时的规则原样移植，外层聚合改为场景等权。这适用于 N2 的全部量：R、进入目标种子的两条定向迁移比、S_B，都在同一批场景重抽索引内重算；这批索引就是第 1 条的 20,000 行，其中前 2,000 行上两条迁移比的逐抽值，与第 7 项普通种子对照冻结版的 2,000 行算出的相同。冻结版第 4 节第 7 项写的是"只替换数据取值，不改计算"；外层聚合由三级改为场景等权是对第 7 项实现方式的改动，在此写明，计算的其余部分不改。第 7 项绑定的另一个包装 `wrap_cl176.py`（跨种子的可加性）同样处理。两个包装在 WOMD 上的移植要写成执行规格：场景到键的映射、动作键、单位、聚合、每个被读取的输入字段与输出；N2 保留"原账本 → 扰动账本"这一个方向。移植只提供包装实际读取的字段，不写第 6 条禁止落盘的量。这份规格经复审并推送，是冻结本补充说明的前提（第 9 节）。
>    - **门槛 `m_mm`**（`wrap_cl168.py` 只在表 4 第 2 项的三档计数与恰在边界的计数里用到它；这一项在 nuPlan 上是事后指定、不在登记内的描述量；登记的 N2 量与第 7 项的均值、比值都不用它）。规则与 nuPlan 相同：参照种子的正式账本 S0 的 Top-1 ADE 在最终评估窗口集全部场景上（含 L = 0）的场景等权均值乘 0.01，单位 mm，不舍入（nuPlan 的出处：CL189 派发第 23 行"M_MM = 0.01 × 种子 2 的 S0"，种子 2 即 20261007）。参照种子：20261007 通过可用性门则取它；否则取通过的种子里编号最小的；没有一颗通过时取 20261007，结果只存档。同一个数用于全部普通种子对（两个方向）与全部 N2 运行。它在全部种子的可用性门判定之后、任何包装运行之前算出并写进运行记录，与 Δ_W 分开记。nuPlan 上的 m 约为 nuPlan Δ 的 1.02 倍（一颗种子的误差对三颗的平均），两边的计数都约为"原生误差的 1%"，但不是逐字相同的规则。
>    - **第 7 项普通种子对的带**：冻结版的 2,000 行重抽索引给两条带，95% 为主（两端 0.025、0.975），98.75% 为辅（两端 0.00625、0.99375），后者标为"名义，只为与 nuPlan 上同一分析的带及本稿第 9、10 项对齐水平"。理由：冻结版第 4 节写"全部照 CL197 的定义"，CL197 的区间是 95%，冻结版通篇写出的唯一水平也是 95%；98.75% 在 nuPlan 上来自四个确认性参数的同时覆盖，第 7 项在 WOMD 上没有这样一族；2,000 次重抽下 98.75% 的每一端只靠约 12 次抽取。两条带写在同一行的不同字段里，不另起一行。没有任何读法、判读线或预测依赖这两条带。第 7 项的比值照旧只报点值。
>    - **N2 的事后收益均值为零**：普通种子对照原程序，自迁移比无定义即失败停止。N2（同一颗种子的原账本对扰动账本）另有例外：某一侧的场景等权事后收益均值 H̄ 为零时，要求该侧的自迁移均值也为零，该侧的自迁移比记"不适用"；依赖它的比值与带记 NA，其余有定义的量照报；其余对账一律照旧，任何别的对账失败都停止。原账本 H̄ = 0、扰动账本 H̄′ > 0 时 R(ε) = 0；H̄′ = 0 时 R(ε) 记 NA。
> 6. **真值读取的安排**。噪声对照补充说明 01 第 6 项为 nuPlan 规定了 15 次读取。WOMD 上不另开读取：在第 8 节规定的每颗种子唯一的一次读取里，真值留在该进程的内存中，N1、N1b（各四个幅度）与两份 N2 扰动账本的打分、以及包装所需的描述表，都由这同一份内存中的真值算出。全部正幅预测在读真值之前封存并取 SHA。落盘规则照补充说明 01 第 6 项：可以写逐窗、逐动作的 ADE 标量；不写真值坐标、逐帧误差向量、窗口数很少的格子的分位数。
> 
> 第 9、10 项在 WOMD 上不设预测。草稿 v0.1 第 4 节写"照噪声对照登记第 4 节的同一组区间"，这句作废：那些区间是各方针对 nuPlan 给的，没有人针对 WOMD 给过。读法照噪声对照登记第 5 节；它的每条规则都要求三颗种子，有种子不可用时见第 7 节。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:210-228`

> - 主判定用通过可用性门（冻结版第 4 节第 2 项）的种子的平均：先在每个场景上对这些种子取平均，再做场景重抽。各颗种子自己的数只作描述。
> - Δ_W = 0.01 × 通过可用性门的各颗种子 S0 的 Top-1 ADE 在最终评估窗口集上的场景等权均值的平均（与 nuPlan 的 Δ 同一规则）。它在全部种子的读取完成之后、任何终点的带与状态算出之前算出并记录，之后不改。它由同一批窗口算出，按固定参照使用，带不含它的抽样误差。
> - 三颗都通过：用三颗。只有两颗通过：用这两颗，并在每处写明"三颗登记种子中两颗通过"。
> - **只有一颗通过**：Δ_W 与合并的量记 NA；W1–W4 不判状态（记"无法判定"）；本节的描述读法（描述臂、偏差的方向、12a）也都不套用。只报这一颗的数值。
> - **没有一颗通过**：报三颗的可用性门结果；Δ_W、合并的量与全部读法记 NA。
> - 没通过的种子：它的误差类量照冻结版存档、不解读；缺失的种子对逐一列出。
> - 第 9、10 项的读法每条都要求三颗种子（噪声对照登记第 5 节）。有任何一颗没有通过可用性门：这些读法记"不适用"，只报通过的种子的数值。N2 的 T_B 是进入种子 B 的两条定向迁移比的平均；缺一条时 T_B 与 S_B 记 NA，不用剩下的一条代替。第 7、11 项照冻结版只对两颗都通过的种子对作解读。
> - 缺数：任何读法所需的量缺失、所在格子为空或分母为零，该读法记 NA 并报缺失的个数，不落入别的分支。噪声对照登记第 5 节的规则照原来的顺序判（含 N2 的第 0 步）：一个谓词所需的输入有缺时，若已有的输入足以在逻辑上判定它（"任一颗"型的已有一颗满足；"三颗都"型的已有一颗不满足），照判；否则该谓词无法判定，判读到此为止，只报数值。
> - 预测表里的 P1–P15 逐条都没有写明按几颗种子判（P1、P2 所在的早期草稿另有一句"只有两颗通过时用通过的种子"）。v0.6 起一律按通过的种子的平均判，至少要两颗通过；只有两颗时照判并注明；少于两颗记"不适用"。终点或所需的量为 NA 时，相关预测记"不适用"，不算作"其余"一档的命中。
> 
> **带**
> - **重抽**。本稿定义的量（第 9、10、12 项与第 13–15 项）用一张 20,000 行的场景重抽索引矩阵，百分位区间（`numpy.quantile` 线性插值）。生成办法：建一个 `Generator(PCG64(20261115))`，先调用 `integers(0, n, size=(2000, n))` 得到第 1–2,000 行，这就是冻结版第 4 节的矩阵（已核：调用形式照 CL197 `statistics_core.py` 第 106–107 行，探针阶段的种子为 20261114，正式评估按冻结版第 78 行为 20261115；CL279 `stand_in.py` 第 157 行同此）；不重建生成器，接着调用 `integers(0, n, size=(18000, n))` 得到第 2,001–20,000 行；n 为最终评估窗口集的场景数，行内的位置对应最终窗口集的序号。程序里断言前 2,000 行与冻结版的矩阵逐元素相同。各颗种子、各个配对差、各个子总体与各个水平都用这同一张矩阵，所以每一次重抽里 W1 = W2 + W4 都成立。冻结版第 1–8 项只用前 2,000 行，做法不变。
> - 增到 20,000 次的理由：状态是把带的两端与 0、Δ_W 相比的门槛式读数，端点的蒙特卡罗抖动本身就能改变状态。2,000 次时 95% 带每一端靠约 50 次抽取，20,000 次时约 500 次；给早先的预测判分用的 98.33% 带每一端由约 17 次增到约 167 次。
> - 区间类型取百分位区间，依据一次不读真值的核对（`cl314_interval_coverage_check\coverage_check.py` `d72dc7ee2cacfd1ad5ed4ee2135cd6a1e82d4f9fd1941109850c42e4aaad2aac`，结果 `COVERAGE_CHECK.json` `4a4efa4f673d07d102cb4be6eb9342f55ad8e6597d3b3630d917cfc0782b0b10`；判据先于运行写进假设与推理台账，取自 Fable 第 23 轮回答里的改选条件）：把 nuPlan 开发集上三颗种子平均的逐窗对比（N6 − 基线、S − N6、S − 基线，2,915 窗）当作总体，独立抽 5,858 个作为一个数据集，做 2,000 次重抽的 95% 百分位区间，重复 2,000 个数据集。总体均值落在区间之外的比例，两侧分别为 2.95% / 3.2%、2.8% / 2.35%、3.15% / 3.05%（名义各 2.5%，蒙特卡罗标准误约 0.35%），覆盖率 93.8%–94.9%；没有一侧超过事先定的 4%，不改用 BCa。局限：总体是 nuPlan 开发集的经验分布（其中最大的 3% 窗口占了均值的九成以上），WOMD 上的尾部可能不同；只核了独立抽样下的覆盖。
> - 本稿定义的量：任何一次所需的重抽无定义，该量的带报 NA。冻结版第 1–8 项照 CL197 的做法（见第 9、10 项第 1 条）。
> - **W1–W4 各用 95%**（两端 0.025 与 0.975），每张表的表头写明水平。理由（第 23 轮两份回答一致）：对多个终点做 Bonferroni 保护的是把它们合起来的结论（"至少一个成立"之类），本稿没有这样的结论，每个终点各有各的读法；在甲–戊的状态表下把带加宽并不更稳妥，它让"下端 > 0"与"上端 < Δ_W"同时变难，把结果从甲、乙、丙与丁都推向唯一没有信息的戊；98.75% 的带比 95% 宽约 27%，相当于丢掉约 38% 的场景；nuPlan 上的 98.75% 来自那边登记的四个确认性参数与 40 个日簇的重抽，名义数字相同不等于覆盖相同；冻结版自己的分析与可用性门用的是 95%。代价：nuPlan 一栏（名义 98.75% 的日级带）与 WOMD 一栏的同一个状态字母建立在不同的水平上，并列时须写明；nuPlan 上按 98.75% 判为甲的对比按 95% 判也是甲。此前各版写的是 98.75%（用户 21:52 裁定，替代 11:46 的 98.33%）。
> - 本稿的描述量的带用 95%（写成固定的数字，以后终点的水平若再改动，它不跟着变），标为描述性的：各描述臂与描述对照相对 C-eval 的增量，以及 N6 − M1、M2 − C-eval、N6 − M2、N6-1se − N6、C-eval − C-train（每颗种子的与合并的都给）；第 12a 项每颗种子的比值；第 12b 项评估窗口上每颗种子的均值。
> - 第 9、10 项每颗种子的量用 98.75%（见第 9、10 项第 1 条；用户 12:22 确认）：均值类的量（P̄、平均收益、最坏损失、原生误差的变化、窗内 Spearman 的均值及其排除计数、两个账本最优替换相同的窗口占比、候选数对齐版的均值）与比值（ρ、ρ_b、R、T、S）。
> - 只报点值的：第 9、10 项跨窗口的 Spearman（P 对 H、H 对 H′）；第 9、10 项三颗种子的算术平均（噪声对照补充说明 01 第 5 项）；并列的 U32（照冻结版第 5 项交付的区间规则，不另算）；第 12a 项各颗比值的算术平均；训练集一侧的全部汇总量（场景重抽的索引不适用于训练记录）；第 12b 项的中位数与半样本众数；第 11 项。冻结版原有各项照旧。

## Known scale and limits

Headroom, deletion, rank, action counts and the placebo describe development measurements before the first consultation. The arithmetic for L uses (forwards−1)/14. The slot-order check uses a separate intervention and cannot calibrate perturbation response. No verified physical annotation scale, independent main-model noise measurements before the elicitation, or identified additive partition. The current assignment records the unread status.

`cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:40`

> | Spearman of H_w between seeds, replaceable windows (L_w >= 1) [main] | Spearman (average ranks, window-equal, one computation) | both | 0.8506677087294954 | both | 0.8300287642949029 | both | 0.823496197566081 | 0.8347308901968264 | 2455/40 | 2455/40 | 2455/40 |

`cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:47`

> | within-window Spearman of D_w(.) over the 14*L_w swaps | day-equal mean | both | 0.2777418133557236 | both | 0.20156906663754132 | both | 0.17700672400139944 | 0.2187725346648881 | 2455/40 | 2455/40 | 2455/40 |

`cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:58-63`

> | oracle-action transfer: day-equal mean of D^(dst)_w(a*_src), all windows (zero extension) | day-equal mean | 20261006 -> 20261007 | 36.6290639229982 | 20261006 -> 20261008 | 35.50161830696897 | 20261007 -> 20261008 | 36.88089981754878 | 36.33719401583865 | 2915/40 | 2915/40 | 2915/40 |
> | H-bar of the destination seed | day-equal mean | 20261006 -> 20261007 | 63.99400844873285 | 20261006 -> 20261008 | 70.34919138811323 | 20261007 -> 20261008 | 70.34919138811323 | 68.23079707498643 | 2915/40 | 2915/40 | 2915/40 |
> | ratio: transfer mean / H-bar of the destination seed | ratio of means | 20261006 -> 20261007 | 0.5723827091147545 | 20261006 -> 20261008 | 0.5046485624988664 | 20261007 -> 20261008 | 0.5242547794768324 | 0.533762017030151 | 2915/40 | 2915/40 | 2915/40 |
> | oracle-action transfer: day-equal mean of D^(dst)_w(a*_src), all windows (zero extension) | day-equal mean | 20261007 -> 20261006 | 33.21749276144275 | 20261008 -> 20261006 | 30.572384326460117 | 20261008 -> 20261007 | 33.17751691969761 | 32.32246466920016 | 2915/40 | 2915/40 | 2915/40 |
> | H-bar of the destination seed | day-equal mean | 20261007 -> 20261006 | 57.35374316482015 | 20261008 -> 20261006 | 57.35374316482015 | 20261008 -> 20261007 | 63.99400844873285 | 59.567164926124384 | 2915/40 | 2915/40 | 2915/40 |
> | ratio: transfer mean / H-bar of the destination seed | ratio of means | 20261007 -> 20261006 | 0.5791686981263643 | 20261008 -> 20261006 | 0.5330495036497063 | 20261008 -> 20261007 | 0.5184472378578523 | 0.5435551465446409 | 2915/40 | 2915/40 | 2915/40 |

`cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:69`

> | 1: replaceable windows whose oracle swaps are the same action (both non-abstain) | windows | both | 214 | both | 164 | both | 193 | 190.33333333333334 | 2455/40 | 2455/40 | 2455/40 |

`cl248_forward_information/REPORT_CL248.md:248`

> | 每窗前向数：全部窗口 中位数 / 均值；可替换窗口 中位数 / 均值 | 435 / 566.35；533 / 672.28 | |

`cl182_seed1_scoring_store_b6/REPORT_CL182.md:114`

> | H^del (policy-legal deletion oracle) | Top-1 ADE | all | day-equal mean | 27.708335410948035 | [24.02520520892333, 31.391465612972738] | 2915 / 40 | 0 / 0 |  |

`cl182_seed1_scoring_store_b6/REPORT_CL182.md:875-879`

> | gap distribution | Top-1 ADE | (i) | all | min | 9.381621168813581e-07 | 2455 / 40 | window distribution, numpy.quantile linear |
> | gap distribution | Top-1 ADE | (i) | all | Q1 | 0.05668272549339215 | 2455 / 40 | window distribution, numpy.quantile linear |
> | gap distribution | Top-1 ADE | (i) | all | median | 0.4985268878653244 | 2455 / 40 | window distribution, numpy.quantile linear |
> | gap distribution | Top-1 ADE | (i) | all | Q3 | 2.7175755983080307 | 2455 / 40 | window distribution, numpy.quantile linear |
> | gap distribution | Top-1 ADE | (i) | all | max | 466.05885200366504 | 2455 / 40 | window distribution, numpy.quantile linear |

`cl152_seed2_oracle_descriptives/REPORT_CL152.md:42`

> | H̄^del | 32.268 | [27.487, 37.050] | 2,915 / 40 | 0 / 0 |

`cl137_inplace_equivalence/REPORT_CL137.md:7-12`

> ## 0. 结论
> 
> - **100 个窗口、69,776 个替换动作，全部在容差内，没有 Top-1 变化**：
>   - 原位写法与压紧写法的输出逐动作比较，前 30 帧 xy 最大差 **3.95e-5 m**（欧氏距离；按坐标取绝对值为 3.87e-5 m），全部 60 帧为 1.59e-4 m；
>   - 模态概率最大差 1.19e-6；
>   - **Top-1 模态编号不同的动作：0**；

`cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:309`

> - m_w(a) = 动作 a 下模态概率最高的模态编号；切换指示 s_w(a) = 1[m_w(a) ≠ m_w(S0)]。

`cl240_placebo_truth_and_round2/PLACEBO_TRUTH_SPEC_v1_0.md:22-26`

> 把 e 换成安慰剂误差场 e′，令 y′ = ŷ_0 − e′，其余不变，重算每个动作的收益 D′(a) = mean_t |e′_t| − mean_t |e′_t + δ_{a,t}|、每窗 H′_w = max(0, max_a D′) 与 W′_w，再聚合成 H̄′、W̄′。
> 
> | 安慰剂 | e′ 的取法 |
> |---|---|
> | **供体（主）** | 同一颗种子、另一个 vehicle-day、同一速度层（冻结稿 B5 切点）的窗口的 e，在该层内按 J(S0) 排序后取名次最近的 20 个窗口中由随机流抽出的一个；整体乘一个标量使 mean_t |e′_t| = 本窗的 J(S0)。每窗抽 R = 20 次，H′_w 取 20 次的平均。 |

`cl240_placebo_truth_and_round2/REPORT_CL240.md:11-21`

> 单位 mm（比值、R²、余弦无单位）。三颗平均：均值量取三颗种子的算术平均；比值的主列取"平均量之比"，括号内为"比值的平均"。带：名义 98.75%，日级学生化重抽，按日配对（三颗平均的带用逐日三颗平均序列）。
> 
> | 量 | 20261006 | 20261007 | 20261008 | 三颗平均 |
> |---|---|---|---|---|
> | H̄ | 57.354 | 63.994 | 70.349 | 63.899 |
> | H̄′（供体） | 45.280 | 50.296 | 53.252 | 49.609 |
> | H̄′（符号翻转） | 42.807 | 46.019 | 47.287 | 45.371 |
> | H̄′（旋转） | 10.919 | 10.938 | 11.355 | 11.071 |
> | ρ_pl = H̄′(供体) ÷ H̄ | 0.7895 | 0.7859 | 0.7570 | 0.7764（0.7775） |
> | H̄ − H̄′(供体) | 12.074 | 13.698 | 17.098 | 14.290 |
> | 　带 | [7.682, 16.466] | [8.707, 18.689] | [12.499, 21.696] | [10.251, 18.329] |

`cl234_prereg_drafts_before_cl231_results/NOTE_matched_null_on_main_models.md:11-18`

> 1. 论文草稿（Claude Doc 10a98b63…，rev 14）表 1 的各行：原生误差、最优替换 H、不换 mode 的 H、概率加权 ADE 与 minADE@6 下的 H、最优删除、最坏替换 W、均匀随机替换、边界替换。没有"等搜索次数的扰动"或"内容不变的扰动取最大值"一行。
> 2. 逐窗描述脚本 `cl152_desc.py`（第 236–261 行）产出的量：H、W、Hdel、Hdelall、Hcomb、E_rand、SD_rand、H_same、边界替换。同上。
> 3. CL152–CL183 的各份报告里检索"扰动 / 平移 / jitter / shift / donor / 顺序对照"：只有 CL165、CL181 的不读标签核对提到（数值一致性检查，不是对照实验）。
> 4. 旧模型上的"等搜索次数扰动对照"（10-13 登记、10-14 运行，ρ(δ) 远小于 1）用的是旧的 mini 模型，不是论文的主模型。
> 
> ## 草稿现在靠什么反驳"只是噪声"
> 
> 第 6.3 节末段给了三条：(1) 均匀随机替换的平均收益约 −1 mm；(2) 窗口级 H 的跨种子 Spearman 0.82；(3) 一颗种子的最优替换拿到另一颗种子上保留 52%。

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:42-43`

> - **幅度**：δ ∈ {0.1, 0.3, 1.0, 3.0} m。0.1 m 是定位与标注噪声的量级（审查方的量级判断，没有文献出处；第 17 轮的一份外部回答也把 0.1 m 称为跟踪噪声的量级）；3.0 m 已经是把对象挪开大半个车身，用来看曲线往上怎么走。
> - **N1b：全对象同时扰动（v0.3 新增；用户 2026-11-18 13:22 裁定加入）**。第 17 轮两份回答各自指出同一个偏向：N1 的 14 × L_w 次抽取只落在 14 个圆上（每次只动一个对象、半径固定），一个对象抽几次就接近它的最优方向，次数对齐只是名义上的，N1 会低估「同样多次任意小改动取最大值」能得到的量。N1b：每一次抽取把 14 个非 ego 占用槽位的对象全部平移，各自幅度 δ、各自独立的方向；每窗仍是 n_occ × L_w 次抽取。随机流的实验号取 3；每次抽取按槽号升序依次取 14 个角。幅度、打分、聚合、报告的量与 N1 相同，记 P̄_b(δ)、ρ_b(δ)。δ 指每个对象各自的平移幅度：同一 δ 下 N1b 的联合位移范数是 N1 的 √14 倍。N1b 与 H 只在搜索次数上对齐；ρ_b 高于 ρ 的部分不能全部归于搜索方向更多，也含位移总量更大。

`cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:29-33`

>   - current WOMD addendum draft `cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md` — `3f1734a8e25c109a8b6d1f30fb71beb7b438cced6a836a10a00ae8a95b00daa9`, its earlier drafts and the rulings in that folder
>   - frozen WOMD registration `cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md` — `9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313` and its addenda
>   - frozen nuPlan Stage 2 amendment `cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md` — `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`; held-out split facts `cl234_prereg_drafts_before_cl231_results\EXPOSURE_TEST_DESIGN_v0_1_DRAFT.md` — `f4a3908fa4690dc9e52209519b877e5ab683015a444878654d21be92e9c1054b` and later versions in `cl236_followup_registration_drafts\`; round-2 draft `cl240_placebo_truth_and_round2\ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md` — `5638c20f3db291cffae8ea4db19c905bffbdc0b65fe7e953cf63b4d36e76e5bf`
>   - the CL253, CL254, CL259 and CL290 specifications, designs and reports, for nuPlan development results and arm definitions
> 

## Forecasts and reporting support

The assignment expressly requests the historical forecast record. The quantities here are nuPlan outcomes, not prospective votes on the cutoffs. Retain the two scoring populations, the separate spread check and the single N1b entry. Earlier WOMD text suggesting reused forecasts is superseded. The matched-prefix display does not trigger a reading.

`cl276_external_view_round17/response_codex/RESPONSE_ROUND17.md:1-27`

> ## 1. Search-count-matched jitter
> 
> Each forecast is for a single seed. Brackets give my 10th and 90th percentiles.
> 
> | Jitter distance | Median ρ | 80% interval |
> |---|---:|---:|
> | 0.1 m | 0.04 | [0.012, 0.10] |
> | 0.3 m | 0.10 | [0.035, 0.22] |
> | 1.0 m | 0.25 | [0.10, 0.46] |
> | 3.0 m | 0.42 | [0.19, 0.72] |
> 
> The median candidate-bearing window gives 434 tries, but each object's 31 draws explore a single circle. For a locally linear response, the expected angular distance to the most favorable direction is only 180°/32, or 5.6°. More draws then buy little. I use the earlier models' 1–14% result as a rough scale for small displacements. My median gain curve over the requested range is 40δ/(1.5 + δ) mm, with δ in metres. It gives 2.5, 6.7, 16 and 26.7 mm against a representative 64 mm of headroom. The taper is a forecast assumption. The 78% placebo result changes the scoring target while retaining the full swap search, so it supplies no direct estimate of the jitter gain.
> 
> ## 2. Test-retest
> 
> | Quantity | Median | 80% interval |
> |---|---:|---:|
> | R at 0.01 m | 0.99 | [0.969, 0.999] |
> | R at 0.1 m | 0.93 | [0.83, 0.98] |
> | Within-window Spearman at 0.1 m | 0.88 | [0.72, 0.96] |
> | Same best swap at 0.1 m | 0.51 | [0.31, 0.70] |
> 
> At representative transfer T = 0.54, changing seeds costs 0.46 of headroom. With weights fixed and each object's history translated rigidly, I estimate that 1 cm and 10 cm perturbations incur about 2% and 15% of that cost. This gives 1 − 0.02 × 0.46 ≈ 0.99 and 1 − 0.15 × 0.46 ≈ 0.93. The latter allows about 4.5 mm of regret. A different swap can win by much less than that. For rank stability, my working estimate is an RMS rank displacement of 0.14 of the list length, giving Spearman ≈ 1 − 6 × 0.14² = 0.88. For winner identity, three close rivals each with roughly a one-in-five independent chance of passing the incumbent give 0.8³ ≈ 0.51. These are assumptions about unreported gaps and ranks.
> 
> I find no numerical inconsistency in the packet. In particular, the 0.82–0.85 correlations compare headroom *across windows*. The 0.18–0.28 correlations compare actions *within windows*. Seeds can agree on which windows offer large gains and recover half the available gain with different winning actions.
> 
> ## 3. N1 reading rule

`cl276_external_view_round17/response_fable52/RESPONSE_ROUND17.md:1-33`

> Nothing here has been run; the predictions are order-of-magnitude derivations from the packet's numbers plus my judgement of how a model like this responds locally. All values are three-seed means, and I expect single seeds within about ×1.3 of them.
> 
> ## Q1. ρ(δ)
> 
> | δ | median | 80% interval |
> |---|---|---|
> | 0.1 m | 3% | 1–8% |
> | 0.3 m | 7% | 3–15% |
> | 1.0 m | 15% | 7–28% |
> | 3.0 m | 30% | 15–50% |
> 
> Derivation:
> - **Swap scale.** H̄ ≈ 64 mm is a maximum over a median of 434 swaps, but these have roughly 14 + 31 ≈ 45 effective degrees of freedom (which slot is removed, which candidate enters). The best removal is therefore worth about 40–60 mm.
> - **Local slope.** A removal is like displacing an object by 20 m or more, a secant slope of about 2.5 mm/m. Responses saturate with distance, so I take the local slope for the most influential object as 3–6 times that, about 8–15 mm/m.
> - **Draw count barely matters.** For small δ the gain is about δ·|g_i|·cos θ, and a few draws per object already reach cos θ ≈ 1. So P ≈ δ·max_i|g_i| ≈ 0.8–1.5 mm at 0.1 m, or 1.3–2.3% of H̄.
> - **Mode-flip tail.** Top-1 selection over 6 modes is discontinuous. If about 1% of windows flip to a better mode, worth about 100 mm each, that adds roughly 1.5%. Total is about 3%.
> - **Growth with δ.** I assume a log-log slope of about 0.75 up to 1 m and about 0.6 from 1 to 3 m, because the response saturates. At 3 m (lane-width scale) the shift is a real scene change but still less than a removal.
> - **Cross-checks.** The placebo (78%) says H mostly measures how far the output can be moved, so ρ is roughly the ratio of output displacement from jitter to that from a swap. Item 6 (1–14%) brackets the lower three amplitudes.
> 
> ## Q2. Test-retest
> 
> | quantity | median | 80% interval |
> |---|---|---|
> | R(0.01 m) | 0.985 | 0.96–0.995 |
> | R(0.1 m) | 0.90 | 0.80–0.96 |
> | within-window Spearman, 0.1 m | 0.80 | 0.62–0.93 |
> | same best swap, 0.1 m | 55% | 35–75% |
> 
> Derivation:
> - **R(0.1 m).** Moving all objects by 0.1 m shifts each ADE by about 2–3 mm. Base and swapped outputs move together, so swap gains shift by only about 1–2 mm. The selection loss is then about 2–5 mm of 64 (3–8%), plus a few percent from mode flips near ties.
> - **R(0.01 m).** The same effects are about ten times smaller, so only near-tie mode flips remain.
> - **Spearman.** It is lower than R suggests because most swaps have gains near zero, and 1 mm of noise reorders them.
> - **Same best swap.** Candidates entering the same slot are near-tied, with top gaps around 1 mm, so the exact action often changes while the gain is kept. I would expect about 85% agreement on the removed slot.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:65-82`

> 三方的预测并列记录，都写于任何结果之前；命中与否照实报告，不改。Codex 与 Fable 给的是中位数与 80% 区间（Codex 按单颗种子，Fable 按三颗平均并预计单颗在其 1.3 倍以内），它们没有看过审查方的数。
> 
> | 量 | 审查方（v0.1，2026-11-17） | Codex | Fable 5.2 |
> |---|---|---|---|
> | ρ(0.1 m) | ≤ 0.15 | 0.04 [0.012, 0.10] | 0.03 [0.01, 0.08] |
> | ρ(0.3 m) | ≤ 0.30 | 0.10 [0.035, 0.22] | 0.07 [0.03, 0.15] |
> | ρ(1.0 m) | ≤ 0.60 | 0.25 [0.10, 0.46] | 0.15 [0.07, 0.28] |
> | ρ(3.0 m) | 未写 | 0.42 [0.19, 0.72] | 0.30 [0.15, 0.50] |
> | ρ(δ) 随 δ 不减 | 成立 | 隐含 | 隐含 |
> | R(0.01 m) | ≥ 0.95 | 0.99 [0.969, 0.999] | 0.985 [0.96, 0.995] |
> | R(0.1 m) | ≥ 0.85 | 0.93 [0.83, 0.98] | 0.90 [0.80, 0.96] |
> | 窗内 D 与 D′ 的 Spearman 均值，ε = 0.1 m | ≥ 0.80 | 0.88 [0.72, 0.96] | 0.80 [0.62, 0.93] |
> | 最优替换相同的窗口占比，ε = 0.1 m | 未写 | 0.51 [0.31, 0.70] | 0.55 [0.35, 0.75] |
> | ρ_b(0.1 m)（N1b） | 0.10 [0.04, 0.25]（v0.3 新写） | 未问 | 未问 |
> 
> N1b 的预测只有审查方的（推理：线性响应下，14 个对象同时随机平移的收益是 14 项之和，434 次里的最大值约为单对象最优方向收益的 2–8 倍，取决于敏感度集中在一个对象还是分散）。
> 
> 命中的判法：审查方与 Codex 的预测逐种子判；Fable 的预测按三颗种子点值的算术平均判，它的「单颗在 1.3 倍以内」另按实测三颗均值的 1.3 倍判。区间命中含端点；中位数只报偏差。「ρ(δ) 随 δ 不减」指该种子四个幅度的点值依次不减。

`cl277_codex_review_noise_controls_v0_3/REVIEW_CODEX_NOISE_CONTROLS_v0_3.md:25`

> 13. **(f) MUST-FIX**「Fable 按三颗平均」「逐种子判定」。均值落在预测带内而单颗越界会有两种命中结果。改为「审查方、Codex 逐种子，Fable 按三颗点值算术平均；区间命中含端点，中位数只报偏差，单颗上限另按实测三颗均值的 1.3 倍判。」

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:118`

> 4. **候选数对齐版**。照噪声对照登记第 2 节第 5 项原文：在 L_w ≥ 32 的窗口上，N1 每个槽位取抽次 0–31，N1b 取前 448 次，各取窗内最大值并与 0 取大，与同一颗种子、同一批窗口的 U32 并列。并列的 U32 就是冻结版第 4 节第 5 项按 CL197 第 3 节 D 算的那个量（每窗 100 次、每次无放回抽 32 个候选的最优替换的平均；取 CL197 写的"含弃权（下限 0）"的那一行），不另算，并限于同一批进入评分的窗口。下限加在每次抽取的最大值上还是加在平均之后，照第 5 项实际交付的做法，由执行规格只读核实并写明；N1、N1b 一侧是对窗内最大值取下限。它与 nuPlan 上并列的量结构相同（每次无放回抽 32 个候选、14 个被替换槽位全部保留、对各次抽取的最优值取平均）；已知的差别是每窗抽取次数（nuPlan 为 200 次）与聚合（nuPlan 为日等权，1,445 个窗口、40 天）；nuPlan 那个量的下限位置与随机流本稿没有核实（已核 CL197 派发第 44 行与噪声对照补充说明 02）。这一项没有登记的读法，只并列数值。执行规格须只读核实第 5 项实际交付的定义并写明。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:125`

> 第 9、10 项在 WOMD 上不设预测。草稿 v0.1 第 4 节写"照噪声对照登记第 4 节的同一组区间"，这句作废：那些区间是各方针对 nuPlan 给的，没有人针对 WOMD 给过。读法照噪声对照登记第 5 节；它的每条规则都要求三颗种子，有种子不可用时见第 7 节。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:227-228`

> - 第 9、10 项每颗种子的量用 98.75%（见第 9、10 项第 1 条；用户 12:22 确认）：均值类的量（P̄、平均收益、最坏损失、原生误差的变化、窗内 Spearman 的均值及其排除计数、两个账本最优替换相同的窗口占比、候选数对齐版的均值）与比值（ρ、ρ_b、R、T、S）。
> - 只报点值的：第 9、10 项跨窗口的 Spearman（P 对 H、H 对 H′）；第 9、10 项三颗种子的算术平均（噪声对照补充说明 01 第 5 项）；并列的 U32（照冻结版第 5 项交付的区间规则，不另算）；第 12a 项各颗比值的算术平均；训练集一侧的全部汇总量（场景重抽的索引不适用于训练记录）；第 12b 项的中位数与半样本众数；第 11 项。冻结版原有各项照旧。

## Purpose and proposed readings

The two claims answer different questions about a search maximum. The historical proposal names appear only in the internal provenance. The operational specifications in the packet are anonymous. Forecast attribution identifies a scoring population and does not identify either threshold proposal.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:15-22`

> ## 0. 要回答的问题
> 
> 事后最优的提升空间 H 是在每个窗口的全部合法替换里取最大值得到的。另一种解释是：预测器对输入的任何小改动都有不规则的反应，在同样多次的改动里取最大值，本来就会得到一个正数。本登记用两个实验检验它：
> 
> - **N1 等搜索次数的小扰动对照**：不换任何对象，只做同样多次的小位置扰动，取最大收益，与 H 比。
> - **N2 重测稳定性**：给整个输入加一次固定的微小扰动，重算账本，看原先的最优替换还保留多少收益。
> 
> 对象：三颗 nuPlan 正式种子（20261006、20261007、20261008）的最终 checkpoint，dev 的 2,915 个评估窗口。只做 oracle 层的补充描述，不涉及策略阶段，不碰 confirmation 与封存集。

`cl276_external_view_round17/PACKET_ROUND17_v1.md:26-29`

> ## 4. What the readings are for
> 
> - N1 answers the objection that taking the maximum over hundreds of arbitrary small input changes yields a positive number anyway. The paper will carry one of two sentences, or neither: (a) "noise-scale perturbations, maximised over the same number of tries, obtain only a small part of H"; (b) "more than half of H can be obtained by maximising over noise-scale perturbations". The rule must say for which values of ρ(0.1 m) and its interval each sentence may be used.
> - N2 separates three parts of H: a part shared across seeds (about the transfer ratio T of item 1), a seed-specific part that is a stable response of that model, and a part that changes under imperceptible input changes. The paper will carry one of two sentences, or neither: (c) "the seed-specific part is a stable response of the model, not numerical accident"; (d) "the seed-specific part cannot be distinguished from sensitivity to tiny input changes". The rule must say for which values of R(0.1 m), possibly in relation to T, each sentence may be used.

`cl276_external_view_round17/response_codex/RESPONSE_ROUND17.md:29-45`

> Let [l, u] be the reported interval for ρ at 0.1 m.
> 
> - Use **(a)** if u ≤ 0.20.
> - Use **(b)** if l > 0.50.
> - Use **neither** if u > 0.20 and l ≤ 0.50.
> 
> I define “small” as at most one fifth of headroom, about 13 mm at the middle seed. Exactly one half falls short of “more than half.” In each case the whole interval must support the wording.
> 
> ## 4. N2 reading rule
> 
> For each target seed, take T as the mean of its two incoming transfer ratios. Use S = (R − T)/(1 − T) at 0.1 m, and let [l, u] be the interval for S. S measures the fraction of the cross-seed shortfall recovered on retest.
> 
> - Use **(c)** if l ≥ 0.80.
> - Use **(d)** if u ≤ 0.20.
> - Use **neither** if l < 0.80 and u > 0.20.
> 
> These cutoffs require evidence that at least four fifths of the seed-specific margin survives, or that at most one fifth does. At T = 0.54 the corresponding R boundaries are 0.908 and 0.632. Scaling by 1 − T keeps the interpretation consistent across seeds. Retain negative S when R < T. Such a result gets (d) if u ≤ 0.20 and otherwise gets neither.

`cl276_external_view_round17/response_fable52/RESPONSE_ROUND17.md:35-62`

> ## Q3. Reading rule for N1
> 
> For each seed s, compute ρ_s(0.1 m) with a 95% percentile interval [lo_s, hi_s]. Use a bootstrap over days, with numerator and denominator resampled together.
> 
> - **(a)** if and only if hi_s ≤ 0.20 for all three seeds.
> - **(b)** if and only if lo_s > 0.50 for all three seeds.
> - **Neither** in every other case; report the numbers only.
> 
> The two conditions cannot both hold, and "neither" covers the rest. I chose 0.20 because it is well below both the transfer ratio (0.50) and the placebo share (0.78), and it leaves at least 80% of H unexplained by noise. The 0.50 threshold is the literal wording of (b). Either sentence must quote ρ and say "single-object 0.1 m shifts". My prediction puts (a) at about 95%.
> 
> ## Q4. Reading rule for N2
> 
> Use values relative to T, not fixed R. The seed-specific part has size 1 − T, so the quantity that matters is the stable fraction of it. With T at 0.50–0.58, a fixed threshold such as R ≥ 0.7 would correspond to anything from 29% to 40% of that part being stable.
> 
> For each seed B:
> - T_B is the mean of the two directed transfer ratios into B (same denominator as R_B).
> - S_B = (R_B(0.1 m) − T_B) / (1 − T_B).
> - [lo_B, hi_B] is the 95% interval from a paired day bootstrap, with R and T recomputed on the same resampled days.
> 
> The rule:
> - **(c)** if and only if lo_B ≥ 0.50 for all seeds. This is equivalent to R ≥ (1 + T)/2, about 0.75–0.79.
> - **(d)** if and only if lo_B ≤ 0 and hi_B ≤ 0.25 for all seeds. The estimate must be indistinguishable from T and also precise; a wide interval does not license (d).
> - **Neither** otherwise; report S as "x% of the seed-specific part is stable".
> - **R below T** gives S < 0. This falls under (d) if hi_B ≤ 0.25. If hi_B < 0 on any seed, the three-part split itself has failed, because the "shared" part does not survive 0.1 m either. In that case, withdraw the shared-part claim and check the pipeline for truncation, ordering or action-index misalignment.
> 
> Two gates apply before either sentence is used:
> - R(0) must equal 1.000 on a rerun.
> - R(0.01 m) must be at least R(0.1 m) within its interval.

## Which winner feeds R and T

The original CL168 instruction said earliest ledger order. The frozen registration binds the wrapper, whose ordered key is (integer outgoing slot, incoming ID as UTF-8 bytes). Exact positive ties use the first such key. The scorer separately stores an argmax row, including when all swaps are nonpositive. The wrapper’s explicit comparison of the two choices is a check. It uses the wrapper’s choice for the signed transfer itself. The protocol ports the same window-level rule to WOMD.

`cl168_cross_seed_s2_s3/PROMPT_CL168_cross_seed_s2_s3.md:13`

> 记 s = 20261007，s′ = 20261008；D 为 Top-1 ADE 收益（mm）；可替换窗口 = L_w ≥ 1 的 2,455 个；聚合按三级聚合、日等权；并列与弃权按乙部通用规定和补充说明 1（最大收益 ≤ 0 取弃权；并列取账本顺序最靠前者）。

`cl168_cross_seed_s2_s3/cl168_cross.py:146-147`

> def tie_key(o, i):
>     return (int(o), i.encode('utf-8'))

`cl168_cross_seed_s2_s3/cl168_cross.py:168-185`

>     swap = np.flatnonzero(kind == A_REP)
>     dele = np.flatnonzero(kind == A_DEL)
>     if len(dele) != n_occ or len(swap) != n_occ * L_w or (L_w >= 1 and n_occ != K):
>         raise Stop('%s: action counts do not match L_w / n_occ' % wid)
>     # swaps in tie-rule order (o slot, then i byte order); record whether the file order already is that order
>     skeys = [tie_key(rows[j][2], rows[j][4]) for j in swap]
>     order = sorted(range(len(swap)), key=lambda k: skeys[k])
>     if order != list(range(len(swap))):
>         chk['windows_swap_file_order_not_tie_order'] += 1
>     swap = swap[order]
>     dele = np.array(sorted(dele, key=lambda j: int(o[j])), dtype=np.int64)
>     Ds = D[swap]
>     H = max(0.0, float(Ds.max())) if len(Ds) else 0.0
>     a_star = None                                  # position in `swap` (tie order) of the oracle swap, None = abstain
>     if len(Ds) and float(Ds.max()) > 0:
>         a_star = int(np.flatnonzero(Ds == Ds.max())[0])
>         if int(np.sum(Ds == Ds.max())) > 1:
>             chk['windows_tied_max_swap'] += 1

`cl168_cross_seed_s2_s3/cl168_cross.py:205-208`

>     if a_star is not None and int(swap[a_star]) != int(w['best_swap']):
>         chk['windows_a_star_ne_windows_csv_best_swap'] += 1
>     return {'J0': J0, 'Ds': Ds, 'Dd': Dd, 'swap_keys': [skeys[k] for k in order], 'del_o': [int(o[j]) for j in dele],
>             'H': H, 'a_star': a_star, 'Hdel': Hdel, 'd_star': d_star, 'L_w': L_w}

`cl168_cross_seed_s2_s3/cl168_cross.py:223-246`

>     S, T = seed_window(rs, ws, chk['seed_' + SEED_S]), seed_window(rt, wt, chk['seed_' + SEED_T])
>     if S['swap_keys'] != T['swap_keys'] or S['del_o'] != T['del_o']:
>         raise Stop('%s: tie-ordered action keys differ between seeds' % wid)
>     L_w = S['L_w']
>     row = {'window_id': wid, 'vehicle_day': ws['vehicle_day'], 'recording_id': ws['recording_id'], 'L_w': L_w,
>            'J0_s': S['J0'], 'J0_t': T['J0'], 'absdJ0': abs(S['J0'] - T['J0']),
>            'H_s': S['H'], 'H_t': T['H'], 'Hdel_s': S['Hdel'], 'Hdel_t': T['Hdel'],
>            'rho_D': None, 'rho_self_s': None, 'rho_self_t': None,
>            'a_s': None, 'a_t': None, 'same_a': 0, 'both_abstain': 0, 'd_s': None, 'd_t': None}
>     def tr(src, dst, D_dst_key, star_key):
>         st = src[star_key]
>         return float(dst[D_dst_key][st]) if st is not None else 0.0
>     for a, b, name in ((S, T, 'st'), (T, S, 'ts'), (S, S, 'ss'), (T, T, 'tt')):
>         row['g_' + name] = tr(a, b, 'Ds', 'a_star')
>         row['gd_' + name] = tr(a, b, 'Dd', 'd_star')
>     if L_w >= 1:
>         row['rho_D'] = spearman(S['Ds'], T['Ds'])
>         row['rho_self_s'] = spearman(S['Ds'], S['Ds'])
>         row['rho_self_t'] = spearman(T['Ds'], T['Ds'])
>         ka = lambda X: None if X['a_star'] is None else '%d|%s' % (X['swap_keys'][X['a_star']][0],
>                                                                 X['swap_keys'][X['a_star']][1].decode('utf-8'))
>         row['a_s'], row['a_t'] = ka(S), ka(T)
>         row['same_a'] = int(row['a_s'] is not None and row['a_s'] == row['a_t'])
>         row['both_abstain'] = int(row['a_s'] is None and row['a_t'] is None)

`cl131_post_seed2_tools/tools/cl131/scoring.py:122-129`

>     swaps = D[k == A_REP]
>     H = max(0.0, float(swaps.max())) if len(swaps) else 0.0
>     if t6_max > T6_TOL_MM or dec_max > T6_TOL_MM:
>         raise InvariantFailed('%s: T6/decomposition residual %.3g/%.3g mm' % (side['window_id'], t6_max, dec_max))
>     wrow = {'window_id': side['window_id'], 'scorable': True, 'J_S0_mm': J0, 'minADE_S0_mm': minade[s0], 'm0': m0,
>             'L_w': len(side['cand_ids']), 'n_occ': int((k == A_DEL).sum()), 'H_w_mm': H,
>             'zero_extension': len(swaps) == 0, 'best_swap': int(np.flatnonzero(k == A_REP)[np.argmax(swaps)]) if len(swaps) else -1,
>             'max_G_del_mm': float(D[k == A_DEL].max()) if (k == A_DEL).any() else 0.0,

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:55-60`

> - **重算**：在扰动后的输入上重做该窗口的完整账本（原生、全部合法删除、全部合法替换），照正式流程打分并生成 CL152 格式的描述表（包装要读其中的 H̄ 与 H̄^del），得到 D′。
> - **报告的量**：把（原账本，扰动后的账本）当作一对来源，用冻结的跨种子包装 `wrap_cl168.py`（23967589…）计算，不改它的任何计算。包装拒绝两侧标识相同（第 119–120 行），所以两侧用不同的标识：原账本用种子号，扰动账本用「种子号-eps序号」；两侧各自绑定打分后的 actions / windows CSV、四份预期 SHA 与各自的 T1_B1。只取「原账本 → 扰动账本」这个方向。包装的其余必需参数照正式的跨种子运行：四份预期 SHA 是两侧各两份，按 `wrap_cl168.py` 第 60–79 行的写法传入；CL152 脚本、统计脚本、城市表、评分目录与 `m_mm` 沿用正式运行的取值；另指定 staging 与 out 目录。
>   1. **保留比 R(ε)** = 原账本的最优替换在扰动后账本里的收益 D′（保留符号；最优替换与并列、不动作的规则沿用 CL168）的日等权均值 ÷ 扰动后的 H̄′。与同一颗种子作为目标的定向跨种子迁移比同一个定义，可以直接并列。
>   2. 窗口级 H 与 H′ 的 Spearman：取 `cl168_cross.py` 表 1 的主行，只在 L_w ≥ 1 的窗口上等权算一次（对应跨种子的 0.82–0.85）。
>   3. 窗内各替换收益 D 与 D′ 的 Spearman 均值（对应跨种子的 0.18–0.28）。
>   4. 两个账本的最优替换是同一个动作的窗口占比：表 4 的 same_a 计数 ÷ 全部可替换窗口数；两侧都弃权的窗口只进分母（对应跨种子的 6.7–8.7%）。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:119`

> 5. **跨种子比较与 N2 的包装**。nuPlan 上冻结的包装 `wrap_cl168.py` 按车日与录制聚合，并要读 `vehicle_day`、`recording_id`，在 WOMD 上不能原样用。WOMD 上以场景为键配对，把它的窗内动作键、并列与弃权规则、比值无定义时的规则原样移植，外层聚合改为场景等权。这适用于 N2 的全部量：R、进入目标种子的两条定向迁移比、S_B，都在同一批场景重抽索引内重算；这批索引就是第 1 条的 20,000 行，其中前 2,000 行上两条迁移比的逐抽值，与第 7 项普通种子对照冻结版的 2,000 行算出的相同。冻结版第 4 节第 7 项写的是"只替换数据取值，不改计算"；外层聚合由三级改为场景等权是对第 7 项实现方式的改动，在此写明，计算的其余部分不改。第 7 项绑定的另一个包装 `wrap_cl176.py`（跨种子的可加性）同样处理。两个包装在 WOMD 上的移植要写成执行规格：场景到键的映射、动作键、单位、聚合、每个被读取的输入字段与输出；N2 保留"原账本 → 扰动账本"这一个方向。移植只提供包装实际读取的字段，不写第 6 条禁止落盘的量。这份规格经复审并推送，是冻结本补充说明的前提（第 9 节）。

## Unusable seeds and uncertainty

A failed usability gate disables the noise readings. The draft calls for reporting only passing seeds’ numerical values. The 40-day ratio widths and coverage at the 0.625% tails remain unknown; the CL314 independent-window check addressed three 95% endpoint contrasts. The unscored noise-control status is study-specific. WOMD aggregation assumes independent scenarios.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:215-217`

> - 没通过的种子：它的误差类量照冻结版存档、不解读；缺失的种子对逐一列出。
> - 第 9、10 项的读法每条都要求三颗种子（噪声对照登记第 5 节）。有任何一颗没有通过可用性门：这些读法记"不适用"，只报通过的种子的数值。N2 的 T_B 是进入种子 B 的两条定向迁移比的平均；缺一条时 T_B 与 S_B 记 NA，不用剩下的一条代替。第 7、11 项照冻结版只对两颗都通过的种子对作解读。
> - 缺数：任何读法所需的量缺失、所在格子为空或分母为零，该读法记 NA 并报缺失的个数，不落入别的分支。噪声对照登记第 5 节的规则照原来的顺序判（含 N2 的第 0 步）：一个谓词所需的输入有缺时，若已有的输入足以在逻辑上判定它（"任一颗"型的已有一颗满足；"三颗都"型的已有一颗不满足），照判；否则该谓词无法判定，判读到此为止，只报数值。

`cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:36`

> **Round 25 — first priority; deliver it before starting round 26.** The noise-control reading rules (frozen for nuPlan; applied on WOMD through the addendum). Ask whether the paper sentences and the exact thresholds of the frozen readings for N1, N1b and N2 are supported at the nominal 98.75% level with which they were frozen, and, if not, what thresholds or level should replace them; separately for nuPlan (city-stratified day-level resampling) and for WOMD (scenario resampling on 20,000 shared rows), if the answer differs. The nuPlan noise-control labels have not yet been read; a change is still possible through a new addendum before that read. Include at least: the full frozen rules with their order, prerequisites, all-three-seed requirement, undefined-band handling and the 0.01 m / 0.1 m wording; every quantity's definition, denominator, support and paired resampling; how the thresholds arose (the original round-17 question, its premises including the absence of a stated level, what each proposal specified, the original alternatives, how they were merged, the lead's approval and the freeze); the nuPlan and WOMD band methods; the transfer, winner, abstention and rank-correlation definitions that the readings rely on; the scale evidence that existed before round 17 (audit 17.3, 17.4); the forecasts on record and their two scoring targets (audit 17.2); and the decision just taken on WOMD (98.75%, 20,000 rows) as a fact.

`cl286_noise_controls_execution/stageA/REPORT_CL286_stageA.md:5-11`

> ## 1. 结论
> 
> - 规格 §4 中不需要前向的五道闸 **P、T、U、K 与伪真值** 全部通过，均为全覆盖：三颗种子，2,915 个评估窗，所有方法和幅度。
> - 本阶段**读取 dev 真值 0 次**，没有打开 H5，也没有向访问日志追加任何文字。
> - 我没有解析 scored CSV 正文、U32 行或历史包装记录里的对账值，也没有读或列出确认集、封存集。
> - GPU 未占用：没有调用模型，全部在 CPU 上以 `nice -n 19` 运行。
> - 停下原因：第一阶段已完成，按派发**等待用户明确触发**后再做闸 R、闸 V 和正幅前向。

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:38-43`

> ## 5. 比值的带与三颗种子的平均
> 
> - 日级重抽的索引：`stat_inference.make_index_bundle` 的默认参数（`BOOTSTRAP_SEED = 20261021`，10,000 次，按城市层、层内有放回、保持层内日数），日的排序与 `analyze_effect` 相同。ρ、ρ_b、R、T、S 都在这同一批索引上重算。
> - 百分位带：两端取 0.00625 与 0.99375，`numpy.quantile` 线性插值。
> - 任何一次重抽里分母为零，该量的带报 NA（冻结版对 S 已有此规定，这里推及 ρ、ρ_b、R）。
> - 三颗种子的算术平均只报点值，不另给带；读法只看各颗种子自己的带（冻结版第 5 节）。

`cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md:78`

> - 统计单位：场景，场景等权；区间：按场景重抽 2,000 次的百分位区间，`PCG64(20261115)`，三颗种子共用同一批重抽索引。区间只描述以三颗已训练 checkpoint 为条件、在场景独立假设下的场景重抽不确定性，不量化训练种子之间的不确定性；三颗种子不用来声称对训练分布的精确估计。

`cl314_interval_coverage_check/coverage_check.py:20-35`

> ids = sorted(tabs[0]); assert all(sorted(t) == ids for t in tabs)
> A = np.mean([[t[w] for w in ids] for t in tabs], axis=0)          # (2915, 3) three-seed mean per window
> pop = np.stack([A[:, 1] - A[:, 0], A[:, 2] - A[:, 1], A[:, 2] - A[:, 0]], axis=1)   # N6-base, S-N6, S-base
> names = ('N6 - baseline', 'S - N6', 'S - baseline')
> mu = pop.mean(axis=0)
> idx = np.random.Generator(np.random.PCG64(20261115)).integers(0, N, size=(B, N))
> C = np.zeros((B, N)); 
> for b in range(B):
>     C[b] = np.bincount(idx[b], minlength=N)
> del idx
> rng = np.random.Generator(np.random.PCG64(20261119))
> below = np.zeros(3, int); above = np.zeros(3, int); width = np.zeros(3)
> for rep in range(REPS):
>     X = pop[rng.integers(0, len(pop), size=N)]                      # one synthetic dataset of N windows
>     boot = (C @ X) / N                                              # (B, 3) bootstrap means, shared draws
>     lo, hi = np.quantile(boot, [0.025, 0.975], axis=0)

`cl314_interval_coverage_check/COVERAGE_CHECK.json:13-46`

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
>   },
>   "S - N6": {
>    "population_mean_mm": 1.983788526774484,
>    "population_sd_mm": 44.136474654449074,
>    "skewness": -0.09391416188533855,
>    "share_of_sum_in_top_3pct_windows": 1.919072353640213,
>    "rate_truth_below_interval": 0.028,
>    "rate_truth_above_interval": 0.0235,
>    "coverage": 0.9485,
>    "mean_interval_width_mm": 2.2552248193263686
>   },
>   "S - baseline": {
>    "population_mean_mm": 6.570341455252044,
>    "population_sd_mm": 57.85762415360452,
>    "skewness": 0.7610949311594923,
>    "share_of_sum_in_top_3pct_windows": 0.929192461603092,
>    "rate_truth_below_interval": 0.0315,
>    "rate_truth_above_interval": 0.0305,
>    "coverage": 0.938,
>    "mean_interval_width_mm": 2.9548507040775815
>   }
>  },
>  "criterion": "switch to BCa if any one-sided rate > 0.04",
>  "triggered": false

## Dependencies clarified after the v2 pre-check

### 25.1 · Anonymize the two external forecast columns

The registration distinguishes scoring per seed from scoring the three-seed mean. The table preserves those targets, all entries, the inclusive hit rule and the separate spread check.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:65-82` · `cl324_draft_reask_packets/NOTES_ROUND25_v2.md:5` · `cl327_precheck_round25_26/GATE_RECORD_ROUND25_26_v2.md:26-30`

From `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:82`

> 区间命中含端点；中位数只报偏差。

### 25.2 · Separate observed zero headroom, a zero draw and missing inputs

For observed zero perturbed headroom on nuPlan, the CL168 self-check fails and CL286 requires a stop report. WOMD has a side-specific zero-gain exception. The addendum supplies the partial-predicate and missing-count rules. A draw with a zero required denominator makes the affected band unavailable.

`cl168_cross_seed_s2_s3/cl168_cross.py:396-402` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:194-197` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:221-223` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:95-97` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:122` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:216-217` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:115`

From `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:223`

> 在停止报告中将该幅度的 R 及依赖它的 S 记 NA

### 25.3 · Define support and the usability gate before applying a noise reading

The cached count precedes the future-validity filter. Frozen item 2 takes quantiles over defined draws on the 2,000-row prefix. A finite upper endpoint strictly below zero is necessary. The repeated IDs, dates and stratum sizes describe the nuPlan sampling units. Its nominal level originated in the four-parameter confirmation family.

`cl250_womd_eval_ledger_forward/REPORT_CL250.md:9-17` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:115-116` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:121` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:216` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:330` · `cl197_womd_probe_stage1/score_and_analyze.py:98` · `cl197_womd_probe_stage1/score_and_analyze.py:115-121` · `cl197_womd_probe_stage1/statistics_core.py:106-118` · `cl182_seed1_scoring_store_b6/REPORT_CL182.md:89` · `cl234_prereg_drafts_before_cl231_results/EXPOSURE_TEST_DESIGN_v0_1_DRAFT.md:17-24` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:33` · `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:89` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:115`

From `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:89`

> Pass only if its upper endpoint exists and is strictly below zero.

### 25.4 · State the premises in the original question and proposals

Both responses used the supplied 31-candidate premise. The published replaceable-window median forward count gives (533 − 1)/14 = 38. The placebo constructs a recipient target from a scaled residual. Proposal 2’s common-denominator assumption and negative-band interpretation are attributed only to that proposal, alongside the distinct frozen calculations and narrower reading.

`cl276_external_view_round17/PACKET_ROUND17_v1.md:8` · `cl276_external_view_round17/PACKET_ROUND17_v1.md:17` · `cl276_external_view_round17/PACKET_ROUND17_v1.md:24` · `cl276_external_view_round17/response_codex/RESPONSE_ROUND17.md:12` · `cl276_external_view_round17/response_fable52/RESPONSE_ROUND17.md:13` · `cl276_external_view_round17/response_fable52/RESPONSE_ROUND17.md:49-62` · `cl276_external_view_round17/response_fable52/RESPONSE_ROUND17.md:74` · `cl248_forward_information/REPORT_CL248.md:248` · `cl240_placebo_truth_and_round2/PLACEBO_TRUTH_SPEC_v1_0.md:22-26` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:93-103` · `cl328_gate_after_precheck/GATE_RECORD_AFTER_PRECHECK.md:23`

From `cl276_external_view_round17/response_fable52/RESPONSE_ROUND17.md:50`

> same denominator as R_B

### 25.5 · Define ADE and the support for both correlations

ADE scores the first 30 frames. The longer nuPlan trajectory belongs to replay. Cross-window rank correlations weight windows equally and average tied ranks. The within-window correlation mean uses the defined windows and the registered recording/day hierarchy.

`cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:8` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:309` · `cl240_placebo_truth_and_round2/REPORT_CL240.md:48` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:163` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:166-167` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:117` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:33`

From `cl240_placebo_truth_and_round2/REPORT_CL240.md:48`

> 并列时取最低模态号

### 25.6 · Specify U32 and the historical placebo

The two U32 implementations floor each sampled maximum before averaging. Only the WOMD comparator inherits frozen item 5 and its prefix band. The historical nuPlan placebo uses the same seed, another day, positive donor error, fixed speed tiers and sampling with replacement.

`cl155_seed2_posthoc_analyses/cl155_posthoc.py:118-126` · `cl197_womd_probe_stage1/statistics_core.py:43-55` · `cl197_womd_probe_stage1/statistics_core.py:106-118` · `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:28` · `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:89` · `cl240_placebo_truth_and_round2/REPORT_CL240.md:59-68` · `cl240_placebo_truth_and_round2/PLACEBO_TRUTH_SPEC_v1_0.md:26` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:221` · `cl240_placebo_truth_and_round2/PLACEBO_TRUTH_SPEC_v1_0.md:22-26`

From `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:28`

> Abstaining U32 averages **max(0, maximum) for each draw** with fsum/100.

### 25.7 · Distinguish input, prediction, key and scoring checks

The frozen addendum checks nonzero edits, independent random vectors, key recovery and constructed targets. Its replay covers every row and records probability differences. Sealing precedes truth access. CL286 reports completion of the non-forward checks only at the cited stage.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:13-24` · `cl286_noise_controls_execution/stageA/REPORT_CL286_stageA.md:7-11` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:113` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:117`

From `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:19`

> 用正幅的生产路径（第 2 项的分批）在零幅下做全部抽取的前向，每一行与该种子正式账本的 S0 比较

### 25.8 · Leave the paper wording open for judgment

Search claims concern ratios of population means. Retention statements read S. The frozen word “most” accompanies an inclusive half boundary, and the registration gives no sufficiency cutoff at 0.01 m for “numerical accident”. The respondent can cite numbered branches while judging the wording.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:45-46` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:86-104` · `cl324_draft_reask_packets/NOTES_ROUND25_v2.md:3-7` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:18` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:36` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:86-92` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:93-103` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:44` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:51` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:98-100`

From `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:99`

> 三颗种子都有 l ≥ 0.50

### 25.9 · Limit the 80% attribution to the two external forecasters

The early and frozen texts assign the 80% level to the external ranges. They give the reviewer’s N1b bracket without a probability level, and score that entry per seed with inclusive endpoints.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v0_3_DRAFT.md:59` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v0_3_DRAFT.md:72-74` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:65` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:78-82`

From `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v0_3_DRAFT.md:72`

> 0.10 [0.04, 0.25]（v0.3 新写）

The local noise arm names and retention statistic are also distinguished under cross-packet finding 26.10. `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:39-46` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:93` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:113` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:188` · `cl328_gate_after_precheck/GATE_RECORD_AFTER_PRECHECK.md:18-19`

## v4 dependencies

### Anonymous proposals

The normalized retest quantity uses the increment R − T and the reference amount 1 − T. The two proposal-specific explanations now give that rationale and the consequence of a negative upper bound without reproducing either respondent’s distinctive phrasing. The thresholds, denominator premise and frozen interpretation are intact.

`cl276_external_view_round17/response_codex/RESPONSE_ROUND17.md:29-45` · `cl276_external_view_round17/response_fable52/RESPONSE_ROUND17.md:1-10` · `cl327_precheck_round25_26/GATE_RECORD_ROUND25_26_v2.md:26-30` · `cl276_external_view_round17/response_fable52/RESPONSE_ROUND17.md:49-62` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:93-97` · `cl330_resolution_check_round25_26/RESOLUTION_CHECK_REASK_PACKETS_v3.md:34` · `cl331_gate_after_resolution_check/GATE_RECORD_AFTER_RESOLUTION_CHECK.md:24-28`

### Noise-control status

At the stated cutoff the nuPlan freeze record covers all eight label-free checks and the positive-amplitude predictions. WOMD wave 1 stopped during row-key verification before sealing any predictions. Neither noise-control run had read truth. The time applies to both runs.

`cl286_noise_controls_execution/REPORT_CL286.md:15-23` · `cl286_noise_controls_execution/CODE_FREEZE_CL286.md:3-5` · `cl308_womd_noise_controls_presealing/REPORT_CL308_WAVE1.md:3` · `cl308_womd_noise_controls_presealing/REPORT_CL308_WAVE1.md:7-19` · `cl329_cl308_stop_and_cl286b/RULINGS_2026-11-19_1449_cl308_wave1_stop_and_cl286b.md:3` · `cl329_cl308_stop_and_cl286b/RULINGS_2026-11-19_1449_cl308_wave1_stop_and_cl286b.md:23-29` · `cl329_cl308_stop_and_cl286b/RULINGS_2026-11-19_1449_cl308_wave1_stop_and_cl286b.md:88-95` · `cl330_resolution_check_round25_26/RESOLUTION_CHECK_REASK_PACKETS_v3.md:36` · `cl331_gate_after_resolution_check/GATE_RECORD_AFTER_RESOLUTION_CHECK.md:30-32`

### Forecast uncertainty

The external 80% predictive ranges concern eventual point estimates. Resampling bands concern variation in the data. The reviewer’s N1b range still has an unspecified probability level.

`cl324_draft_reask_packets/PACKET_ROUND25_v2.md:70` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:65-82` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:86` · `cl324_draft_reask_packets/CHANGES_ROUND25_v2_to_v3.md:7` · `cl324_draft_reask_packets/CHANGES_ROUND25_v2_to_v3.md:15` · `cl330_resolution_check_round25_26/RESOLUTION_CHECK_REASK_PACKETS_v3.md:38` · `cl331_gate_after_resolution_check/GATE_RECORD_AFTER_RESOLUTION_CHECK.md:34`

### Verbatim questions

Restored the v2 question text. The reply instructions now give the permission to answer “none”.

`cl324_draft_reask_packets/PACKET_ROUND25_v2.md:95-98` · `cl324_draft_reask_packets/PACKET_ROUND25_v2.md:97-98` · `cl330_resolution_check_round25_26/RESOLUTION_CHECK_REASK_PACKETS_v3.md:54-56` · `cl331_gate_after_resolution_check/GATE_RECORD_AFTER_RESOLUTION_CHECK.md:48-56` · `cl324_draft_reask_packets/PACKET_ROUND25_v2.md:91-98`
