# CL298 v0.1　一次前向对照移植到 WOMD 的执行规格（送审稿）

**验收目标**　在 CL279 的双适配器上实现 F0 的 N1–N6、S_donor、M1、M2、N6-1se。B 用 nuPlan dev 的已交付列核对九个有参照的臂；C 在两颗 WOMD 种子的同一批替身场景上跑全套，包括 N6-1se。所有 WOMD 数字、区间、状态均标 **STAND-IN，仅验证流程，无科学含义**。本稿依据尚未冻结的补充说明；待裁定项见同目录 `NOTES_FOR_REVIEWER_CL298.md`。（DISPATCH_CODEX_WRITE_SPEC_CL298.md:9–17,23,34–50；WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:72–86,137–149,158–161）

## 1　输入绑定与执行边界

`BOUND_FILES_CL298.txt` 是本规格的逐文件 SHA-256 表，整件 SHA-256 为 `f3206f07ae8bd6d4c29625fda59d4028a4a70b38d0e986db4ad8c038a626d29b`。先核验下列定义和实现的摘要，再按清单逐项核对其余依赖。表中简称对应清单的完整相对路径；同名 `config_real.json` 必须带任务号。报告、冻结记录与表头仅用于定位或核实接口，不能作为新算法。（BOUND_FILES_CL298.txt；DISPATCH_CODEX_WRITE_SPEC_CL298.md:19–37,54）

| 文件 | SHA-256 |
|---|---|
| WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md | `51b3525449b7b16414096f47327f36f8d1a9604ef62cb92d57f76d66ba9f44cf` |
| SPEC_CL279_v1_1.md | `cc7bb5639572b36140b1dd0602b940d95e26069f270a3d2dbe8988b9457556b7` |
| PROMPT_CL279_SUPPLEMENT_01.md | `496bacc29588f7a67b1d59730eb5eed2321d18f61823ad656411e0b5b2bc02c1` |
| analysis_core.py | `7f1d6e0349f81cf6af88cc50285bd141653e4ee1f1f3b572018a802ecba66267` |
| SPEC_CL259_v1_2.md | `bcb272bb945157bebbb095ee7feb0a11c653f4850b8b7ff5886b88b028016254` |
| cl259_core.py | `1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68` |
| cl259_run.py | `f3b87a557afe080549f728d010978fec9ac8da18dcf4baa017b46599265a2291` |
| DESIGN_CL290_v0_1.md | `f05eb8a57b0ba257045c33a2ee372ef220c1a2a631327452e22e4dfec3741665` |
| SPEC_CL290_PART1_v0_1.md | `5ea0a50c3c4216e4faa27fbf1ae285f44556f560849c2ccff10e49d72a2dfbb6` |
| SUPPLEMENT_01_CL290_PART1.md | `048ed675dcf4ba26cf77ffa75c65c44f138d748a3a3159391e55733d99e1e5bd` |
| cl290_run.py | `d976dac9db9a00f79f2c8bffd0ea83462b865135665481b849b3893bd67cb9ad` |
| DEFINITION_MEMO_CL253_F0.md | `08a7952389460b127dbbcc46b84dbcdf0b567b3d187305b47a3cdf404f98f2d7` |

起草阶段的两份逐窗 CSV 只验首行，CL290 报告只取 §5；限定文本的摘要和服务器原件登记摘要分列于清单。追加日志只取末三条的格式，不绑 SHA。执行 B 使用的独立参考须有交付时的整文件绑定。CL259 以 CL290 配置所列的三份 CSV 和一份 SUMMARY 为准；CL290 的三份 CSV 整件摘要由执行方在读真值前对既有交付清单核实，本稿记「待核」。来源冲突、缺失或服务器副本不符即停。（DISPATCH_CODEX_WRITE_SPEC_CL298.md:21–28；CL290 part1/code/config_real.json:22–27,67–81；REPORT_CL290_PART1.md:142,159,163–165；SUPPLEMENT_01_CL290_PART1.md:22）

## 2　A 的共同输入、排除集和数值路径

1. **适配器和行序。** 以 `analysis_core.run/score_errors` 为单入口，向同一次拟合注入窗口表、F0、已存账本、真值来源和聚合器。只在本任务新目录派生入口，原模块原样导入。现有 C、CG、S 路径继续使用 `replacement_scores`、`c_outer/cg_outer`、`grid_candidates` 和 `select_joint3`。新增臂接共享中间数组；保留原三臂各自的初始化和选择，不能把新名称直接塞进旧 `ARMS` 循环。核心不得自行打开文件。（analysis_core.py:17–19,39–47,92–138,141–165,167–209；SUPPLEMENT_01_CL290_PART1.md:15）
2. **F0 与账本。** 每种子分开。可替换 R 取 `dev.repl`（WOMD 为 `L_w≥1`）。沿用 `history_columns/assemble/ledger_summary` 的 36 列顺序，即 18 个 ctx、N/100、L/100、v0、15 个 S0 摘要。nuPlan 适配器用 `nuplan_features/nuplan_summaries/nuplan_reader` 对齐；CL259 的原始 F0 组装及取行路径为 `cl245_run.features`、`run.fit/pred`。WOMD 直接读已绑定的折、历史和两张 S0 表；`select_womd_history` 保留原索引与账本行偏移，`scenario_fold` 为 UTF-8 的 `womd-fold-v1|` 加原 scenario_id 取 SHA-256 整数模 5。（features.py:12–25,28–51；adapters.py:68–106,116–128,189–194,317–344；cl245_run.py:69–88；cl259_run.py:246–262,277–291；REPORT_CL279.md:27–36）
3. **新适配字段。** `Trajectories.from_shard` 目前交付 S0 Top-1、替换 Top-1 和行身份。为 N4 暴露本窗六个原生 S0 模态 `traj[s0][:,:30,:2]` 的 float64 与首个最大概率模态 k0；从同一分块读取并核对 Top-1。WOMD 的 xy30 已与 `full_s0[:,:30,:2]` 对齐。为供体保留或按索引取其 S0 与全部合法替换的 float64 Top-1；保留账本顺序，只在替换行选赢家。上列输入均无标签，无折排除。保持原运算的动作轴和内存布局；如需显式 s0、swap mask，取原动作行与掩码。（adapters.py:109–113,161–186,222–243,272–284；cl240_core.py:39–46；cl259_run.py:166–189,335–355；SPEC_CL279_v1_1.md:23–26）
4. **基线和残差。** 记外折 a、窗 w 的折 h；`all_keys(3)` 给五折的一、二、三元非空集。对每个 K，`elig[K]=R & (fold∉K)`。e=y₀−y（m），H(e,c)=`cl244_core.corr_gain(e,c)`（mm）。`correction_tables` 用 `build_prior` 的窗等权线性十分位切点、右侧归层和 `stratum_median` 拟合逐帧逐分量的表 T_K；P10 空层退同训练集 P3（0.5、5 m/s）。C-eval 在全部外折窗上用 T_{a}，G_c=H(e,T_{a})。双空的分歧见复审核记；保留 WOMD 的 `strict_tables=True` 停线，严禁静默填零。新接口在造表当时保留相同 `p10["strata"]` 供 N6 使用。（WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:61–74；PROMPT_CL279_SUPPLEMENT_01.md:11–13；analysis_core.py:50–66,141–159；cl243_core.py:15–26,43–61；cl244_core.py:14–25）
5. **训练、内留出、外测。** 对模型键 K，训练窗 i 的目标 `r_K[i]=e[i]−T_{resid_key(K,fold[i])}[i]`。外折 a 下预测 h 折只用 `K=model_key(a,h)={a,h}`；h=a 时退为 {a}。训练 X 和目标都限 elig[K]。外窗收益取 `Rout`，内留出收益取 `Rtr[j]=R_of[model_key(a,fold[tr[j]])][tr[j]]`。岭回归 `Ridge.predict` 使用训练列均值和总体标准差，常数列置零，目标展平 60 维；按折批量预测，在 `predicted[a,alpha][w]` 对应 CL259 的 `BASEB[('F0',alpha)][a][w]`。不为同一窗另取标签。只读取已写入的可替换下标，不使用未初始化的预测行。（cl245_core.py:17–31；analysis_core.py:69–89,143–160,167–174；cl244_core.py:59–81；cl259_run.py:231–236,254–291,506–515；DEFINITION_MEMO_CL253_F0.md:9–17）
6. **调参与兑现分开。** 每个外折分别取 `tr=flatnonzero(R & (fold!=a))`、`te=flatnonzero(R & (fold==a))`；keep 是外折之外的**全部**窗。除描述臂按下文继承参数，其他臂独立调参。内留出分数 sc、修正 c、菜单赢家 j 只由历史、账本与已按 K 拟合的量生成；把 sc、j 固定后才以受体的 r 计算实现增量 u。u 只用于内留出 U 或外折收益。不得让受体或供体的真实未来、e、r、实现收益或旧结果列进入逐窗分数、门、菜单或参数输入。允许的标签依赖只在排除目标折的表与模型拟合、原有的嵌套留出调参，以及事后的兑现。（SPEC_CL259_v1_2.md:13–18,52–57,65；cl259_core.py:1–8,157–173,213–216；cl259_run.py:343–360,506–526）
7. **网格和聚合。** α={0.1,10,10³,10⁵,10⁷}，Λ={0.1,0.2,0.3,0.5,0.7,1.0,1.5,2.0}，步长集合 B={5,10,20,30,50,75,100,150} mm，κ={0.05,0.1,0.2,0.3,0.5,0.75,1.0}。每组参数调原 `grid_candidates`，通过 CL279 的 `grid_api` 注入 `PC.grid_thresholds` 和适配器聚合。P6 用有限内留出分数，原序为 +∞、九个线性分位点（.99,.98,.95,.90,.85,.75,.65,.50,.25）、−∞、0；空集照原函数。相同数值的行保留原网格编号。仅 `isfinite(sc) & (sc>tau)` 出手。将已出手的 u 和 1 写回全长零数组，U 与 rate 在 keep 上算；nuPlan 用原 `PC.agg3`（录制内窗等权、日内录制等权、日等权），WOMD 用 `scenario_agg`。外折沿用内层选出的**数值 τ**。（cl259_core.py:20–30；cl245_core.py:42–53；analysis_core.py:158–161,167–188；stand_in.py:45–50；DEFINITION_MEMO_CL253_F0.md:17–23；cl248_core.py:42–51）

## 3　A 的逐臂定义与要移出的驱动语句

**N1–N6**　补充说明对 N1–N5 引用 CL259 原定义，对 N6 明定为主一次前向臂。下表的 g(x)=`gate_score(x)`，即 1000 × 逐帧二维模长均值；除 N6 的绝对内积门分数外，修正输入为米、步长或上限为毫米。每行共用 §2 的 K、tr、te、Rtr、Rout。新接线是从 `cl259_run.run` 提出 `fields`、`corr`、网格和逐折选择循环的 F0 分支；把闭包捕获的 BASEB、r_idx、pos_r、分层、模态和聚合器显式传入。保持索引顺序、批次维度、运算顺序、float64、原选择器，以及强制关闭时建网格**之前**置 NaN 的次序。输出 inc、act、chosen；N 臂总收益均按 `G_c + inc`。（WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:74–80,86；cl259_run.py:459–529；cl259_core.py:128–130,264–278；cl248_core.py:42–51）

| 臂 | 方向、修正与门 | 复用函数及新增接线 |
|---|---|---|
| N1 定步长 | u=r̂；c=(s/1000)u/mean‖u_t‖。方向为零禁出手，否则门分数 g(r̂)。 | 调 `step_corr`、`gate_nan`，接未经投影的预测。SPEC_CL259_v1_2.md:38,43–47；cl259_core.py:55–62,128–130；cl259_run.py:468–472,487–489 |
| N2 限幅 | c=r̂·min(1,s/g(r̂))；g(r̂)=0 禁出手，门分数 g(r̂)。 | 调 `n2_corr` 后对原预测取门分数。SPEC_CL259_v1_2.md:39,43–47；cl259_core.py:65–71；cl259_run.py:490–492 |
| N3 平滑 | 对 r̂ 的 x、y 分别在无截距 {t,t²} 基上取最小二乘拟合值 u。步长、零方向规则同 N1，门仍看原 r̂。 | 调 `n3_field` 再 `step_corr`。保留全体 r_idx 的 RHS 拼接顺序及矩阵调用。SPEC_CL259_v1_2.md:40,43–47；cl247_core.py:18；cl259_core.py:30,34–41,55–62；cl259_run.py:468–472,487–489 |
| N4 原生模态 | 把 60 维 r̂ 投影到本窗其余五个模态相对 k0 的差张成的空间，得 u。步长、零方向规则同 N1，门仍看原 r̂。 | 接 §2 的 M6、K0，依原模态序逐窗调 `n4_field`（lstsq 的 rcond=None），再 `step_corr`。SPEC_CL259_v1_2.md:41,43–47；cl259_core.py:44–62；cl259_run.py:174–178,468–472,487–489 |
| N5 纵向限幅 | d 保留 r̂ 的 x 并把 y 置零；c=d·min(λ,b/g(d))。门为 g(d)>τ，g(d)=0 禁出手。 | 调 `n5_corr` 和 `gate_nan`，接入 Λ×B 网格。SPEC_CL259_v1_2.md:50；cl259_core.py:74–81；cl259_run.py:493–499 |
| N6 主轴符号步 | 每个 K、每个 P10 层，以 elig[K] 上 r_K 的未中心化矩阵做 SVD；第一右奇异向量按 x 分量之和非负取向，缩放到逐帧模长均值 1。m_k=训练层 g(r_K) 中位数（mm）；i=⟨r̂,v_k⟩ 为展平内积。c=(κ m_k/1000) sign(i) v_k，分数为 abs(i)。无该训练层或 i=0 禁出手。 | 调 `n6_fit/n6_lookup/n6_inner/n6_corr/gate_nan`。岭回归和轴/步长共用相同 K 和训练窗，查层用该 K 的切点。保存 N6 的选中行、门控修正及对应内留出数组，供 §4 使用。WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:78；SPEC_CL259_v1_2.md:52–57；cl259_core.py:84–130；cl259_run.py:459–481,496–525 |

选择域分别为 N1–N4 的 (α,s,τ)、N5 的 (α,λ,b,τ)、N6 的 (α,κ,τ)。对全网格先取 Umax−U≤`PC.SEL_TOL_MM` 的集合。N1–N4/N6 调 `select_step`，按小 p、大 α、低 rate、小 grid 决定；p 分别存 s/κ。N5 调 `select_n5`，按小 b、小 λ、大 α、低 rate、小 grid 决定。外折只对 te 用入选修正调用 `gated(corr_gain(Rout[te],c),sc,tau)`。全长 inc 初值 0、act 初值假。（cl259_core.py:264–278；cl259_run.py:498–526；SPEC_CL259_v1_2.md:44–56）

### S_donor 的供体与菜单

nuPlan 完全复用 `run` 中的 `first_donor(stratum_p3(dev.v0),dev.day,dev.v0,list(dev.window_id),dev.repl)`。内部只取按原顺序的可替换窗，向 `donor_pools` 传整数 P3 层、整数日、`1.0+abs(float(v0))` 与原始窗口 ID。对受体 w，候选为同层、异日、键为正的其他可替换窗；将候选与 w 按 (键, ID 的 UTF-8 字节) 排序，以到 w 的秩距、小秩依次排序，最多保留 20 个，取第一个再映回全局下标。空池或不可替换为 −1。配对本身无折排除，不加同折或训练折限制。（cl259_run.py:90–106；cl259_core.py:243–255；cl240_core.py:18–19,101–118；SUPPLEMENT_01_CL290_PART1.md:16）

WOMD 把「别的 vehicle-day」换成「别的 scenario_id」。`womd_table` 已把一个场景映到唯一整数 day/rec，day_names/rec_names 保留原 ID；`first_donor` 会调用 int，故传此一一映射的整数而非场景字符串，排序仍用原 scenario_id。每个其他场景均通过异日条件，仍须同 P3 且可替换。`donor_pools` 对 day 只作不等比较，`first_donor` 只映回索引；`three_level_mean` 的单窗录制/单录制日也有定义；WOMD 的 keep 直接由 fold 产生，U/rate 走场景均值。上述调用链没有要求一日多窗。（WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:69,80,83；adapters.py:197–207,317–344；cl240_core.py:109–118；cl259_core.py:243–255；cl243_core.py:29–40；analysis_core.py:143–145,167–170；stand_in.py:45–50）

S_donor 用 **受体** w 在 K=model_key(a,h_w) 下的 λr̂ 与 **供体** d 的原始菜单。按 `prior_stack`、`pick_dhat` 原批次，调用 `dhat(Y_d,s0_d,p)`，在 sw_d 中按账本序取首个最高分 j。评分没有供体未来；兑现才调 `window_realized(Y_d,s0_d,sw_d,res5_w)`，用受体 r_K 在 `gains(Y_d,s0_d,Y_d[s0_d]−r_K[w])` 上取同一 j。不要把轨迹先平移到受体再算 ADE。只抽出 `window_scores` 的 donor 分支，不执行其他对照；空池保留 NaN 分数、无赢家、零增量、假开关。提取原 `run.base_of/s_arm/lam_keys/choose_s` 所需分支，逐折独立选 (α,λ,τ)，用 `select_s→select_joint3`（小 λ、大 α、低 rate、小 grid）。总量用 `total_with_action` 复制 G_c，只在出手处加 u。（SPEC_CL259_v1_2.md:65,69；cl259_core.py:151–173,202–206,213–216,281–284；cl243_core.py:64–75；cl240_core.py:49–61；cl259_run.py:326–330,343–360,368–405,437–445；cl245_core.py:61–65；cl253_core.py:116–121）

## 4　A 的三个描述臂

**M1**　仅在受体的 N6 已出手处，将其修正换成 κ*·(m_k/g(r̂))·r̂；g(r̂)=0 时保留门控后的 c₆，其余窗修正为零。r̂、层、m_k 取受体外折 {a} 与已选 α*；出手标志直接取 N6 的原开关，即 `actM1[te]=act6[te]`。原样提出 `cl290_run.run` 的外折块：先取 `use=on6 & (g_>0)`，保留括号、`np.where` 和除零保护；m_k、g 均为 mm，这个比值不再除以 1000。只有兑现函数接收 Rout。总量 G_c+incM1。新工作仅是由 CL279 扩展核心提供入选行、层值、预测和 c₆，不再选参。（WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:81–82；DESIGN_CL290_v0_1.md:59；SUPPLEMENT_01_CL290_PART1.md:19；cl290_run.py:456–462,689–692,777–792,802）

**M2**　同一配对 d(w)，N6 的 α*、κ*、数值 τ* 全部冻结。外折 a 的受体 w 用自己的 V、m、has（{a}），只把预测换成 `BASEB[('F0',alpha*)][a][d]`：供体属于折 h_d，这一项的模型键为 {a,h_d}，同折时为 {a}。它不是在供体自己的外折另选参数。按原 `run` 的外折块取 donor[te]，用 hasd 遮住 −1；调 `n6_inner→n6_corr→gate_nan→gated` 对新内积重判门。与 N6 的出手窗可以不同；无供体、无受体层或零内积则关。用受体 Rout 兑现，总量 G_c+incM2。新代码仅接表和移出该块，M1/M2 均只在外折算。（WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:81–83；SUPPLEMENT_01_CL290_PART1.md:19；cl290_run.py:399–414,421–437,777–803；cl259_core.py:102–130）

**N6-1se**　逐字执行「α、κ 取 N6 选出的值不变；门槛改选」。这是新增的选择器。既有 `select_step` 只选通常的 N6，没有可比较的 nuPlan 实跑列。输入仅为该外折的 N6 已选行、同一 (α*,κ*) 的原 P6 候选行和该设置的内留出零扩展增量。真实 nuPlan B 入口须显式略过此臂的选择、预测与报告；以下日级定义只用于合成手算或接口。（WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:84,159；DISPATCH_CODEX_WRITE_SPEC_CL298.md:17,44；cl259_core.py:264–273；cl259_run.py:508–525）

1. U* 直接取 N6 的 `ch['U']`，τ* 取 `ch['tau']`。保留 `cl290_run.run` 已有的 `ci,sci=corr(...,ptr)`、`gii,gai=gated(corr_gain(Rtr,ci),sci,tau*)`；在全长零数组 z 上赋 `z[tr]=gii`，然后只看 keep。不可替换、强制关和门未过都保留 0。用这个直接增量避免从“总量减基线”二次相减。不用外折 inc6/Rout，不取被选择窗子集，不把候选 U 的离散度当 SE。（cl290_run.py:443–470；cl245_core.py:42–53；cl248_core.py:47–51；WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:84）
2. WOMD 在 keep 的**全部场景**上每场景取一个 z。nuPlan 形式上先取每段 recording 内全部保留窗 z 的均值，再在同一 vehicle-day 内等录制均值，按原三级聚合取逐日向量（也可按日掩码调用已绑定 `PC.agg3`）；两者均包含全零单位，空单位不计。令 D 为单位数，SE=std(z_unit,ddof=1)/√D。D<2 时样本 SE 无定义，保留单位数与「待核」，停报该项，不生成阈值或状态；草稿没有规定退回 N6 或令 SE 为零。运行前若会遇到此情形须先裁定。（DEFINITION_MEMO_CL253_F0.md:17,49–51；PROMPT_CL279_SUPPLEMENT_01.md:13；stand_in.py:45–50；DISPATCH_CODEX_WRITE_SPEC_CL298.md:44,49；WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:84）
3. 取同一 (α*,κ*) 的原 12 行（含 +∞ 全关），严格按 `U >= U* - SE` 过滤，从中按 (rate,grid) 字典序取最小；不另加 SEL_TOL_MM，不改 U* 为网格全局最大，不重求分位数。沿用新选中的数值 τ 于外折 te，对同一 c、sc 调 `gated(corr_gain(Rout[te],c),sc,tau)`，其他窗 inc=0，总量 G_c+inc。新阈值只来自内留出，同窗外折标签只可用于兑现。（WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:77–78,84,86；cl245_core.py:42–53；cl259_run.py:512–525；cl290_run.py:449–465）

## 5　B 的独立参照与通过判据

种子 20261006、20261007、20261008 分别跑；适配器沿用 nuPlan 的原日、录制、折、速度和可替换窗。对每颗种子分别用 `window_id` 与 dev 一一对齐，拒绝重复、漏行、多行，核对 `fold`、`replaceable` 两列的整数值。表头只在起草时读过第一颗的第一行；其余种子必须在授权的 B 中核验。引用的“259 首行”和“290 首行”分别指清单限定视图中两个不同目录的同名 CSV。（backtest.py:33–42,97–123；cl290_run.py:110–126；CL259 code/config_real.json:109–125；DISPATCH_CODEX_WRITE_SPEC_CL298.md:14,25–26,42）

| B 臂 | 独立逐窗 CSV | 收益列（float64） | 出手列（整数） | 对齐 outer_fold 的 chosen |
|---|---|---|---|---|
| N1 | CL259 | `total\|N1\|F0` | `act\|N1\|F0` | `N1\|F0`，p=s |
| N2 | CL259 | `total\|N2\|F0` | `act\|N2\|F0` | `N2\|F0`，p=s |
| N3 | CL259 | `total\|N3\|F0` | `act\|N3\|F0` | `N3\|F0`，p=s |
| N4 | CL259 | `total\|N4\|F0` | `act\|N4\|F0` | `N4\|F0`，p=s |
| N5 | CL259 | `total\|N5\|F0` | `act\|N5\|F0` | `N5\|F0`，lam、b |
| N6 | CL259 | `total\|N6\|F0` | `act\|N6\|F0` | `N6\|F0`，p=κ |
| S_donor | CL259 | `total\|Sdonor\|F0` | `act\|Sdonor\|F0` | `Sdonor\|F0`，lam |
| M1 | CL290 | `total\|M1` | `act\|M1` | 继承同折 N6，无独立 chosen |
| M2 | CL290 | `total\|M2` | `act\|M2` | 继承同折 N6，无独立 chosen |

表源：CL259 `results/real/out/PER_WINDOW_s20261006.csv:1`，`cl259_run.py:437–445,498–536,555,641–656`；CL290 `part1/results/real/out/PER_WINDOW_s20261006.csv:1`，`cl290_run.py:461–473,777–805,807–822,840,909–924`。CL259 里的 `N*|F0|score`、`S_donor|donor_dev_index` 均不能代替总收益或 act。M1、M2 两对列都已实际写出；不用聚合值代替逐窗验收。（同两份 CSV:1；DISPATCH_CODEX_WRITE_SPEC_CL298.md:42）

- 收益列要求 shape 一致、全为有限值，并且 `numpy.array_equal` 在两边解析为 float64 后为真；开关只准 0/1，按整数全列 `array_equal`。每种子、每列分别判定，不许容差、四舍五入、文本比较或按种子平均抵消。数值相等而零的符号位不同不构成失败；需要定位时复用 `first_diff/bits_differ_equal_value`。CL279 的对齐和访问方式适用，其旧收益容差 1e−6 和有限 τ 容差 1e−9 不适用于 CL298。CL279 报告确有小的非零差，不能据其通过推断本次精确复现。（DISPATCH_CODEX_WRITE_SPEC_CL298.md:34,42；SUPPLEMENT_01_CL290_PART1.md:13–15；cl290_core.py:97–114；backtest.py:45–93；REPORT_CL279.md:38–48）
- 从 CL259 `SUMMARY.json → results.per_fold[str(seed)][arm]` 按唯一 `outer_fold` 对齐全部五折；比完整 `chosen` 键集及逐值，不只比 (α,p/λ/b,grid,τ)，还比随行写入的 T、U、rate、acted、S_size。先剥除临时键，按 `strip/from_json_num/same_choice` 的既有表示恢复 `"inf"`、`"-inf"`；有限 τ、±∞ 的符号、网格号均须精确一致。M1/M2 用已经对过的 N6 选择；其继承值可直接核对 CL290 同折 `N6|F0` 的 chosen，无 M1/M2 的独立参数表。B 运行不以参考值初始化预测或选择。（cl245_core.py:45–53；cl259_run.py:383–392,437–444,512–526,555,641–642；cl290_core.py:117–137；cl244_run.py:51–64；cl290_run.py:110–126,461–484,780–800；SUPPLEMENT_01_CL290_PART1.md:14）
- 全部通过才报告 B 通过。任一不等即停，报告种子、臂、列/键、首个窗或折、差数及必要差值，不生成新科学量，不启动第二次真值运行；比较中断也要补访问记录。保持 CL259 相同特征值、预测分组、线性代数环境、运算顺序。冻结前在无标签数据上排查数值路径。旧 `backtest.compare` 的容差和 `run.add_arm` 的科学汇总不能一并移入。（DISPATCH_CODEX_WRITE_SPEC_CL298.md:14,34,41,47–50；cl259_run.py:254–291,417–424；CODE_FREEZE_CL290_PART1.md:24,38；SUPPLEMENT_01_CL290_PART1.md:28）

## 6　C 的 STAND-IN 输入、终点与读法

只用绑定的未来清零缓存、CL279 折和 F0 表、两颗种子 20261006/20261007 的 xy30 账本。输入严格通过 `WomdCache/WomdLedger` 的索引、路径与 SHA 核对；依 `stand_in_truth` 用最后两个有效 ego 历史点做 CV。以 `PCG64(SeedSequence([20261118,279,superset_index]))` 依次抽 A、B、C，零均值正态，标准差依次 0.4、0.15、0.3。t=1…30 除以 10；替身未来为 CV+(A t+0.5 B t², 0.5 C t²)。两种子共用；CV 无效排除并计数；按原 superset_index 升序对齐，保留原折号。这里不做真实未来掩码资格过滤，不打开转换场景、原始分片、真实训练表或封存目录，也不编写 WOMD 评估标签读取器。（stand_in.py:78–91,111–130,169–189；cl247_core.py:74–85；adapters.py:25–32,197–243,327–344；SPEC_CL279_v1_1.md:15,75–85,109–111；DISPATCH_CODEX_WRITE_SPEC_CL298.md:15）

外部 C-train 接口复用 `synthetic_table/CorrectionTable`。在最终集 v0≥0.5 的窗上按九个十分位切点划层；每颗种子计算层内 e_standin 的逐帧逐分量中位数乘 0.5，给该层作外部校正；低速窗校正为零。它只为 C-train 流程提供替身，不得流入任何选择门、岭回归或 N6 拟合。C-eval 用 §2 的折外表。场景逐一对齐后构造下表数组，在同一场景上先配对再聚合。（stand_in.py:94–101,123–148；analysis_core.py:22–36,151–155；WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:61–70,94–99）

| 终点 | 角色 | 每个种子每个场景进入重抽的量 |
|---|---|---|
| W1 | 次要 | S(F0) − C-eval。沿 CL279 取 S 的已兑现、零扩展增量。 |
| W2 | 关键次要 | S(F0) 总收益 − N6 总收益。 |
| W3 | 次要 | C-train − S0。取该种子合成外表的 `external_gain`。 |
| W4 | 主正面 | N6 − C-eval。取相对 G_c 的 N6 增量。 |

终点来源：WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:90–106；DISPATCH_CODEX_WRITE_SPEC_CL298.md:46；stand_in.py:125–137；cl259_run.py:519–526。全臂输出覆盖 §2–4 的总收益、相对 C-eval 的增量、出手标志与相应选中参数；保留 CL279 的 C/CG/S 和 C-eval−C-train 描述项。描述配对额外仅有 N6−M1、M2−C-eval、N6-1se−N6；各给点值与带，不分甲–戊。复审须确认描述带水平，不能将旧默认或四终点的水平自动赋给描述带。（WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:68,80–85,91–92,107；stand_in.py:131–148,155–166；DISPATCH_CODEX_WRITE_SPEC_CL298.md:15,50）

共用一次 `Generator(PCG64(20261115)).integers(0,n,size=(2000,n))`。每次有放回抽 n 个场景，同一索引用于各种子和每个配对差。每场景先取两种子平均，随后对这个向量重抽；各种子点值和带仅作描述。继续调用 `estimate` 对重抽均值取 `np.quantile(...,method="linear")`；**W1–W4 明传 level=0.9875**（两端 0.00625、0.99375），保持函数原有 `edge=(1-level)/2` 运算。固定 Δ_W=0.01×两种子同场景 S0 Top-1 ADE 平均值的场景均值，不随重抽重估；不重拟合或重选门。不要调用 CL279 仅列 W1/W3 的旧常量作为本任务终点表。（stand_in.py:28–31,45–57,155–166,238–246；WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:20,38,90–99）

只在两种子平均的四个终点上调用 `cl253_core.state(point,low,high,Δ_W)`。low>0 时，point≥Δ_W 为甲，其余按 high≥Δ_W 为乙、high<Δ_W 为丙；low≤0 时按 high<Δ_W 为丁、否则戊。缺失无法判定，不能发“通过”的数值表。按草稿，W4/W1/W3 为甲、丙或丁、乙或戊依次对应草稿所指主张成立、未达、不确定；W2 的这些分支依次对应 S 对 N6 有 ≥Δ_W 的优势、一次前向能到与 S 相差不到 Δ_W、其余不确定，仅限这两个策略。N6−M1 带下端>0 倾向层轴、上端<0 倾向完整方向、含零未分出；M2−C-eval 带上端<0 对应用别窗预测亏损、下端>0 对应有层级修正、含零无从判断；N6-1se−N6 只给点值与带。此处仅规定字段与分支，干跑报告不得从替身数据写科学结论。（cl253_core.py:193–201；stand_in.py:162–166；WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:101–107；DISPATCH_CODEX_WRITE_SPEC_CL298.md:15,46,50）

## 7　测试与验收（封闭清单）

1. **已有代码的无真值核对。** 沿用 CL279 已绑定的折、特征、S0 和表的核对；重用其已有记录与输入 SHA，凡本次扩展触及的入口才重跑相应旧核对。对 N1–N6 调用 CL259 已有的步长、限幅、基投影、零场、分层主轴例；S_donor 只取其「供体为自己」的合成恒等式，对 S(F0) 的分数、首个赢家、兑现增量及门后开关/总收益求同，测试钩子仅在合成输入有效。这些核对及 B 同一组有参照臂的合成预演都在读真值前做，比较对象来自原冻结语句与独立的合成输入。M1/M2 对照原外折块，不重做 CL290 的 T1/T2 测试。不得为了测试调用旧驱动上指向真实标签的 dry 配置。（prepare_womd.py:15–53；adapters.py:68–90,116–128,168–186；REPORT_CL279.md:13–15,27–36；CL259 code/tests/test_cl259.py:42–141,143–170；CODE_FREEZE_CL259.md:26–36；cl290_run.py:777–803；SUPPLEMENT_01_CL290_PART1.md:15,28）
2. **N6-1se 手算和有条件恒等式。** 以下数字是本规格按草稿专门构造的测试输入，独立于任何实测值。固定 α*、κ*，四个等权内留出单位各一窗，sc 依次 1、2、3、4，过门后可兑现的增量依次 0、0、0、4 mm。标准 P6 中，能只放行末窗的多行 U=1、rate=1/4；N6 在此组中取 rate 最低、再取最小 grid 的行（九个分位点中最早的 .99 行）。已选逐单位增量 (0,0,0,4)，均值 1、样本方差 4、SE=2/√4=1。故界为 0，+∞ 全关行恰在界上，U=0、rate=0，N6-1se 选它。把 SE **仅在此合成核对中**置 0，有资格的行须 U≥1；在最小 rate 的并列中仍取原 N6 的网格号、数值门槛。一般恒等式只要求：当 N6 的 τ* 在 U* 并列设定中已有最低出手率，并按同一最小网格号规则消解同率时，SE=0 选回 τ*。不能把“同率”扩大成“任意一个网格号”，也不能要求在真 nuPlan 上跑一次予以印证。（DISPATCH_CODEX_WRITE_SPEC_CL298.md:17,44；WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:84；cl259_core.py:264–273；cl245_core.py:42–53；DEFINITION_MEMO_CL253_F0.md:23）
3. **B 的逐种子回测。** 仅 §5 的窗口身份、九对收益/开关和已有 chosen；每一列、每一折都要通过。真值读数按 §8 对账。本项不含 N6-1se。（DISPATCH_CODEX_WRITE_SPEC_CL298.md:14,17,34,42,47）
4. **C 的场景聚合和完整干跑。** 沿用 `check_aggregation` 的十场景手算（零扩展、同索引配对带）；每颗种子及平均按 §6。沿用 `run_seed/attempt/main/compare_relabel` 的闭合核对：各臂只在可替换窗出手、关闭时增量零、C-train 低速修正零；已要求的逐窗量与带有限，合法无穷阈值用既有标记；逐窗直接均值与适配器相差≤1e−9 mm。两次**替身**运行的确定性输出逐字节相同，按 [2,4,1,0,3] 重命名折号后，按原场景与对应外折对齐的逐窗量与选参相同。这里的重复绝不重复 B 的真值访问。四个终点、描述配对和文件标记齐全才可报告 C 完整。（stand_in.py:60–75,139–152,169–190,194–234；SPEC_CL279_v1_1.md:79–85,97–103；DISPATCH_CODEX_WRITE_SPEC_CL298.md:15,46,50）

## 8　真值前的预算、冻结与一次 B 访问

**先做不需标签的工作。** 只读核实运行环境、输入身份、已有交付清单、存储位置和绑定。nuPlan 计时用 `cl290_run.load_dev_only` 取得 Dev，结合历史与账本，用合成真值；不得调用 `R244.load_env`（它会打开标签表）、`H5Truth`、评分解锁或读真实参考行来计时。可用 CL259 合成轨迹公式作为 nuPlan 计时替身；WOMD 的唯一替身按 §6。先完成 §7 的无真值项，确认新代码、配置、环境（含 NumPy/BLAS、线程设置）、输入/参照绑定和合成检查，写冻结记录。已交付参考可对文件作整件摘要核实，记录结果列实际查看范围。旧 CL279、CL259 或 CL290 的运行时间不是 CL298 估计值。（cl290_run.py:103–107,246–267；cl244_run.py:67–82；cl259_run.py:190–199；CODE_FREEZE_CL290_PART1.md:51–67；REPORT_CL290_PART1.md:128–138；DISPATCH_CODEX_WRITE_SPEC_CL298.md:47–49）

**预算算法。** 冻结前按实际无标签窗口/折/种子数、可替换数、各自与首供体菜单行数计数。对受体 w，用 O_w=14L_w，有 d 时 D_w=14L_d，否则 0；每个外折、α、λ 的 S/S_donor 对应 O_w/D_w 个替换行分数。按实际读入的动作行、批次、N1–N6 网格、SVD/岭拟合、两颗替身运行及其复跑折号核对分别估时，不套用 16 供体或 T1/T2 的乘数。用一颗种子一外折的合成计时区分固定读盘、可随折数/先验数增长的部分；按实际待跑规模外推，列 B、C 和全任务预计墙钟与峰值 RSS（含并行工作进程与重抽矩阵），说明共享内存计法。具体计数、机器负载、时间、RSS 均待核。估计墙钟超过 **8 小时**或 RSS 超过 **12 GB**，即停报、不启真值；运行中触线安全停止本任务，保留记录。不得自行减窗、减种子、换算法/并行实现或改网格以压线。（DISPATCH_CODEX_WRITE_SPEC_CL298.md:48–50；SUPPLEMENT_01_CL290_PART1.md:21；cl240_core.py:15；cl259_run.py:133–136,394–400,498–518；cl290_run.py:235–267；stand_in.py:155–161,216–227）

**访问记录。** 在本机 `cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md` 的现有末尾追加**一条** CL298 B 的预访问记录。追加当时重查末项、顺延编号，并发时核对本条只有一份。用途限回测；列执行方、已授权范围、规格和冻结件 SHA、原数据/账本/参考/解锁路径及用途、预期实例数和逐种子窗口数。先完成预记再打开真实参考数据行、标签表或 H5；运行后向同一条补记实际起止和时区、逐种子 gate、实例数、get 次数、退出/失败点、写入文件和谁查看何物。服务器放本条的未编号副本供开门，移出 `NuPlanTruth.__init__` 中写死的 CL279 条目文件名；用配置传本任务副本，保留独占创建的每种子启动标记。日志动态追加，不以其旧 SHA 或旧编号开门。（DISPATCH_CODEX_WRITE_SPEC_CL298.md:28,47；DEV_TRUTH_ACCESS_LOG.md 末三条，尤见其预记与补记；adapters.py:131–158；backtest.py:128–144；SPEC_CL290_PART1_v0_1.md:201–207）

**真实读取。** B 单次运行，原三份 dev/scoring 解锁；对每种子先 `check_split("dev","scoring",unlock)`，核实通过及绑定，随后**只构造一个** `SC.H5Truth("dev",cfg["h5"],cfg["cache"],"scoring",unlock)`。每个 dev ego 的 window_id **只调一次 get**，要求前 30 帧 mask 全真，取 float64 xy；在同一遍生成 y₀−y，后续所有臂从共享内存兑现和回测，第二次账本访问也不得另读真值。按原 Dev 预期每种子 2,915 窗，实际逐种子和合计必须对账；用 finally 记数、关闭文件、补记中断。CL259 配置原 H5 为 `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5`；若沿用 B 的 `load_env` 原路径，则已解锁的标签表只为原环境服务，不把其 D 或任何参考量送进新臂。禁止读取其他 split、非 ego 或 WOMD 评估真值，禁止失败后改码再读。（CL259 code/config_real.json:16,28–53,86–89,107–130；adapters.py:131–158；analysis_core.py:128–138；backtest.py:97–105,128–144；cl244_run.py:67–82；REPORT_CL279.md:36,48；REPORT_CL290_PART1.md:142–145；DISPATCH_CODEX_WRITE_SPEC_CL298.md:14–17,47–49）

## 9　服务器写入与执行交付

只连 241，使用密钥 SSH 加 `-o BatchMode=yes`；连接后第一条服务器命令为 `nvidia-smi`。VPN 需要时 `rasdial NEWSLAB442` 只试一次。仅用 CPU，长作业脱离 SSH 以 `nice -n 19` 执行。禁止 sudo、删除任何已有服务器文件、终止或更改他人进程（特别是 `nvidia-cuda-mps-server`）。在 `/home/thsxw/cl131/` 下新建 CL298 专属目录，实际名称开工核实后记入冻结记录；若已存在不得覆盖。部署副本、标准输出/错、临时文件、字节码、日志、测试、B 核对和 C 输出只写此目录。`/mnt/evo` 及旧任务目录只读；尤其须给 `attempt` 独立输出目录，不能直接运行向原 CL279 特征目录建子目录的旧 `stand_in.main`。路径、权限、输入或定义有疑即停报。不使用 workflow skill、子代理或多代理编排。（DISPATCH_CODEX_WRITE_SPEC_CL298.md:41,47–50；SPEC_CL290_PART1_v0_1.md:209–213；stand_in.py:169–190,216–218,238–246；prepare_womd.py:61–67）

| 交付 | 内容与位置 |
|---|---|
| 执行包及冻结记录 | 交新入口、适配器/核心扩展、配置、闭集测试、所复用函数的源与行号、逐件 SHA、实测预算及停止决定。服务器写入清单列实际绝对路径。冻结后只用绑定版本。（DISPATCH_CODEX_WRITE_SPEC_CL298.md:34,41,48–50；SPEC_CL290_PART1_v0_1.md:201–217） |
| B 核对与访问记录 | 给每颗种子每列的相等结论及差异定位、每折 chosen 核对、读数与 gate；只交核对和访问事实，无新 dev 科学统计。真实逐窗量留服务器；旧参考只读。失败只写核对/审计，不出结果。真值坐标、逐帧 e/r、可反推它们的缓存，以及窗数≤4 的组分位数，任何文件、日志、临时输出或异常转储均不得写。（DISPATCH_CODEX_WRITE_SPEC_CL298.md:14,34,47；SPEC_CL279_v1_1.md:93–95；SPEC_CL290_PART1_v0_1.md:201–207；cl290_run.py:946–949） |
| C 输出 | 服务器保存逐种子逐窗标量、逐折参数、汇总与核对；文件名、CSV 列名、JSON 外层、日志及报告表均带 `STAND-IN`。报告含固定 Δ_W、四个终点的逐种子和平均点/带、平均状态、规定的描述配对和核对结论；用“流程验证，无科学含义”标明。无原始轨迹、无逐帧误差。（stand_in.py:28–41,131–138,155–166,175–190,228–234；DISPATCH_CODEX_WRITE_SPEC_CL298.md:15,46–50） |
| 本机交付 | 在任务目录交执行代码与配置、冻结记录、测试/回测核对记录、含 STAND-IN 表的执行报告、实际写入及产物 SHA-256 清单，并在唯一访问条目补记。报告列待核项、失败位置或完整通过的依据；执行回复给出报告路径及 SHA。现在这份规格包的四件文件与未来的执行交付分开留存。（DISPATCH_CODEX_WRITE_SPEC_CL298.md:30–37,47–55；SPEC_CL279_v1_1.md:93–95；SPEC_CL290_PART1_v0_1.md:215–217） |
