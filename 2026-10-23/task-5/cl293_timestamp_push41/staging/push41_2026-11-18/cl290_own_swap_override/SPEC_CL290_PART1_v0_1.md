# CL290 第 1 部分执行规格 v0.1

## 1. 文件绑定

根目录为 `D:\Codex\2026-10-23\task-5\`。按下表与 `BOUND_FILES_CL290_PART1.txt` 校验原始字节。下文用文件名引用表中的唯一路径。报告的整文件摘要取自设计，正文取材限第 5 节。旧测试仅供参照。访问日志按追加记录使用，不固定摘要。（DISPATCH_CODEX_WRITE_SPEC_CL290_PART1.md:11–26；DESIGN_CL290_v0_1.md:7；CODE_FREEZE_CL259.md:7–23）

| 相对路径 | SHA-256 |
|---|---|
| `cl290_own_swap_override/DISPATCH_CODEX_WRITE_SPEC_CL290_PART1.md` | `a51ca02c70b877bf4f45017eca8da91769d41fe826c8c740e1a6f42c7bd5aa0e` |
| `cl290_own_swap_override/DESIGN_CL290_v0_1.md` | `f05eb8a57b0ba257045c33a2ee372ef220c1a2a631327452e22e4dfec3741665` |
| `cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md` | `bcb272bb945157bebbb095ee7feb0a11c653f4850b8b7ff5886b88b028016254` |
| `cl259_direction_prior_selection_controls/PROMPT_CL259_v1_2.md` | `c37bf5b62f0b30060d8b5fc66dfa17759f01a5f6126401b420c0ed9cd8bf1145` |
| `cl259_direction_prior_selection_controls/CODE_FREEZE_CL259.md` | `e6cfbd9bad1329f9ea07665b65f5ec4f3986f9256f7b0d081638ad36ef6129a2` |
| `cl259_direction_prior_selection_controls/REPORT_CL259.md` | `0704f6c6d00fc6920986f97abd2e89a294503786270033a348566a30b95cfb37` |
| `cl282_codex_definition_memo_cl253/DEFINITION_MEMO_CL253_F0.md` | `08a7952389460b127dbbcc46b84dbcdf0b567b3d187305b47a3cdf404f98f2d7` |
| `cl259_direction_prior_selection_controls/code/cl240_core.py` | `00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40` |
| `cl259_direction_prior_selection_controls/code/cl240_run.py` | `59f038e09a86734fa70638f65eb3e9c5f9a0aa9003f74d1f13db55ddc20e10ad` |
| `cl259_direction_prior_selection_controls/code/cl243_core.py` | `5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8` |
| `cl259_direction_prior_selection_controls/code/cl244_core.py` | `97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c` |
| `cl259_direction_prior_selection_controls/code/cl244_run.py` | `667a4efa702d9881910ef8a16e8c8def8113cd775e458ce90f3556516bef1702` |
| `cl259_direction_prior_selection_controls/code/cl245_core.py` | `d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb` |
| `cl259_direction_prior_selection_controls/code/cl245_run.py` | `8619be90f12af7eee460009605e424b8761cacce2ed049e4eb45ffbe9be2b096` |
| `cl259_direction_prior_selection_controls/code/cl247_core.py` | `4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db` |
| `cl259_direction_prior_selection_controls/code/cl248_core.py` | `2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de` |
| `cl259_direction_prior_selection_controls/code/cl248_run.py` | `c599b5e18785f7e8388db6fb60b10148c2ea14ff4f5ceaf46cd8f209a011c4c9` |
| `cl259_direction_prior_selection_controls/code/cl253_core.py` | `e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2` |
| `cl259_direction_prior_selection_controls/code/cl253_run.py` | `d3890adef2f7920abf4160db68b0e9a3bf1f93316ce10233e5ca29b55490205f` |
| `cl259_direction_prior_selection_controls/code/cl259_core.py` | `1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68` |
| `cl259_direction_prior_selection_controls/code/cl259_run.py` | `f3b87a557afe080549f728d010978fec9ac8da18dcf4baa017b46599265a2291` |
| `cl259_direction_prior_selection_controls/code/config_dry.json` | `a7f0f5ee3ce77653f058e90238a4403d45e9c5688b300531df42c48ea3253659` |
| `cl259_direction_prior_selection_controls/code/config_real.json` | `392e105247e283c58a3c09c1e4d751c734b2155f8ff94ace5ded801941f2b4bd` |
| `cl259_direction_prior_selection_controls/code/tests/test_cl259.py` | `01e4e1f2a2f42f27933e9c16e5ab393e9047c4593d50c0633a189ef1e1bf3798` |

运行时依赖沿用配置的 `files`、`tools_sha256`、特征表、账本和解锁文件。真跑原样调用 `cl244_run.load_env` 及其 SHA 校验，保留工具包校验。实跑/替身配置是模板，CL290 新配置另存，只读旧件。CL259 自己的逐窗参照与逐折选择需单独定位，其完整摘要在本次可读资料中待核，不能把配置里的 CL253 摘要当作 CL259 的。（config_real.json:2–29,30–105,107–130；config_dry.json:22–32,69–108,129–133；cl244_run.py:67–82；cl259_run.py:76–88,123–131；REPORT_CL259.md:497–503,518–520）

## 2. 被估量、单位与排除集

在 AutoBot 的 nuPlan dev 上，比较允许本窗替换覆盖的策略与一次前向策略。收益为 Top-1 ADE 的减少量（mm），三级零扩展日等权。所比较的是两种构造策略。一次前向策略仍可改进会使这个差偏高，本窗输出尚有其他用法会使它偏低。本次是开发集事后分析。三个系统分别按各自种子建模，只有三系统平均参与主判定。（DESIGN_CL290_v0_1.md:3–5,9–15,64–67；config_real.json:109–125）

- 窗口按 `dev.window_id` 排序对齐。令 `w` 为全 dev 下标，`b=fold[w]`，`a` 为外折，`r_idx=flatnonzero(dev.repl)`。以 `J=model_key(a,b)` 记排除集，字母 K 留给供体个数。`allowed[J]` 排除 J 中各折的全窗，`elig[J]=allowed[J] & repl`。中位数表用五折的一至三元非空键，岭回归和 N6 层参数只用一、二元键。（cl259_run.py:38,90–106；cl245_core.py:14–31；DEFINITION_MEMO_CL253_F0.md:5,11）
- `y0` 是 S0 首行、存储概率首个最大模态前 30 帧的 xy，轨迹为 float64，单位 m。令 `e=y0−y`，`g(x)=1000·mean_t ‖x_t‖₂`。原样调用 `top1_xy`、`gate_score`、`corr_gain(r,c)`。最后一项为把当前误差 r 改成 r−c 后的收益。实现时保留各原函数的浮点运算次序。（cl240_core.py:15–17,39–61；cl248_core.py:42–44；cl244_core.py:14–19；cl259_run.py:166–172,190–199）
- 原样沿用 `run` 中的 `build_prior`、`stratum_median`、`MED` 与 `R_of` 代码段。每个 J 在 elig[J] 上以等窗权 v0 的九个线性十分位数切 P10，等值归右。按层对 e 逐帧逐分量取中位数，空层退回同一 elig 的 P3；P3 也空时无进一步回退。训练窗 h 用 `R_of[J][h]=e_h−MED[resid_key(J,fold[h])][h]`。对留出窗 w，`ŷ_c=y0−MED[J][w]`、`r=R_of[J][w]`、`G_c^a(w)=corr_gain(e_w,MED[J][w])`。外折 b=a 时分别就是驱动的 `Rout[w]` 和 `Gc[w]`。所有不可替换窗均保留这一基线。（cl243_core.py:15–26,43–61；cl244_core.py:14–25；cl245_core.py:24–31；cl259_run.py:211–236；DEFINITION_MEMO_CL253_F0.md:7–15；DESIGN_CL290_v0_1.md:15）
- F0 原样调用 `cl245_run.features` 取 `Xb['rep']`，由已存 ctx、N/100、L/100、v0、S0 概率和轨迹摘要构成。岭回归原样调用 `cl244_core.Ridge.predict` 及构造器，训练输入、标准化、60 维目标均取相同 elig[J]。直接复用 `cl259_run.run` 内 `fit/pred` 及填充 `BASEB[('F0',α)][a][w]` 的语句。它已按窗的折选择了排除 J 的模型。外折和内层留出均从这个数组取 r̂，无需另拟一套。（cl245_run.py:69–88；cl244_core.py:46–81；cl259_run.py:246–262,268–292；DEFINITION_MEMO_CL253_F0.md:13–17）
- 菜单、先验、N6 修正、候选分数、最大者身份、生效标志及预测轨迹只接收账本与特征、窗口结构和已拟合参数。实现收益另设评估入口，只在动作已经选定后取目标窗残差。训练用残差、内层总收益选择参数、外层评估分别按上面的排除集取数；标签表只供原环境/核对。（cl259_core.py:3–8,157–173,213–216；cl259_run.py:340–360,506–522；REPORT_CL259.md:485–491；DISPATCH_CODEX_WRITE_SPEC_CL290_PART1.md:30–33）

## 3. 真跑第一步：设计第 4 节的逐窗回归

先按系统、全体 window_id 及顺序读**独立**的 CL259 参照。服务器只读位置据 `REPORT_CL259.md:499–503` 为 `/home/thsxw/cl131/cl259_dirprior/real/out/`，文件名据 `cl259_run.py:645–656` 为 `PER_WINDOW_s{system}.csv`。种子见 `config_real.json:109–125`。只需原列及 `SUMMARY.json` 中对应的 `results.per_fold[system][arm][a].chosen`。后者的结构据 `cl259_run.py:389–392,429–444,524–526,554–555,636–645`。读取真实参照纳入同一次访问记录。无舍入、无增益容差。CSV 的整数按整数读，浮点按原写出的 repr 还原；有限 float64 的逐位核对包含符号位。错行、缺应有列或缺独立参照即停。（DESIGN_CL290_v0_1.md:87–89；cl259_run.py:123–131,648–656）

| 重算对象 | 对旧 CSV 的总收益列 | 对旧 CSV 的出手列 |
|---|---|---|
| 修正基线 | `total\|baseline` | **没有此列，待审** |
| N6(F0) | `total\|N6\|F0` | `act\|N6\|F0` |
| S(F0) | `total\|S\|F0` | `act\|S\|F0` |
| S_donor(F0) | `total\|Sdonor\|F0` | `act\|Sdonor\|F0` |

列名按实际拼接规则，表格中的竖线均为普通字符。基线进入 TOT 而未进入 ACT，不能声称做过第八列独立核对。草案建议标为「基线是逐窗参照，无独立出手列」并核对其全窗总收益；若设计坚持独立核对标志，须提供独立来源或由审查方修订设计。在此问题裁定前不启动真跑。S 与 Sdonor 用绑定的 `s_arm/lam_keys` 代码段、`select_joint3` / `select_s`、`total_with_action` 原样重算，N6 依第 4 节。不能把参照列抄作重算值。（cl259_run.py:318,368–406,415–444,500–535；cl259_core.py:281–284；DESIGN_CL290_v0_1.md:89）

其余逐窗恒等式在同一回归门中核对。只有比较所必需的中间量可先在内存中产生。（DESIGN_CL290_v0_1.md:51–55,87–89；REPORT_CL259.md:429–431）

1. 冻结旧 S_donor 的 (α,λ,数值 τ)，在 D₁ 上单用模式 c；冻结旧 S 的相应参数，在 O 上单用模式 c。两次均以 ŷ_c 为未生效回退，逐窗比较生效标志与总收益到各自旧臂，含空池与不可替换窗。（DESIGN_CL290_v0_1.md:46–52,89；cl259_run.py:373–392,404–406,434–444）
2. T1 库阶段全关（τ=+∞）逐窗复现 N6；T2 本窗阶段全关逐窗复现**实际选定的** T1。比较返回的预测、继承的最终动作标志及总收益；新阶段自身生效掩码应全假。先通过三个系统的旧列、两个单用 c 核对及 T1 全关，再在内存中选出供最后一项使用的 T1。立即核对 T2 全关，全部通过才做 T2 搜索、汇总和发布。只持有续算必需的内存状态，同一窗不重开真值。（DESIGN_CL290_v0_1.md:51–55,87–89,104；cl245_core.py:56–65；cl259_run.py:636–656）
3. 任一不一致即停，只记失败系统、核对项与定位信息，所有新统计量均不写。沿用旧失败出口 `RegressionStop` 的做法；不得以误差阈值或事后选参消除差异。（DESIGN_CL290_v0_1.md:89；cl259_run.py:660–678；PROMPT_CL259_v1_2.md:30–33）

## 4. 逐折冻结 N6 的修正 c₆

每个 (系统,a) 在 F0 上原样调用 CL259 的选择路径。具体为 `n6_fit(R_of[J][elig[J]],pri10[J]['strata'][elig[J]])`，每个单/双元键 J 拟合一次，与 α 无关。在各 P10 层对未中心化的训练残差作 SVD，第一右奇异向量按 x 分量之和定号，按每帧范数的均值归一。mₖ 为训练残差 g 的中位数（mm）。`n6_lookup` 以当前窗口 v0 在该 J 切点下的层取 V,m,has。N6 缺层不借用基线的 P3 回退。（cl259_core.py:84–111；cl259_run.py:460–481；SPEC_CL259_v1_2.md:52–57）

| 目标窗 | r̂ 的数组元素 | V、m 的拟合和查层 | 冻结参数来源 |
|---|---|---|---|
| 外折 a 中的 w | `BASEB[('F0',α*)][a][w]`，J={a} | `n6fit[J]`、`pri10[J]['strata'][w]` | 本种子外折 a 的 N6(F0) |
| 内层留出 b≠a 中的 w | 同一数组及 α*，J={a,b} | 同式，使用 J={a,b} 的 V、m 和切点 | 同一个 (α*,κ*,τ*)，包括原数值 τ* |

原样复用 `run` 内 `fields/corr` 的 N6 分支、`grid_candidates` 和 `select_step`。用 `Rtr=R_of[model_key(a,fold[w])][w]` 评估各 (α,κ) 的内层候选及 P6 网格。原联合选择在 U 容差内取小 κ、大 α、低 rate、小网格号。α 用第 7 节网格，κ∈{0.05,0.1,0.2,0.3,0.5,0.75,1.0}。将重现选择与旧 `per_fold['N6|F0']` 的 `chosen.alpha,p,tau` 对齐；p 是 κ。S、Sdonor 的冻结选择同样按各自折号核对。旧 JSON 若将无穷存为字符串，依据原网格与符号还原对应的无穷值；不从报告小数重建门槛。（cl259_run.py:464–497,500–526,389–392,429–444；cl259_core.py:21–24,265–273；cl244_run.py:51–64；DESIGN_CL290_v0_1.md:43,89）

在这两组窗口上分别取上表的 r̂、V、m。原样调用 `n6_inner(r̂,V)` 得内积 z，`n6_corr(z,V,m,has,κ*)` 得候选 `c=(κ*m/1000)·sign(z)·V`、|z| 和 ok。`gate_nan` 使缺层或 z=0 的分数为 NaN；原样调用 `gated` 取实际掩码 `on6=repl & isfinite(score) & (score>τ*)`。逐窗保存 **门后** c₆＝on6 时的 c，否则为同形零向量。T1/T2 决策都可访问的基底为 `ŷ_c−c₆`。内层缓存按 (系统,a,w) 索引，不能从把每窗按其自身外折拼出的 N6 外测列取值。N6 的收益严格沿用旧驱动的 `Gc+gi` 次序。（cl259_core.py:114–130；cl248_core.py:47–51；cl259_run.py:476–497,508–526；DESIGN_CL290_v0_1.md:43）

## 5. R 的打分、覆盖与兑现

给定目标窗 w、模型键 J、该阶段的 α 和 λ，`p=λ·BASEB[('F0',α)][a][w]`，`q=p−c₆[a,w]`。每项偏移 δ 带有来源窗 d 与替换行 j，δ=Y_d[j]−Y_d[s0_d]。目标窗与来源窗使用同一系统账本；j 在 Y_d[j] 中指账本行，`window_realized` 的 [a,j] 则以 sw 筛选后的局部替换序号索引，二者须按同一行映射。表中「生效输出」只在本阶段的最大分数有限且严格大于 τ 时使用。（DESIGN_CL290_v0_1.md:43–52；cl259_core.py:151–173,202–206；cl259_run.py:337–355,386–388）

| 模式 | 打分先验 | 单项分数（mm） | 生效输出 | 相对 ŷ_c 的实现增量（评估用） |
|---|---|---|---|---|
| a | p | g(p)−g(p+δ) | ŷ_c−c₆+δ | `corr_gain(r,c₆−δ)` |
| b | q | g(q)−g(q+δ) | ŷ_c−c₆+δ | `corr_gain(r,c₆−δ)` |
| c | p | g(p)−g(p+δ) | ŷ_c+δ | 原样 `window_realized(Y_d,s0_d,sw_d,res5)` 的 [a,j] |

三式据 DESIGN_CL290_v0_1.md:45–52；`corr_gain` 据 cl244_core.py:14–19；`res5[a]=R_of[model_key(a,fold[w])][w]` 和供体坐标系兑现据 cl259_run.py:343–360、cl259_core.py:213–216。a、b 的式子一次给出相对 ŷ_c 的全部增量，故不再加一次 N6 收益。c 取受体残差、供体 S0 数值原点，正好沿用 S/S_donor 的实现路径。

每个原始菜单分别原样调用 `cl259_core.pick_dhat(Y_d,s0_d,sw_d,pri)`，内部原样调用 `cl243_core.dhat/best_first`；p 用 `prior_stack`，q 在相应 p 行减去该外折已过门的 c₆。用原始 float64 Top-1 轨迹及其 S0 作差；把所有偏移平移到共同原点再用范数公式重写，可能破坏回归的舍入一致性。同一供体内取账本顺序首个最大者，跨供体精确同分保留池序靠前者，只在分数严格增加时替换当前最佳。空菜单置分数 NaN、行无效、本阶段关。门槛在选出最大分数**之后**应用。（cl243_core.py:64–75；cl240_core.py:39–61；cl259_core.py:151–173,202–216；cl259_run.py:179–189,386–388；DESIGN_CL290_v0_1.md:49–52）

先生成动作及其生效掩码，后在评估端原样调用 `cl245_core.total_with_action(G_c^a,on,u)` 得基于 ŷ_c 的生效总收益。生效时即使增量为零，开关仍为真，动作标志不能从收益反推。最终总收益数组先复制回退策略的总收益，只将 on 处直接替换为上式的值。输出轨迹、动作身份和最终出手标志按同一掩码复制。拒绝时不进行浮点加减，库阶段或本窗阶段的开关与「最终沿用的臂出手」分开记。（cl245_core.py:56–65；cl259_run.py:386–392,404–406,441–445；DESIGN_CL290_v0_1.md:51–55,89）

## 6. T1、T2 与描述臂

**T1 的库。** 原样调用 `cl243_core.stratum_p3(v0)`（界点 0.5 与 5 m/s，等值进高层）与 `cl240_core.donor_pools`。逐字沿用 `cl259_core.first_donor` 的实参：只对 `r_idx=flatnonzero(repl)`，按该序送入四个列表 `int(tier[k])`、`int(day[k])`、`1.0+abs(float(v0[k]))`、`window_ids[k]`。保留默认 `n_nearest=20`。同层异 vehicle-day、排序键为正。对每个目标，按（键、UTF-8 编码的 window_id）排候选及自己，再按（与自己的秩差绝对值、较低秩）取前 20。这里的「近」是秩近。没有同折或训练折限制。配对只用无标签元数据，三种子共用。（cl240_core.py:18–20,34–36,101–118；cl243_core.py:15–16；cl259_core.py:243–255；cl259_run.py:90–107；REPORT_CL259.md:438）

若 w=r_idx[t]，按原序把 `pools[t][:K]` 的每个局部下标 l 映回 `d=r_idx[l]`。D_K 依次取这些 d 的全部替换行，供体内按槽 1…14、槽内 i=0…L_d−1，不含 S0 或删除动作，不去重。长度为各供体的 14L_d 之和；池短即用尽现有供体，不补齐，池空则回 N6。K=1 的 d 与原样调用 `first_donor` 的输出逐窗相同。生效时取 R 的输出，未生效取 N6 的完整决定。一次前向指预存库已备妥时本窗的边际成本。（DESIGN_CL290_v0_1.md:49–55；SPEC_CL259_v1_2.md:65；cl259_core.py:243–255；cl259_run.py:179–189,347–355）

**T2。** O(w) 仅取本窗自己的 14L_w 个替换偏移，行序同上。R 的基底依然是 ŷ_c 或 ŷ_c−c₆，由 T2 的模式决定。生效时丢弃库动作，未生效逐窗完整继承已冻结的 T1。两阶段各自选 α、λ、模式、τ，T2 没有 K。（DESIGN_CL290_v0_1.md:45–55；cl259_run.py:179–189）

**T1[K]。** 对 K=1、4、16 的每个子网格，复用同一批候选，在该 K 内按第 7 节重新取最佳 θ1。固定 K 的曲线点均评估在外折；T2 的回退始终来自 K 也参与联合选择的 T1。（DESIGN_CL290_v0_1.md:51–58）

**M1。** 复制 N6 的实际出手掩码和 c₆。仅在 on6 且 g(r̂)>0 时，将 c₆ 换为 `κ*·mₖ·r̂/g(r̂)`，其中 r̂ 用受体的 N6 α*、mₖ 用受体的 J 和 P10 层。比值 mₖ/g(r̂) 单位相消，结果为 m；g(r̂)=0 保留 c₆，未出手窗保持 ŷ_c。不再建门槛或选参；评估用 `corr_gain`。（DESIGN_CL290_v0_1.md:43,59；cl248_core.py:42–44；cl259_core.py:84–98,114–125；cl244_core.py:14–19）

**M2。** 只做外折描述。d 是同一 `first_donor`；取 `BASEB[('F0',α*)][a][d]`，即用 d 的特征和 `model_key(a,fold[d])` 的岭模型，始终排除受体外折 a。层和 V、m、has 则取 w 在 J={a} 下的值。用这个 r̂_d 重新算内积、符号、有效性和 |内积| 门，沿用受体的 κ*、数值 τ*。缺供体时草案规定不出手，保留 ŷ_c；不要用下标 −1 取末窗。M2 不继承 N6 的出手集合，无内层再调参。（DESIGN_CL290_v0_1.md:59–60；cl259_core.py:102–130,243–255；cl259_run.py:277–291,476–497,519–525）

## 7. 网格、内层选择、并列与计算量

每颗种子、每个外折 a 独立执行 N6 → θ1 → θ2。令 tr 为折外可替换窗，te 为折内可替换窗，keep 为外折以外各 vehicle-day 的**全部窗**。N6 已选定。在同一 a 的四个内层留出折上拼接预测，再选一个设置。两个阶段均用 α∈{0.1,10,10³,10⁵,10⁷}，λ∈{0.1,0.2,0.3,0.5,0.7,1.0,1.5,2.0}，模式 a、c、b。θ1 另有 K∈{1,4,16}。均用 P6 的 12 个门槛。（DESIGN_CL290_v0_1.md:43–55；cl259_core.py:20–25；cl259_run.py:265–291,368–392；DEFINITION_MEMO_CL253_F0.md:17,23）

**内层数组约定。** 以下名称指新驱动的内存对象，以系统和 a 分开存储；同一 w 在不同 a 下可以有不同预测和回退。按 `cl259_run.py:326–330,343–360,373–392` 的分数、行号、实现增量分存做法扩展，阶段顺序据 DESIGN_CL290_v0_1.md:49–55。

| 数组及索引 | 写入时机与内容 |
|---|---|
| `N6_inner[a,w]` | 冻结 N6 后，tr 上保存门后 c₆、on6、回退预测；评估侧保存相对该键基线的 N6 增量与总收益。不可替换窗填基线。 |
| `T1_best[a,α,λ,模式,K,w]` | 各自的 D_K 上保存最大分数、供体全局下标与供体内替换序号。评估端另存该动作若生效时相对本窗 ŷ_c 的增量。无标签字段在先。 |
| `T1_inner[a,w]` | 只用该 a 已选 θ1，逐个 tr 窗在 T1_best 与 N6_inner 间按门选择；保存库阶段开关、选择身份与最终预测（可用基底和动作身份表示）。评估端保存对应总收益。供 T2 在同一 a 上逐窗回退。 |
| `T2_best[a,α,λ,模式,w]` | 各设定各自的 O(w) 最大分数、替换序号；评估端另存如果覆盖的增量。模式 b 仍减 c₆，不减 T1 的偏移。 |
| `T2_inner[a,w]` | 对每个候选 τ 临时按 T2_best 生效输出或 T1_inner 回退拼出 T2 自己的预测/总收益；选定 θ2 后只保留该设置。 |

对每个 (a,α,λ,模式,K) 单独取 `T1_best[…,tr].score`；对每个 (a,α,λ,模式) 单独取 `T2_best[…,tr].score`。分别原样调用 `cl245_core.grid_candidates(PC,dev,sc,u,tr,keep)`，内部原样调用 `PC.grid_thresholds(sc[isfinite(sc)])`。sc 是该设定每窗唯一的最大分数。阈值按原编号依序为 +∞、窗等权 type-7 分位数（.99、.98、.95、.90、.85、.75、.65、.50、.25）、−∞、0。没有有限分数时按原实现全为 +∞。仅有限且严格大于 τ 才生效；−∞ 对全部有限分数生效。不能混合 K、模式、α、λ，不能用逐动作散点、旧门槛或 te 造网格。（cl245_core.py:42–53；DEFINITION_MEMO_CL253_F0.md:17,23,53–55；DESIGN_CL290_v0_1.md:49–54）

**候选 U 的实现。** 对 tr 的每个候选最佳动作，先在评估端求 `Uon[w]=G_c^a(w)+u_on[w]`，其中 u_on 据第 5 节。给 `grid_candidates` 的 u 可取 `Uon−fallback_total`，用原函数得到 τ、grid 和本阶段的日等权 rate。它原来的 U 只聚合开门相对回退的增量。对每个返回行，**供选择的 U** 置为完整策略在 keep 上的 `PC.agg3(dev,stage_total,keep)['mean']`。stage_total 复制整列回退总收益，在 tr 的开门位置直接写入 Uon。T1 回退 N6，T2 回退 T1_inner；关门且前一臂有效时仍兑现前一臂的总收益。不可替换窗相对基线增量为零，总收益为其键下基线。均经窗→recording→vehicle-day 逐级等权。直接组装避免先减后加的舍入误差。（DESIGN_CL290_v0_1.md:49–55；cl245_core.py:42–53,61–65；cl259_run.py:265–266,373–391；DEFINITION_MEMO_CL253_F0.md:11,17,25）

1. 对该 a 的全部 T1 候选统一比较上述 U，得 θ1；各固定 K 的描述臂在自身候选内另选。对 tr 原样回放选中的 θ1 形成 T1_inner。该数组只使用 a 的内层留出预测，不能用各窗自己的外层 T1 总收益拼接。
2. 冻结 θ1，逐个 T2 候选在同一 tr 上求 T2 自己的 U，选 θ2。不得只优化开门窗的平均收益，也不得按本窗真值决定沿用库动作还是本窗动作。
3. 对 te 按 J={a} 的 r̂、V、m 和三个已选设置依次出 N6、T1、T2，分别沿用内层选中的**数值** τ。评估只在此时使用 Rout[te]。重新选择偏移时只看分数。按相同方法在 te 应用 T1[K]、M1、M2。（DESIGN_CL290_v0_1.md:43–60；cl259_run.py:373–392,508–525；DEFINITION_MEMO_CL253_F0.md:11,15–23）

**并列。** 在当前搜索域先以一次全局最大值保留 `Umax−U≤PC.SEL_TOL_MM` 的所有行（绑定定义备忘录给出 10⁻⁶ mm）。对这些行先留本阶段 rate 精确最小者，再对 T1 留 K 最小者（T2 跳过），再按模式 a、c、b 留最靠前者。对余行**原样调用** `cl253_core.select_joint3(rows,PC.SEL_TOL_MM)`：小 λ、大 α、低 rate、小 grid。全关有最小生效率；同为零时继续用其余键。不同阶段不合并池，不先在各子池挑一个代表再去找全局容差集。N6 仍原样用 `select_step`。这里的 rate 由 `grid_candidates` 对该阶段开关本身在 keep 上零扩展日等权求得。（DESIGN_CL290_v0_1.md:53–55；cl245_core.py:42–53；cl253_core.py:116–121；cl259_core.py:265–273；DEFINITION_MEMO_CL253_F0.md:23）

**规模与缓存（执行预算，不列为结果）。** 一个「评分」计一个先验下一个替换行的分数。令 B(w)=Σᵈ14L_d（前 min(16,池长) 个供体），O(w)=14L_w。每窗每种子有 25 个 (a,α)、8 个 λ。按三种模式逐项独算，K=16 的库约需 600·B(w) 次，本窗需 600·O(w) 次；a、c 共用先验和最大者后，分别仅需 400·B(w) 与 400·O(w)。这些是替换行口径；实际 `dhat` 也会算同块的 S0、删除行，再按 sw 屏蔽。若按设计用约 435 个偏移示意一个来源窗且池满，库约 6,960 项，独算约 417.6 万次，共用约 278.4 万次；本窗共用约 17.4 万次。**435 不是已核实的供体均值**。三系统主搜索的全量复用预算为 `3×400×Σ_repl(B(w)+O(w))`（不含回归/兑现；相同窗结构时）。实际总数及耗时待核。旧记录的 1,684,821 是保留的所有动作轨迹条数，不能当作供体替换数。（DESIGN_CL290_v0_1.md:11,45–52；cl240_core.py:15–19；cl259_run.py:133–138,179–189；cl259_core.py:157–173；REPORT_CL259.md:429–431；DISPATCH_CODEX_WRITE_SPEC_CL290_PART1.md:34）

按系统保留可替换窗的原始 `YALL/KIND`、S0/替换行位置、池的 dev 下标、F0 预测、各键层参数、门后 c₆ 和必要的评估残差。设计回归第一步期间只留续算所必需的跨种子状态；无标签账本可按需重新只读，真值只读一遍。做新搜索时一次处理一个系统/外折或先验块、一个受体、一个来源菜单。原样调用 `pick_dhat`（默认每批 64 个先验，可取更小批）。在第 1、4、16 个可用供体处或池尽时保存前缀赢家；短前缀后的 K 复用最后赢家。a、c 共用分数/行号，分别兑现。b 用 q 重评，T2 对 O 同法；P6 的每个 τ 只重做掩码和聚合。旧 S/Sdonor 的可复用 p 评分保留到其最后一次使用。窗口处理完就释放逐动作工作区，保留最大分数、赢家身份及兑现标量，选定后按身份取轨迹。禁止将逐动作×先验×全窗的张量物化或落盘。旧任务记录的 Top-1 缓存约 0.75 GB，12 GB 为沿用的常驻内存停线；在缓存后及大块处理中检查，不能靠外存转储残差续算。（cl259_run.py:54–63,179–189,206–210,326–360；cl259_core.py:151–173；REPORT_CL259.md:429–431；PROMPT_CL259_v1_2.md:41）

## 8. 终点、标志与读法

以下逐字引自 DESIGN_CL290_v0_1.md:64–83。

主判定只用三系统平均；带为名义 98.75% 的日级带，与 CL259 相同的 `Reporter`。

- **E1（唯一的主终点）= T2 − 对照**，对照取 T1 与 N6 两者中三系统平均增量（点值）较大的一个。
- **E2（有效性）= T1 − N6**。它决定 E1 的对照，也说明偏移库有没有在 N6 之上加东西。

| E1 的状态 | 读法（范围：AutoBot、nuPlan 开发集、这个库、这种打分） |
|---|---|
| 甲 | 本窗口的换对象前向在"N6 + 偏移库"之上有 ≥ Δ 的增量 |
| 乙 | 有增量，是否 ≥ Δ 未定 |
| 丙 | 有增量，但小于 Δ |
| 丁 | 没有 ≥ Δ 的增量；S 相对 N6 多出的部分可由预存的偏移拿到。不读作"换对象前向不含信息"（它在这里只被当作菜单） |
| 戊 | 开发集分辨不了 |

库是否够大的两个标志（任一成立，E1 标为上界，状态甲按乙读）：θ1 在 15 个折 × 种子里有 ≥ 8 个选 K = 16；或 T1[16] − T1[4] 的三系统平均点值 > 0.5 mm。库只按速度配对、来自 40 天，远小于实际可以预存的量；库弱则 E1 偏高。

E2 的带整体在 0 以下：第二阶段的调参在这个样本量下不可靠，E1 不给量级结论。

描述量：T2 − N6、T2 − S、S − T1、T1 − S_donor、T1[K] 曲线、各阶段生效率、每折选出的模式与 K、各颗种子的状态。M1：N6 − M1 带下端 > 0 → 在相同的出手窗口与步长下，层主轴的方向好于 r̂ 的完整方向；带上端 < 0 → 完整方向更好；带含 0 → 未分出。M2：M2 − C-med 带下端 > 0 → N6 有一部分是层级的修正，C-med 作为基线偏弱，各增量偏高；带含 0 且 N6 − M2 带下端 > 0 → N6 需要本窗口自己的特征。

带到留出集的默认规则（最终以第二轮登记 v0.2 与 WOMD 补充说明 04 为准，这里先写下以免事后挑）：N6 一定带（它是六个对照里事后最好的，+5.12 需要确认）；E2 带下端 > 0 时一次前向臂换成 T1；E1 为甲、乙或戊时带 T2，为丙或丁时不带。

判定实现原样调用 `cl244_run.paired(rep,T_A,T_B)` 在全窗做配对差，`rep.mean_q` 给日级结果；原样调用 `cl253_run.avg_tree` 走 `Reporter.average`，取三个系统同日的平均序列建带。以未舍入的三系统平均点增量一次选定 E1 对照，所有种子描述沿用同一对照。精确同值时草案取 N6（待审）；不按种子或日各自选赢家。用 `cl253_run.endpoint/bval` 和 `cl253_core.state` 原样计算原状态。Δ 取 3.1852250056378315 mm。保留原状态与适用的原文读法，缺带按 NA，依赖该带的规则记无法判定。库标志按原文两个条件分别记录，E2 带上端严格小于零时执行其限制。（DESIGN_CL290_v0_1.md:15,64–83；config_real.json:27；cl244_run.py:67–87；cl253_run.py:50–60,82–91；cl253_core.py:193–201；SPEC_CL259_v1_2.md:88–98；REPORT_CL259.md:442）

**事先预测（原样登记，仅作参照）。** 下表及两个描述臂的预测来自 DESIGN_CL290_v0_1.md:91–100，单位 mm、三系统平均。外部两列的预测对象按表头保留；预测不进入选择或判定。

| 量 | Codex（第 20 轮，对它自己的设计 (G+O) − G） | Fable（第 20 轮，对 T2 − T1） | 审查方（本设计） |
|---|---|---|---|
| E1 点值与 80% 区间 | +1.6 [−0.1, +3.3] | +2.3 [+0.7, +3.9] | +2.0 [+0.3, +3.7] |
| E1 为甲 / 乙 / 丙 / 丁 / 戊 | 0.12 / 0.33 / 0.05 / 0.43 / 0.07 | 0.24 / 0.42 / 0.02 / 0.21 / 0.11 | 0.17 / 0.38 / 0.03 / 0.30 / 0.12 |
| E2 点值与 80% 区间 | 未给 | +0.9 [−0.3, +2.3] | +0.7 [−0.4, +2.0] |
| T1、T2 的增量 | 未给 | 约 6.0、8.3 | 约 5.8、7.8 |

M1 预计 N6 − M1 > 0（点值 +2 左右）；M2 − C-med 预计在 −1 到 +1 之间。（DESIGN_CL290_v0_1.md:100）

## 9. 报告表目

| 表 | 内容与范围 |
|---|---|
| 逐窗回归 | 各种子第 3 节各项通过/失败；缺少独立旧标志的项单列裁定。失败只交定位信息。 |
| 终点与判定 | 三系统平均 T1、T2 及 N6 对 C-med 的点增量，E1 实际对照，E1/E2 配对点、带、原状态及各种子描述状态；库两标志的原数值及触发情况、相应读法、E2 限制与带入留出集的默认规则。 |
| 描述对照与库曲线 | T2−N6、T2−S、S−T1、T1−S_donor；T1[1]、T1[4]、T1[16] 对 C-med 的收益曲线及标志所需的 T1[16]−T1[4] 点差；N6−M1、M2−C-med、N6−M2 的配对点和带及规定读法。 |
| 阶段生效与逐折选择 | 各阶段实际外测开关的生效率（草案统一用全窗零扩展日等权）；按种子与外折列 N6 冻结参数、θ1、θ2 和固定 K 曲线所用设置。本窗阶段无 K。库标志的计数只数联合选择的 θ1。 |
| 执行记录 | 独立标识合成核对与真跑回归，记录实现选择、冻结摘要、访问条目、实际写入及资源。 |

表目来自 DESIGN_CL290_v0_1.md:43–60,64–83,89,93–100 和 DISPATCH_CODEX_WRITE_SPEC_CL290_PART1.md:23,34–38。收益与配对差按种子及三系统平均排列，判定限三系统平均；生效率另与调参时仅在 keep 上算的 rate 区分。CL259 的其他终点、胜率、稳健性或前向成本表不随旧驱动输出。（cl245_run.py:103–115；cl259_run.py:417–424,537–555；REPORT_CL259.md:442）

## 10. 合成测试（封闭清单）

只用合成窗口、合成账本和替身真值；不用 H5Truth、check_split、真实标签或真实逐窗结果。可复用旧合成窗构造及替身公式，独立的 CL259 路径在同一合成输入上提供参考；旧测试本身不是本轮测试清单。下列三组覆盖全部测试，嵌套恒等式只计一次。（DISPATCH_CODEX_WRITE_SPEC_CL290_PART1.md:35–38；tests/test_cl259.py:1–2,32–38,145–175,193–208；cl259_run.py:190–199；REPORT_CL259.md:465）

1. 重算的基线/N6/S/S_donor 与独立 CL259 参照按第 3 节逐窗逐位比较；用各自原参数单用 R(D₁,c) 与 R(O,c)，对 S_donor 与 S 的总收益、开关做同样比较。基线出手列的裁定同真跑。用于确认身份的旧参数、总收益与输入独立保留，避免两边都读 CL290 数组。（DESIGN_CL290_v0_1.md:87–89；cl259_run.py:368–406,434–444,519–535；tests/test_cl259.py:153–170）
2. R 每种模式做下面同一组三窗手算。为精确表示，30 帧均取表中 x，y 分量为零，ŷ_c=0、G_c=0、λ=1，τ=250 mm，未生效回退 N6；隐藏替身真值使 r=p，仅评估端持有 r。输入均为本规格据 DESIGN_CL290_v0_1.md:45–52 与 DISPATCH_CODEX_WRITE_SPEC_CL290_PART1.md:36 构造的测试常量。表内每项依次是「两个分数 mm；选中候选序号（从 1 起）及开关；最终 x（m）；总收益 mm」。

| 窗 | p, c₆；按序两项 δ（m） | a | b | c |
|---|---|---|---|---|
| 1 | 2, 1.5；−2, −0.5 | 2000, 500；1 开；−3.5；500 | −1000, 500；2 开；−2；2000 | 2000, 500；1 开；−2；2000 |
| 2 | 0.25, 0.25；−0.25, −0.5 | 250, 0；1 关；−0.25；250 | −250, −500；1 关；−0.25；250 | 250, 0；1 关；−0.25；250 |
| 3 | −1, −0.25；+0.5, +1.5 | 500, 500；1 开；+0.75；750 | 500, 0；1 开；+0.75；750 | 500, 500；1 开；+0.5；500 |

3. 嵌套：在非平凡的 N6 / T1（包括实际生效的库动作）上把下一阶段设为全关，按第 3 节逐窗比较预测、最终动作标志和总收益。T1 全关等于 N6，T2 全关等于冻结的 T1。两式也就是设计第 4 节其余合成回归项。（DESIGN_CL290_v0_1.md:51–55,89；DISPATCH_CODEX_WRITE_SPEC_CL290_PART1.md:36）

## 11. 真值访问

合成测试完成后冻结新代码、配置、输入绑定和测试记录。只真跑一次。先在本机 `cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md` 末尾按届时最后条目顺延追加**一条**，并发时在追加当下确认末项。用途写本任务、规格 SHA、冻结代码，登记本次真实参照/标签及 H5 路径、种子、评分解锁、字段与范围。运行后向同一条追加起止时间、计数、评分门、退出状态、文件及查看情况。中止也如实补记；不预占编号，不改原有条目。（DESIGN_CL290_v0_1.md:102–104；DISPATCH_CODEX_WRITE_SPEC_CL290_PART1.md:17,35；DEV_TRUTH_ACCESS_LOG.md:343–355,357–376；PROMPT_CL259_v1_2.md:29–33）

每个系统仅一次 `SC.H5Truth('dev',cfg['h5'],cfg['cache'],'scoring',unlock)`，经 `check_split` 核对 dev/scoring 解锁再读；每个 window_id 只 `get(w)` 一次，前 30 帧 mask 全真，取 ego 的 xy。沿用原 H5、cache、三份种子账本/解锁及绑定版本。标签表经原 `open_label_table` 供环境与既有标签核对。复用第一遍内存及其派生量完成所有回归、选择和评估，禁止另起 CL259 真跑。用实例数、get 次数及实际 `truth.gate` 补记访问。绑定驱动在构造器处间接走门，外部构造器源码本次不在可读范围，部署时核实；不能以另开实例核实。（config_real.json:16,27–53,78–105,107–130；cl244_run.py:67–82；cl240_run.py:3–6；cl259_run.py:148–159,190–210,340–345,363–366；DEV_TRUTH_ACCESS_LOG.md:345–353）

真值坐标、逐帧误差/残差向量（含任何可还原这些量的缓存）、窗口数很少的格子的分位数不落盘；本设计的报告清单不需要任何格子分位数。日志、异常转储和临时文件同样遵守。P6 在内存中求门槛，报告逐折选择，勿输出候选网格的分数样本。（DESIGN_CL290_v0_1.md:49,81,104；DISPATCH_CODEX_WRITE_SPEC_CL290_PART1.md:35,38；PROMPT_CL259_v1_2.md:31–33）

## 12. 服务器写入与停止条件

只连 241，密钥 SSH 加 `-o BatchMode=yes`。连接后首条服务器命令为 `nvidia-smi`，随后只读核对 `/mnt/evo` 可用空间、运行环境与输入；启动前和长作业中可用空间低于 70 GB 即停。VPN 断时 `rasdial NEWSLAB442` 只试一次。无 sudo，不终止或改动他人的进程，尤其是 `nvidia-cuda-mps-server`，不向已有终端输命令，不删除服务器已有文件。CPU 足够，长作业脱离终端以 `nice -n 19` 运行；沿用数值库线程配置（OMP/MKL/OPENBLAS 各设 4），如实际用 GPU 必须说明理由。RSS 超 12 GB 停。只做已存预测的 dev ego 分析；不调用工作流 skill、子代理或多代理编排。（DISPATCH_CODEX_WRITE_SPEC_CL290_PART1.md:34–38；PROMPT_CL259_v1_2.md:37–44；REPORT_CL259.md:447,505）

服务器只在本任务专属、全新的目录内写部署文件、日志、临时文件、测试记录与输出。旧 CL259 目录、账本、解锁及 `/mnt/evo` 均只读。新目录的绝对路径待核，由执行前固定并记入冻结记录，不覆盖旧目录。把 TMPDIR、缓存及可能产生的字节码写入纳入同一边界。路径、版本、逻辑有疑问，或中途失败，即停下报告；冻结后不修改重跑。（DISPATCH_CODEX_WRITE_SPEC_CL290_PART1.md:37,42；PROMPT_CL259_v1_2.md:29–43；REPORT_CL259.md:497–505）

## 13. 执行交付物

本机在 `cl290_own_swap_override/` 交付第 9 节各表组成的报告、执行代码与配置、读真值前的冻结记录、闭集测试及回归记录、服务器实际写入/资源清单与文件 SHA-256 清单；访问条目按第 11 节单独追加。可采用 CL259 的摘要、核对记录与逐种子逐窗标量格式，只保留本设计各表/恒等式所需的总收益和开关，模型、轨迹、残差与逐动作表不入包。执行回复给报告完整 SHA 与完成或停止原因。（DISPATCH_CODEX_WRITE_SPEC_CL290_PART1.md:21–26,35–38；PROMPT_CL259_v1_2.md:46–57；REPORT_CL259.md:497–503,518–520；cl259_run.py:636–656）
