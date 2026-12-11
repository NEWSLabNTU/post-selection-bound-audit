# FREEZE_RECORD_CANDIDATE：策略阶段流程代码的冻结候选（CL162）

- 状态：**候选，未冻结**。审查方看过后才冻结（v1.0 P2 第 6 条第 3 步）。冻结前后这份代码都没有连接过任何真实标签；连接标签的唯一入口 `cl162/labels.py: open_label_table()` 只接受头部带 `"synthetic": true` 与标记串 `CL162-SYNTHETIC-LABELS-NOT-DERIVED-FROM-ANY-LEDGER` 的标签表，没有真实标签的解锁路径（由另一次派发提供）。
- 依据：`POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md`（3e59ed99…5a8945de）、补充说明 1（1deccd58…20c220712）、上位冻结修订稿（9bc95cf8…de3390fd）。
- 本文件逐项列出登记留给代码规定的细节及其取值。v1.0 P2 第 6 条第 3 步：冻结的代码是训练过程与全部数值细节的最终规定。
- 代码文件与 SHA-256 见文末"绑定"一节。

## 1. 参数初始化

| 项 | 取值 |
|---|---|
| 网络 | `LayerNorm(d) → Linear(d, 64) → SiLU → Linear(64, 32) → SiLU → Linear(32, 1)`，d = 111（G_direct、G_rank）或 43（P_del）；与 Q2 `Ranker`（`train_select.py` 9a20d4d2）同构 |
| 初始化方法 | PyTorch 2.11 的模块默认初始化：`Linear` 权重 `kaiming_uniform_(a = √5)`，偏置 U(−1/√fan_in, 1/√fan_in)；`LayerNorm` 权重 1、偏置 0、eps = 1e-5、带仿射参数 |
| 初始化的随机数 | 在 CPU 上构造模型：`torch.random.fork_rng(devices=[])` 内 `torch.manual_seed(init_seed)` 后构造，再 `.to(device)`。不影响全局随机状态 |
| init_seed | `SeedSequence([seed, 1]).generate_state(1, uint64)[0] mod 2^63`，seed 为 P5 的派生种子 s × 100 + 10a′ + b′ |

## 2. 随机流及其算法

每次拟合两条互相独立的流，都由 P5 的派生种子 seed 经 numpy `SeedSequence` 派生：

| 流 | 算法 | 用途 |
|---|---|---|
| 初始化流 | torch CPU 默认生成器（mt19937），种子 = init_seed（上表） | 只用于参数初始化 |
| 抽样流 | `numpy.random.Generator(PCG64(SeedSequence([seed, 2])))` | 训练中的全部抽样 |

- 派生种子：嵌套内层 (a, b)、外层整折 (a, 5)、最终策略五折留出 (5, b)、最终 40 天 (5, 5)；G_direct、P_del、G_rank 用同一组种子（G_rank 的两条流与 G_direct 相同，训练目标不同）。
- 合成标签的生成：`Generator(PCG64(SeedSequence([162000, kind, system index, part])))`，kind：noise 1、planted 2、heavy 3（只用于测试，不属于策略流程）。
- 重抽带：登记的 `stat_inference.py`（f102a34b）内部的 `PCG64(20261021)`，10,000 次，每次 `analyze_effect` 调用重新建立索引束；本代码不另设随机流。

## 3. 抽样的实现

- **MSE 回归（G_direct、P_del）**：训练表的行按 window_id 的 UTF-8 字节序、槽位号、候选 ID 字节序排列（即特征表的行序）。权重 p = P5 行权重 ÷ 其 `math.fsum` 之和。每一步：`u = rng.random(8192)`（float64，[0, 1)），`idx = searchsorted(cumsum(p), u × cumsum(p)[-1], side='right')`，再截到最后一行。批内不加权，损失 `mean((f(x) − y/100)²)`。
- **G_rank**：每一步先 `u = rng.random(64)`，按窗口份量 1 ÷（训练日的 recording 数 × recording 的评估窗口数）归一后的累积和同样用 searchsorted 抽 64 个可替换窗口（有放回）；然后按抽中的顺序，对每个窗口依次 `ia = rng.integers(0, n, 512)`、`ib = rng.integers(0, n, 512)`（n = 该窗口动作数），即有放回的有序对，a 与 b 独立均匀，a = b 的对因 |D_a − D_b| = 0 ≤ 0.01 mm 自然被剔除。BCE 项在该窗口全部动作上算（|D| ≤ 0.01 mm 的不计），RankNet 项在 512 对上算（|D_a − D_b| ≤ 0.01 mm 的不计）；无剩余元素的项记 0；窗口损失 = 2 × BCE + RankNet，一步的损失 = 64 个窗口损失的平均。实现上把每个窗口的平均写成带系数 1/(剩余数 × 64) 的加权和，三组行（全部动作、a 端、b 端）拼成一次前向，以免对带梯度的张量做 gather/scatter。
- **步数**：每一次参数更新抽一个批；快照在第 T 次 `optimizer.step()` 之后立即取（`state_dict` 的深拷贝到 CPU）。外层整折拟合与最终 40 天拟合只需要 T* 的快照，代码只训练到 T* 步：抽样流与更新顺序与训练到 10,000 步完全相同，所以 T* 处的参数逐位相同。

## 4. 数据类型转换

| 环节 | 类型 |
|---|---|
| 特征表 | float64（x(o, i) 111 列、x(o) 43 列） |
| 标准化参数 | float64：加权总体均值 Σp·x、加权总体方差 Σp·(x − 均值)²，按 20 万行分块、numpy 逐元素相乘后按列求和；标准差 < 1e-6 的列记入掩码 |
| 标准化输出 | float64 中做 (x − 均值)/标准差 并截到 [−10, 10]，掩码列置 0，再转 float32 |
| 标签 | float64 mm；训练目标 y/100 后转 float32 |
| 模型与优化 | float32（FP32），AdamW，lr 1e-3 恒定，β (0.9, 0.999)，ε 1e-8，权重衰减 1e-4，作用于全部参数（含 LayerNorm 与偏置，PyTorch 默认单一参数组），`zero_grad(set_to_none=True)` |
| 预测 | float32 前向（每批 65,536 行），转 float64；MSE 模型 ×100 得 mm，G_rank 保留原始分数 |
| 聚合 | float64，三级聚合的每一级都是 `math.fsum(values)/n`（与 cl100 `ego_scorer.aggregate` 相同的算法，T3 逐位一致） |
| 分位数 | float64，Hyndman–Fan 第 7 型，自写（n = 1 时取该点） |

## 5. 确定性设置

- `torch.use_deterministic_algorithms(True)`；`torch.backends.cudnn.benchmark = False`；`torch.backends.cuda.matmul.allow_tf32 = False`；`torch.backends.cudnn.allow_tf32 = False`；`torch.set_float32_matmul_precision('highest')`；`torch.set_num_threads(--threads)`。
- GPU：环境变量 `CUBLAS_WORKSPACE_CONFIG=:4096:8`，`CUDA_VISIBLE_DEVICES` 只给一张卡。
- CPU：`OMP_NUM_THREADS`、`MKL_NUM_THREADS`、`OPENBLAS_NUM_THREADS` 与 `--threads` 相同。
- 输出：`--out` 下没有时间戳与耗时；JSON 用 `sort_keys`、浮点用 Python `repr`；权重与标准化参数用自定义的无时间戳容器（`.bin` 原始字节 + `.json` 索引），不用 `torch.save`（含随机的序列化 id）或 `np.savez`（zip 时间戳）。耗时与内存写在 `--out` 之外的 `--timing` 文件。
- 平台记录：`CONFIG.json` 的 `platform` 字段（Python、numpy、torch、CUDA 版本、设备名）。同一平台同一命令可重复（T6）；不要求跨平台逐位相同，冻结的权重文件为最终依据（P5）。

## 6. 快照时点

- 预算网格 T ∈ {1,000, 3,000, 10,000}；快照在第 T 次参数更新之后立即取（见第 3 节）。
- 嵌套内层与最终五折留出拟合训练到 10,000 步并取三个快照；外层整折拟合与最终 40 天拟合训练到所选 T*。

## 7. 梯度裁剪

- Q2 的实际做法（`train_select.py` 9a20d4d2 第 90 行）：每一步 `loss.backward()` 之后、`opt.step()` 之前调用 `torch.nn.utils.clip_grad_norm_(net.parameters(), 5.0)`，即对全部参数的梯度按总 L2 范数裁剪到不超过 5.0（默认 `norm_type = 2`、`error_if_nonfinite = False`）。Q2 的这一步用于它自己的成对排序损失。
- 本代码：裁剪做成参数 `--clip`（`none` 或一个最大总 L2 范数），三个学习型策略共用；实现与 Q2 相同的调用位置与函数。默认值写为 `none` 只是占位，**取值由审查方在冻结时定**。合成测试中两种取值的对比见 `REPORT_CL162.md` 第 6 节。

## 8. 其余由代码写定的细节

- 训练权重中"所在 recording 的评估窗口数"取该 recording 全部评估窗口（含不可替换的窗口），"所在训练日的 recording 数"取该日有评估窗口的 recording 数；归一用 `math.fsum`。
- 训练表权重和为 0：抛出 `FitStopped`，不产出模型；该策略在该系统上记为失败，阳性对照记为未完成。训练损失或预测出现非有限值同样停止。
- G_direct 的窗口分数与动作：该窗口全部合法替换的最高预测分，`argmax` 取第一个（账本顺序：o 槽位号升序，再 i 的账本顺序）。P_del：14 个槽位的最高预测分，并列取槽位号小的。
- H_cv：ego 第 19、20 帧不都有效时该窗口没有可评分对象（不可评分，恒弃权）；dev 上这种窗口为 0 个。
- 阈值：网格 12 点按 P6 编号；S 为空时 12 个点都按全弃权（τ = +∞）处理，选择准则因此落在第 1 点；出手条件 s_w > τ。
- 选择准则：U_max − U ≤ 1e-6 mm 的候选里依次取动作率（日等权均值，全精度）最小、T 最小（H_cv 视为相同）、网格编号最小。
- 重抽带：调用登记的 `stat_inference.analyze_effect()`，每个 vehicle-day 一行 `{city, vehicle_day, B: 1.0, D: 日值}`，`replicates = 10,000`、`seed = 20261021`；城市层取折表 `city_stratum`（"未认证"自成一层，与登记代码的 `EXPECTED_CITIES` 一致）；`expected_cities` 默认传 dev 的 5 个层（开关 `--band-strata`）。
- 报告开关：`--band-scope listed|all_day_means`、`--band-strata dev|present`（见 REPORT 第 8 节的歧义清单）。

## 9. 绑定

冻结候选 = 241 `policy_pipeline_v1_0/code_s2/` 的部署 tar `55c174272d7d961e5535a01f8c60e514557984cd8dcb3e3595b7d067cd745751`（本机 `remote\deploy_cl162_stage2.tar`），阶段 2 与 T8 都用它运行：

| 文件 | SHA-256 |
|---|---|
| `cl162/features_v1.py` | aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5 |
| `cl162/labels.py` | 3580845ffb739555b9db9e213a46107e9347e24b53e0d914bc15d68181ab2f5d |
| `cl162/core.py` | 44d0ecd497666e39da15241f794acdd37fc676ac73e54ea621d8b1ce041e1eca |
| `cl162/report.py` | 96f859966533474638c144a3a2a90a2e8dcce50582d58d50c41f5d889c70c2fa |
| `cl162/run_pipeline.py` | bc484b3428fb06ebc5ad9892389b04c8a4c5cb73243aac11463794a09d2d9159 |
| `cl162/compare.py` | f35703fafdf094463ec7383b2ee31995ecb3eff3d82dce6aa865a9bd6594bbac |
| `tests/test_cl162.py` | 6ca09fa4ba54028d11b8978f03c2c64ec182a23afbc7835c060f25fcf1aa6e53 |
| 特征列清单 `columns_v1_0.csv` | 33b4d0ada9deba33…（全文见 `results\features\MANIFEST.json`） |

T8 平台：Linux 6.8.0-138，Python 3.10.22，numpy 2.2.6，torch 2.11.0+cu128（CUDA 12.8），NVIDIA GeForce RTX 5090（GPU1），`--threads 4`，`CUBLAS_WORKSPACE_CONFIG=:4096:8`。

审查方在冻结时需要定：梯度裁剪取值（第 7 节）；REPORT 第 8 节第 1–3 条的读法（前两条有开关，第 3 条没有）。
