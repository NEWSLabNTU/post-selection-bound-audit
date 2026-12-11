# 重排后预跑作业申请草稿（CL107 C，2026-11-07，未申请，未授权）

本草稿只供审查，不申请启动。20 根都已补齐，剩余阶段终态为 `completed_verified`（2026-11-07 21:14:59 CST），启动 stdin 已经能够生成，见第 2 节。

**r7 更新（第二次预跑 s02）：**
- s01 已于 2026-11-08 01:22:33 CST 启动一次（PID 3125464），终态为 `inconclusive`：身份核对 `identity_passed`；workers 2 的 PSS 记录在区间内有 123 次完整采样，而旧规则要求至少 124 次，因此被判无效（见 `STATUS_READ_01_REPORT_PRERUN.md`）。s01 永不再启动，它的部署目录和证据只读。
- 计数规则已改（见第 3 节第 5 步）。s02 使用新的部署目录 `P/code/task_CL107_prerun_s02`、新的写入域 `P/runtime/task_CL107_prerun_s02`、新的启动锁 `prerun.lock.s02`、新的 gate 名 `prerun_s02` / `prerun_status_s02`，以及新的批准行，不复用 s01 的任何东西。
- 身份核对和两次吞吐测量全部重跑，顺序和参数与 s01 相同。
- **两次身份结果必须一致：** s02 的新 manifest SHA 必须等于 s01 的 `3ffda6be5f2c0d6eb54de639699a3994a21ef712fd29127475be0d0d9ae48b7e`，且 s02 的身份状态也必须是 `identity_passed`；读回时如果两次结果不同，就停下报告。

## 1. 作用

正式 v3 启动之前，用 v3 配置和同一条 rev10 读取路径做两件事：

1. 确认训练样本序列与旧运行完全相同；
2. 测量 workers 2 和 workers 4。

预跑全程不建模型、不建优化器，`CUDA_VISIBLE_DEVICES=''`，不调用账本，不预占空间。

## 2. 批准行与 stdin

| 步骤 | 批准行 | stdin SHA-256 |
|---|---|---|
| **s02 启动**（一次 SSH，不重试） | `批准 CL107：重排后预跑作业 s02 脱离启动` | `f1dfb6014659a731682e04ac27caf5f65e24140fa05775eb51ca71ce869c33ab`（r7，由 `set_prerun_sha.py` 生成，绑定 `T8_ROOTS_V3.json` `2167f64a…`） |
| **s02 状态读取**（每次一 SSH，每次另批，各占一个 `read_NN` 组） | `批准 CL107：重排后预跑作业 s02 状态读取` | `5ef16c6832233e8622749d4faff4f0b5f838ae469c67df8535ce1867d193b43f` |
| s01 启动（已用一次，作废） | `批准 CL107：重排后预跑作业脱离启动` | `dfa3513433885015e1a1e8af14d1583cc476d976e43ddedc037df7999ead72b1`（已用） |
| s01 状态读取 | `批准 CL107：重排后预跑作业状态读取` | `05b3ba9ffa36fac4fd75f670e31e12d802cbb913af45f1c908c60645f97d97d3`（不变；read_01 已用） |

- **启动 SSH：** 限时 300 s，只用一次。退出码、超时或结果不明时都不重试，也不第二次启动。SSH 结束不能证明远端作业已经结束。
- **状态读取：** 远端文件是 `tpack_t7r1/remote_t7_status.py`（`4d016635…`），与 CL106 状态读取逐字节相同，只读不写。

## 3. 服务器上做什么

**启动 SSH（远端脚本嵌在 `run_prerun_start.py` 的 `REMOTE_SRC` 中，token 扫描与编译都已通过）：**

1. 核对账号和主机。
2. 确认部署目录 `P/code/task_CL107_prerun_s02` 和写入域 `P/runtime/task_CL107_prerun_s02` 都不存在，且路径中没有符号链接（r7；s01 用的是 `…_prerun_s01` 和 `…/task_CL107_prerun`）。
3. 确认 `P/code/task_CL106_repack_rest_s01/job/terminal.json` 存在，且 `state` 为 `completed_verified`。不满足就不启动。
4. 写入部署文件（`0444`）和 `job/job.json`，创建写入域。
5. 以 `start_new_session` 脱离启动 `job_prerun.py`。环境变量为 `PYTHONHASHSEED=20261006`、`CUDA_DEVICE_ORDER`、`CUBLAS_WORKSPACE_CONFIG`、`CUDA_VISIBLE_DEVICES=''`。

**部署文件（都按 SHA 绑定）：**

| 文件 | SHA |
|---|---|
| `job_prerun.py` | 本目录版本 |
| `job_repack.py` | `2b177d61…` |
| `compare_manifest_identity.py` | `93cae7ff…` |
| `tpack_wk_r2/job_rb.py` | `ea4bc7a3…` |
| `tpack_wk_r2/job_wk.py` | `81e96b2c…` |
| `cl99_formal/remote_formal_start.py` | `7d12b0f4…` |
| `cl99_formal/job_formal.py` | `de7f8d0d…` |

后四个文件只用 ast 取出指定的定义来执行，文件的其余部分不运行。

**作业（`job_prerun.py`）的步骤：**

1. 核对环境变量和部署文件的 SHA，再核一次剩余阶段的终态。
2. 对 `P/runtime/task_CL106_repack/repack.process.lock` 加 `flock(LOCK_EX|LOCK_NB)`，持有到作业结束。拿不到就以 `stopped_locked` 结束。这个文件不由预跑创建。
3. **身份步骤（单独的子进程）：**
   - 用正式启动的 `read_frozen()` 读 20 根新的 `file_list.pkl`，核对 count、键格式、h5 路径和新 `file_list_sha256`。不符就以 `stopped_frozen` 结束。
   - 用 `job_formal.py` 的 `run_config()` 生成 v3 配置，并核对它与本地 `FORMAL_CONFIG_v3_DRAFT.json` 逐字段相同，只有两项冻结 SHA 例外。不同就以 `stopped_config` 结束。
   - 按 `train_entry.py:663–677` 和 `build_data` 的顺序生成 705,832 行，不建模型：resolve、代码核对、`load_runtime`、`check_bound_sources`、`check_read_layout`、严格确定性、`seed_all`、`resolve_model_config`、`ShuffleTrace` 包住 `build_dataset`、`build_manifest`、`manifest_bytes`、`check_membership`。
   - 用 `compare_manifest_identity.main()` 与旧 manifest（`a5a28b88…`）比较 `(root_id, h5_name, record_key)` 序列，并输出旧→新 artifact 映射。不一致就以 `identity_mismatch` 结束。
   - **读取顺序判定（r6，复审 v7 R3）：** 序列比较通过后，还要按正式流程构建 loader（不迭代），只有同时满足以下几条，结果才写成 `identity_passed`：
     - `train_shuffle is False`；
     - sampler 类名为 `SequentialSampler`，batch_sampler 类名为 `BatchSampler`；
     - `in_order` 为 `True`；或为 `None`（没有这个属性）且 torch 版本低于 2.6。依据：`in_order` 参数是 torch 2.6.0 引入的（据 PyTorch 2.6 发布说明，本地无法离线核实），本地 torch 2.8.0 的 `dataloader.py:261` 已有，默认 `True`；在此之前 DataLoader 总是按 sampler 顺序交付；
     - 没有 `worker_init_fn`。
     任一条不满足，状态写成 `loader_order_unverified`，作业停止。
   - **来源字段（r6，复审 v7 R4）：** `identity.json` 带上 `job_sha256`（job.json 的 SHA）、`config_sha256`、`prerun_code_sha256`（job_prerun.py 自身的 SHA）和 `run_id`。`run_id` 由主进程生成，传给子进程；主进程会核对子进程写出的这几项与自己一致。
4. **吞吐步骤（主进程，先 workers 2，后 workers 4），每次依次做：**
   - 驱逐：按表序读其他根的新 `0.h5`，读够 90 GiB 为止；
   - 读一次驻留比例；
   - 调用 `job_repack.Job.loader_pass`：根 0002 的新文件，按旧 manifest 的请求顺序读 20,000 个样本，batch 128，SequentialSampler。
   - 计时开始前那一刻，读 `/proc/meminfo`（用 WK r2 的 `meminfo()`，M = min(MemTotal, MemAvailable) / 2），读驻留比例（mincore），并开始每 1 s 采样一次进程树 PSS（用 WK r2 的 `proc_tree` / `proc_kib`）。
5. 判定（`workers_verdict`），先核两道有效性门，再比较：
   - 任一次计时开始时驻留比例 ≥ 10%，或样本数、顺序不符 → `inconclusive`。
   - **PSS 采样有效性（r5 复审 P3，r6 复审 v7 R2）：** workers 2 和 4 两次中，任一次 PSS 记录的 `valid` 不为真 → `inconclusive`，并写明原因。计时区间 `[t0, t1]` 用 `time.monotonic()` 表示：`t0` 取 `just_before` 返回前的一刻（`loader_pass` 紧接着开始自己的计时），`t1 = t0 + wall_s`（`wall_s` 是 `loader_pass` 自己测得的计时长度，在 Linux 上与 monotonic 是同一时钟）。每次采样都记下开始和结束的 monotonic 时刻。`valid` 为真要同时满足：
     - 采样线程没有出现异常（异常会被记下，采样随即停止，线程不会静默死掉）；线程一直运行到 `stop()`；`incomplete == 0`；
     - 区间内的有效计数 ≥ `min_samples` = 3（r7）。有效计数只算结束时刻 ≤ t1 的完整采样；在 `join()` 期间才完成的采样不算，单独计入 `late`。原来按区间长度推算的门槛 max(3, floor((t1 − t0) / 间隔) − 1) 已删除：采样循环是「采一次 + 等一个间隔」，实际周期略大于间隔，这个门槛在长区间上系统性偏严（s01 的 workers 2 因此以 123 / 124 被判无效）。覆盖改由下面的端点、间隔和启动时刻条件保证；
     - 第一个有效采样在 `t0 + 2 × 间隔` 之内开始，最后一个有效采样在 `t1 − 2 × 间隔` 之后结束；
     - 相邻两个有效采样的开始时刻之间，最大间隔 ≤ `3 × 间隔`；
     - 采样器的启动时刻 `t_start_sampler` ≤ t0。
     这是对采样内存的保证，不是对连续峰值的观测。
   - 只有两次测量和两次 PSS 记录都有效，才比较：samples/s(4) ≥ samples/s(2)，且 workers 4 的峰值 PSS ≤ M → `workers4_confirmed`；
   - 否则 → `workers4_not_confirmed`，停下等用户裁定，不自动退回 2。
   - `workers_verdict.json` 带上与 `identity.json` 相同的 `job_sha256`、`config_sha256`、`prerun_code_sha256`、`run_id`，另带 `identity_sha256`（r6，复审 v7 R4）。

**写入：** 都以独占方式创建，合计不到 1 MB。

- `job/{rows.jsonl, terminal.json, stdout.txt, stderr.txt, job_started.json, identity.stdout, identity.stderr}`
- `P/runtime/task_CL107_prerun/prerun/{config_v3.json, frozen_summary.json, identity.json, throughput_w2.json, throughput_w4.json, workers_verdict.json}`

两份各约 100 MB 的 manifest 只放在内存中，不写入磁盘。

**不做的事：** 不删除，不发信号，不碰 GPU，不碰账本；不修改旧运行目录、不加载其 checkpoint，只读取已绑定的旧 manifest（`a5a28b88…`）；也不碰 v3 正式运行的部署目录和写入域。

**证明范围（复审 P1(2)）：** 预跑只证明数据集索引序列的身份，即 `(root_id, h5_name, record_key)` 逐行相同。它不重新哈希 H5：manifest 行中的 `artifact_sha256` 取自所配置的根，不是对文件字节的独立核对。文件字节由正式入口核对，即 `entry_samples.check_read_binding` 会实际哈希每个 `0.h5` 和 `file_list.pkl`。所以预跑通过不能当作文件内容未变或接收已完成的证明。

## 4. 账本

本预跑没有找到要求预占的现有规则：它只写上面几个小文件，与以往的部署目录和状态读取做法相同。所以不预占，也不调用账本。

## 5. 估计耗时（推断）

依据是 CL106 pilot 的 read_03 证据：

- 驱逐：每次约 601 s（读 108 GB，约 180 MB/s）；
- workers 2 读新文件：计时 136 s，整个 `loader_pass` 调用约 166 s。

| 阶段 | 估计 | 依据 |
|---|---|---|
| 前置检查、加锁 | < 1 min | |
| `read_frozen`（20 × 约 19 MB 的 `file_list.pkl`） | 1–3 min | |
| 全量 `build_dataset`、manifest、比较 | 约 10–30 min | 单根装配约 30 s × 20 根，加上两份 705,832 行的解析。这一项没有直接测量 |
| 2 次 ×（驱逐约 10 min + 一次读取约 3 min） | 约 26 min | |
| **合计** | **约 40 min–1 h** | |

剩余阶段终态已在 2026-11-07 21:14:59 CST 写出（`completed_verified`），所以启动前置条件中的这一项已经满足。另一项前置条件，即能否拿到 `repack.process.lock`，要到启动时由作业自己判断。

## 6. 补齐后的生成顺序（都在本地）

1. 剩余阶段终态的状态读取（另批）。
2. `python -B make_addendum.py`
3. `python -B make_roots_v3.py`
4. `python -B make_run_formal_v3.py`
5. `python -B make_config_diff_v3.py`
6. `python -B set_prerun_sha.py`，然后交审查。

## 7. 披露

- **顺序效应风险：** 测量顺序固定为先 2 后 4，每次之前都驱逐 90 GiB，并核驻留比例 < 10%。即便如此，缓存和顺序效应也不能完全排除。WK r2 当时看到的正反向差异很大。所以本测量只按第 3 节的规则判定，不推出 2 和 4 之间的确定快慢。
- **PSS 的范围：** PSS 只在计时循环期间采样，每秒一次，是采样点上的值，不是连续的峰值。采样器类是本次新写的，读数函数用 WK r2 的原函数。WK r2 的整类 `Sampler` 没有复用，因为它还会查询 GPU。
- **身份比较的方式：** 新 manifest 在内存中交给 `compare_manifest_identity.main()`。为此替换了它的 `load()`，替换后的函数仍做原函数的那三项检查（SHA、逐行 JSON、四个键）。旧 manifest 仍由原函数从文件读取。
- **不建模型：** `train_entry` 在 `build_data` 之前会建模型（`train_entry.py:673–674`）。在已审的应用层构造器（`AutoBotEgo`、`BaseModel`）里没有发现 NumPy 随机调用；第三方构造器（Lightning、`torch.nn`）的内部没有完全审计；本预跑省略了模型构建。shuffle trace 绑定的是 NumPy 的随机数，本预跑会记录 `numpy_state_before_build` 并核对这次调用。若出现 `identity_mismatch`，这个值需要与旧运行的同名值对比并进一步诊断，见 `SOURCE_AUDIT_C1_P1.md` (i)。
- **冻结 SHA：** 预跑生成的两项冻结 SHA 只是预跑时刻的值。正式启动会按同一规则重新生成，签字后 `basis` 改变，`frozen_root_record` 的 SHA 也会随之改变。
