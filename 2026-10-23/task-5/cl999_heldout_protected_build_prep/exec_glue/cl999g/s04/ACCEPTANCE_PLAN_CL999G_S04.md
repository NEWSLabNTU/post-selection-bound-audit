# CL999G 补充 04/05 验收计划：留出接标签入口（合成标签演练）

写于 2026-12-08，会话「留出套用连接」。依据：派发 CL999G 99b886da 第 1、2 节；补充 04 c4ef3f2b；补充 05 13a2a6b1。本计划的 SHA-256 在第一次运行之前记进 `PLAN_DIGEST_RECORD_S04.txt`。之后不改本文件；要改就另起新名并写明取代关系。

## 0 范围与不做的事

- 只用合成标签。留出标签与开发集标签都不读。任何测试都不以真实留出 H5 为目标，也不读真实的 `private_ho7b_v0L_a1`。
- 241 上的读取只在下列范围：glue_rehearsal、W/code_r3、W/code_g1、三个开发集账本目录，以及 stage1_r2_retry/input（只读账本与交接物）。写入只在 join_build 与 W/code_g1/inputs。
- 已绑模块按摘要原样载入，不改：
  - postlabel_analysis 37b506e8、day_bands 6521c647；
  - cl949 postlabel 1fadad15、bands 9d394c0e、displacement 7dfaef9a、prelabel 0bfe9ee2；
  - stat_inference f102a34b，复制到 `W/code_g1/inputs/stat_inference.py`；
  - cl162 report.py 96f85996、core.py 44d0ecd4、`__init__.py` e3b0c442，复制到 `W/code_g1/inputs/cl162/`，作为独立包；
  - cl485_core 67a947f1、cl474_core 5998c8fe；
  - a1 代码根里的 cl240_core 00ddbf73、cl253_core e04ffb3f、cl247_core、cl131（ledger、common、cache_build），以及读取器 ho7b_join_reader e0839712。
- 不和 a1 代码根的 `cl162/core.py`（933547df）混用。

## 1 新写的模块（代码根 `join_build/code_g4/`）

| 文件 | 作用 |
|---|---|
| `join_entry.py` | 主程序：核封存 → 载入模块 → 标签前结构 → 读标签 → 掩码对账 → 损失 → 登记输出 → 第二份封存清单 → 补充分析 → 公开文件 |
| `join_labels.py` | 账本与封存输出 → 每个动作、每个臂的 Top-1 ADE、概率加权 ADE、minADE@6、3 s Top-1 FDE；H、W、H^del |
| `join_registered.py` | 登记第 1.6 节第 33–52 行、第 4.2 节两类调用、v1.1 第 4 节、策略部分 |
| `join_supp.py` | 补充分析 (a)(b)(c) 与补充批的带 |
| `join_stats.py` | 三级等权、显示门槛、平均秩 Spearman、第 7 型分位数、11.7 秩回归、加权 AUC、连通块、比值型聚类带 |
| `make_standins_g4.py` | 演练替身：缓存、H5 与合成标签、放行单、批准件、v₀/L 封存件；派生包 A′ 与 B 组变体 |
| `rehearse_g4.py` | 跑 A、B、C，并做独立手算核对 |
| `selftest_g4.py` | U 组单元合成测试 |

## 2 七条性质（派发第 1 节）→ 函数 → 测试

| 性质 | 函数 | 检查与期望 | 单字段违例（必须被拒或按登记分支处置） |
|---|---|---|---|
| 1 核封存，再读 | `check_a1_seal`、`check_v0L_seal` | 三处：`seal_manifest.json` 核 a1 记录第 15 行；清单 10 个文件逐个核清单；`PUBLIC.json`、`read.trace` 核记录第 17、25 行。v₀/L 先核 `v0L_manifest.json` 摘要，再核所列文件，键与 a1 覆盖逐键逐序相等，L 档与各系统封存的 `cells.L_band` 逐窗相等。正式值由 `real_bindings_g4.py` 从 ssh_6495 第 15、17、25 行与补充 02 报告读出，与代码常量比对（R0）。 | B1：清单摘要错一位。B1c：PUBLIC.json 摘要错一位。B6：v₀/L 少一窗、多一窗。都在读标签前被拒；访问记录不写；H5 打开次数为 0。 |
| 2 读多少 | `read_labels` | 读取器留出模式只开一次，每窗读一次，取 30 帧。读前比较请求键数与封存覆盖（`decision_coverage.expected_rows`、`observed_rows`、`protected_coverage.qualified`）；读后比较 `windows_read` 与同一组数。A 期望 2915（正式 4817）。 | B3a：派生包的覆盖数比键数多一，读前被拒。B3b：测试里把读取器改成少读一窗，读后被拒；不写登记输出；访问记录后半记实际读数与非零退出码。 |
| 3 掩码对账 | `reconcile_masks` | 每窗 30 帧掩码全为有效，并与封存资格逐键相符（封存的键都是合格窗）。 | B2：替身 H5 里一个窗的掩码少一帧。按登记第 4.2 节末段处置：总体与分母不变，这一窗的损失记不可用；依赖它的全集量与三系统均值记 NA 并写原因；受限表在各自有限支持上照算；不重读。 |
| 4 覆盖全部输出 | 第 3 节各行 | 每个输出键都在结果里，值有定义或是 NA 加原因（A3）。 | 第 3 节各行的单元测试 |
| 5 先封存登记输出 | `seal_registered`、`run_supplementary` | 登记输出全部写进 `registered/`，写 `registered_manifest.json` 并算摘要，之后才建 `supplementary/`。私有事件日志按顺序记录各步。 | B4：(b) 抛异常，只跳过 (b)；登记文件与 A 的摘要逐字节相同；公开文件跳过数为 1。B5：没有封存凭据就调用 `run_supplementary`，必须被拒。 |
| 6 不外露 | `main`、`write_public` | stdout 与 stderr 都是空的。公开文件只有四个字段：`windows_read`、`a1_seal_manifest_sha256`、`registered_manifest_sha256`、`supplementary_skipped`。退出码 0、2、3 的含义写在 `join_entry.py` 文档串里。 | C 组 |
| 7 身份与日志 | `load_bound_modules`、读取器 `AccessLog` | 启动时把全部模块摘要、a1 清单摘要、v₀/L 清单摘要写进私有根 `identity.json`。访问记录照补充 01 第 5 节，由读取器写前半；入口最后用最终退出码写后半。演练只写替身记录。 | B1、B6：没有访问记录。B3b：后半的读数与退出码都如实记。 |

## 3 登记输出 → 函数 → 合成测试

“A”指演练 A（r2 开发集替身包加合成标签），“A′”指派生替身包（合成暴露标志与命中键），“U”指单元合成测试。

| 出处 | 输出 | 函数（`join_registered.py`） | 测试 |
|---|---|---|---|
| 1.6 第 33 行 | 总体与覆盖：候选、部分有效剔除、合格、可替换、有效日、录制、无合格窗日（切分车日数减有效日，切分车日数由配置给出：正式 243，A 为 40）；掩码对账数 | `coverage_table` | A；B2 计入不符 1 |
| 1.6 第 34 行 | 十二项对比与第 4.2 节批调用（三增量、§6.8 五项、O12 两项、O20 两项），原样调用 `postlabel_analysis.analyze` | `contrasts_and_theta` | A（手算 h1、h2）；U：W 缺口只让依赖它的对比与均值记 NA |
| 1.6 第 34 行 | O3 配对收益：N6-1se − C-med、N6-1se − N6 只报点值，注 “no band was specified for this contrast”；N6-1se 未定义时记 NA 并写状态 | `o3_pairs` | A；U：未定义分支 |
| 1.6 第 34 行 | O11：C-med − S0、N6 − S0、S − S0，只报点值与计数；固定表注；C-med − S0 三系统均值有限且 ≤ 0 时加附句 | `o11_totals` | A；U：附句两个分支 |
| 1.6 第 35 行、4.2 | θ1–θ4，各系统与共同支持均值；θ 调用 bundle=None；参照值读法见第 5 节 D1 | `contrasts_and_theta` | A（手算 h3） |
| 1.6 第 36 行 | 兑现比 U/H̄、U_Pdel/H̄^del 与集中度：取自 `report.py` 的 policy 第 3、6 项；A13 正收益份额（按日、按车辆 ID、按日期）只对 θ1–θ4 | `policy_tables`、`theta_descriptors` | A；U：分母为零记 NA |
| 1.6 第 37 行 | Stage 2 A13 第 4 点只对 θ1–θ4，按系统报，另报三系统算术平均（补充 05 第 5 条）：分城市点值；连通块（补充 05 第 2 条，大小必须恰为 150、92、1，否则 NA）；日期见于 dev 或训练（补充 05 第 3 条，表注写训练一侧是同城口径）；日中位数、截尾均值、影响最大的 5 日、每车日窗数分布、窗等权均值。列表类的量（影响最大的 5 日、窗数分布）只按系统报。 | `theta_descriptors`、`join_stats.connected_blocks` | A（r2 走 NA 分支）；U1：243 个车日组成 150/92/1 时取用，改一条边时记 NA |
| 1.6 第 37 行 | 策略部分（补充 05 第 4 条）：五组封存参照（H_cv、H_cv_tau0、G_direct、G_direct_forced、P_del）调用 `Reporter.policy`；G_direct 与 P_del 调用 `item9`；H_cv 与 G_direct 调用 `b11`（Stage 2 B11 的策略范围）；另调用 `rswap`；三系统用 `Reporter.average`。Options 取默认（带照 report.py 原样）。阳性对照、B*、P8 不算，写明原因：留出包没有它们的输入。 | `policy_tables` | A；U12：参照动作与账本行号的对应，错一位被拒 |
| 1.6 第 38 行 | 全集原始与日等权动作率：N6、S、M1、M2、N6-1se，以及四个匹配参照 | `action_rates` | A |
| 1.6 第 39 行 | 匹配分歧率、两参照共有出手比例（§6.6、11.20）；有缺口的匹配依 6.3 | `matching_rates` | A；U：零名额与缺口 |
| 1.6 第 40 行 | O3 选择诊断：从交接物取 m、SE、(N6, N6-1se) 原网格号，均值行按种子顺序并列三对；交接物先按封存包里 `bindings.fit_handoff` 的摘要核对 | `o3_selection` | A（r2 交接物） |
| 1.6 第 41 行 | O16 四类计数及各自 ÷ N、非空桶数、条件零率 ③／(③+④)、S 有限性失败数；日等权指示均值见第 5 节 D3 | `o16_table` | A |
| 1.6 第 42 行 | M2 供体诊断（封存计数原样报） | `m2_diagnostics` | A |
| 1.6 第 43 行 | O4 切点；O5/O13 两张难度表（封存的 P_diff 五分位、接标签后算的实际 J 五分位）× L 档；格内量依 11.13；边际行；30 窗且 5 日显示；三系统同名格均值；抑制格计数；B1 种子对平均 J 切点 | `difficulty_tables` | A（手算 h4）；U2：门槛 29 窗/4 日与 30 窗/5 日；U4：第 7 型分位、Q1 为 x ≤ c1、常量全进 Q1 |
| 1.6 第 44 行 | O8 速度三档（v₀ 取自 v₀/L 封存件） | `speed_table` | A（替身 v₀ 含一个非有限值） |
| 1.6 第 45 行 | O10：P_diff 与实际 J 的 Spearman，三系统算术均值 | `o10_spearman` | A；U7 |
| 1.6 第 46 行 | B1 调整值（11.7 秩回归）与 O17 未调整参照，dev 历史栏 0.851／0.830／0.823 | `b1_adjusted` | A；U5：常量列、共线列（≤ 1e-10）与 n < p+2 |
| 1.6 第 47 行 | B1 分格加权相关 | `b1_cells` | A |
| 1.6 第 48 行 | B2 加权 AUC | `b2_auc` | A；U6：平分计半、一类权重为零记 NA |
| 1.6 第 49 行 | B3 两种边际相关 | `b3_marginal` | A |
| 1.6 第 50 行 | O18 四指标边际点值、侧间差（未见过 − 见过）、单单位侧标记、C-med − S0 背景行 | `o18_marginal` | A′（手算 h5）；U3：两个单位才报差，一个单位标“单一车辆／日期侧，不显示” |
| 1.6 第 51 行 | O18 联合支持（只计数） | `o18_joint` | A′ |
| 1.6 第 52 行 | Q9 紧、宽两档剔除后的 J、H、N6 − C-med、S − N6 与覆盖；未定键取封存暴露件的 `tight_undetermined_keys`、`wide_undetermined_keys`（没有这两个字段时记 NA 并写原因） | `q9_exclusion` | A′；U8：剔除后三级权重重算 |
| v1.1 第 4 节 | A、G′、G″ 计数；两个分点；π、σ；G′ 对 x′ 与 x 的贡献，G″ 对 x 的贡献；C_x、V′、V″ 的点值与两带，V 的点值；每毫米收益；两条约束的违反数；第 5 节四格；第 6 节第 4–7 项。用 cl949 的 `read_after_connection`、`apply_increments`、`registered_batch`、`check_anchor`、`check_geometry`、`placebo`、`check_closure`；锚点用十二项批的原束 | `displacement_v11` | A |

## 4 补充分析计划（02e6fcfd）→ 函数 → 测试

全部在登记输出封存之后、同一进程里依次运行。每一项都包在自己的异常处理里：出错只跳过这一项，记下异常类名和出错位置。

| 项 | 函数（`join_supp.py`） | 定义要点 | 测试 |
|---|---|---|---|
| (a) | `supp_a_donor_ratio` | 两个动作集 H、H_nat。供体池照 `cl240_core.donor_pools`：P3 档、不同车日、J(S0) > 0、最近 20 名。抽取照 `donor_draw` 的写法，随机流是 `PCG64(SeedSequence([20261208, 7, 系统序号, 窗口序号]))`，窗口序号是封存键按 UTF-8 字节序的位置。供体场照 `scaled_donor_fields`。H′ 照 `window_hw`，H_nat′ 照 `hnat_placebo`，都取 20 次的均值。比值型：每日一行，B = 日 H、D = 日 H′。均值型：H̄ − H̄′。三系统按计划处理。 | A；U：用另写的循环复算一个窗的 H′ |
| (b) | `supp_b_secondary` | 三种误差：概率加权 ADE、minADE@6、3 s Top-1 FDE。平移施加到所在动作的 6 个模态上（C-med、N6 用 S0 的模态，S 用所选动作的模态）。N6 − C-med、S − N6 与各自的 H，均值型两带。 | A（手算 h6）；U11：小例手算三种误差 |
| (c) | `supp_c_projection_L` | 逐窗调用 `cl485_core.Seed.add`，供体方向传空数组；L 的分子、分母取 `rows[wid][0:2]`（min6，删除）。同时报 `finish()` 的合并比值与冻结日级函数在日行上的比值，并照报计数。某窗抛 ArithmeticError 或 ValueError 时整项跳过。 | A |
| 带 | `supp_bands` | 补充批另起一个 PCG64(20261021) 随机流，签名去重、按 repr 排序。均值型 B≡1。比值型线性化为 (D − θ̂B)/B̄，代入 4.3 的同一公式。 | U9：比值型聚类带与另写的公式一致；U10：登记批的索引束不变 |

## 5 我的几处读法（逐条交 7b，在 WALK 里定）

- **D1　θ 的参照值。** θ1–θ4 都对 (0, Δ)。依据：Stage 2 第 219 行“关于改善与 0、与 Δ 的关系”用于四个参数的主结果表；登记第 115 行写“θ1–θ4 双带均可用时依 Stage 2:219–223 及原参照范围”。cl965 演练里用的是测试值。
- **D2　概率加权 ADE。** 取 Σ p_k·ADE_k ÷ Σ p_k，概率按账本存储值转成 float64。依据是补充计划 (b) 的文字。cl131 的评分把多模态指标交给 ego_scorer（2c422b83）计算；那个文件不在我的读取范围，没有核对。策略第 7 项与补充 (b) 用的是同一个函数。
- **D3　O16 的日等权指示均值。** 封存包里只有四类的总数（`n6_pool_counts`），没有逐窗归类。所以：④ 由封存的 N6 分数是否有限逐窗得出，可以算；①②③ 的日等权均值记 NA，原因写“封存包只存四类总数”。这是第 0 步没有查出来的缺口，单列交你定。
- **D4　A13 的列表类量。** 只按系统报，不求三系统均值。
- **D5　H 的支持。** 全部合格窗都算 H，不可替换窗记 0（Stage 2 B1、report.py 第 62–64 行）。O13、O18、Q9、B1、B3 用同一个 H；B1、B3、O13 只取可替换窗。
- **D6　动作身份。** 各臂损失用封存输出：S0、C-med、M1、M2、N6-1se 直接用；N6 与 W-N6 的出手窗是 C-med 减去去门步；S、W-S 与 A-S 菜单的动作是“C-med 加上所选替换的 Top-1，再减原生”。θ 与策略部分用账本动作本身（相对 S0，不加校准）。封存的 S0 与账本 S0 的 Top-1 要逐位相等，不等就在读标签之前停下。
- **D7　访问记录的后半。** 在进程结束前、带最终退出码写一次。
- **D8　(a) 的非有限 v₀。** 这种窗不进供体池，也不作受体，逐系统计数。
- **D9　(c) 的点值。** 同时报 CL490 的合并比值与冻结日级函数的 θ，各自标明。

## 6 演练

### A：合成全链（r2 开发集替身包，2915 窗）

- 替身由 `make_standins_g4.py` 建在 `join_build/g4/`：
  - 缓存：WINDOWS.jsonl 与窗口元数据；
  - H5：每窗 60 帧合成未来轨迹及掩码。轨迹用独立随机流按封存的 S0 加平滑偏移生成，不经被测代码；
  - 批准件与放行单（替身）；
  - v₀/L 封存件：键取 r2 的键；L 取账本的替换数 ÷ 14；v₀ 用合成值，含一个非有限值；
  - 替身访问记录路径。
- A1：exit 0；公开文件只有四个字段；访问记录两行；读数 2915。
- A2：独立手算核对。核对脚本另写简单循环，不调用被测函数：
  - h1：一个系统的 N6 − C-med 三级等权点值；
  - h2：S − N6 三系统均值的点值与聚类带；日级带用同一束另行调用 `analyze_effect`；
  - h3：一个系统的 θ2；
  - h4：一个难度格的平均原生 J；
  - h5（A′）：O18 一项侧间差；
  - h6：(b) 的 minADE@6 N6 − C-med。
  - 容差：同一算术次序时逐位相等；另写的循环与被测代码求和次序不同时，用 1e-9 mm，逐项写在记录里。
- A3：第 3、4 节每一行的输出键都在。
- A4：事件日志显示 `registered_manifest` 写在 `supplementary/` 建立之前。

### B：单字段违例

B1、B1c、B2、B3a、B3b、B4、B5、B6（少一窗）、B6（多一窗），期望见第 2 节。被拒的情形另核三件事：H5 打开次数为 0（strace）；没有访问记录；没有登记输出。

### C：外露检查

- 三种情形：成功（A）、受控失败（B1）、部分写入（测试里让第三个登记输出文件写出后抛异常）。
- 比较每种情形的 stdout、stderr、替身访问记录与公开文件的全部字节：
  - stdout 与 stderr 必须都是 0 字节；
  - 公开文件的键集合必须相同，只允许已登记的计数与摘要不同；
  - 访问记录只允许时刻、读数、退出码与摘要不同；
  - 这几处字节里不得出现任何窗口键、录制名、路径或数值结果（扫 r2 键集合与私有根路径）。

### U：单元合成（`selftest_g4.py`）

U1–U12，见第 3、4 节，每例 PASS/FAIL。

## 7 交回

代码与 `SHA256SUMS_CL999G_S04.txt`、本计划及其摘要记录、A、B、C、U 的原始记录（ssh 记录与私有根摘要清单），然后停下。
