1. MUST-FIX（a）「C、CG、S 各自的 `alpha`、`lam`、`tau`、`grid`。」C 无后两键（cl253_run.py 411、541–544）。改为「按种子及 outer_fold 对齐；C 比 alpha、lam；CG、S 另比 grid、tau。有限 tau 用原容差，无穷阈值按同号或对应存储标记比较。」

2. MUST-FIX（a）「格式与 nuPlan 的 `cl131` 缓存相同」会使照搬的 cache_index 打开 HEADER.json（cache_build.py 268–271）；WOMD 建缓存只写 WINDOWS.jsonl 作索引（prepare_inputs_cl250.py 165–170）。改为「直接读 WINDOWS.jsonl，逐行交给 load_window。」

3. MUST-FIX（a）「`cache_build.ego_features(s0)['ego_speed_t0_mps']`。」load_window 返回带 s0_ 前缀的键，ego_features 取无前缀键，WOMD 元数据也无 v0（cache_build.py 131–138、253–265；prepare_inputs_cl250.py 140–146）。改为「将 s0_obj_trajs、s0_obj_trajs_mask 去掉 s0_ 前缀后传入 ego_features。」

4. MUST-FIX（b）「逐窗重现 CL253 的 `PER_WINDOW` 各列。」表头含 F1/F3、投票及供体列，按派发第 7 行遇规格冲突须停。改为「按 window_id 一一对齐，仅比较规格第 1 节列出的八列。」

5. MUST-FIX（b）「核心（与数据集无关）输入：窗口表（标识、折号、是否可替换、v0）、两套特征」未指定三臂用哪套；nuPlan 用 rep、WOMD 改用 all 也能过回测。改为「两适配器均把 A 的同一特征构造接入核心；三臂仅在可替换窗用 rep 拟合、调参和出手，all 不进入三臂。」据 cl253_run.py 255–266、381。

6. MUST-FIX（b）「把折号整体置换后外折的参数选择会变」会误停：折号重命名保留每个训练集。改为「整体重命名折号后，按原场景和对应外折比较，逐窗结果及所选参数应一致。」

7. MUST-FIX（d）「十分位切点都在这个集合上取。」全体一次取点与逐折取点不同。改为「C-eval 的每个排除集 K 仅用最终集内折不在 K 的可替换窗拟合全速度 P10，空层按同一训练集回退 P3；外测 K={a}，内验 K={a,b}，训练窗 g 的残差用 K∪{g} 的修正。」据 cl253_run.py 120–122、220–244、382–393。

8. MUST-FIX（d）「聚合与区间不在核心里」遗漏调参时的聚合。cl253_run.py 394–401 和 cl245_core.py 42–52 用 U、rate 选参。改为「内层候选也调用适配器的聚合；nuPlan 用原 agg3，WOMD 在外折以外全部场景上等权算 U、rate，未出手计零；阈值网格取内层可替换窗的有限分数。」

9. MUST-FIX（d）「不出手与被排除出"可替换"的窗口按 0 计入」会抹掉不可替换窗的基线收益。改为「仅三臂相对 C-eval 的未出手增量置零；总收益保留基线，C-eval 应用于全部最终窗，C-train 应用于其中 v0≥0.5 的窗，S0 ADE 逐窗实算。」据 cl253_run.py 227–244、515–539。

10. MUST-FIX（d）「全部 5,858 个窗口当作最终窗口集」与「`cv_pred` 返回 None 的窗口在干跑里排除」给出两个分母。改为「A 表保留全部窗口；干跑先筛出 CV 有效窗，两种子共用此集，沿用原折号与 superset_index，再拟合、算 Δ_W 和重抽。」

11. MUST-FIX（d）「每层的修正取该层替身误差中位数的一半」未定种子与误差方向，合并两种子或反号均改变收益。改为「干跑在最终集 v0≥0.5 的场景上取线性十分位切点，等于切点入右层；每种子独立取 S0 Top-1 减替身 y 的逐时刻逐分量中位数×0.5，连同切点传入外表接口。」据骨架 46–49 行。

12. MUST-FIX（d）「一次性抽出 2,000 × n 的索引矩阵」未定集合行序，同一随机索引会抽到不同场景。改为「最终集按 superset_index 升序，两种子按此对齐；用指定生成器 integers(0,n,size=(2000,n))，对固定逐窗结果取线性百分位。」

13. MUST-FIX（e）「每个量的 98.33% 场景重抽区间与五种状态」会给 Δ_W 自身判状态。改为「Δ_W 只算一次作固定参照；本次可算的登记终点 W1、W3 对种子平均给 98.33% 区间及状态，其余增量作描述，干跑演示区间单独标明。」据骨架 69–77 行。

14. MUST-FIX（f）「下只许读 `formal_v1/cache/` 与 `formal_v1/phase_b_r3/ledger_*/`。」若折表写进获准的 formal_v1/cl279_port/，后续读取即越界。改为「上述限制适用于既有输入；允许读回本任务在 cl279_port/ 写出的折表、特征和干跑输出。」

15. MUST-FIX（b）「S0 摘要与 `cl253_run.py` 内部算出的逐位相同。」S0S 仅在内存（170、183 行）；重跑整个驱动会多读 dev 真值并计算排除项。改为「直接用同种子账本的 S0 traj、probs 调 cl244_core.s0_summary 作参照，与 A 表对应行逐位比。」

16. OPTIONAL（d）「折号 = int(SHA256("womd-fold-v1|" + scenario_id) 的十六进制值, 16) mod 5。」UTF-8 与 UTF-16 给出不同散列。改为「原样拼接 ID，以 UTF-8 编码，无 BOM、无换行，取完整摘要转整数后模 5。」

（c）none

Verdict CL279: sendable after MUST-FIX items
