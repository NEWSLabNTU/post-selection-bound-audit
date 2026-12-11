## 5. 实现细节、测试、访问日志、241 上的写入与资源

### 5.1 新增实现细节（规格没写到、由执行方决定的）

沿用 CL244 / CL245 / CL247 / CL248 已执行做法的部分不再列出。

1. **代码结构**。`cl253_run.py` 以 `cl248_run.py` 为底本：CL248 v1.1 模式的代码段（F0 的耦合调参三臂、F1 的解耦调参三臂）从 `cl248_run.py` 逐行复制，只去掉 F2、F3 与不参加回归核对的输出；被绑定的 core 文件原样复制、原样调用。10 个被绑定文件的 SHA 在进程启动时再核一次。
2. **回归核对的次序**。每个系统：读完真值后先核对 G_c（对 CL244 的 `gain|C-med|P10` 与 CL248 的 `baseline` 列）；第二遍之前核对 `C|F1`、`CG|F1`、`CGc|F0` 三列以及每折的 α、C 的 λ、CG 的 λ / τ；第二遍之后核对 `S|F1`、`Sc|F0`。任何一项不同即以 rc = 4 停下，只写 `REGRESSION_FAILED.json`。新量在该系统的五列全部通过之后才聚合；三个系统都通过之后才写输出文件。B 部分的内层选择与第二遍的打分为了只读一遍账本，与 CL248 模式的打分在同一遍里完成（在内存中，核对通过之前不聚合、不输出）。
3. **第二遍打分的先验数**。每个可替换窗口 665 个：CL248 模式 F1 的 5 折 × 12 个 λ，耦合 F0 的 5 折，B 部分 3 个特征集 × 5 折 × 5 个 α × 8 个 λ。
4. **B 部分的内层预测**。每个 (特征集, α)：训练窗口属于折 b 时用排除 {a, b} 的模型，外层折窗口用排除 {a} 的模型（同 CL248）。C 的候选为 5 个 α × 9 个 λ；CG 与 S 的候选为 5 个 α × 8 个 λ × P6 的 12 个网格点。CG / S 的并列规则写成 `cl253_core.select_joint3`：U 与最大值相差不超过 `PC.SEL_TOL_MM` 的候选中，按（较小 λ，较大 α，较低出手率，较小网格点）取第一个。
5. **A1**。出手集合为 s_w > τ 的可替换窗口。"出手率"同时给出占全部 2,915 个窗口与占可替换窗口两种。"涉及的天数"为出手窗口所在的不同 vehicle-day 数。分数箱只含可替换窗口；s_w < 100 的窗口不进入任何箱。三系统平均一栏里的计数、出手窗口上的窗口等权量、"去掉最大 k 天"是三个系统各自数值的算术平均；增量的带由三个系统逐日平均的序列算出（`Reporter.average`）。"去掉最大 k 天"照 CL248 补充 02 的代码：按日贡献（该日窗口的 α_w × 增量之和）从大到小排序，去掉前 k 天，不论这些天的贡献是否为正。
6. **A1 判据 3** 用每个系统增量的点值是否 > 0。
7. **A2**。J_r 用 `cl248_core.gate_score(Rout)`（与 `scaled_donor_fields` 内部的量纲算式相同）。`donor_pools` 只传入可替换窗口的子数组（tiers = `cl243_core.stratum_p3(v0)`，days = dev 的日序号，窗口号 = window_id），返回的下标映射回全体序号。对象 (i) 的修正为该窗口所在外层折的 λ* × p_w，出手与真实增量取 CL248 模式重算的 CG(F1) 臂（已与 CL248 逐位核对）。"真实增量"与"安慰剂增量"都只在"出手且供体池非空"的窗口上非零。"安慰剂 ÷ 真实"是两个三级均值点值之比；三系统平均一栏是两个三系统平均之比。
8. **A3 / C 的配额**。⌈q·n⌉ 先把 q·n 四舍五入到 9 位小数再取上整，避免二进制误差多取一个窗口。并列按 dev 窗口序号小者在前（对 −分数做稳定排序）。
9. **A3 的出手窗口**。两个总体（全部窗口、可替换窗口）各自排序取前 ⌈q·n⌉ 个；r 用每个窗口自己所在折的 `Rout`（对全部 2,915 个窗口都有定义）。
10. **C：票数**。m(a) 用 `cl240_core.ade_mm(M, Ŷ_a)` 的 argmin（`cl247_core.decompose` 的规则；`decompose` 本身要传真值，所以没有直接调用，而是对一个窗口的全部替换一次算出 (14 L_w, 6) 的距离矩阵）。g_sw 等于 CL240 的 `mean_abs_delta`。投票臂 V 的可出手窗口不足 Q 个时全部出手。
11. **C：差距臂**。k0 为存储概率的 argmax（并列取小下标）；p 归一后，k2 为 k ≠ k0 中 p 最大者（并列取小下标）；分数为 −(p[k0] − p[k2])。
12. **C2 的秩**。在可替换窗口内对 g_nat、g_sw、f 各自取平均秩（`cl240_core.avg_ranks`）再相加。
13. **D：供体**。池为 `donor_pools(tiers, days, J0, window_ids)`，其中 tiers、days 与 CL240 一样取自 `window_quantities.csv`（v0_mps、vehicle_day），J0 为第一遍算出的 J(S0)。抽取为 `stream(seed_no, window_no)` 的第一次 `integers(0, len(pool), size=20)`；seed_no 读自 CL240 的 `config_real.json`（1 / 2 / 3），window_no 为窗口在 window_id 字节序中的序号。e′ = `scaled_donor_fields(E[供体], J0w)`，J0w 照 CL240 第二遍的算法取 `ade_mm(ŷ_0, ŷ_0 − e)`。
14. **D：聚合**。H̄_nat 与各 H̄′_nat 用 v1.2 `Reporter.mean_q`（与 CL247 相同，带也由它给出）；"可替换窗口"一套只在可替换窗口上取三级均值（对应 CL247 的 `H_nat_on_replaceable_windows`）。比值 = H̄′_nat ÷ H̄_nat；三系统给出"均值之比"与"各系统比值的平均"两种（同 CL240）。另报 H_nat − H′_nat 的逐窗差的三级均值与带。换对象供体上界与 CL240 的核对用 CL240 自己的聚合（`cl240_run.Agg`）。
15. **D 的三项核对都只记录，不作为中止条件**（规格第 1 节的回归核对才是中止条件）。
16. **读法的机械归类**写在冻结的代码里（`cl253_core.state`、驱动末尾的 `readings`），报告只转录归入的档位。
17. **线程与进程**。单进程，OMP / MKL / OPENBLAS 线程数 4，`nice -n 19`，不使用 GPU（`CUDA_VISIBLE_DEVICES=` 置空）。

### 5.2 测试（步骤 1；都不读真值）

`code/tests/test_cl253.py`，6 项，241 上与本机都通过：

| 测试 | 内容 | 结果 |
|---|---|---|
| `test_B_single_grid_tau_minus_inf_cg_equals_c` | α、λ 网格各只留一个值且 τ = −∞ 时，CG 逐窗等于 C（8 个 λ 各试一次） | 通过 |
| `test_A3_beta_zero_and_one_hot` | β = 0 时增量恒为 0；概率为独热时 d_w = 0、g_nat = 0、三个 β 下增量为 0 | 通过 |
| `test_C_votes` | 6 个原生模态两两不同；全部替换等于 Top-1 时 f = 0、没有 m_vote、任何配额下都不出手；全部等于第 j 个模态（j ≠ k0）时 m_vote = j、f = 1（k0 取遍 0–5，L 取 1、3、7） | 通过 |
| `test_A2_self_donor` | 供体换成窗口自己（r′ = r）时安慰剂增量与真实增量逐位相同（50 个窗口 × 3 个 λ） | 通过 |
| `test_D_identity` | e′ = e 走安慰剂路径时与 H_nat 逐位相同（200 组；轨迹与真值取 float32 可表示的数，与账本的存储精度一致） | 通过 |
| `test_label_free_signatures` | 代码审读的机械部分，见 5.3 | 通过 |

规格第 1 节回归核对的干跑版在 241 的干跑里做（241 上找到了 CL248 v1.1 的干跑输出 `cl248_fwdinfo/v2/dry_out/`）：三个系统五列总收益与基线逐位相同。干跑（步骤 2）rc = 0，用时 2:15:23。详见 `CODE_FREEZE_CL253.md`。

### 5.3 代码审读：特征、门槛分数、票数的函数不接触真值

计算特征、门槛分数、票数与出手集合的函数及其参数：

| 函数 | 参数 |
|---|---|
| `cl248_core.f1_extra` | `traj_s0, probs_s0` |
| `cl248_core.delta_stats` | `delta` |
| `cl248_core.gate_score` | `p` |
| `cl244_core.s0_summary` | `traj_s0, probs_s0` |
| `cl253_core.nat_direction` | `f1x` |
| `cl253_core.g_nat` | `d` |
| `cl253_core.votes` | `Ysw, y0, M, k0`（y0 是 S0 的 Top-1 预测轨迹，不是真值） |
| `cl253_core.gap_second` | `probs` |
| `cl253_core.quota` / `top_q` / `rank_sum` / `score_bin` | `q, n` / `score, eligible, Q_` / `a, b` / `s` |
| `cl240_core.avg_ranks` | `x` |

这些函数的参数里没有真值、e、r 或标签（`test_label_free_signatures` 按参数名机械核对一遍）。驱动中它们的调用点：`f1_extra`、`delta_stats`、`votes`、`gap_second` 在第一遍里只接收账本数组；s_w = `gate_score(p_w)`，p_w 是岭回归对特征的预测（模型用训练折的 r 拟合，被预测窗口自己的 r 不进入）；出手集合由分数与配额决定。真值、e、r 只进入评估函数（`corr_gain`、`c_outer`、`cg_outer`、`a3_inc`、`mode_switch_inc`、`placebo_gain`、`hnat_true`、`hnat_placebo`）、岭回归的拟合目标与内层选择的 U。

### 5.4 访问日志

`T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md` 第 38 条（读取之前追加，运行之后补记时间与查看）。追加前文件 SHA `2dbdaae5…`；追加只在文件末尾写入，原有内容未改。

### 5.5 241 上的写入与资源

只在新建目录 `/home/thsxw/cl131/cl253_swapinfo/` 下写：

- `v1/`：部署包与解出的 15 个文件、`run1.sh`、`tests.log`、`dry_out/`（干跑输出）及其日志；
- `real/`：`run2.sh`、`out/`（`SUMMARY.json`、`RUN_CHECKS.json`、`PER_WINDOW_s*.csv`）、`run.stderr`、`run.time` 等；
- `tmp/`：TMPDIR（空）。

`/mnt/evo` 上没有写任何东西；没有使用 GPU；没有碰任何进程；没有用 `sudo`；没有向已有终端发送输入；没有读 confirmation、封存集、非自车目标的真值或任何 WOMD 文件；没有做新的前向，没有训练神经网络。VPN 全程未断，没有用过 `rasdial`。

资源（`/usr/bin/time -v`）：

| 运行 | 墙钟 | 用户态 CPU（s） | 内核态 CPU（s） | CPU 占用 | 最大常驻内存 |
|---|---|---|---|---|---|
| 干跑（#410，01:53:32 – 04:08:55） | 2:15:23 | 1507.64 | 2078.24 | 44% | 1,033,836 kB |
| 真实运行（#431，04:11:38 – 05:35:28） | 1:23:50 | 1444.01 | 1477.42 | 58% | 1,061,372 kB |

开工前（#407，01:42）：`nproc` 24，负载 45.17 / 40.57 / 40.42，GPU 0 / 1 已被其他任务占用（21.6 GB / 16.8 GB，本任务不用 GPU）。真实运行启动时（#431，04:10）负载 26.26 / 28.61 / 34.54。

本任务的 ssh_log 调用：#407（只读探查）、#410（部署、合成测试、启动干跑）、#411 / #427 / #429（等待干跑）、#430（取回干跑的汇总与日志）、#431（核对 SHA、启动真实运行）、#432 / #433（等待）、#434（取回真实运行输出）。#408、#409、#412–#426、#428 属于并行会话。

### 5.6 交付文件

见 `SHA256SUMS_CL253.txt`。逐窗标量（分数、票数、是否出手、增量、总收益、H_nat 与各安慰剂上界）在 `results/real/out/PER_WINDOW_s*.csv`；其中不含 e、r 或真值坐标。
