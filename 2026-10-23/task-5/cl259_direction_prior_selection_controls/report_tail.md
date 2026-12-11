## 5. 实现细节、测试、访问日志、241 上的写入与资源

### 5.1 新增实现细节（规格没写到、由执行方决定的）

沿用 CL244 – CL253 已执行做法的部分不再列出。

1. **代码结构**。`cl259_run.py` 以 `cl253_run.py` 为底本，保留：第一遍（真值、S0 的 Top-1、S0 摘要、F1 块、6 个原生模态）、C-med 修正与残差、岭回归、CL253 B 部分 F0 的 C / CG 选择（代码行原样复制）与 S 的选择。去掉：CL248 模式的各臂、F3、CL253 的 A / C / D 三部分以及它们用到的 CL240 聚合对象。F1 只算 r̂（第 5 节用）。12 个被绑定文件原样复制、原样调用，SHA 在进程启动时再核一次；`cl253_run.py` 被导入，只调用其 `avg_tree`、`bval`、`endpoint`。
2. **S_donor 的两种做法取前一种**：第一遍把每个可替换窗口全部动作的 Top-1 轨迹（`cl240_core.top1_xy` 返回的 float64 原值）与动作类型留在内存里（1,684,821 条，0.75 GB）。因此第二遍不再读账本分片（CL253 的第二遍是重读分片再取同一组数），供体的菜单也从内存取。第一遍结束后检查常驻内存，超过 12 GB 即停。
3. **回归核对的次序**。每个系统：读完真值后先核对 G_c（对 CL244 的 `gain|C-med|P10` 与 CL253 的 `B|total|baseline`）；第二遍之前核对 `B|total|C|F0`、`B|total|CG|F0`；第二遍之后核对 `B|total|S|F0`。任何一项不同即以 rc = 4 停下，只写 `REGRESSION_FAILED.json`。第二遍为了只走一遍，把各选择臂的打分与 S(F0) 的打分一起算出（在内存中）；N1–N6 与各选择臂的调参、聚合都在该系统四列全部通过之后才做；三个系统都通过之后才写输出文件。
4. **r̂ 与第二遍的打分数**。r̂ 取 `BASEB[('F0', α)][a][w]`，共 25 个（外层折 a，α）设定。每个可替换窗口：自己的菜单上 25 × 11 个 λ 的 `dhat` 分数（前 8 个 λ 即 S(F0)）与 25 个纯方向分数；便宜近似菜单上同样的 275 + 25 个；供体菜单上 25 × 8 个；配对窗口的 r̂ 在自己菜单上 25 × 8 个；S_rand58 取自己菜单那 25 × 8 行分数在子集上的第一个最大值，不另算 `dhat`。`dhat` 每次 64 个先验一批（同 CL253）。
5. **N1–N4 的方向场与限幅**。N3 对 {t, t²} 的最小二乘用 `numpy.linalg.lstsq`（`rcond=None`），x、y 两个分量各为一列右端项。N4 每个窗口、每个 (a, α) 调用一次 `numpy.linalg.lstsq`，基为 5 列 60 维向量。"u 为 0"按 mean_t |u_t| = 0（精确等于 0）判定；N2 按 g = 0、N5 按 s_d = 0、N6 按内积精确等于 0 或该层没有训练窗口判定。被强制不出手的窗口修正置为 0、门槛分数置为 NaN（`cl259_core.gate_nan`），再交给 `cl245_core.grid_candidates`；外层评估用 `cl248_core.gated`（只有分数有限且 > τ 才出手）。
6. **N5**。d 用 `cl243_core.x_only(r̂)`。
7. **N6**。`numpy.linalg.svd(…, full_matrices=False)` 的 `Vt[0]`；x 分量之和 < 0 时取反（恰为 0 时不动）；除以 mean_t |v_t|。层取 `pri10[K]['strata']`（切点由 `elig[K]` 的 v0 定出，对全部窗口都有定义）；窗口所在层不在拟合结果里即"该层没有训练窗口"。v_k、m_k 对 15 个大小不超过 2 的排除集各拟合一次，与 α 无关。
8. **并列规则**。N1–N4 与 N6：`cl259_core.select_step`，在 U 与最大值相差不超过 `PC.SEL_TOL_MM` 的候选中按（较小 s 或 κ，较大 α，较低出手率，较小网格点）取第一个。N5：`select_n5`，按（较小 b，较小 λ，较大 α，较低出手率，较小网格点）。各选择臂：`cl253_core.select_joint3`；纯方向档的 λ 记为 +∞，因此排在 λ = 10 之后。S_dir 只有纯方向档，并列时先取较大 α，再照 P6。
9. **纯方向档**。分数 = −1000 × Σ_t x_t ÷ 30，其中 |r̂_t| > 0 的帧 x_t = δ_t · r̂_t ÷ |r̂_t|，|r̂_t| = 0 的帧 x_t = |δ_t|；r̂ 用未乘 λ 的 `BASEB`。在替换行上取第一个最大值（`numpy.argmax`，同 `best_first`）。
10. **S⁺_cheap**。`dhat` 分数与纯方向分数都在 `cl244_core.cheap_Y` 的近似轨迹上算；实现收益取所选替换在真实输出上的 D_c。"所选动作落在采样的一行一列之外"按 `cl248_core.cheap_set(L_w, 14, 13, i0)` 判定。
11. **S_donor**。`cl259_core.first_donor`：只把可替换窗口的子数组传给 `cl240_core.donor_pools`（tiers = `cl243_core.stratum_p3(v0)`，days = dev 的日序号，排序键 = 1 + |v0|，窗口号 = window_id），取返回池的第一个，下标映射回全体序号。三个系统共用同一组供体（供体由无标签量决定）。打分 `dhat(Y_d, s0_d, λ r̂_w)`，实现增量 `gains(Y_d, s0_d, Y_d[s0_d] − r_w)` 在所选动作上的值，r_w 按规格第 0 节的规则取（内层用 `R_of[model_key(a, fold(w))][w]`，外层即 `Rout[w]`）。
12. **S_perm**。`cl259_core.perm_partner`：按（折，P3 速度层）分组，组内按 dev 序号升序，取下一个（末尾取第一个）。配对与外层折 a 无关；用的是同一 (a, α) 设定下配对窗口的 `BASEB`。
13. **S_rand58**。`cl259_core.rand_subset`：`Generator(PCG64(SeedSequence([20261118, 59, k]))).choice(14 L_w, size=min(58, 14 L_w), replace=False)` 后升序，k 为窗口的 dev 序号（0 起）。
14. **总收益**。N1–N6 与 C、CG：G_c + 增量（不出手处增量为 0）。各选择臂：`cl245_core.total_with_action`（同 CL253 的 S）。
15. **每个臂的量**。U、对 C-med 的增量与带：`cl245_run.qblock`（v1.2 `Reporter.mean_q`）。出手率给出占全部 2,915 个窗口与占可替换窗口两种。"出手窗口上的平均收益与胜率"按窗口等权，胜率为增量 > 0 的比例。三系统平均：点值为三个系统的算术平均，带由逐日平均的序列算出（`cl253_run.avg_tree` → `Reporter.average`）；计数与窗口等权量取三个系统数值的算术平均。
16. **保留比例**为两个三系统平均增量（点值）之比（`cl259_core.retention`）。
17. **读法的机械归类**写在冻结的代码里（`cl253_core.state`、`cl259_core.reading_62`、驱动末尾的 `readings`），报告只转录归入的档位。
18. **规格清单之外多算的一项**：S(F0) − CG(F0)。它是 CL253 的描述量，这里只作复现对照（2.5 节末行）。
19. **测试钩子**。驱动里有四个只用于本机合成数据测试的开关（供体取自己、配对取恒等、子集取全部替换、S⁺ 只留 8 个 λ），只有配置里写了 `synthetic_test` 才允许打开；241 上的两份配置都没有这个键，本次运行中全部关闭（第 4 节末行）。
20. **线程与进程**。单进程，OMP / MKL / OPENBLAS 线程数 4（与 CL253 相同），`nice -n 19`，不使用 GPU（`CUDA_VISIBLE_DEVICES=` 置空）。没有使用工作流、多代理编排或子代理。

### 5.2 测试（步骤 1；都不读真值）

`code/tests/test_cl259.py`，9 项，241 上（ssh_log #451）与本机都通过：

| 测试 | 内容 | 结果 |
|---|---|---|
| `test_N134_step` | N1、N3、N4：修正的 `gate_score` 与 s 之差 ≤ 1e-9 mm（8 个 s）；u 为 0 的窗口修正为 0、分数为 NaN、τ = −∞ 时也不出手 | 通过 |
| `test_N2` | g ≤ s 时 c 与 r̂ 逐位相同；g > s 时 `gate_score(c)` = s（≤ 1e-9）；g = 0 不出手 | 通过 |
| `test_N3_exact` | r̂ = b·t + a·t² 时 u = r̂（≤ 1e-9） | 通过 |
| `test_N4_exact_and_degenerate` | r̂ = M[k] − M[k0] 时 u = r̂（≤ 1e-9）；6 个模态完全相同时 u 恰为 0、不出手 | 通过 |
| `test_N5` | c 的 y 分量恒为 0；λ·s_d ≤ b 时 c = λ d；否则 `gate_score(c)` = b（≤ 1e-9）；s_d = 0 不出手 | 通过 |
| `test_N6` | 残差全是同一形状的倍数时 v_k 与该形状成比例、mean_t \|v_k,t\| = 1、x 分量之和 ≥ 0；出手窗口上 `gate_score(c)` = κ·m_k（≤ 1e-9）；内积为 0 或该层无训练窗口时不出手 | 通过 |
| `test_S_identities` | 供体取窗口自己、配对取恒等、子集取全部替换、S⁺ 只留 8 个 λ 时，逐窗的分数、所选替换、实现收益与照 `cl253_run.py` 写法算出的 S(F0) 逐位相同；同一窗口两次抽取的下标相同；候选相同时选择相同；纯方向档并列时排在 λ = 10 之后 | 通过 |
| `test_pure_direction` | 各帧 r̂ = (1, 0)、两个替换偏移 (−1, 0) 与 (1, 0)：纯方向档与 `dhat` + `best_first` 选同一个动作；r̂ = 0 的帧手算核对贡献为 −1000·\|δ\| ÷ 30 | 通过 |
| `test_label_free_signatures` | 代码审读的机械部分，见 5.3 | 通过 |

另在本机用合成的窗口结构与合成账本把驱动整体跑通（不连 241，不读任何真实数据）：`cl248_run.py`、`cl253_run.py`、`cl259_run.py` 依次运行，四列总收益与 `cl253_run.py` 的输出逐位相同；打开四个测试钩子时 S_donor、S_perm、S_rand58、S⁺ 的逐窗总收益与出手集合都与 S(F0) 逐位相同（三个系统）；把参照值改动 1e-9 后驱动以 rc = 4 停下，只写 `REGRESSION_FAILED.json`。

规格第 1 节回归核对的干跑版在 241 的干跑里做（241 上找到了 CL253 的干跑输出 `cl253_swapinfo/v1/dry_out/PER_WINDOW_s*.csv`）：三个系统四列逐位相同。干跑（步骤 2）rc = 0，用时 1:24:25。详见 `CODE_FREEZE_CL259.md`。

### 5.3 代码审读：逐窗的方向场与门槛分数函数不接触真值

逐窗计算方向场、限幅修正、门槛分数、替换分数与配对的函数及其参数：

| 函数 | 参数 |
|---|---|
| `cl259_core.n3_field` | `rhat` |
| `cl259_core.n4_field` | `rhat, M, k0`（M 为 S0 的 6 个原生模态，k0 为 Top-1 模态） |
| `cl259_core.step_corr` / `n2_corr` | `u, s` / `rhat, s` |
| `cl259_core.n5_corr` | `rhat, lam, b` |
| `cl259_core.n6_lookup` / `n6_inner` / `n6_corr` | `fit, strata` / `rhat, V` / `ip, V, mk, has, kappa`（fit、V、mk 为已拟合的参数） |
| `cl259_core.gate_nan` | `score, ok` |
| `cl259_core.dir_scores` / `pick_dir` | `delta, rhat` / `Y, s0, sw, base` |
| `cl259_core.prior_stack` / `pick_dhat` | `base, lams` / `Y, s0, sw, pri, subsets, chunk` |
| `cl259_core.window_scores` | `Y, s0, sw, base, subset, cheap, donor, perm_base, lams, n8`（Y 为已存的 Top-1 预测轨迹） |
| `cl259_core.rand_subset` / `perm_partner` / `first_donor` / `in_cheap_set` | `dev_index, n_swaps, m` / `fold, tier, repl` / `tier, day, v0, window_ids, repl` / `j, L, i0, n_occ` |
| `cl248_core.gate_score`、`cl243_core.x_only`、`cl244_core.cheap_Y` | `p`；`ebar`；`Y, sw, s0, L, o0_idx, i0` |

这些函数的参数里没有本窗的真值、e、r 或标签（`test_label_free_signatures` 按参数名机械核对一遍）。r̂ 是岭回归对特征的预测，模型用训练折的 r 拟合，被预测窗口自己的 r 不进入。

拟合函数只读训练窗口的残差：`cl244_core.Ridge` 的拟合目标是 `R_of[K][allowed[K] & repl]`；`cl259_core.n6_fit(res_train, strata_train)` 在驱动里的唯一调用是 `n6_fit(R_of[K][elig[K]], pri10[K]['strata'][elig[K]])`，`elig[K]` 是排除集 K 之外的可替换窗口，与产生 r̂ 的那次岭回归所用的窗口相同。

真值、e、r 只进入：第一遍的 e、C-med 修正与残差的构造、岭回归与 N6 的拟合目标、评估函数（`corr_gain`、`c_outer`、`cg_outer`、`cl259_core.window_realized`）、内层选择的 U，以及与标签表的逐值核对。

### 5.4 访问日志

`T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md` 第 40 条（读取之前追加，运行之后补记时间与查看）。追加前文件 SHA `a737ad14…`；追加只在文件末尾写入，原有内容未改。

### 5.5 241 上的写入与资源

只在新建目录 `/home/thsxw/cl131/cl259_dirprior/` 下写：

- `v1/`：部署包与解出的 17 个文件、`run1.sh`、`tests.log`、`dry_out/`（干跑输出）及其日志；
- `real/`：`run2.sh`、`out/`（`SUMMARY.json`、`RUN_CHECKS.json`、`PER_WINDOW_s*.csv`）、`run.stderr`、`run.time` 等；
- `tmp/`：TMPDIR（空）。

`/mnt/evo` 上没有写任何东西；没有使用 GPU；没有碰任何进程；没有用 `sudo`；没有向已有终端发送输入；没有读 confirmation、封存集、非自车目标的真值或任何 WOMD 文件；没有做新的前向，没有训练神经网络。VPN 全程未断，没有用过 `rasdial`。

资源（`/usr/bin/time -v`）：

| 运行 | 墙钟 | 用户态 CPU（s） | 内核态 CPU（s） | CPU 占用 | 最大常驻内存 |
|---|---|---|---|---|---|
| 干跑（#451，11:39:39 – 13:04:05） | 1:24:25 | 2020.02 | 897.12 | 57% | 1,841,072 kB |
| 真实运行（#461，13:06:37 – 14:37:19） | 1:30:42 | 1892.22 | 1829.69 | 68% | 1,886,548 kB |

开工前（#450，11:24）：`nproc` 24，负载 31.67 / 39.27 / 41.25，GPU 0 / 1 已被其他任务占用（27.1 GB / 10.3 GB，本任务不用 GPU）。真实运行启动时（#461，13:05:38 开始核对 SHA，进程 13:06:37 启动）负载 21.27 / 28.24 / 31.72。

本任务的 ssh_log 调用：#450（只读探查）、#451（部署、合成测试、启动干跑）、#452 / #455（等待干跑）、#453（只读查看进度）、#460（取回干跑的汇总与日志）、#461（核对 SHA、启动真实运行）、#462 / #463（等待）、#464（取回真实运行输出）。#454、#456–#459 属于并行会话。

### 5.6 交付文件

见 `SHA256SUMS_CL259.txt`。逐窗标量（N1–N6 的门槛分数、各臂是否出手、各臂总收益、S⁺_cheap 所选动作是否落在采样行列之外、供体与配对窗口的 dev 序号、S_rand58 的子集大小）在 `results/real/out/PER_WINDOW_s*.csv`；其中不含 e、r 或真值坐标。
