# CL v0.63 报告：第 7–20 批与 dev 的串行 H5 驱动（只在本地实现与测试）

## 本次交付了什么、没做什么

- **交付内容**：本地代码、配置模板、dev 派生输入和本地测试。三个测试文件全部 PASS。
- **服务器**：本任务没有连接服务器。没有 SSH，没有读服务器文件，也没有打开任何账本。
- **账本**：测试用的是真实的 `cross_stage_ledger.py`，跑在本地临时 SQLite 上，测试结束后即删除。
- **既有代码**：以下文件一个字节都没有改动——`run_full_autobot_h5.py`、`verify_full_h5.py`、`supervisor.py`、`base_dataset_provenance.py`、`d_parent.py`、`shared_budget.py`、`ledger_client.py`、E writer、checker、原生 `base_dataset.py`、账本代码。阶段 0 的 7 个代码文件按 `CODE_MANIFEST.json` 逐个核对，SHA 全部相同。
- **配置模板不能直接用于启动。** 它含有 14 个预检占位项，驱动会拒绝读取它（见第 5 节）。
- **启动与否由审查方决定。**

文中缩写：`T5` = `D:\Codex\2026-10-23\task-5`，`P` = `/mnt/disk1/thsxw/unitraj_av2_v1`。机器可读的汇总见 `HANDOFF.json`。

---

## 1. 改动清单（全部为新文件，位于 `T5\cl63_serial_driver\`）

| 文件 | 作用 | SHA-256 |
|---|---|---|
| `serial_driver.py` | 串行驱动：按 7→20→dev 的固定顺序逐批执行；断点续跑；脱离 SSH 启动；dev 判定 | `a659f05d54f48b0cbcf45051e05adf8e556e27677730708afb603fb4f29121b6` |
| `dev_filter_confirm.py` | dev 的 DEVFILTER 外壳内 worker。对缺失 ego 的场景重新调用冻结的 `trajectory_filter`，只读场景文件，只写一个结果文件 | `c2751410426a99b5e2aec662c993fe33d1d4b9b117ccf32d4ead0cde76608dc0` |
| `dev_inputs/build_dev_inputs.py` | 生成 dev 派生输入的脚本（见第 4.1 节） | `d83e48e240d251a7bf3cc587eb4205fea0fdb02540308f48955318df99b5c442` |
| `dev_inputs/dev_scene_manifest.json` | dev 的 scene_manifest，2,915 行 | `31a32838fb822309991d4b085fbd55dd5780b3941bf8a8ff446df2be46015e75` |
| `dev_inputs/dev_targets_ego.csv.gz` | dev 目标表（A 格式），2,915 行 | `b8437ddb1b3bac204eeed86d3a992d6efeeb65127414cdf5af593395439c8b28` |
| `dev_inputs/DEV_INPUTS.json` | 派生记录：输入 SHA、输出 SHA、连接判据计数、替代来源说明 | `97f6c23ea25f9173815db2979b0b00ca43d33c42a0e069435c843203d56192a4` |
| `config/build_serial_config.py` | 由本地只读记录生成配置模板 | `af36a869c1bd6fdb961649b8dcf164310a2b529ba15b68665747c0bc8643a9d6` |
| `config/SERIAL_CONFIG_TEMPLATE.json` | 配置模板，状态为 `TEMPLATE_PREFLIGHT_BINDINGS_REQUIRED` | `d73f94974efbae9bf477aafb6c0ab2dbf36485a28604b7c75a2c9f9ec57dc13f` |
| `config/finalize_config.py` | 用只读预检结果填写 14 个占位项，其余内容不动 | `2076b712ab95d462021a259d2c6083d643dff79db0b9e24904fd56e7722cb2a3` |
| `tests/test_serial_driver.py` | 驱动测试：真实账本 + 桩外壳 | `4f3c49acdb1a3c31ebb618b2557ddc506a201b47dfe48454bd3c7a541805a34f` |
| `tests/test_dev_filter_confirm.py` | 用真实冻结代码测试 DEVFILTER 的核心函数 | `b79b70ca33ade652cabe3ddc2bd1745b756f1b8c70031df68ea810dee0c4f5b6` |
| `tests/test_dev_inputs_and_config.py` | 测试派生输入、配置模板与 finalize | `c4096392685cff9581de4dd2bca7aafde8ef42005d1f2462cbdb779fac713c61` |
| `tests/results/*.out.json` | 三个测试的原始输出 | 见 `HANDOFF.json` |

**模板绑定的代码 SHA。** 模板 `code_sha256` 共列 9 个文件：阶段 0 的 7 个文件（与 `CODE_MANIFEST.json` 相同），加上 `serial_driver.py` 和 `dev_filter_confirm.py`（等于上表中的值）。

**模板沿用的外部绑定。** 以下取值与阶段 1 配置（`stage1_config.json`）相同：
- E writer `74afc0e0…`、checker `dee55254…`；
- 原生 `base_dataset.py` `c190bd89…`、`autobot_dataset.py` `620f04d3…`；
- `cross_stage_ledger.py` `81af7620…`；
- A 名单 `355221cd…`、读取配置 `c9986209…`；
- 解释器 `unitraj_cu128`；
- 外壳参数：M = 12 GiB、swap 0、TasksMax 64、T = 2 GiB、`/dev/shm` = 64 MiB，WRITE 与 VERIFY 各 6 h。

---

## 2. 驱动行为

### 2.1 每批的周期

**训练批**直接调用未改动的 `d_parent.run_batch`，流程与阶段 1 相同：

1. 预算四闸：
   - free：每批新读；
   - 在途 = 生产账本在途 + 配置中绑定的隔离账本合计 42,422,243,329 B；
   - 未来义务 = 本批之后序列中的各批，按 §3 公式计算，dev 用估计值并标注。
2. 核对该批的 recording 提交 token 与索引 token 均为 COMMITTED（每批新读账本状态）。
3. 预占一次，`authorize_write(0, reserved)` 一次。
4. WRITE 外壳 → 退出证明 → VERIFY 外壳 → 退出证明。
5. 产物检查（含未改动的 checker 结论），两次快照，commit。
6. 写该批回执。

**沿用阶段 1 的附加判据：**
- 每个 supervisor 回执中的 plan SHA 必须等于驱动写出的 plan；
- `memory.swap.peak` 必须为 0。

**本任务新增一条判据：**
- VERIFY 的 `sample_comparison` 必须覆盖该批登记的全部样本目标，即 `sample_records == records_equal == 登记样本目标数`。不满足则 hold。

### 2.2 推进与停止

- **推进**：本批回执为 COMMITTED，才进入下一批。
- **停止**：其他任何结果都会让整个驱动停止。不跳过该批，不重试，不进入下一批。“其他结果”包括：
  - 预占前停止：四闸不过、token 不是 COMMITTED、产物目录已存在；
  - hold → close_held：任一外壳异常结束、任一判据不过、账本调用被拒。
- **每批独立的资源**：
  - 产物目录：`P/data/h5/<batch>-autobot-full`，dev 为 `P/data/h5/dev-v1-autobot-full`；
  - 独立的 scope 名：`h5-<batch>-<随机>`，WRITE、VERIFY、DEVFILTER 各一个；
  - 独立的 plan 和控制子目录：`P/runtime/task_CL63_h5_serial/<batch>/run-<ns>/`，存放 plan、外壳 stderr、`BATCH_RECEIPT.json`，dev 另有 `devfilter/`。
- **超时**：每批 WRITE、VERIFY 各 6 h（supervisor 内部上限），父进程在 6 h + 600 s 时 kill 整个 scope。超时按失败处理并停止。整个驱动不设总上限。
- **进度文件**：每批结束时向 `progress.jsonl` 追加一行，内容为状态、token、预占、commit 字节、内容清单 SHA、树 SHA、未来义务、回执路径与 SHA。只追加，不改写。
- **分段运行**：命令行可选参数 `<through>` 让驱动在某一批 COMMITTED 后正常停止，例如只跑第 7 批。

### 2.3 断点续跑（不自动）

起始批必须在命令行上显式给出。启动前逐项核对：

- **起始批之前的每一批：**
  - 恰有一份 COMMITTED 回执；
  - 账本中该 token 为 COMMITTED，且 task_id 和 output_root 与配置一致；
  - 产物目录存在，`_tree_state` 等于回执中的第二次快照（含 mtime）；
  - `sha256_manifest` 等于回执中 commit 时的内容清单。
- **起始批及之后的每一批：** 产物目录不存在，也没有 COMMITTED 回执。

任一不满足，驱动写 `START_REFUSED_<run>.json`，退出码为 3。此时没有预占，也没有创建任何批次目录。

因此：
- 已 HELD 的批次因产物目录被保留，不能被重跑，也不能被跳过；
- 预占前停止的批次（目录未建）可以由人显式从该批重新启动。

### 2.4 脱离 SSH

`serial_driver.py launch <config> <sha> <start> [<through>]` 用 `subprocess.Popen` 启动 `run`，参数为：
- `start_new_session=True`；
- `stdin=/dev/null`；
- stdout 和 stderr 写入 `P/runtime/task_CL63_h5_serial/driver-<start>-<ns>.{stdout,stderr}.log`（`xb` 模式）；
- `cwd` 为控制目录。

启动后打印子进程的 pid、ppid、sid。PPID=1 只有在 launch 进程退出后才成立，需由启动方在同一 SSH 内复核。

### 2.5 写入面

驱动只写控制目录：plan、stderr、回执、进度、DEVFILTER 结果。产物目录只由外壳内的 writer 和 verifier 写入，与阶段 1 相同。

新代码中：
- 没有删除、改名、截断、`chmod`、`utime`、`write_text` / `write_bytes` 调用；
- `open` 只用 `rb`、`xb`，以及对 `progress.jsonl` 的唯一一次 `ab`；
- 失败路径照搬 `run_batch`：hold 实测值，然后 close_held（带外层 PID 身份），不删除任何文件。

---

## 3. 第 7–20 批的绑定（全部来自本地只读记录）

### 3.1 记录来源与核对

来源是 10/26 的只读快照 `T5\task_D_recovery_morning_snapshot_20261026\…\train-s02-batch-00NN\` 中的三份文件。每份本地副本先与 `ACCEPTED_BATCH.json` 绑定的 SHA 比对，全部一致：

| 文件 | 从中取出的内容 |
|---|---|
| `ACCEPTED_BATCH.json` | `status` 为 PASS |
| `autobot.result.json`（E 回执） | 样本 H5 的路径与 SHA；E 回执中 checker 的 `targets_actual` |
| `dispatch.result.json` | `scene_manifest`、`conversion_binding`、`dataset_mapping`、`scenario_root`；recording token 与索引 token（运行时还会在服务器上重读此文件，核 SHA 与 token 列表） |

另外两项核对：
- **A 登记目标数**：用 `conversion_binding.json` 的本地副本（SHA 与 dispatch 记录一致）和 A `355221cd…` 重算，与 `FUTURE_OBLIGATIONS.json` 逐批相等。
- **样本 H5 的 §1.1 对照**：VERIFY 中按 v0.50 精确规则比较全部样本目标，样本必须全部参与比较。dtype/shape 的参照是该批自己的样本记录，与阶段 1 对第 6 批的做法相同。

### 3.2 逐批数值

| 批次 | 锚点 | A 目标 | 预占 = FSIZE (B) | 开始时未来义务 (B) | 样本目标（§1.1 对照范围） | recording / 索引 token |
|---|---|---|---|---|---|---|
| 0007 | 3,605 | 38,063 | 33,092,820,992 | 432,997,339,136 | 708 / 38,063 | 23 / 1 |
| 0008 | 3,617 | 33,589 | 29,266,132,992 | 403,731,206,144 | 688 / 33,589 | 21 / 1 |
| 0009 | 3,620 | 35,485 | 30,887,813,120 | 372,843,393,024 | 1,014 / 35,485 | 35 / 1 |
| 0010 | 3,538 | 35,179 | 30,626,086,912 | 342,217,306,112 | 952 / 35,179 | 31 / 1 |
| 0011 | 3,731 | 34,902 | 30,389,166,080 | 311,828,140,032 | 810 / 34,902 | 27 / 1 |
| 0012 | 3,563 | 35,005 | 30,477,262,848 | 281,350,877,184 | 918 / 35,005 | 30 / 1 |
| 0013 | 3,509 | 33,946 | 29,571,481,600 | 251,779,395,584 | 971 / 33,946 | 36 / 1 |
| 0014 | 3,744 | 35,426 | 30,837,350,400 | 220,942,045,184 | 1,178 / 35,426 | 43 / 1 |
| 0015 | 3,708 | 43,764 | 37,968,986,112 | 182,973,059,072 | 1,154 / 43,764 | 32 / 1 |
| 0016 | 3,605 | 31,464 | 27,448,582,144 | 155,524,476,928 | 996 / 31,464 | 35 / 1 |
| 0017 | 3,782 | 42,567 | 36,945,174,528 | 118,579,302,400 | 961 / 42,567 | 28 / 1 |
| 0018 | 3,502 | 37,754 | 32,828,530,688 | 85,750,771,712 | 834 / 37,754 | 24 / 1 |
| 0019 | 3,538 | 37,184 | 32,341,000,192 | 53,409,771,520 | 1,073 / 37,184 | 37 / 1 |
| 0020 | 2,689 | 31,456 | 27,441,741,824 | 25,968,029,696（仅 dev，估计） | 1,010 / 31,456 | 34 / 1 |
| dev-v1 | 2,915 | 2,915（ego） | 25,968,029,696（估计） | 0 | 不适用 | 1 / 0 |

- 第 7–20 批预占合计 440,122,130,432 B，与 `FUTURE_OBLIGATIONS.json` 相同。
- dev 预占按 2,915 × 10.2 = 29,733 个目标套用 §3 公式计算，标注为估计。它比阶段 1 使用的 dev 估计 25,431,155,228 B 多 536,874,468 B，差额来自 ceil4K 加 512 MiB sidecar 余量。
- “开始时未来义务”是该批四闸中使用的值，逐批递减。
- **命名痕迹**：group 名和 `dataset_name` 沿用 W:414 的 `batch_id + '_sample'`（W 未改动）。dev 的前缀因此为 `dev-v1_sample`。

---

## 4. dev

### 4.1 派生输入（按审查方定义，全部在本地生成，不连服务器）

生成脚本 `dev_inputs/build_dev_inputs.py`（`d83e48e2…`）。连续运行两次，输出逐字节相同。

**输入：**

| 输入 | 本地路径 | SHA-256 |
|---|---|---|
| DEV_ALLOWLIST.json | `T5\cl61_h5_contract\stage0\evidence\dev_allowlist\` | `9a2237f8c40574bc5b64897b10c8a2a3ef9ab8bac0ba511e8d73632148d12cb2` |
| dev cbound | `T5\readonly_h5_inputs_and_filelock_20261026\originals\runtime\task_D_dev_conversion_2026-10-23_v1\lists\dev2915.cbound.json` | `7ac982fa92afaf9b44642db754195a5a588f55d3080c478a6ba029c729e24e9d` |
| task B dev_anchors.csv | `D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_B\outputs\` | `fbd23945ec9d103de62f61174c8f7a61fdd9ea5dd26aab8d122a4798b1c61890` |
| dev dataset_mapping.pkl | `T5\readonly_h5_four_indices_20261027\originals\data\scenarionet\task_D_dev_anchors_2026-10-23_v1\` | `6cb6175cb24f4915912c255d8145cd7099cceaf1d0428f419c8856dd696a1048` |

**输出：**

| 输出 | 行数 | SHA-256 |
|---|---|---|
| `dev_scene_manifest.json` | 2,915 | `31a32838fb822309991d4b085fbd55dd5780b3941bf8a8ff446df2be46015e75` |
| `dev_targets_ego.csv.gz` | 2,915 | `b8437ddb1b3bac204eeed86d3a992d6efeeb65127414cdf5af593395439c8b28` |

**连接判据：以下每条都是 2,915/2,915。**
- scenario_id 等于 cbound 的 start_token；
- `(recording_id, actual_anchor_timestamp_us)` 与 dev_anchors 一致；
- 一一对应，无重复：三方的键集合全部用完；
- export_name 等于文件名，也等于 `sd_nuplan_v1.1_<scenario_id>.pkl`；
- path 等于 `root/<mapping>/<name>`，mapping 的键集合等于名单文件名；
- start_token、锚点 token 与 dev_anchors 一致；
- cbound 的 `expected_timestamps_sha256` 等于 task B 的 `sampled_81_timestamps_sha256`；
- 每行都有 sdc_id。

**manifest 的格式与顺序：**
- 每行的字段集合恰好等于 writer 的 `MANIFEST_FIELDS`；
- 行顺序为 cbound 的锁定顺序；
- `batch_id = dev-v1`。

**dev_targets 各列的来源：**

| 列 | 取值 |
|---|---|
| `eligible_vehicle_track_ids_json` | `[该场景 metadata.sdc_id]`，即 `["ego"]`（sdc_id 来自阶段 0 的只读读取） |
| `eligible_vehicle_target_count` | 1 |
| `actual_anchor_token` | cbound |
| `vehicle_day`、`anchor_id`、`nominal_grid_timestamp_us`、`member_path` | 从 task B 原样复制 |
| `model_timestamps_sha256` | **替代来源**，见下 |

- **`model_timestamps_sha256` 的替代来源。** 取值为 dev cbound 的 `expected_timestamps_sha256`，没有从 DB 重算。
  - 登记依据：与 task B 的 `sampled_81_timestamps_sha256` 一致 2,915/2,915；切片规则 `rows[idx-40:idx+121][::2]` 与 canonical JSON + SHA-256 规则同 task A 相同；在第 6–20 批上，C 的同名字段与 A 的 `model_timestamps_sha256` 逐行相等 53,283/53,283。
  - 不用 task A 代码计算的原因：它需要 nuPlan DB 中的 `lidar_pc` 时间戳，本地没有。
  - 用途：不进判据，只被写入产物中的 `full_sample.json`。dev 走 start_token 路径，checker 只在 conversion_binding 路径上比较这个字段。
- **省略的 A 列。** `cache_key` 和 `cache_namespace_sha256` 没有写入：未改动的 writer（`full_sample`）、E 的 `build_expectations` 和 checker 都不读这两列。

**用未改动的代码读取派生文件（本地）：**
- writer 的 `full_sample` 读出 2,915 个锚点，全部带 start_token；
- E 的 `build_expectations` 得到 2,915 个期望目标，全部是 ego；
- checker 因此走 `EXISTING_FROZEN_START_TOKEN` 路径。

### 4.2 dev 周期的判定（`run_dev_batch`，由配置中的 `judgement: DEV_EGO_SUBSET` 选用）

`run_dev_batch` 是 `run_batch` 的逐步复制：同样的四闸、一次预占与授权、同样的快照与 commit、同样的 hold → close_held 收尾。只有以下三处不同。

**差异 1：接受 WRITE 退出码 1，前提是 8 条全部成立。** 未改动的 writer 在 dev 上必然以 1 结束：期望只含 ego，checker 会把非 ego 记录计为 unexpected。8 条条件：
- 外壳返回 1，没有被父进程 kill；
- supervisor 回执 `worker_exit == 1`，`stop_reason` 为空；
- `gate_report` 的唯一错误恰为 `RuntimeError: checker exited 1`，且 checker 返回码为 1；
- provenance 核验为 PASS；
- 受保护读取覆盖 2,915/2,915 个场景；
- writer 的期望为 2,915 个锚点、2,915 个目标、2,915 个 ego。

**差异 2：产物检查。** 仍调用未改动的 `product_checks`。只在差异 1 成立时，接受 WRITE 回执为 `FAILED` 加 gate 为 `FAIL` 这一组合。其余各项（文件数、单文件大小、OOM、swap、verification）与训练批完全相同。

**差异 3：dev 判定**，在两次快照之前执行。
- **checker 完整性**：
  - checker 的执行 SHA 为 `dee55254…`；
  - `unmapped_count` 与 `duplicate_identity_count` 均为 0；
  - 期望数为 2,915，scene/sdc 映射 2,915/2,915 PASS。
- **ego 与非 ego 记录**：
  - **期望 ego ⊆ 实际**：缺失的 ego 只能按下面的规则放行；
  - **非 ego 记录只计数**：每条必须映射到 manifest 中的一个 dev 锚点，且没有重复。
- **provenance 交叉核对**：
  - 行数等于 checker 的实际记录数，也等于 ego 数加非 ego 数；
  - 每行都映射到 manifest；
  - ego 行数等于在位的 ego 数；
  - 全部记录满足 `slot[0] == center`。
- **缺失 ego 的分类**（逐条列出）：

| 先按 native 日志和记录分类 | 是否需要重跑过滤器确认 | 确认结果为丢弃 | 确认结果为保留 / 未调用 / 出错 |
|---|---|---|---|
| 日志中有该文件的异常行 → `EXCEPTION_IN_NATIVE_LOG` | 否 | — | 不放行 |
| 场景内有其他记录 → `FILTER_SILENT` | 是 | `FILTER_CONFIRMED`，放行 | `NOT_CONFIRMED_<verdict>`，不放行 |
| 场景无记录，且日志有该 scenario_id 的 `no center objects` 行 → `NO_CENTER_OBJECTS` | 是 | `NO_CENTER_OBJECTS_FILTER_CONFIRMED`，放行 | `NOT_CONFIRMED_<verdict>`，不放行 |
| 其他 → `UNEXPLAINED` | 否 | — | 不放行 |

- **只有存在需要确认的缺失 ego、且没有阻断项时，才启动 DEVFILTER 外壳。** 任一缺失 ego 不放行，就 hold → close_held。

**独立的过滤器确认（`dev_filter_confirm.py`）。** 按审查方的要求，它独立调用冻结的 `trajectory_filter`。

- **为什么放在单独的外壳里。** 我没有在驱动进程里直接加载 UniTraj 和场景，而是在 dev 判定函数中启动第三个外壳（role DEVFILTER）。外壳结构与 WRITE、VERIFY 相同（systemd scope、MemoryMax、swap 0、TasksMax、unshare、Landlock、RLIMIT），但可写目录只有 `控制目录/dev-v1/run-<ns>/devfilter/`，不写产物目录，RLIMIT_FSIZE 为 64 MiB。这样读场景的代码仍在内核约束内，产物树也不受影响。
- **执行过程**：
  - 对每个待确认的场景：先核对 SHA，再用原生 `read_scenario` 读取；
  - 在与 `W.native_write` 相同的实例设置下，调用绑定的未打补丁 `base_dataset.py`（`c190bd89`）的 `preprocess`（`AutoBotDataset.__new__`、`OmegaConf.create(W.CONFIG)`、`is_validation=False`、`starting_frame=0`）；
  - `preprocess` 像在 writer 中一样调用 `self.trajectory_filter(ret)`，被调用的是同一个冻结函数，本脚本只截取它的输入和返回的 track id。
- **判定**：

| 冻结函数的结果 | verdict |
|---|---|
| 返回的 track id 中没有该场景的 sdc_id | `EGO_DROPPED` |
| 返回的 track id 中有 sdc_id | `EGO_KEPT` |
| 元数据自带 `tracks_to_predict`，`trajectory_filter` 未被调用 | `FILTER_NOT_INVOKED` |
| preprocess 出错 | `ERROR` |

- **对照验证**：本地测试表明，这一判定与原生 preprocess→process→postprocess 是否产出 ego 记录一致（见第 5 节第 6 项）。

**dev 回执的字段：**
- 计数：`ego_expected`、`ego_records`、`ego_missing_count`、`non_ego_records`、`records_total`；
- 清单：`ego_missing`，每条含 recording、ts、scenario_id、类别、过滤器输入证据；按类别的计数 `ego_missing_by_category`；
- `section_1_1`：`NOT_APPLICABLE`，不以其他对照替代；
- `dtype_shape_reference`：只比第 6 批样本签名（VERIFY 中 `compare=False`，不做逐键对照）。

**登记的评估总体（写在回执中）：**
- 登记评估总体 = ego 记录，即 `center_objects_id == metadata.sdc_id`；
- 非 ego 记录只计数，不属于任何已登记的总体；
- 协议规定的 +0.1 s 至 +3.0 s 共同有效帧，在评估时应用，不在写出时应用。

**dev 的 token 核对。** 核对 dev 转换的唯一预占 `1ee9399285ba49c193dea19226950b7d` 为 COMMITTED。本地记录 `task_D\config\dev_conversion.actual.json` 显示其 `ledger_state` 为 COMMITTED。dev 没有单独的索引 token：`dataset_mapping.pkl` 与场景在同一产物根下。

---

## 5. 本地测试（三个文件，全部 PASS；原始输出见 `tests\results\`）

**测试方式**：沿用阶段 0 的做法。
- 账本：真实 `cross_stage_ledger.py`（`81af7620`），进程内跑本地临时 SQLite，不走 socket；
- 驱动逻辑：未改动的阶段 0 `d_parent`、`shared_budget`；
- 桩：只替换 `launch_shell`、`exit_proof`（依赖 Linux `/proc` 和 systemd）以及 `os.statvfs`。桩写出的文件与真实 supervisor、writer、verifier 写出的同名文件结构相同。

| # | 提示 §4 的要求 | 结果（原始数字见 `test_serial_driver.out.json`） |
|---|---|---|
| 1 | 三批连续成功 | 第 7–9 批 3 笔 COMMITTED。进度文件 3 行。未来义务 9,432,133,632 → 8,801,177,600 → 8,161,665,024，逐批递减，每批都等于其后各批预占之和。四闸在途 = 1 GiB 旧 HELD + 42,422,243,329 = 43,495,985,153。`authorize_write` 每批一次，参数为 `actual=0, next=reserved`。§1.1 对照范围写入回执，第 7 批为 `7/100` |
| 2a | 第二批判据失败（WRITE 回执记录 `oom_kill 1`） | 第 8 批 `FAILED_HELD_CLOSED`，原因 `Stop: product checks failed`，账本为 CLOSED_RESIDUAL，worker 身份为 `PID_START_IDENTITY_EXITED`，`files_modified_or_deleted=False`。6 个产物文件全部保留。驱动退出码 1。第 9 批无预占、无产物目录、无控制目录。进度文件 2 行 |
| 2b | 第二批判据失败（§1.1 对照不等，VERIFY 退出 1） | 同上，原因 `Stop: VERIFY shell returned 1` |
| 3 | 第二批外壳异常结束（返回 −9，`outer_wall_timeout`，没有回执） | 第 8 批 `FAILED_HELD_CLOSED`，原因 `Stop: exit proof failed after WRITE`，账本为 CLOSED_RESIDUAL。残留的 `0.h5` 保留。第 9 批无预占 |
| 4 | 第二批四闸不过 | 第 8 批 `STOPPED_BEFORE_RESERVE`，`budget_rejected=True`。没有预占，第 8、9 批都没有产物目录。进度文件 2 行（COMMITTED、STOPPED_BEFORE_RESERVE） |
| 5 | 续跑：从第 3 批显式启动 | **满足条件时正常**：第 7、8 批 COMMITTED 且树一致，从第 9 批启动后得到 COMMITTED。<br>**以下情况都被拒（退出码 3），没有预占，也没有建批次目录：**<br>• 跳过第 9 批、直接从第 10 批启动：`0 COMMITTED receipts`；<br>• 第 7 批产物的 mtime 被改动：`product tree state differs from its receipt`；<br>• 账本中第 8 批被改为 HELD：`ledger state HELD`；<br>• 第 8 批已 HELD，从第 9 批启动：`0 COMMITTED receipts`；从第 8 批启动：`product dir already exists`；<br>• 对已 COMMITTED 的第 9 批再次启动：被拒。<br>**另外**：几次后续运行之后，第 7–9 批的树状态和内容清单仍等于各自回执 |
| 6 | dev 周期 | **全序列通过**：第 7→20 批加 dev，共 15 笔 COMMITTED。`section_1_1 = NOT_APPLICABLE`；ego 清单相关字段全部存在。合成数据中：期望 ego 5，在位 3，缺失 2（`FILTER_CONFIRMED` 1、`NO_CENTER_OBJECTS_FILTER_CONFIRMED` 1），非 ego 4，记录总数 7。步骤序列与 `run_batch` 相同，另有 dev 新增的 4 步。VERIFY 的 plan 中 `compare=False`，参照第 6 批样本。DEVFILTER 的 plan 只含 2 个待确认场景，`mapping_dir=scenarios`，可写目录只有 devfilter。dev 预占等于 `batch_reservation(reservation_targets)`。<br>**失败场景**：<br>• 过滤器返回 `EGO_KEPT` → `NOT_CONFIRMED_EGO_KEPT`，hold → CLOSED_RESIDUAL；<br>• 日志中有该场景的异常行 → `EXCEPTION_IN_NATIVE_LOG`，DEVFILTER 不启动，hold；<br>• gate 错误不是 checker 退出 1 → `Stop: WRITE shell returned 1`，hold；<br>• checker `unmapped_count=1` → hold |
| 7 | 每批 plan SHA 与 scope 名互不相同 | 三批场景：6 个 plan 的 SHA 互不相同，6 个 scope 名互不相同。全序列场景：31 个 plan（14 × 2 + dev 3 个）的 SHA 全部不同，31 个 scope 名全部不同 |
| 8 | 没有任何代码路径会删除、改名或改写已提交的产物 | **静态检查**（AST）：`serial_driver.py` 和 `dev_filter_confirm.py` 中没有 remove、unlink、rmtree、rename、replace、truncate、rmdir、chmod、utime、move、copy、symlink、link、write_text、write_bytes 调用，也没有 `mkdir(exist_ok=…)`；`open` 只有 `rb`、`xb`，以及对 `progress.jsonl` 的唯一一次 `ab`。<br>**动态检查**：失败路径保留全部产物文件；续跑后已提交的树不变（见第 5 项） |

**其他测试（同一文件）：**
- **配置拒绝**：
  - 有未绑定的预检项时拒绝启动；
  - 序列缺少一批（顺序不等于 7..20, dev）时拒绝。
  - 两种情况都没有任何账本调用，也没有建目录。
- **脱离 SSH**：`Popen` 收到的参数为 `start_new_session=True`、`stdin=DEVNULL`、`close_fds=True`；日志与 `cwd` 都在控制目录；子进程参数为 `-B -I … run <config> <sha> <start> <through>`。

**`test_dev_filter_confirm.py`：用真实冻结代码测试。**
- 被测代码：本地绑定副本 `base_dataset.py`（`c190bd89`）、W.CONFIG（`74afc0e0`）；numpy、torch、scipy 用真实库；只 stub 本机没有的模块，与阶段 0 的 `test_provenance_patch` 相同。
- 四个合成场景的判定：

| 场景 | 判定 | 原生路径产出的 center |
|---|---|---|
| 移动的 ego | `EGO_KEPT` | 含 ego |
| 静止的 ego（`moving_distance` 0.8 < 2.0） | `EGO_DROPPED` | 不含 ego |
| ego 在当前帧无效 | `EGO_DROPPED` | 不含 ego |
| 元数据自带 `tracks_to_predict` | `FILTER_NOT_INVOKED` | — |

- SHA 不符、scenario_id 不符时，在给出任何判定之前就报错。
- 每个场景处理完后，实例上的截取钩子都已移除。

**`test_dev_inputs_and_config.py`：**
- 派生文件可逐字节复现，SHA 等于 `DEV_INPUTS.json` 中的记录；十项连接判据各 2,915；manifest 字段与 writer 一致；
- 未改动的 `full_sample` 和 `build_expectations` 读取派生文件得到 2,915/2,915/2,915；
- `model_timestamps_sha256` 2,915/2,915 等于 cbound 的值；
- `load_config` 拒绝模板，列出 14 个未绑定项；`finalize_config` 恰好只填这 14 项，其余字节不变；预检结果缺项或多项时都被拒；
- 模板中 dev 的数值：`reservation_targets` 29,733，预占 25,968,029,696 B。

**运行命令：**

```
cd D:\Codex\2026-10-23\task-5\cl63_serial_driver\tests
python test_serial_driver.py
python test_dev_filter_confirm.py
python test_dev_inputs_and_config.py
```

本机为 Python 3.9.13（numpy 2.0.2、torch 2.8.0+cpu、scipy 1.13.1），环境设置了 `PYTHONDONTWRITEBYTECODE=1`，没有在任何目录留下 `__pycache__`。

---

## 6. 未覆盖的行为（明确列出）

1. **没有真实运行过。** 驱动没有连过真实账本（socket）、systemd 或命名空间。`launch_shell` 和 `exit_proof` 在测试中都是桩。真实外壳的行为只由阶段 0 的 V0–V8 覆盖。真实 `/proc` 下 close_held 的 PID 身份核验也没有在本机执行过：Windows 上 `_proc_start_ticks` 返回 None。
2. **`dev_filter_confirm.main()` 没有端到端运行过。** 端到端需要服务器上的 omegaconf、真实 `AutoBotDataset`、真实场景和 supervisor 外壳。本地只用真实冻结代码测试了核心函数 `confirm_scene`，场景为合成数据。
3. **dev 真实数据未知：**
   - dev 场景能否通过 checker 的 scene/sdc 检查（例如 `track_length == 81`）；
   - 实际缺失多少个 ego；
   - 每个锚点的车辆数是否接近 10.2，即 29,733 个目标的估计预占是否够用。超出时 writer 的 Quota 报错，结果是 hold（保守失败）。
4. **dev 判定依赖 native 日志的原文格式。** 判定匹配 `c190bd89` 中的 `Warning: {e} in {file}` 和 `Warning: no center objects at time step {i}, scene_id={sid}`。日志来自 `W.native_write` 把 stdout/stderr 重定向后写入的 `native.log`。这些都是读代码得出的，没有在真实运行中观测过。
5. **一种情况会被判为保守失败。** 过滤器保留了 ego，但 ego 记录在之后的 process 或 postprocess 中被丢弃。此时判为 `NOT_CONFIRMED_EGO_KEPT` 并 hold。真实数据中是否会出现，不知道。
6. **第 7–20 批的 dtype/shape 没有与第 6 批交叉比对。** 参照是该批自己的样本记录，与阶段 1 对第 6 批的做法相同。
7. **还有 14 个绑定项缺失。** 各批样本 `file_list.pkl` 的 SHA 本地没有记录，需要在启动前做一次只读预检，再用 `finalize_config.py` 填写。驱动会拒绝任何仍有占位项的配置。各批样本目录中是否真的存在 `file_list.pkl`，本地无法确认。
8. **驱动不核对第 6 批（阶段 1）的状态。** 第 1–5 批不在本任务范围内。续跑的前置条件只覆盖本序列内（7..20、dev）。
9. **部署没有做。** 代码目录 `P/code/task_CL63_h5_serial`、`inputs/` 中的两份 dev 派生文件、控制目录 `P/runtime/task_CL63_h5_serial` 都没有写入服务器。驱动要求控制目录事先存在。
10. **续跑核对的耗时没有实测。** 续跑时会重算每个已完成批次产物的内容清单（每批约 30 GB 读取）。
11. **以下情况没有测试：**
    - 运行期间有其他进程写生产账本或占用磁盘。驱动只是每批重新读取，测试中没有这类并发；
    - 控制目录的实际体积。回执中的外壳输出只保留首尾几行，日志里的心跳约每 5 分钟记一条。
12. **一个提示文字可能误导。** 训练批的 VERIFY 以 0 退出、但样本对照数不等于登记数时（例如绑定了别的 `file_list.pkl`），失败原因会显示为 `exit proof failed after VERIFY`。具体原因记录在该步结果的 `section_1_1_scope_ok` 中。
13. **两处只用于本机测试的替身**：`os.statvfs` 和 `os.getsid`，因为 Windows 上没有这两个函数。
14. **在途量中的旧 1 GiB HELD。** `973eb53b…` 照常从生产账本计入在途，与阶段 1 相同。驱动不处理它。
