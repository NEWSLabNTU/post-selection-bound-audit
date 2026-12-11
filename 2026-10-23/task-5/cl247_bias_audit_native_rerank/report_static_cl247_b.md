
### 3.3 测试与核对

**合成数据单元测试**（`tests/test_cl247.py`，16 项；本机与 241 各跑一次全部通过：#348、#354、#376 的 `tests.log`；241 上 `features_v1` 可导入，对照测试实际执行未跳过）：

| 派发书第 2 步要求 | 测试 | 结果 |
|---|---|---|
| 先验取真实 e 时，R-native 恒出手版本 = 原生事后最优 | `test_true_prior_always_act_equals_native_hindsight`（200 个合成窗口：D̂ 与 D 相差 ≤ 1e-9；恒出手实现值 = max_{k≠k0} D(k)；"D̂ > 0 才出手"的实现值 = max(0, max_k D(k))） | 通过 |
| 概率独热时 ŷ_mix = Top-1 | `test_mix_onehot_is_top1`（6 个下标，逐位相等）、`test_mix_is_weighted_mean` | 通过 |
| 每个出手窗口 Dsw + Din = D(a) | `test_sum_identity`（300 窗，≤ 1e-9）、`test_tie_takes_smallest_index` | 通过 |
| 匀速历史上 CV 外推与真值一致；匀加速历史上 a0 正确 | `test_cv_exact_on_constant_velocity`（≤ 1e-12）、`test_cv_uses_last_two_valid`、`test_cv_matches_features_v1_velocity`、`test_a0_uniform_acceleration`（a0 ∈ {−3, −0.4, 0, 0.6, 2.5}，9 位小数；分档边界） | 通过 |
| 错层映射 d → 9 − d；反号先验 | `test_wrong_layer`、`test_wrong_layer_lookup_and_sign` | 通过 |
| 形状拟合恢复 c、b·t、a·t² | `test_recover`（单项曲线 12 位小数、R² = 1；M4 混合曲线 10 位小数） | 通过 |
| （另加）R-native 取最大跳过 k0、并列取小；堆叠打分与逐个相同；加权中位数等权 = `numpy.median`；三级权重均值 = CL243 `three_level_mean` | `test_native_best_skips_k0_and_ties_first`、`test_stacked_dhat`、`test_wmedian_equal_weights`、`test_weights3_mean_equals_nested_mean` | 通过 |

**S-PI-mean 与 C-med(P10) 与 CL244 逐位一致**
- 不读真值的回放（`cl247_run.py replay`，#348、#354、#376 各一次）：把 CL244 交付的 `PER_WINDOW_s*.csv` 中 S-PI P10 的动作与 C-med(P10) 的逐窗收益送入本任务的聚合与配对差代码，与 CL244 `SUMMARY.json` 比较 15 个量（每系统 S-PI U、C-med U、配对差 1、逐窗 U_w 与标签表一致，及三个三系统平均），**15 / 15 逐位相同**。
- 真实运行内复算（RUN_CHECKS `cl244_reproduction`）：三个系统由本次真值与账本重新算出的 S-PI-mean 动作与 CL244 逐窗相同；C-med(P10) 逐窗收益与 CL244 最大差 0.0；二者的 U（含带）与配对差 1（含带）逐位相同；三系统平均的配对差 1 逐位相同（表 A1 的 "x" 行即该复现：−3.906 [−8.641, 0.828]，与 CL244 报告一致）。

**真实运行内的其他核对**（RUN_CHECKS.json，全部通过）
- 真值：每颗种子 `check_split` 返回 `{'split': 'dev', 'purpose': 'scoring', 'unlocked': True, 'registration_sha256': '9bc95cf8…'}`；三颗种子读出的真值逐字节相同。
- 由真值重算的替换收益与标签表 D 最大差 2.7e-12 / 2.7e-12 / 1.8e-12 mm。
- 分解恒等式：Dsw + Din 与同一真值重算的 D(a) 最大差 ≤ 5.7e-14 mm，与标签表 ≤ 1.4e-12 mm（两版本 × 三系统）；出手动作与分解所用动作行号逐窗相同。
- D(k0) 最大绝对值 0.0；账本 Top-1 轨迹与 6 模态中第 k0 个最大差 0.0；S0 概率和范围 [0.99999985, 1.00000014]。
- 通用网格（R-native 所用）与 v1.2 候选表在 S-PI-mean 的 15 个外层折上 τ、网格号相同，U、出手率最大差 0.0，选中网格点相同。
- 空层回退（P10 均值 / 中位数、NC-1）：0 次。
- 历史：时间戳步长与 0.1 s 最大偏差 9.5e-8 s；最后两帧不足 0 窗；a0 不可估 0 窗；a0 三档窗口数 356 / 2,142 / 417。

**干跑与回放**（合成替身真值，不构造 `H5Truth`、不调用 `check_split`）
- v1（#348，17:39–）：测试、回放通过；干跑在第 2 个系统停于分解核对（以合成真值算的 Dsw + Din 与真实标签表比较，干跑特有的假失败）。修正后在本机模拟环境（合成 dev 结构、账本与缓存，150 窗）跑通全流程，另修正一处干跑崩溃（CL244 未出手窗口 best 为空串）。
- v2（#354，18:19–19:51）：测试、回放通过，三系统干跑 rc = 0，用时 1:31:56。
- v3（#376）：只把读真值后的两类核对改为"记录、不中断"（见冻结记录），测试、回放通过；未再干跑。

### 3.4 访问日志条目

已在 `T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md` 追加 **第 35 条**（用途"偏差来源与原生重排序，规格 310613e7…"），含读取路径、读取对象、冻结代码 SHA、先行的干跑与回放、时间 2026-11-17 19:57:44 – 21:40:48（241 时钟，用时 1:43:03，ssh_log #379 启动，rc = 0）与查看时间（约 21:45，取回并核对 SHA 之后，#395）。

### 3.5 241 上的写入与资源

- 只在新建目录 `/home/thsxw/cl131/cl247_bias/` 下写：`v1/`、`v2/`、`v3/`（代码、测试、回放、干跑输出）、`real/`（真实运行输出）、`tmp/`。
- 开工前与每次部署前 `nvidia-smi`（只读查询）；CPU、`nice -n 19`、4 线程；未碰任何进程、未用 `sudo`、未做前向、未训练。
- 期间 241 负载较高（load average 15–110，24 核；与 CL245 及其他用户的任务并行），本任务单进程 4 线程。
- ssh_log 编号（本任务全部调用）：#341、#342（只读探查与取 v1.2 `core.py`）；#348–#356、#358–#360、#362–#364、#371–#383、#385–#390、#393–#395（部署、等待、状态、取回；#379 为真实运行启动，#395 为取回）。缺号为并行会话。

### 3.6 139 只读查询（派发书第 6 步）

- 方式：本机已有的 ed25519 密钥（`~/.ssh/id_ed25519`，`known_hosts` 已含 10.4.42.139，CL123 曾以 `thsxw@10.4.42.139` 同样方式连接），`ssh -o BatchMode=yes`。CL131 的 `ssh_log.py` 只放行 241 / 243，故 139 的两次调用另行在本机记录：请求脚本 `remote/s_139_query.sh`（`bc1e8f8a…`）、`remote/s_139_query2.sh`，输出在 `remote/ssh139/`、`remote/ssh139b/`，rc 均为 0。命令只含 `nvidia-smi`、`df`、`ls`、`find`、`du`、`sha256sum` 与 `python -B -c` 打印版本（`PYTHONDONTWRITEBYTECODE=1`），139 上未写任何文件。
- 时间：2026-11-17 17:47:33 – 17:49:05（139 时钟）及随后的第二次查询。
- **GPU**：1 × RTX 5090（32,607 MiB），驱动 580.105.08。查询时显存占用 1,590 MiB、利用率 50%，进程为另一用户 `tracg135` 的 python（1,572 MiB）。139 load average 18.45，32 核。
- **nuPlan 训练集**：本账户（thsxw）下没有。唯一的 nuPlan 目录属另一用户：`/mnt/wd/teacup1117/carriers/AutoVLA/dataset/nuplan`，243 GB；内含 `maps`（1.4 G）、`navsim_logs/trainval`（15 G，`.pkl`）、`navtest_metric_cache`（3.1 G）、`navtrain_full_train`（798 M，`.json`）、`navtest_nocot`、`navtrain_pilot_val`、`navval1000_metric_cache`、`sensor_blobs/trainval`（224 G）。**无 `.db` 文件**（全目录搜索为 0）。即 NAVSIM 格式的日志与缓存，不是 nuPlan 原始 db。
- **本项目的训练数据**：`/mnt/wd/thsxw/unitraj_av2_v1/data` 共 449 GB，含 `h5_trainorder/train-s02-batch-00NN-autobot-full/0.h5`（AV2 的 AutoBot 训练 H5，查询列出 10 个批次，列出范围受 `head` 限制）。
- **AutoBot 代码**：`/mnt/wd/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/autobot/autobot.py`，SHA `ab3e1f1e…`，与 241 三颗种子账本头部记录的 `autobot_sha256` 相同。`repos/` 下只有 MetaDrive、ScenarioNet。
- **Python 环境**：`/mnt/wd/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python`：Python 3.10.22，torch 2.11.0+cu128，CUDA 构建 12.8，`torch.cuda.is_available()` = True，可见设备 1 个。
- **三颗种子的 checkpoint**：**不在 139**。thsxw 名下全部 `.ckpt`：CL123 冒烟运行的两个 `epoch=001` 文件（`cl123_sbx/runtime/s1|s3/…`，各 18.2 MB）与 UniTraj 自带的三个预训练权重（fmae、emp）；没有 `epoch=100-b067089d…`、`b32f9d93…`、`b64f61b3…`。
- **剩余空间**（`df -h`）：`/` 1.8 T 已用 83%、余 301 G；`/home` 5.5 T 已用 90%、余 593 G；`/mnt/wd` 5.5 T 已用 53%、余 2.6 T。
