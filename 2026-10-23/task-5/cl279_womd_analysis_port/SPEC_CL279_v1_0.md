# CL279 规格 v1.0：WOMD 上修正臂与选择臂的分析代码（不读评估真值；在 nuPlan 上回测；WOMD 上用替身真值干跑）

写于 2026-11-18 13:5x（UTC+08:00），审查方。依据：WOMD 补充说明 04 骨架 v0.3（`5305fcec716cddabd71233431f662a64f49ff5e2eceec75557888a812b76baf7`）第 13–15 项与第 8 节第 1 条（"全部代码在不读评估真值的核对上通过，用替身真值干跑一次，然后冻结"）；用户 2026-11-18 13:22 指示。上游：CL253（规格 `722f9ac2…`，报告 `45a7877d…`）、CL250 阶段 B（报告 `2f6c753a09625a085ff405bc6173f2cc6ed1142136ac9703791b1bf4d9d1f958`）。

## 0. 目的与范围

把 nuPlan 开发集上 CL253 的三种用法 C(F0)、CG(F0)、S(F0) 与它们的基线（十分位中位数修正），搬到 WOMD 的评估窗口上，做到读评估真值之前代码已经冻结。本任务交付：

- A：WOMD 评估窗口的折表与 F0 特征表（只用历史帧与 S0 输出）。
- B：一个与数据集无关的分析核心，加 nuPlan 与 WOMD 两个数据适配器；在 nuPlan 上用真实标签回测，逐窗重现 CL253 已交付的结果。
- C：WOMD 上用替身真值把全流程干跑一遍（含场景等权聚合与场景重抽区间）。

**本任务不读、不列任何 WOMD 评估真值**：不打开 `/mnt/evo/thsxw/womd_eval/` 下任何转换后的场景文件或原始分片；只读那里的输入缓存（未来段已清零）与两颗种子的账本。不写、不部署任何读取 WOMD 评估真值的代码；真值读取器是冻结之后另一份派发的事。

不在本任务内（等 CL259 交付与补充说明 04 冻结后另派）：一次前向对照 N1–N6 与 S_donor、安慰剂真值、训练集偏差表的实际取值（CL268 封存中）、第三颗种子。代码须按种子列表、按"可插入的修正表"写，后面加这些不必改核心。

## 1. 数据与被绑定的文件

全部在 241。开工前做只读核实，路径或 SHA 不符就停。

**WOMD 评估侧（只读）**
- 输入缓存：`/mnt/evo/thsxw/womd_eval/formal_v1/cache/`，索引 `WINDOWS.jsonl`，5,858 个窗口；格式与 nuPlan 的 `cl131` 缓存相同（`s0_*`、`cand_*`、`w_*`；元数据含 `window_id` = `scenario_id`、`superset_index`、`slot_ids`、`cand_ids`、`n_occ`、`N_w`、`L_w`、`future_zero: true`），见 `prepare_inputs_cl250.py` 第 140–147 行。
- 账本：`/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_<种子>/`，种子 20261006（INDEX `a540ac6f084f4ca96a01b39f148b343a2d430fea234e9d567174e7492bb9dba9`）与 20261007（INDEX `e312c05e1b2de6e4a1e1592887542d2357003989f69e6018c898ab6938b682eb`）。每个窗口一个分块：`traj`（动作数 × 6 × 30 × 2）、`probs`、`top1`、`a_type`、`o_slot`、`i_index`，另有 `full_s0`（6 × 60 × 5）与顺序对照的 `order_*`（本任务不用），见 `forward_cl250_r3.py` 第 141–189 行。读分块前按 INDEX 核对 SHA。
- 账本的动作顺序与 nuPlan 相同（`cl131.ledger.actions_for` / `semantics.enumerate_actions`）：S0、删除、替换。

**nuPlan 回测侧（只读）**：`cl253_swap_information_final_and_cg_f1\code\config_real.json` 所列的全部路径（缓存、三颗账本、特征表、标签表、解锁文件、`stat_inference.py`）。

**被绑定的代码**（开工前按 `SHA256SUMS_BOUND.txt` 核对；原样调用或原样导入，不改写、不复制后修改）：
- `cl253_swap_information_final_and_cg_f1\code\` 下的 `cl253_run.py`、`cl253_core.py`、`cl248_run.py`、`cl248_core.py`、`cl245_run.py`、`cl245_core.py`、`cl244_run.py`、`cl244_core.py`、`cl243_core.py`、`cl240_core.py`、`cl240_run.py`、`cl247_core.py`；
- `cl162_policy_pipeline_code\code\cl162\features_v1.py`（`ctx_vec`、`valid_frames`、`last2_velocity`、`path_length`、`CTX_NAMES`）；241 上 `config_real.json` 的 `v12_code` 目录里的同名文件须与它 SHA 相同，不同就停；
- 241 上 `/home/thsxw/cl131/formal_s20261008/code` 的 `cl131` 工具（`tools_sha256` = `914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26`）：`cache_build.load_window`、`cache_build.ego_features`、`ledger.actions_for`。

**回测的参照**：`cl253_swap_information_final_and_cg_f1\results\real\out\PER_WINDOW_s20261006.csv`、`…7.csv`、`…8.csv`（SHA 见 `SHA256SUMS_BOUND.txt`）的列 `fold`、`replaceable`、`B|total|baseline`、`B|total|C|F0`、`B|total|CG|F0`、`B|total|S|F0`、`B|CG|F0|act`、`B|S|F0|act`，与同目录 `SUMMARY.json` 的 `results.per_fold[种子].B.F0[外折]` 里 C、CG、S 各自的 `alpha`、`lam`、`tau`、`grid`。

## 2. A 部分：WOMD 的折表与 F0 特征表

**折表。** 每个窗口的折号 = int(SHA256("womd-fold-v1|" + scenario_id) 的十六进制值, 16) mod 5。写 `FOLDS_WOMD.csv`（`scenario_id`、`superset_index`、`fold`，按 `superset_index` 升序），报告各折窗口数。

**F0 特征表。** 列的定义与顺序照 `cl245_run.features`（第 69–88 行）：
- `rep`（36 列，只对 `L_w ≥ 1` 的窗口）：18 个 ctx 列（`features_v1.ctx_vec` 作用在 `s0_obj_trajs`、`s0_obj_trajs_mask` 上；nuPlan 的特征表里它存为每个窗口第一行的 `ctx_*` 列）、`N_w ÷ 100`、`L_w ÷ 100`、`v0`、S0 摘要 15 列（`cl244_core.s0_summary`，输入为该种子账本 S0 行的 `traj` 与 `probs`）；
- `all`（20 列，全部窗口）：ego 的两列（`last2_velocity` 的模、`path_length`，写法照 `cl245_run.features` 第 78–81 行）、`N_w ÷ 100`、`L_w ÷ 100`、`v0`、S0 摘要 15 列。
- `v0`：`cache_build.ego_features(s0)['ego_speed_t0_mps']`。
- 与种子无关的列（ctx、ego 两列、N_w、L_w、v0）存一份；S0 摘要每颗种子一份。
- 账本 S0 行（`a_type` 为 S0 的那一行）的 `traj` 须与该分块 `full_s0[:, :30, :2]` 逐位相同，不同就停。

**A 部分在 nuPlan 上的核对。** 同一段特征代码作用在 nuPlan 缓存上，得到的 ctx 18 列与 nuPlan 特征表（`config_real.json` 的 `features` 下 `x_o.npy` 的对应列）最大绝对差 ≤ 1e-9，`v0` 与 `dev.v0` 最大绝对差 ≤ 1e-6，S0 摘要与 `cl253_run.py` 内部算出的逐位相同。不过就停。

可以回报的 WOMD 特征统计（都只来自历史帧与 S0 输出）：窗口数、`L_w ≥ 1` 的窗口数、`N_w`、`L_w` 的分位点、`v0` 的 P3 三层计数与分位点、每窗动作数之和（须为 2,505,514 减去顺序对照的 77,678）。

## 3. B 部分：分析核心与 nuPlan 回测

**结构。**
- 核心（与数据集无关）输入：窗口表（标识、折号、是否可替换、v0）、两套特征、每个窗口的"S0 Top-1 轨迹、全部合法替换的 Top-1 轨迹、动作身份"的读取函数、每个窗口的真值读取函数、可选的外部修正表；输出：逐窗的基线收益、C / CG / S(F0) 的收益与是否出手、每个外折选中的参数。
- 聚合与区间不在核心里：nuPlan 适配器用 `cl162` 的 `Reporter`（三级聚合与名义带），WOMD 适配器用第 5 节的场景等权与场景重抽。
- 核心里的计算必须就是 CL253 的计算：导入并调用被绑定文件里的函数，或在驱动里逐步调用它们；不重新推导公式。`cl253_run.py` 里与 nuPlan 绑定的部分（第 1 节回归核对、F1 / F3、投票、A / C2 / D 各节）不搬。

**回测（nuPlan，三颗种子）。** 用 nuPlan 适配器、nuPlan 的折（`PER_WINDOW` 的 `fold` 列须与适配器的折一致）与真实标签跑核心，逐窗比较第 1 节"回测的参照"所列各列：
- 收益列最大绝对差 ≤ 1e-6 mm；
- 两个 `act` 列完全相同；
- 每个外折选中的 `alpha`、`lam`、`grid` 与 `SUMMARY.json` 相同，`tau` 相差 ≤ 1e-9。
三颗种子全部通过才算通过。任何一项不过就停下报告差异的位置与大小，不调参数去凑。

**nuPlan 真值读取。** 回测要读 dev 真值：只经 `cl131/scoring.py` 的 `H5Truth`（先 `check_split`），用法与 `cl253_run.py` 相同，沿用各种子的评分解锁文件；每颗种子读一次；用途只有"核对移植后的代码逐窗重现 CL253 已交付的结果"，不计算任何新的量。读取须在用户同意之后（见派发），并由执行方写出访问记录条目的文本（`access_entry_40.md`），审查方追加到 `DEV_TRUTH_ACCESS_LOG.md`。e、r 与真值坐标只在内存里。

## 4. C 部分：WOMD 上的替身真值干跑

**替身真值**（只用历史帧，不含任何真实未来）：对每个窗口，ŷ_CV = `cl247_core.cv_pred`（ego 历史）；`g = Generator(PCG64(SeedSequence([20261118, 279, superset_index])))`；a = g.normal(0, 0.4)，b = g.normal(0, 0.15)，c = g.normal(0, 0.3)；t = 0.1, 0.2, …, 3.0 s；替身 y(t) = ŷ_CV(t) + (a·t + 0.5·b·t², 0.5·c·t²)（x 为行驶方向）。`cv_pred` 返回 None 的窗口在干跑里排除并计数。

**干跑内容。** 两颗种子；全部 5,858 个窗口当作最终窗口集；折用 A 部分的折表；外部修正表用一张合成表（按 v0 ≥ 0.5 m/s 的十分位分层，每层的修正取该层替身误差中位数的一半；v0 < 0.5 m/s 不修正）来走通"C-train"的接口。算出并聚合：
- Δ_W（0.01 × 两颗种子 S0 Top-1 ADE 的场景等权均值）；
- C-train − S0、C-eval − S0、C-eval − C-train、C(F0)、CG(F0)、S(F0) 各自对 C-eval 的增量，每颗种子与两颗平均；
- 每个量的 98.33% 场景重抽区间与五种状态（甲–戊，定义照 CL253 规格 6.1，Δ 换成 Δ_W）。
- 所有干跑输出的文件名、表头与报告里都带"STAND-IN"字样；这些数没有任何科学含义，报告里只用来说明流程走通。

**干跑的核对。** 两次运行逐字节相同；没有 NaN；S(F0) 的出手只发生在可替换窗口；不出手的窗口增量为 0；逐窗增量的场景等权均值与聚合函数的输出一致（≤ 1e-9）；把折号整体置换后外折的参数选择会变而总窗口数不变（只作连通性检查）。

## 5. WOMD 的聚合与区间

- 单位：场景（一个场景一个窗口），等权；不出手与被排除出"可替换"的窗口按 0 计入（零扩展）。
- 区间：按场景有放回重抽 2,000 次，`numpy.random.Generator(PCG64(20261115))`，一次性抽出 2,000 × n 的索引矩阵，所有量、所有种子共用；取百分位区间，水平由参数给定（W1–W3 用 98.33%）。差值、多颗种子的平均都在同一批索引上算。
- 最终窗口集由参数给出（一个 `scenario_id` 的集合）；Δ_W、折表、十分位切点都在这个集合上取。干跑时集合 = 全部 5,858 个。

## 6. 回报（`REPORT_CL279.md`）

只读核实的结果；A 部分的计数、特征统计与 nuPlan 核对的三个最大差；B 部分回测逐列的最大差、`act` 不同的窗口数、参数是否相同（每颗种子）；C 部分的核对结果与 STAND-IN 表；新代码与部署包的 SHA；显卡使用（本任务不需要显卡，用了就写明原因）；与规格不符之处。逐窗文件留在 241。

## 7. 测试（只做这些）

1. 折号函数：三个手算的 `scenario_id`。
2. 特征：A 部分的 nuPlan 核对（真实数据）；另用 3 个合成窗口核对列顺序与 `rep` / `all` 的行集合。
3. 回测（第 3 节）。
4. 聚合：10 个场景的手算例子（均值、零扩展、同一批索引上的差值区间）。
5. 干跑的各项核对（第 4 节）。

## 8. 停止条件

第 1–4 节写明"停"的各项；需要打开 WOMD 评估侧的场景文件或原始分片才能继续；需要改写被绑定的文件；回测不过；需要 sudo、终止或改动别人的进程、删除不是本任务创建的文件；VPN 断开后 `rasdial NEWSLAB442` 只试一次。

## 9. 不做什么

不读 WOMD 评估真值，不写读它的代码；不读 CL268 的封存目录；不训练，不前向；不碰 confirmation 与封存集；不在 nuPlan 上计算回测以外的任何量；不据回测或干跑的结果改动定义、网格或门槛；不使用工作流（workflow）skill，不派生子代理，不做多代理编排。
