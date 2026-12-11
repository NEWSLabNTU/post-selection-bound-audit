# CL v0.62 阶段 1 报告：第 6 批 AutoBot 全量 H5

**状态：HELD_CLOSED**

- WRITE 外壳内的各项判据全部通过。
- VERIFY 外壳内，§1.1 对照 859/859 相等；但"dtype/shape 与样本记录一致"这一项为 41,327/41,600，没有通过。
- D 父进程据此 hold，随后 close_held，结果 CLOSED_RESIDUAL；产物目录没有删除，也没有修改。
- 本次没有重试，没有提交（commit）。

结论只写观测到的事实。缩写：`P` = `/mnt/disk1/thsxw/unitraj_av2_v1`。机器可读的汇总见 `HANDOFF.json`（SHA `16d1b5d1…`）。

**绑定与执行：**
- 提示文件 `PROMPT_CL_v0_62_stage1.md`，SHA `15a36756…`。
- 配置 `stage1_config.json`，SHA `d8d7f932…`。
- 账本 token：`809f58f195f14fd3b1b294789db16a61`。

**SSH 会话，均为单次、没有重试，每段开头都记录了 `nvidia-smi`：**
- 只读预检 1 次；
- 部署并启动 1 次；
- 只读轮询 2 次，间隔 30 分钟；
- 只读收尾 1 次。

---

## 1. 启动与脱离 SSH（附加条件 3）

- 代码部署在 `P/code/task_CL62_h5_batch0006/`：8 个文件，权限 0444，逻辑大小 127,057 B，分配 147,456 B。
  - 作为未计费的固定开销登记，运行后不删除。
  - 其中 7 个文件的 SHA 与阶段 0 `CODE_MANIFEST.json` 一致；新增的 `stage1_driver.py` 为 `b2df6fed…`。
- driver：PID 3902913，PPID=1，SID 即其本身（3902913），stdin 为 `/dev/null`。
  - 日志写在 `P/runtime/task_CL62_h5_batch0006/` 下；`driver.stderr.log` 为 0 B。
- `loginctl show-user`，启动与结束时各记录一次：

  | 时刻 | State | Linger | 会话数 | 用户 systemd 管理器 |
  |---|---|---|---|---|
  | 启动 | active | no | 1,784 | running |
  | 结束 | active | no | 1,787 | running |

  两次的管理器启动时间都是 `Timestamp=Tue 2026-10-13 00:05:20 CST`，期间没有停止。

## 2. 预算四闸（附加条件 1）

**输入：**
- 在途 43,495,985,153 B = 生产账本在途 1,073,741,824 B（即旧 HELD）+ 隔离账本未结承诺 42,422,243,329 B。
- 本批 36,118,081,536 B。
- 未来义务 465,553,285,660 B = 第 7–20 批按 §3 公式计算的 440,122,130,432 B + dev 估计 25,431,155,228 B。
  - 第 7–20 批各批的数字见 `evidence\config\FUTURE_OBLIGATIONS.json`；每批输入文件的 SHA 都与登记一致。

**结果（free 8,108,784,828,416 B）：**

| 闸 | 按运行时口径（shared_budget 原式，未改动） | 另算：把本批也计入 |
|---|---|---|
| 实时：free − 在途 − 本批 ≥ 4 TB | 8,029,170,761,727，通过 | — |
| 完成：free − 在途 − 未来 ≥ 4 TB | 7,599,735,557,603，通过 | free − 在途 − 本批 − 未来 = 7,563,617,476,067 |
| autobot_h5 阶段 ≤ 1.1 TB | 已提交 13,031,063,552 + 已预占 1,073,741,824 + 固定 4,294,967,296 + 未来 = 483,953,058,332，通过；加本批的 next 检查也通过 | 已提交 + 已预占 + 固定 + 本批 + 未来 = 520,071,139,868 |

**预占前的检查：**
- 24 条 recording 的提交 token 和 1 个索引 token（来自 `recovered_index.result.json`，SHA `81870d0b…`），在账本 `status` 中全部为 COMMITTED。
- reserve 了 36,118,081,536 B；`authorize_write` 只调用一次，参数为 `actual=0, next=36,118,081,536`。

## 3. 判据（合同 §1 六行）

### 3.1 写入前（WRITE 外壳）：通过

- 3,532/3,532 个场景文件：读取前核对 SHA 等于允许名单（`scene_manifest.json`，SHA `cef7a109…`），读取后 `metadata.scenario_id` 等于名单。

### 3.2 写出后（WRITE 外壳）：通过

- 记录条数一致：provenance 行数、H5 group 数、`file_list.pkl` 条目数都是 41,600。
- 每条记录的 `(scenario_id, center_objects_id)` 都与 H5 一致：41,600/41,600。
- `slot_object_ids[0] == center_objects_id`：41,600/41,600；padding 一致：41,600/41,600。
- 未改动的检查器 `dee55254…` 返回 0，结论 PASS：
  - targets_expected = targets_actual = 41,600；
  - missing、unexpected、duplicate、unmapped 均为 0；
  - ego 目标 2,581/2,581；
  - SDC 映射 3,532/3,532。
- `0.h5`：28,465,508,479 B，SHA `6949ea9a…`。
- `native.log` 中有 64,860 行，全部是同一类原生警告："object type in data is not a selected type"。

### 3.3 资源：部分数字见下表

- 产物目录 14 个文件（上限 16）。
- 分配 28,520,488,960 B，不超过预占 36,118,081,536 B。

| | WRITE | VERIFY |
|---|---|---|
| `memory.peak` | 12,884,901,888（等于 MemoryMax） | 12,884,901,888 |
| `memory.events` | max 38,355；oom 0；oom_kill 0 | max 4,332；oom 0；oom_kill 0 |
| 写回执时的 `memory.current`（此时 worker 已退出） | 12,225,339,392 | 12,295,897,088 |
| `memory.swap.current` / `swap.peak` / 采样最大值 | 0 / 0 / 0 | 0 / 0 / 0 |
| `pids.peak` | 6 | 6 |
| 外壳墙钟 | 2,335.1 s（worker 2,334.5 s） | 232.6 s（worker 232.3 s） |

- 合同 §3 写的是"峰值超过 6 GiB 再复议"；本次两段外壳的 `memory.peak` 都等于 12 GiB 上限。

### 3.4 读回（VERIFY 外壳，未打补丁的 `c190bd89`）：未通过

- 41,600 条全部读出，collate(batch_size=1) 全部成功（41,600 条）。
- 读出的 `(scenario_id, center_objects_id)` 多重集合等于 provenance；重复为 0。
- **dtype/shape 签名与样本记录一致的只有 41,327/41,600，不一致 273 条。** 判据要求全部一致，所以 census_status 为 FAIL。
  - `verification.json` 只记录了计数，没有记录是哪 273 条、哪些键不同。具体是哪些键：**无法判断**。
- §1.1 对照：859 个样本目标逐键按 v0.50 精确规则比较，859/859 相等，first_difference 为空，结论 PASS。
- VERIFY worker 退出码为 1 → D 父进程停止：`Stop: VERIFY shell returned 1`。

### 3.5 提交：未执行

- 没有到达提交这一步。
- 两段外壳的退出证明都成立：scope 显示 not-found/inactive，无成员进程，外层 PID 已退出，没有进程引用产物目录；supervisor 回执中的 plan SHA 与 driver 写出的一致（`0502514c…`、`f01c8102…`）；`swap.peak` 为 0。

### 3.6 失败路径：已执行

- hold：实测 28,520,488,960 B → HELD。
- close_held：
  - worker 身份按外层 PID 记录：PID 3920006，start_ticks 658040524，模式 `PID_START_IDENTITY_EXITED`；
  - 产物树两次快照一致：14 个文件，树 SHA `3991f71f…`；
  - 结果 CLOSED_RESIDUAL，artifact `73a8981f…`；残余计入已提交 28,520,488,960 B，释放 7,597,592,576 B；
  - `files_modified_or_deleted` 为 false。

## 4. 实测数字

- H5 字节：28,465,508,479；目标数 41,600；两者之比约 684,267.0 B/目标。
- driver 总耗时 2,570.1 s。
- 账本之后的状态：
  - 本任务 `cl62-train-s02-batch-0006-autobot-full` 为 CLOSED_RESIDUAL；
  - autobot_h5 已提交 41,551,552,512 B；
  - 在途 1,073,741,824 B；
  - free 8,080,243,765,248 B。

## 5. 登记事项

- **旧 1 GiB HELD** `973eb53b…`：运行前后都是 HELD，actual 为 0，输出根不存在。按附加条件 5，本次没有动它。
- **命名痕迹**：group 名与 `dataset_name` 沿用 W:414 的 `batch_id + '_sample'`。
  - group 名形如 `train-s02-batch-0006_sample-0-<cnt>-<i>`，provenance 第一行即为 `train-s02-batch-0006_sample-0-0-0`；
  - W 没有改动。

## 6. 服务器上留下的文件（均不删除）

| 目录 | 文件数 | 逻辑字节 | 分配字节 |
|---|---:|---:|---:|
| 产物 `P/data/h5/train-s02-batch-0006-autobot-full`（已作为 CLOSED_RESIDUAL 残余计入账本） | 14 | 28,520,448,708 | 28,520,488,960 |
| 控制 `P/runtime/task_CL62_h5_batch0006` | 8 | 110,180 | 139,264 |
| 代码 `P/code/task_CL62_h5_batch0006`（未计费固定开销） | 8 | 127,057 | 147,456 |

- 产物目录的 14 个文件：`0.h5`、`provenance.jsonl`（19,320,687 B）、`file_list.pkl`、`native.log`、`writer_identity.json`、`full_sample.json`、`identities.json`、`checker_plan.json`、`checker.stdout.json`、`checker.stderr`、`gate_report.json`、`supervisor_receipt.json`、`verification.json`、`supervisor_receipt_verify.json`。
- 控制目录的 8 个文件：`stage1_config.json`、两个 plan、两个 shell stderr、两个 driver 日志、`D_PARENT_RECEIPT.json`。
- 逐项路径、大小、SHA（64 MiB 以下的文件）见 `HANDOFF.json` → `server_files_left`。
- 另有两个临时 scope（`h5-train-s02-batch-0006-0ff0ca3c`、`h5-train-s02-batch-0006-77b77920`），事后都是 not-found。

## 7. 交付

- `STAGE1_REPORT.md`：本文件。
- `HANDOFF.json`。
- `evidence\`，其中：
  - `config`：future obligations、stage1 config 及生成脚本；
  - `preflight`、`launch`、`polls`、`final`：各次 SSH 的原始输出；`final\files` 下有取回的控制目录文件和产物小文件；
  - `build_handoff.py`。
- `code\`：`stage1_driver.py` 与本地测试。

## 8. 只读定位（用户 2026-10-27 批准）

**执行情况：**
- 第 1 次 SSH 在脚本第 1 行就失败了（`NameError: null`，我嵌入 JSON 的方式写错）：服务器上没有执行任何命令（连 `nvidia-smi` 也没有），没有打开任何文件。证据见 `evidence\locate\attempt1_failed_line1\`。
- 修正后第 2 次 SSH 完成：exit 0，stderr 0 B，耗时约 17.5 分钟（12:44:11 → 13:01:38）。
- 打开的文件，全部以只读模式：本批 `0.h5`、`provenance.jsonl`，以及第 4 项所需的第 6 批样本 `0.h5`。
- 没有导入 UniTraj 或 SDK；三个文件读取前后的 stat 都不变：True。
- 签名的取法与 `verify_full_h5.py` 相同：bytes 类型的 dataset 记为字符串，其余记为 dataset 的 dtype 与 shape。参照签名是 `verification.json` 中的 `reference_signature`，即样本第 0 条记录（`verify_full_h5.py` 中 `ref = signature(sample_ds[0])`）。
- 结果文件：`evidence\locate\LOCATE_RESULT.json`。

### 8.1 差异模式（已核）

| 键 | 参照 dtype/shape | 实际 dtype/shape | 实际值 | 记录数 |
|---|---|---|---|---:|
| `kalman_difficulty` | `<f8 [3]` | `<i8 [3]` | `[-1, -1, -1]` ×273 | 273 |

- 只有 1 种差异模式。所有 273 条记录除 `kalman_difficulty` 之外的键，签名都与参照相同。
- 273 条的 `(scenario_id, center_objects_id)` 与 provenance 对应行一致：273/273。
- 每条记录的明细见本节末尾的附表。

### 8.2 场景与 recording 分布（已核）

- 涉及 249 个场景，本批共 3532 个场景。
- 没有哪个场景是全部记录都不一致（0 个）；249 个场景都只有部分目标不一致：其中 225 个场景各 1 条，24 个场景各 2 条。
- 涉及 22 条 recording，本批共 24 条。场景到 recording 的对应来自第 6 批 conversion binding 的本地副本（SHA `2bb4283a…`，`start_token` 等于 scenario_id）。

| recording_id | 不一致场景数 | 不一致记录数 | 该 recording 在本批的场景数 |
|---|---:|---:|---:|
| 2021.05.21.11.47.54_veh-27 | 16 | 18 | 213 |
| 2021.05.21.12.42.04_veh-35 | 15 | 18 | 176 |
| 2021.05.21.13.15.49_veh-25 | 27 | 28 | 207 |
| 2021.05.21.13.48.27_veh-27 | 24 | 30 | 184 |
| 2021.05.21.14.38.10_veh-35 | 17 | 19 | 160 |
| 2021.05.21.14.55.23_veh-25 | 30 | 31 | 181 |
| 2021.05.21.17.47.35_veh-35 | 18 | 22 | 164 |
| 2021.05.21.19.37.23_veh-27 | 12 | 12 | 103 |
| 2021.05.21.19.38.21_veh-25 | 16 | 17 | 112 |
| 2021.08.24.18.07.48_veh-45 | 4 | 4 | 62 |
| 2021.08.24.18.30.46_veh-08 | 6 | 7 | 156 |
| 2021.08.24.18.56.54_veh-45 | 4 | 4 | 57 |
| 2021.08.24.19.26.32_veh-08 | 5 | 6 | 130 |
| 2021.08.24.20.03.01_veh-45 | 3 | 3 | 52 |
| 2021.08.25.13.48.45_veh-28 | 16 | 16 | 443 |
| 2021.08.25.14.46.50_veh-45 | 2 | 2 | 82 |
| 2021.08.25.17.22.01_veh-41 | 9 | 10 | 157 |
| 2021.08.25.17.55.51_veh-41 | 7 | 7 | 151 |
| 2021.09.08.03.54.54_veh-51 | 6 | 7 | 153 |
| 2021.09.10.03.54.15_veh-51 | 2 | 2 | 149 |
| 2021.09.10.05.48.49_veh-49 | 7 | 7 | 195 |
| 2021.09.10.06.18.56_veh-51 | 3 | 3 | 120 |

### 8.3 产生该键的源码（只引用源码）

`kalman_difficulty` 不是在 `base_dataset.py` 里计算的。`base_dataset.py`（`c190bd89`）中与它相关的行如下：
- `:465`：`postprocess` 调用 `get_kalman_difficulty(output)`。
- `:140-143`：每条记录的每个键按原值写成 dataset，写出时不转换 dtype。
- `:145-146`：`np.stack(...)` 后存入 `file_info`。

计算本身在 `common_utils.py`，引用的是本地副本 `readonly_consumer_binding_20261026\originals\project\unitraj\datasets\common_utils.py`（SHA `f26f3866…`）：
- `:361`：三个值初始化为 Python 整数 `-1`。
- `:359`：`valid_future = int(center_gt_final_valid_idx)`。`center_gt_final_valid_idx` 在 `base_dataset.py:615-618` 计算：是中心目标未来掩码中最后一个有效帧的下标；一个有效帧都没有时为 0。
- `:363`、`:369`、`:374`：只有当 `valid_future` 分别 ≥ 19、≥ 39、≥ 59 时，才把 2 s、4 s、6 s 三个值依次改为 `calculate_epe(...)` 的返回值。
- `:328-332`：`calculate_epe` 返回 `math.sqrt(...)`，类型是 Python float。
- `:378-379`：try 块中出现任何异常，三个值都重置为整数 `-1`。
- `:380`：`np.array([k2, k4, k6])`，dtype 由这三个元素的类型决定。

**由源码可得：**
- 三个值都保持整数 `-1` 时（`valid_future < 19`，或 try 块中出现异常），数组为整数类型，本次观测为 `<i8`；
- 只要至少一个值被赋为 `calculate_epe` 的 float，数组即为 `<f8`。
- 本次 273 条的实际值都是 `[-1, -1, -1]`。它们分别对应 `valid_future < 19` 还是异常分支：**无法判断**，因为这次没有读取 `center_gt_final_valid_idx` 的值。
- 本次运行实际用的 UniTraj 根目录（`P/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch`）里的 `common_utils.py` 没有打开；它与上面引用的本地副本是否相同：**无法判断**。

### 8.4 第 6 批样本与内存（已核 / 未找到）

- **样本 `0.h5`（`98aca37d…`，859 条）不是全部同签名（已核）：** 856/859 与参照签名相同；另有 3 条 `kalman_difficulty` 为 `<i8 [3]`，其余键与参照相同。这 3 条的 group 是：`train-s02-batch-0006_sample-0-12-19`、`train-s02-batch-0006_sample-0-2-7`、`train-s02-batch-0006_sample-0-5-15`。
  - 按 `verify_full_h5.py` 的比较规则推出：§1.1 对照逐键比较时包含 dtype，且 859/859 相等，所以全量 H5 中与这 3 条对应的记录，其 `kalman_difficulty` 也是 `<i8`，即它们在上面的 273 条之内。这次 SSH 没有逐条核对这一对应关系。
- **WRITE worker 的峰值 RSS：未找到。** supervisor 回执中没有 RSS 字段，也没有采集 `ru_maxrss`。
- 可列出的是 cgroup 数值（整个 scope 合计，与 RSS 是两回事）：
  - WRITE：`memory.peak` 12,884,901,888，采样到的 `memory.current` 最大值 12,884,901,888，写回执时（worker 已退出）`memory.current` 12,225,339,392；
  - VERIFY：`memory.peak` 12,884,901,888，采样最大值 12,884,881,408。

### 8.5 附表：273 条记录

| # | scenario_id | center_objects_id | recording_id | group | n_valid_slots |
|---:|---|---|---|---|---:|
| 1 | 149dc7f501655024 | dc5c74e5330b52d2 | 2021.05.21.11.47.54_veh-27 | train-s02-batch-0006_sample-0-148-13 | 15 |
| 2 | 3669c7b31a775e8a | 3d24e191a802576a | 2021.05.21.11.47.54_veh-27 | train-s02-batch-0006_sample-0-125-9 | 15 |
| 3 | 38a10175af3553bf | 8270d53fd2de59f6 | 2021.05.21.11.47.54_veh-27 | train-s02-batch-0006_sample-0-163-4 | 15 |
| 4 | 4120b6b78e7d5473 | 8987c2f2a77252df | 2021.05.21.11.47.54_veh-27 | train-s02-batch-0006_sample-0-161-9 | 15 |
| 5 | 43fe8c080ec053e5 | 419383c0eb975d5e | 2021.05.21.11.47.54_veh-27 | train-s02-batch-0006_sample-0-193-7 | 15 |
| 6 | 44498a9b7b655737 | ac811c3f45815db0 | 2021.05.21.11.47.54_veh-27 | train-s02-batch-0006_sample-0-197-0 | 15 |
| 7 | 5114ff4772755d55 | 7634681a79c851d2 | 2021.05.21.11.47.54_veh-27 | train-s02-batch-0006_sample-0-57-17 | 15 |
| 8 | 639cb94943725231 | 52e7f6e18eff545f | 2021.05.21.11.47.54_veh-27 | train-s02-batch-0006_sample-0-152-21 | 15 |
| 9 | 65a85c6c7a145ef2 | 9a685bce4a9f5d9e | 2021.05.21.11.47.54_veh-27 | train-s02-batch-0006_sample-0-124-1 | 15 |
| 10 | 8041a2d26fd956b2 | f09b605f99b955ae | 2021.05.21.11.47.54_veh-27 | train-s02-batch-0006_sample-0-198-0 | 15 |
| 11 | 8b7559dfb8a259c9 | 5c84620047435770 | 2021.05.21.11.47.54_veh-27 | train-s02-batch-0006_sample-0-74-10 | 15 |
| 12 | 9186f91fab325f3a | 0f90a36b36fa5060 | 2021.05.21.11.47.54_veh-27 | train-s02-batch-0006_sample-0-126-9 | 15 |
| 13 | 98e8ad82606b5141 | 85b14886355e5454 | 2021.05.21.11.47.54_veh-27 | train-s02-batch-0006_sample-0-118-1 | 15 |
| 14 | a288ab4781b25190 | 72ac93c0efdd5e3e | 2021.05.21.11.47.54_veh-27 | train-s02-batch-0006_sample-0-40-11 | 15 |
| 15 | a288ab4781b25190 | dc1062702bf2504e | 2021.05.21.11.47.54_veh-27 | train-s02-batch-0006_sample-0-40-4 | 15 |
| 16 | be891d4736375030 | 33eb6dad9e495ea8 | 2021.05.21.11.47.54_veh-27 | train-s02-batch-0006_sample-0-165-2 | 15 |
| 17 | be891d4736375030 | d17ce99aa6185736 | 2021.05.21.11.47.54_veh-27 | train-s02-batch-0006_sample-0-165-26 | 15 |
| 18 | ef7ca2820aea5095 | 4e613f2a28da5826 | 2021.05.21.11.47.54_veh-27 | train-s02-batch-0006_sample-0-27-7 | 15 |
| 19 | 113d2e7ad1025997 | 4e33186d13e654eb | 2021.05.21.12.42.04_veh-35 | train-s02-batch-0006_sample-0-807-7 | 15 |
| 20 | 113d2e7ad1025997 | 9c4be08352345778 | 2021.05.21.12.42.04_veh-35 | train-s02-batch-0006_sample-0-807-6 | 15 |
| 21 | 14ac8f78edaf5f80 | fd3baa8902b45706 | 2021.05.21.12.42.04_veh-35 | train-s02-batch-0006_sample-0-756-10 | 15 |
| 22 | 16f6a8caa2565e63 | 348bd61aa2e6557e | 2021.05.21.12.42.04_veh-35 | train-s02-batch-0006_sample-0-783-2 | 15 |
| 23 | 414831703fa25d7d | 1f94d5f8971f53eb | 2021.05.21.12.42.04_veh-35 | train-s02-batch-0006_sample-0-887-6 | 15 |
| 24 | 5a244788e25c5e5c | 12641cf569ca5433 | 2021.05.21.12.42.04_veh-35 | train-s02-batch-0006_sample-0-849-10 | 15 |
| 25 | 5a5f42827dea5de1 | 83768e2a90915627 | 2021.05.21.12.42.04_veh-35 | train-s02-batch-0006_sample-0-886-11 | 15 |
| 26 | 6471d224f6155431 | 9737dd9b8ec452da | 2021.05.21.12.42.04_veh-35 | train-s02-batch-0006_sample-0-853-13 | 15 |
| 27 | 6db2aefd786054e1 | 252081bdca435924 | 2021.05.21.12.42.04_veh-35 | train-s02-batch-0006_sample-0-819-8 | 15 |
| 28 | 8890378a24a35092 | 32e05941ce8e5373 | 2021.05.21.12.42.04_veh-35 | train-s02-batch-0006_sample-0-779-7 | 15 |
| 29 | 8890378a24a35092 | aa99598ba28d51a5 | 2021.05.21.12.42.04_veh-35 | train-s02-batch-0006_sample-0-779-8 | 15 |
| 30 | 982e654a33a95b80 | b8300aa940535830 | 2021.05.21.12.42.04_veh-35 | train-s02-batch-0006_sample-0-860-10 | 15 |
| 31 | ac2361e6c1ee5841 | 6b24f2382d0c5da3 | 2021.05.21.12.42.04_veh-35 | train-s02-batch-0006_sample-0-833-6 | 15 |
| 32 | b897c7b6064155df | ba4234ddf91f555e | 2021.05.21.12.42.04_veh-35 | train-s02-batch-0006_sample-0-794-22 | 15 |
| 33 | b897c7b6064155df | dd584e3b85c85c0e | 2021.05.21.12.42.04_veh-35 | train-s02-batch-0006_sample-0-794-13 | 15 |
| 34 | e9fcd705772f5039 | a0de85923e755915 | 2021.05.21.12.42.04_veh-35 | train-s02-batch-0006_sample-0-838-3 | 15 |
| 35 | ef5195c856545aa5 | a2b439caa76654d5 | 2021.05.21.12.42.04_veh-35 | train-s02-batch-0006_sample-0-827-9 | 15 |
| 36 | f8028317a7875447 | 4b7b9b490bf15171 | 2021.05.21.12.42.04_veh-35 | train-s02-batch-0006_sample-0-865-1 | 15 |
| 37 | 0d82b37a5a3759be | 9feda10068d95b41 | 2021.05.21.13.15.49_veh-25 | train-s02-batch-0006_sample-0-1343-19 | 15 |
| 38 | 17bf00e8c72a5dbf | 4503e16ef1745561 | 2021.05.21.13.15.49_veh-25 | train-s02-batch-0006_sample-0-1276-32 | 15 |
| 39 | 19be5c119920523f | 11ffa683b3345bd8 | 2021.05.21.13.15.49_veh-25 | train-s02-batch-0006_sample-0-1275-14 | 15 |
| 40 | 1db2b30b841e54bc | d65a249860a757f0 | 2021.05.21.13.15.49_veh-25 | train-s02-batch-0006_sample-0-1234-0 | 15 |
| 41 | 251c970b47d45781 | 47c9f194e52e5e7b | 2021.05.21.13.15.49_veh-25 | train-s02-batch-0006_sample-0-1350-9 | 15 |
| 42 | 262abef990ec5272 | 636a650a233d5098 | 2021.05.21.13.15.49_veh-25 | train-s02-batch-0006_sample-0-1277-4 | 15 |
| 43 | 2c73fa5e3c56504a | 06c2f22b97685b9a | 2021.05.21.13.15.49_veh-25 | train-s02-batch-0006_sample-0-1283-16 | 15 |
| 44 | 2ef8b1209c005b9b | d823cb24f6925a74 | 2021.05.21.13.15.49_veh-25 | train-s02-batch-0006_sample-0-1365-9 | 15 |
| 45 | 32b83b2aed295e2c | 16c6e97f365a52ef | 2021.05.21.13.15.49_veh-25 | train-s02-batch-0006_sample-0-1315-0 | 15 |
| 46 | 363d59c852e15b48 | cfa5ef1f92615d51 | 2021.05.21.13.15.49_veh-25 | train-s02-batch-0006_sample-0-1226-7 | 15 |
| 47 | 3c80d6c89c2f5567 | 498b378974855076 | 2021.05.21.13.15.49_veh-25 | train-s02-batch-0006_sample-0-1378-14 | 15 |
| 48 | 494d6f4c35f75e79 | 186d62e9b91c5408 | 2021.05.21.13.15.49_veh-25 | train-s02-batch-0006_sample-0-1386-2 | 15 |
| 49 | 4e163574cf215173 | 74aa371ab2b350a0 | 2021.05.21.13.15.49_veh-25 | train-s02-batch-0006_sample-0-1204-23 | 15 |
| 50 | 5cf6da2216dc58ab | f8c9c7605a7c5030 | 2021.05.21.13.15.49_veh-25 | train-s02-batch-0006_sample-0-1228-10 | 15 |
| 51 | 6fdc705184a35992 | af43e2ac674c5a7a | 2021.05.21.13.15.49_veh-25 | train-s02-batch-0006_sample-0-1351-2 | 15 |
| 52 | 7ab959cc5f5e5c47 | 98545519392351f7 | 2021.05.21.13.15.49_veh-25 | train-s02-batch-0006_sample-0-1362-9 | 15 |
| 53 | 7ed125dbcd8d5a41 | e59198582f1b5bea | 2021.05.21.13.15.49_veh-25 | train-s02-batch-0006_sample-0-1294-12 | 15 |
| 54 | 8007a5ba99765b46 | 78d02648c82d50e1 | 2021.05.21.13.15.49_veh-25 | train-s02-batch-0006_sample-0-1308-16 | 15 |
| 55 | 83ec142fb3ee5966 | 668c3f8a42235a69 | 2021.05.21.13.15.49_veh-25 | train-s02-batch-0006_sample-0-1301-3 | 15 |
| 56 | 8fce5702c92f5218 | 2c60eb3cb2495527 | 2021.05.21.13.15.49_veh-25 | train-s02-batch-0006_sample-0-1304-2 | 15 |
| 57 | 933744cb1cb457ae | 8b680a0b07235a66 | 2021.05.21.13.15.49_veh-25 | train-s02-batch-0006_sample-0-1322-5 | 15 |
| 58 | a1cc265d8fc358be | e5f519d667855c10 | 2021.05.21.13.15.49_veh-25 | train-s02-batch-0006_sample-0-1342-14 | 15 |
| 59 | a2941272d11f5be1 | 81a3a326966652db | 2021.05.21.13.15.49_veh-25 | train-s02-batch-0006_sample-0-1245-17 | 15 |
| 60 | bff87d498f355013 | 35d4c82958e35c39 | 2021.05.21.13.15.49_veh-25 | train-s02-batch-0006_sample-0-1240-11 | 15 |
| 61 | c9b334036c145819 | 8b20ad2e0048531f | 2021.05.21.13.15.49_veh-25 | train-s02-batch-0006_sample-0-1383-11 | 15 |
| 62 | c9b334036c145819 | f479b4a4912a53a8 | 2021.05.21.13.15.49_veh-25 | train-s02-batch-0006_sample-0-1383-8 | 15 |
| 63 | d707e64afcc2556b | 3b6ba35b413a546c | 2021.05.21.13.15.49_veh-25 | train-s02-batch-0006_sample-0-1324-1 | 15 |
| 64 | f74ee8bb66d75df1 | c300e8d3e7c057ed | 2021.05.21.13.15.49_veh-25 | train-s02-batch-0006_sample-0-1377-11 | 15 |
| 65 | 1194143640e15823 | a410cdfdde14510a | 2021.05.21.13.48.27_veh-27 | train-s02-batch-0006_sample-0-1565-0 | 15 |
| 66 | 1194143640e15823 | d86e1d200144589e | 2021.05.21.13.48.27_veh-27 | train-s02-batch-0006_sample-0-1565-10 | 15 |
| 67 | 167717d9552e5c8f | aded0688e6955806 | 2021.05.21.13.48.27_veh-27 | train-s02-batch-0006_sample-0-1742-13 | 15 |
| 68 | 17cd795bc54e5492 | 4bf534ab0fd35e10 | 2021.05.21.13.48.27_veh-27 | train-s02-batch-0006_sample-0-1739-17 | 15 |
| 69 | 17cd795bc54e5492 | e7d9d25b43555319 | 2021.05.21.13.48.27_veh-27 | train-s02-batch-0006_sample-0-1739-20 | 15 |
| 70 | 1b38179be56d58fc | 394868687ebd50ca | 2021.05.21.13.48.27_veh-27 | train-s02-batch-0006_sample-0-1684-0 | 15 |
| 71 | 1cfcd82c4b575064 | 493588e2ab985207 | 2021.05.21.13.48.27_veh-27 | train-s02-batch-0006_sample-0-1576-12 | 15 |
| 72 | 2fdd25e047ab5c82 | 4ad1ae57b8055443 | 2021.05.21.13.48.27_veh-27 | train-s02-batch-0006_sample-0-1616-8 | 15 |
| 73 | 43dbfdf44bf55abf | 2022718c23b35517 | 2021.05.21.13.48.27_veh-27 | train-s02-batch-0006_sample-0-1604-6 | 15 |
| 74 | 462f33f409c656ec | 7d44f4c812405121 | 2021.05.21.13.48.27_veh-27 | train-s02-batch-0006_sample-0-1648-4 | 15 |
| 75 | 56e11f4439455651 | 817ef2e2c7715bbf | 2021.05.21.13.48.27_veh-27 | train-s02-batch-0006_sample-0-1733-21 | 15 |
| 76 | 7358db22df7b5d88 | b616b02f9daa5772 | 2021.05.21.13.48.27_veh-27 | train-s02-batch-0006_sample-0-1698-15 | 15 |
| 77 | 82c242a3b91c5873 | ae18f73c514b5e05 | 2021.05.21.13.48.27_veh-27 | train-s02-batch-0006_sample-0-1561-18 | 15 |
| 78 | 871bc4b38cb2504e | 65fb07065df25053 | 2021.05.21.13.48.27_veh-27 | train-s02-batch-0006_sample-0-1712-20 | 15 |
| 79 | a8db9d6bcb0a5515 | 19ccc664889353e3 | 2021.05.21.13.48.27_veh-27 | train-s02-batch-0006_sample-0-1736-29 | 15 |
| 80 | a95b09421ff85257 | a0e2931daeff59fd | 2021.05.21.13.48.27_veh-27 | train-s02-batch-0006_sample-0-1589-3 | 15 |
| 81 | ae71fdb21f1b5b8f | 3105fb304ff35197 | 2021.05.21.13.48.27_veh-27 | train-s02-batch-0006_sample-0-1672-14 | 15 |
| 82 | ae71fdb21f1b5b8f | eae79282a91752e9 | 2021.05.21.13.48.27_veh-27 | train-s02-batch-0006_sample-0-1672-15 | 15 |
| 83 | b0acb50411ff5627 | 41400651f4c251df | 2021.05.21.13.48.27_veh-27 | train-s02-batch-0006_sample-0-1649-10 | 15 |
| 84 | b0acb50411ff5627 | 7be9861bc6f25dae | 2021.05.21.13.48.27_veh-27 | train-s02-batch-0006_sample-0-1649-2 | 15 |
| 85 | b121407354085941 | 1c7486b6284a541c | 2021.05.21.13.48.27_veh-27 | train-s02-batch-0006_sample-0-1619-30 | 15 |
| 86 | b121407354085941 | ec02c921bd955121 | 2021.05.21.13.48.27_veh-27 | train-s02-batch-0006_sample-0-1619-13 | 15 |
| 87 | b984dbf837cc50c5 | 7103f969e39d51ad | 2021.05.21.13.48.27_veh-27 | train-s02-batch-0006_sample-0-1721-13 | 15 |
| 88 | c222c8b1fc495c8b | 4cac38aee3365b03 | 2021.05.21.13.48.27_veh-27 | train-s02-batch-0006_sample-0-1710-17 | 15 |
| 89 | c7918c523d9a5eaa | e49735362cc857b9 | 2021.05.21.13.48.27_veh-27 | train-s02-batch-0006_sample-0-1713-20 | 15 |
| 90 | d463662a57485f6f | 79b89418f91f5391 | 2021.05.21.13.48.27_veh-27 | train-s02-batch-0006_sample-0-1591-6 | 15 |
| 91 | d59564d100555859 | d33106d6bd9f587b | 2021.05.21.13.48.27_veh-27 | train-s02-batch-0006_sample-0-1694-11 | 15 |
| 92 | e270dc39de8959b5 | 38f5e13909875ff4 | 2021.05.21.13.48.27_veh-27 | train-s02-batch-0006_sample-0-1647-6 | 15 |
| 93 | f5ad0c8dad59578b | 249b7a8537e856ad | 2021.05.21.13.48.27_veh-27 | train-s02-batch-0006_sample-0-1695-5 | 15 |
| 94 | f5ad0c8dad59578b | dbaaa8bdd3cd553a | 2021.05.21.13.48.27_veh-27 | train-s02-batch-0006_sample-0-1695-22 | 15 |
| 95 | 07aff89d261c5b4e | a8ea3c907851569a | 2021.05.21.14.38.10_veh-35 | train-s02-batch-0006_sample-0-1997-6 | 15 |
| 96 | 40fa96527fcd5421 | d6f988c841e05136 | 2021.05.21.14.38.10_veh-35 | train-s02-batch-0006_sample-0-2006-5 | 15 |
| 97 | 4ea2005de1db51f1 | 33f83cfbd2de5fcd | 2021.05.21.14.38.10_veh-35 | train-s02-batch-0006_sample-0-2036-21 | 15 |
| 98 | 555e27733c5e5c08 | 26ae5af00ff95994 | 2021.05.21.14.38.10_veh-35 | train-s02-batch-0006_sample-0-2067-7 | 15 |
| 99 | 6058164e6e345d19 | 860d5a2b62015dd0 | 2021.05.21.14.38.10_veh-35 | train-s02-batch-0006_sample-0-2012-24 | 15 |
| 100 | 6058164e6e345d19 | 8e18d74e89635512 | 2021.05.21.14.38.10_veh-35 | train-s02-batch-0006_sample-0-2012-21 | 15 |
| 101 | 6d70bb7e23e45a4e | ed92c6919a755bc3 | 2021.05.21.14.38.10_veh-35 | train-s02-batch-0006_sample-0-2013-8 | 15 |
| 102 | 848afe52baee5393 | fdce9130e34d5434 | 2021.05.21.14.38.10_veh-35 | train-s02-batch-0006_sample-0-2078-0 | 15 |
| 103 | 8d789cbbef0958a3 | e4a9e1e30b215caf | 2021.05.21.14.38.10_veh-35 | train-s02-batch-0006_sample-0-2017-19 | 15 |
| 104 | 95d9b62e3bc95492 | b6a5416dd2e9583b | 2021.05.21.14.38.10_veh-35 | train-s02-batch-0006_sample-0-2018-18 | 15 |
| 105 | 9c43ce0d71c258af | afffb91150d05524 | 2021.05.21.14.38.10_veh-35 | train-s02-batch-0006_sample-0-1985-1 | 15 |
| 106 | aae3664049325d30 | 452a39d68c275aa2 | 2021.05.21.14.38.10_veh-35 | train-s02-batch-0006_sample-0-1971-7 | 15 |
| 107 | b4cd6ce989e0514d | 7373d94d4244504f | 2021.05.21.14.38.10_veh-35 | train-s02-batch-0006_sample-0-2066-13 | 15 |
| 108 | c4e11b60edf35a33 | e49bdffbb54a5846 | 2021.05.21.14.38.10_veh-35 | train-s02-batch-0006_sample-0-1979-10 | 15 |
| 109 | c97d9ef12b44580f | 59f93f10a93054e5 | 2021.05.21.14.38.10_veh-35 | train-s02-batch-0006_sample-0-2038-23 | 15 |
| 110 | e73a15fc460f57a1 | 458266c1a4af518b | 2021.05.21.14.38.10_veh-35 | train-s02-batch-0006_sample-0-2048-21 | 15 |
| 111 | eab160e02f485d7e | 1d2e3bd127ef51d8 | 2021.05.21.14.38.10_veh-35 | train-s02-batch-0006_sample-0-2003-14 | 15 |
| 112 | eab160e02f485d7e | 6654dded53f35bf6 | 2021.05.21.14.38.10_veh-35 | train-s02-batch-0006_sample-0-2003-31 | 15 |
| 113 | f4f2dc6c708551bd | 6c592fc529815321 | 2021.05.21.14.38.10_veh-35 | train-s02-batch-0006_sample-0-2014-3 | 15 |
| 114 | 08c64adb31cd584f | 264446f630795faf | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2368-24 | 15 |
| 115 | 0d3dd08cb0d85fbf | ccdd2a494246531c | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2371-13 | 15 |
| 116 | 18276edce86a583b | e2edebe5080556a2 | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2292-6 | 15 |
| 117 | 20a169363525548a | 4c26f63f4b305322 | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2383-3 | 15 |
| 118 | 20c283fc5e635497 | cd678027f1015f4c | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2461-22 | 15 |
| 119 | 2bbe1e414c885f39 | e08c4abc337e5302 | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2367-19 | 15 |
| 120 | 2e43b4c9fbb25b79 | 2c94dedc1a69508c | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2435-25 | 15 |
| 121 | 3ac070d63c1d5e04 | 4f9a349061b75096 | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2399-19 | 15 |
| 122 | 3ac070d63c1d5e04 | b6d6cd9d676a598c | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2399-16 | 15 |
| 123 | 4232266571fe5383 | 09be237e547151be | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2351-9 | 15 |
| 124 | 45f88dd5b15f5749 | 138d3353e3235f28 | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2447-6 | 15 |
| 125 | 472bdfab74cb507f | 7b6d44adf4c9591c | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2339-8 | 15 |
| 126 | 4eb58fdab3ab5048 | 475cfe36d1285610 | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2349-37 | 15 |
| 127 | 4ecec9fcff18590e | bba4807845c856bc | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2307-0 | 15 |
| 128 | 614ea7a1dbb3528c | 582435fdee92519a | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2463-3 | 15 |
| 129 | 716dba0844e1591c | 209b1a378c765f11 | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2359-7 | 15 |
| 130 | 7563282e0e93504f | b405081bb89056a1 | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2332-3 | 15 |
| 131 | 7cd016fa337c5041 | 06eaa74b89d25364 | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2407-21 | 15 |
| 132 | 866afe0b384c500a | 83d0e57861965a4e | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2326-15 | 15 |
| 133 | 8e686eb5d818526d | 050b9c993c1e51f5 | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2364-0 | 15 |
| 134 | 9c9ba135ee32578f | 4a1fcbc71a8a5e7d | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2315-19 | 15 |
| 135 | a545b7ec250f5c9a | 696c8c6a72fc53c4 | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2457-0 | 15 |
| 136 | a703ceb9afe05837 | d728b6aaad4453cc | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2429-12 | 15 |
| 137 | a858141da7bc5145 | 9667fa5ab4fe5820 | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2403-11 | 15 |
| 138 | af1bd1f7d508513f | 2443e0be04de5bf5 | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2400-14 | 15 |
| 139 | b8efc7fef1755172 | 3d7fc084f3b15bef | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2312-1 | 15 |
| 140 | cb00c6ae7bb457d2 | 29f0ac8563e0551b | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2445-6 | 15 |
| 141 | cf118c9315235221 | 0af441e95b705d99 | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2401-27 | 15 |
| 142 | db801ccf40f7554a | 3284689f6f685fc0 | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2362-4 | 15 |
| 143 | e5a58038ec0354b1 | 62779eb5e641574d | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2363-1 | 15 |
| 144 | e797d35b9dca53ca | c7516641c42e579b | 2021.05.21.14.55.23_veh-25 | train-s02-batch-0006_sample-0-2427-5 | 15 |
| 145 | 07dbb00c7a3858f0 | 9ec50d4cddd6515b | 2021.05.21.17.47.35_veh-35 | train-s02-batch-0006_sample-0-2791-8 | 15 |
| 146 | 089b5adceadb51e5 | d1314831b2cd598a | 2021.05.21.17.47.35_veh-35 | train-s02-batch-0006_sample-0-2873-5 | 15 |
| 147 | 113a22e162af55ab | 34a27002491459f7 | 2021.05.21.17.47.35_veh-35 | train-s02-batch-0006_sample-0-2730-28 | 15 |
| 148 | 2288bb1b130e5f43 | b0d601fe64a15050 | 2021.05.21.17.47.35_veh-35 | train-s02-batch-0006_sample-0-2764-10 | 15 |
| 149 | 24186d3e7805596a | 68f08149fe1d509a | 2021.05.21.17.47.35_veh-35 | train-s02-batch-0006_sample-0-2825-16 | 15 |
| 150 | 4021a175001350b6 | f2b3eee08db059b1 | 2021.05.21.17.47.35_veh-35 | train-s02-batch-0006_sample-0-2859-2 | 15 |
| 151 | 5d97d5ea2f9850fc | 36e9bd95204e53b1 | 2021.05.21.17.47.35_veh-35 | train-s02-batch-0006_sample-0-2837-9 | 15 |
| 152 | 5d97d5ea2f9850fc | 5bd56a63ee4e5b8c | 2021.05.21.17.47.35_veh-35 | train-s02-batch-0006_sample-0-2837-7 | 15 |
| 153 | 71607bf6371d564e | 1073dc15bd635075 | 2021.05.21.17.47.35_veh-35 | train-s02-batch-0006_sample-0-2751-17 | 15 |
| 154 | 719623a0894157e6 | 23f56f4d24ef5c29 | 2021.05.21.17.47.35_veh-35 | train-s02-batch-0006_sample-0-2836-6 | 15 |
| 155 | 7d8447c096fc5853 | c169b95743b95d71 | 2021.05.21.17.47.35_veh-35 | train-s02-batch-0006_sample-0-2883-0 | 15 |
| 156 | 81febd22de5c56d1 | cac903cf3bb15a5b | 2021.05.21.17.47.35_veh-35 | train-s02-batch-0006_sample-0-2760-9 | 15 |
| 157 | 81febd22de5c56d1 | fd2b95ad3245567e | 2021.05.21.17.47.35_veh-35 | train-s02-batch-0006_sample-0-2760-0 | 15 |
| 158 | 94e9e3bf8cbb5f2d | 6be5c7cce0845298 | 2021.05.21.17.47.35_veh-35 | train-s02-batch-0006_sample-0-2735-14 | 15 |
| 159 | a1b69d59cba35cfd | 018f3413d7155414 | 2021.05.21.17.47.35_veh-35 | train-s02-batch-0006_sample-0-2724-2 | 15 |
| 160 | a1b69d59cba35cfd | 7fe3685f3cf55e71 | 2021.05.21.17.47.35_veh-35 | train-s02-batch-0006_sample-0-2724-11 | 15 |
| 161 | e5c8c0752b045a22 | 7ed5af6002875ab2 | 2021.05.21.17.47.35_veh-35 | train-s02-batch-0006_sample-0-2766-1 | 15 |
| 162 | e5c8c0752b045a22 | f65d0da42b7352e4 | 2021.05.21.17.47.35_veh-35 | train-s02-batch-0006_sample-0-2766-4 | 15 |
| 163 | e63374ea67355c2f | f70f0ac29da65c16 | 2021.05.21.17.47.35_veh-35 | train-s02-batch-0006_sample-0-2813-4 | 15 |
| 164 | f5cf8512ff945caa | 2cfd90fd5e875b26 | 2021.05.21.17.47.35_veh-35 | train-s02-batch-0006_sample-0-2723-8 | 15 |
| 165 | fc940554cddc57f8 | de6c9243bfee5a92 | 2021.05.21.17.47.35_veh-35 | train-s02-batch-0006_sample-0-2748-16 | 15 |
| 166 | fd8ddc6d6071572e | dfb942debe0e5d3a | 2021.05.21.17.47.35_veh-35 | train-s02-batch-0006_sample-0-2806-10 | 15 |
| 167 | 076c6e8a346b5023 | b83bd338168a5a30 | 2021.05.21.19.37.23_veh-27 | train-s02-batch-0006_sample-0-3135-17 | 15 |
| 168 | 09147ed119ba500d | f8f765b2a2f15e65 | 2021.05.21.19.37.23_veh-27 | train-s02-batch-0006_sample-0-3095-11 | 15 |
| 169 | 289926f6390d5a42 | 1cc89319d63852c7 | 2021.05.21.19.37.23_veh-27 | train-s02-batch-0006_sample-0-3139-0 | 15 |
| 170 | 2cf63a4441285874 | 88edfc4ad5d0511d | 2021.05.21.19.37.23_veh-27 | train-s02-batch-0006_sample-0-3119-12 | 15 |
| 171 | 534fbd7c0ff2516d | e009f139f65d56c4 | 2021.05.21.19.37.23_veh-27 | train-s02-batch-0006_sample-0-3121-5 | 15 |
| 172 | 69559d2bad6c5bed | 66eb104502445697 | 2021.05.21.19.37.23_veh-27 | train-s02-batch-0006_sample-0-3172-5 | 15 |
| 173 | 73d81c908ed95c26 | e14cb98266c75b0f | 2021.05.21.19.37.23_veh-27 | train-s02-batch-0006_sample-0-3112-15 | 15 |
| 174 | 8845d3878b585f1a | feba43111b665ac2 | 2021.05.21.19.37.23_veh-27 | train-s02-batch-0006_sample-0-3160-2 | 15 |
| 175 | b7996f3673105625 | c06b576030c752dc | 2021.05.21.19.37.23_veh-27 | train-s02-batch-0006_sample-0-3170-14 | 15 |
| 176 | c1356ddd32e659ba | 6e03a894eb18510a | 2021.05.21.19.37.23_veh-27 | train-s02-batch-0006_sample-0-3132-2 | 15 |
| 177 | d314994063c55c6c | e4f48aa80c175360 | 2021.05.21.19.37.23_veh-27 | train-s02-batch-0006_sample-0-3144-18 | 15 |
| 178 | d9e73fb7bff75eac | 201f2189a8435dcf | 2021.05.21.19.37.23_veh-27 | train-s02-batch-0006_sample-0-3136-0 | 15 |
| 179 | 0848383504f15fb5 | b447ba50f2b05d8d | 2021.05.21.19.38.21_veh-25 | train-s02-batch-0006_sample-0-3281-22 | 15 |
| 180 | 2f8926ba6abc5796 | 34e7e1d7c1595c91 | 2021.05.21.19.38.21_veh-25 | train-s02-batch-0006_sample-0-3343-22 | 15 |
| 181 | 396dd5d4680f5572 | 57b1add4618b5e44 | 2021.05.21.19.38.21_veh-25 | train-s02-batch-0006_sample-0-3293-5 | 15 |
| 182 | 483447256b875e7d | 5eb487d71d8f5dc7 | 2021.05.21.19.38.21_veh-25 | train-s02-batch-0006_sample-0-3275-38 | 15 |
| 183 | 63dcc2f0c21753fc | dbb484def0dc566d | 2021.05.21.19.38.21_veh-25 | train-s02-batch-0006_sample-0-3307-24 | 15 |
| 184 | 671887acf04950a9 | 296ecb2567b55935 | 2021.05.21.19.38.21_veh-25 | train-s02-batch-0006_sample-0-3285-5 | 15 |
| 185 | 6aa8bdb2c23a5ca6 | 24985a254a4c544c | 2021.05.21.19.38.21_veh-25 | train-s02-batch-0006_sample-0-3271-21 | 15 |
| 186 | 8ef80fa8d2835ea0 | 06ebb47c23fb5377 | 2021.05.21.19.38.21_veh-25 | train-s02-batch-0006_sample-0-3273-22 | 15 |
| 187 | 966207ba2ca058cc | 7269079715bb5680 | 2021.05.21.19.38.21_veh-25 | train-s02-batch-0006_sample-0-3277-19 | 15 |
| 188 | a00cb81de12b5fbd | cb5cab5a0da8565f | 2021.05.21.19.38.21_veh-25 | train-s02-batch-0006_sample-0-3342-17 | 15 |
| 189 | bbd3b4cd38c155d2 | eccb456e46a2594c | 2021.05.21.19.38.21_veh-25 | train-s02-batch-0006_sample-0-3352-6 | 15 |
| 190 | bfc06401946a5672 | 9659a11fd73e5fbb | 2021.05.21.19.38.21_veh-25 | train-s02-batch-0006_sample-0-3292-3 | 15 |
| 191 | cbe01b96e7225c54 | d06a34f1e2785c98 | 2021.05.21.19.38.21_veh-25 | train-s02-batch-0006_sample-0-3328-15 | 15 |
| 192 | d8ceda1d314058ac | 44c9b2d5fb45555e | 2021.05.21.19.38.21_veh-25 | train-s02-batch-0006_sample-0-3305-16 | 15 |
| 193 | d8ceda1d314058ac | c3faf2a4c4ed5190 | 2021.05.21.19.38.21_veh-25 | train-s02-batch-0006_sample-0-3305-0 | 15 |
| 194 | d9230c9cafed55dc | 4abdf292a4a1517f | 2021.05.21.19.38.21_veh-25 | train-s02-batch-0006_sample-0-3309-6 | 15 |
| 195 | e4031e2fcd7e5b0a | af990b8c03675f2d | 2021.05.21.19.38.21_veh-25 | train-s02-batch-0006_sample-0-3300-5 | 15 |
| 196 | 06b36595363c55d3 | 28abb91ea0b95588 | 2021.08.24.18.07.48_veh-45 | train-s02-batch-0006_sample-0-657-2 | 3 |
| 197 | 0adc25731e6e51f4 | 03523688608e5a01 | 2021.08.24.18.07.48_veh-45 | train-s02-batch-0006_sample-0-701-5 | 15 |
| 198 | 2f2b8570b2555b83 | 06a07bbb63345929 | 2021.08.24.18.07.48_veh-45 | train-s02-batch-0006_sample-0-664-1 | 8 |
| 199 | 80ca7e4f1e195dd1 | e1774b59759a5762 | 2021.08.24.18.07.48_veh-45 | train-s02-batch-0006_sample-0-707-6 | 15 |
| 200 | 491f02bb2b485138 | 847f1556340a536f | 2021.08.24.18.30.46_veh-08 | train-s02-batch-0006_sample-0-1139-3 | 15 |
| 201 | 5180485f59ff53f0 | 033e7c1598135d32 | 2021.08.24.18.30.46_veh-08 | train-s02-batch-0006_sample-0-1105-0 | 15 |
| 202 | 62690a0cac9e51f4 | 9201a295a90453ae | 2021.08.24.18.30.46_veh-08 | train-s02-batch-0006_sample-0-1073-5 | 15 |
| 203 | 737367e9fc6d53d0 | 198d4906575f5642 | 2021.08.24.18.30.46_veh-08 | train-s02-batch-0006_sample-0-1108-7 | 15 |
| 204 | 737367e9fc6d53d0 | 20ace53ef8955223 | 2021.08.24.18.30.46_veh-08 | train-s02-batch-0006_sample-0-1108-3 | 15 |
| 205 | a779f37f4c6457d5 | cc76eb777156582b | 2021.08.24.18.30.46_veh-08 | train-s02-batch-0006_sample-0-1091-15 | 15 |
| 206 | e15fc4fa985f5ec5 | 56e3e1750b8b557c | 2021.08.24.18.30.46_veh-08 | train-s02-batch-0006_sample-0-1070-3 | 15 |
| 207 | 155fb0d83a145628 | a1049eabb2245a45 | 2021.08.24.18.56.54_veh-45 | train-s02-batch-0006_sample-0-1743-4 | 8 |
| 208 | 44819c894b24569e | 2fe9b81205125509 | 2021.08.24.18.56.54_veh-45 | train-s02-batch-0006_sample-0-1790-1 | 15 |
| 209 | 4f1f43d4caa15a48 | 095d5137a1a85293 | 2021.08.24.18.56.54_veh-45 | train-s02-batch-0006_sample-0-1795-7 | 10 |
| 210 | e45e928941215fb0 | 2c94af4908ba51cc | 2021.08.24.18.56.54_veh-45 | train-s02-batch-0006_sample-0-1799-8 | 15 |
| 211 | 1511dfbb5d0a568e | 3dbb93b726f55cb2 | 2021.08.24.19.26.32_veh-08 | train-s02-batch-0006_sample-0-1920-12 | 15 |
| 212 | 5d238b9047fb56ac | 710480627d7d5b41 | 2021.08.24.19.26.32_veh-08 | train-s02-batch-0006_sample-0-1812-8 | 15 |
| 213 | 5f38c4d800d45397 | 54405f9bcbe056eb | 2021.08.24.19.26.32_veh-08 | train-s02-batch-0006_sample-0-1855-19 | 15 |
| 214 | 855483261e3254cf | 1aca2a9f7bca5daa | 2021.08.24.19.26.32_veh-08 | train-s02-batch-0006_sample-0-1847-3 | 15 |
| 215 | 85a82678c7ce5f35 | 0ca710267f1b588d | 2021.08.24.19.26.32_veh-08 | train-s02-batch-0006_sample-0-1828-5 | 15 |
| 216 | 85a82678c7ce5f35 | c163c30ea66a5705 | 2021.08.24.19.26.32_veh-08 | train-s02-batch-0006_sample-0-1828-1 | 15 |
| 217 | 165ef088db075f50 | 57e08e44c97155e4 | 2021.08.24.20.03.01_veh-45 | train-s02-batch-0006_sample-0-2674-4 | 15 |
| 218 | 816e4ba74f6854c0 | 4eb3d22cbbd75a73 | 2021.08.24.20.03.01_veh-45 | train-s02-batch-0006_sample-0-2720-2 | 15 |
| 219 | ce1f2ea56e1b5c0b | 89ca0de4beb25f5c | 2021.08.24.20.03.01_veh-45 | train-s02-batch-0006_sample-0-2711-0 | 15 |
| 220 | 1b22b9afd8eb5040 | aac162e19299517c | 2021.08.25.13.48.45_veh-28 | train-s02-batch-0006_sample-0-402-9 | 15 |
| 221 | 3235b8d2f8ab56be | a9a7584205b45787 | 2021.08.25.13.48.45_veh-28 | train-s02-batch-0006_sample-0-222-18 | 15 |
| 222 | 33f787c48fc45a18 | df4c03b386a15ab7 | 2021.08.25.13.48.45_veh-28 | train-s02-batch-0006_sample-0-227-7 | 15 |
| 223 | 4dd760ef9f175dd8 | 3310ad5c90325045 | 2021.08.25.13.48.45_veh-28 | train-s02-batch-0006_sample-0-616-3 | 15 |
| 224 | 4f850db8a8005c48 | 87411723bc9a51f5 | 2021.08.25.13.48.45_veh-28 | train-s02-batch-0006_sample-0-441-6 | 15 |
| 225 | 724208c93f995885 | 5ea8d1ee49615d13 | 2021.08.25.13.48.45_veh-28 | train-s02-batch-0006_sample-0-286-4 | 15 |
| 226 | 761d887b79da5970 | 79ed39d166125ba8 | 2021.08.25.13.48.45_veh-28 | train-s02-batch-0006_sample-0-493-2 | 15 |
| 227 | 7908e9b472905237 | c495253dcca05a78 | 2021.08.25.13.48.45_veh-28 | train-s02-batch-0006_sample-0-563-3 | 15 |
| 228 | 7fbee6f06fe75c6a | c2914ea6590d5ba9 | 2021.08.25.13.48.45_veh-28 | train-s02-batch-0006_sample-0-376-2 | 15 |
| 229 | 93823fd5c7af526b | 677b130c14555b3a | 2021.08.25.13.48.45_veh-28 | train-s02-batch-0006_sample-0-247-3 | 15 |
| 230 | 97846a8ef41a5441 | 751fafd2d3db53c5 | 2021.08.25.13.48.45_veh-28 | train-s02-batch-0006_sample-0-464-1 | 15 |
| 231 | 9df7adf37f475120 | e854b332f25e58dc | 2021.08.25.13.48.45_veh-28 | train-s02-batch-0006_sample-0-641-5 | 15 |
| 232 | b7e9d36eacd3532c | 65c0179f1b0053a3 | 2021.08.25.13.48.45_veh-28 | train-s02-batch-0006_sample-0-282-2 | 15 |
| 233 | eea9d80b9bdf54cf | 4dc1534d01a35f91 | 2021.08.25.13.48.45_veh-28 | train-s02-batch-0006_sample-0-620-8 | 15 |
| 234 | ef70b63b36995415 | bc0b0238d3605151 | 2021.08.25.13.48.45_veh-28 | train-s02-batch-0006_sample-0-295-2 | 15 |
| 235 | f0c4363a63f55874 | cce5c7e4c6f65f7d | 2021.08.25.13.48.45_veh-28 | train-s02-batch-0006_sample-0-230-1 | 15 |
| 236 | 4f5da0a941215e29 | 0a6d00dbe95d5ad4 | 2021.08.25.14.46.50_veh-45 | train-s02-batch-0006_sample-0-2894-8 | 15 |
| 237 | acf8633675585031 | ce4fc21974bc5ff0 | 2021.08.25.14.46.50_veh-45 | train-s02-batch-0006_sample-0-2923-3 | 13 |
| 238 | 2c251ae68b9752dd | e3eecab2bcfa516a | 2021.08.25.17.22.01_veh-41 | train-s02-batch-0006_sample-0-2590-12 | 15 |
| 239 | 3b3802b3174651a1 | 1499b1e839fd525b | 2021.08.25.17.22.01_veh-41 | train-s02-batch-0006_sample-0-2530-1 | 15 |
| 240 | 6bc526e90643567e | c33e8e3760ec5130 | 2021.08.25.17.22.01_veh-41 | train-s02-batch-0006_sample-0-2525-6 | 15 |
| 241 | 857b75c042955996 | 46bf4b49f160541c | 2021.08.25.17.22.01_veh-41 | train-s02-batch-0006_sample-0-2524-1 | 15 |
| 242 | 915a8bd996a75140 | 741eb55f86245710 | 2021.08.25.17.22.01_veh-41 | train-s02-batch-0006_sample-0-2568-2 | 15 |
| 243 | b2c8073768215b9e | 32c33f5f32915b78 | 2021.08.25.17.22.01_veh-41 | train-s02-batch-0006_sample-0-2534-2 | 14 |
| 244 | ba53f4ab964359ad | 7e028254dd09523d | 2021.08.25.17.22.01_veh-41 | train-s02-batch-0006_sample-0-2634-4 | 15 |
| 245 | c710442763b855b1 | 152245a0d05558bc | 2021.08.25.17.22.01_veh-41 | train-s02-batch-0006_sample-0-2566-5 | 15 |
| 246 | e6796f78db8d5edd | 0ad46bc606fe5331 | 2021.08.25.17.22.01_veh-41 | train-s02-batch-0006_sample-0-2619-13 | 15 |
| 247 | e6796f78db8d5edd | b71c8a2b7d0e5a0a | 2021.08.25.17.22.01_veh-41 | train-s02-batch-0006_sample-0-2619-5 | 15 |
| 248 | 0e6687a0aea45f9e | f9557df5f821590e | 2021.08.25.17.55.51_veh-41 | train-s02-batch-0006_sample-0-3434-2 | 15 |
| 249 | 4d86898f67f15c57 | 1e8072dbea085e16 | 2021.08.25.17.55.51_veh-41 | train-s02-batch-0006_sample-0-3403-2 | 15 |
| 250 | 640eef383f9f538b | 7bd0654589bd5dfc | 2021.08.25.17.55.51_veh-41 | train-s02-batch-0006_sample-0-3432-9 | 15 |
| 251 | 75e2312ffaf758d9 | 39eca959c4fa5d1c | 2021.08.25.17.55.51_veh-41 | train-s02-batch-0006_sample-0-3384-6 | 15 |
| 252 | 9b0ee27d07cc544b | 5ebd1799f4d85294 | 2021.08.25.17.55.51_veh-41 | train-s02-batch-0006_sample-0-3436-10 | 15 |
| 253 | a5f44305ac45532a | c65c4e20dc3c5cc4 | 2021.08.25.17.55.51_veh-41 | train-s02-batch-0006_sample-0-3483-6 | 15 |
| 254 | d0a7a856bf5852e9 | a4cd1f4fe9e85b1b | 2021.08.25.17.55.51_veh-41 | train-s02-batch-0006_sample-0-3443-13 | 15 |
| 255 | 0c9cd7928c16564d | 6c36a85bf7b25b2a | 2021.09.08.03.54.54_veh-51 | train-s02-batch-0006_sample-0-1016-1 | 15 |
| 256 | 54f771a9205c54a6 | 058c94138a465288 | 2021.09.08.03.54.54_veh-51 | train-s02-batch-0006_sample-0-1044-4 | 15 |
| 257 | 5ecb4aa80b3b5a8f | 6eb6880055495c30 | 2021.09.08.03.54.54_veh-51 | train-s02-batch-0006_sample-0-1006-4 | 15 |
| 258 | 84dec823d81f5d67 | cde06462db465a99 | 2021.09.08.03.54.54_veh-51 | train-s02-batch-0006_sample-0-897-5 | 15 |
| 259 | 970495a6b1a4545c | 0c8d6f63290f5723 | 2021.09.08.03.54.54_veh-51 | train-s02-batch-0006_sample-0-1005-14 | 15 |
| 260 | 970495a6b1a4545c | 0e73afae91165584 | 2021.09.08.03.54.54_veh-51 | train-s02-batch-0006_sample-0-1005-5 | 15 |
| 261 | ff08f7a392845b55 | 63b96b96ffff5e5a | 2021.09.08.03.54.54_veh-51 | train-s02-batch-0006_sample-0-906-10 | 15 |
| 262 | 1beb2c95f1cf50a2 | ca6d33cb682c547c | 2021.09.10.03.54.15_veh-51 | train-s02-batch-0006_sample-0-1517-2 | 15 |
| 263 | fea83f55c561515e | baea126ec2335aa1 | 2021.09.10.03.54.15_veh-51 | train-s02-batch-0006_sample-0-1558-6 | 15 |
| 264 | 22471b5a92c957a8 | cc9f5f2914f854dc | 2021.09.10.05.48.49_veh-49 | train-s02-batch-0006_sample-0-2147-6 | 15 |
| 265 | 3c205b39acc455d2 | 6cba41739f715fd3 | 2021.09.10.05.48.49_veh-49 | train-s02-batch-0006_sample-0-2128-10 | 15 |
| 266 | 633acf5abf6e5bcf | 3ab83c00221c5dd6 | 2021.09.10.05.48.49_veh-49 | train-s02-batch-0006_sample-0-2101-11 | 15 |
| 267 | 8f369f8833395858 | 8feb7d9181885f81 | 2021.09.10.05.48.49_veh-49 | train-s02-batch-0006_sample-0-2209-15 | 15 |
| 268 | aa0c18de6dc75b17 | c194a9ed37425bf6 | 2021.09.10.05.48.49_veh-49 | train-s02-batch-0006_sample-0-2136-7 | 15 |
| 269 | c70d49ff6ce8544d | b11a6d6a9c995622 | 2021.09.10.05.48.49_veh-49 | train-s02-batch-0006_sample-0-2132-5 | 15 |
| 270 | d86939574bc951b4 | 63f24fc43d465d4d | 2021.09.10.05.48.49_veh-49 | train-s02-batch-0006_sample-0-2095-6 | 15 |
| 271 | 0c6403dbacd7590d | 577cd28533ea5afa | 2021.09.10.06.18.56_veh-51 | train-s02-batch-0006_sample-0-3043-3 | 15 |
| 272 | e98f0ad070055ca7 | e1d922ad10f25b78 | 2021.09.10.06.18.56_veh-51 | train-s02-batch-0006_sample-0-3033-2 | 15 |
| 273 | f3169cc697955061 | 71f0d2cd90e550ca | 2021.09.10.06.18.56_veh-51 | train-s02-batch-0006_sample-0-2991-6 | 15 |
