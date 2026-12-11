# CL v0.72 串行驱动运行报告

本报告只记录观测到的事实。缩写：`P` = `/mnt/disk1/thsxw/unitraj_av2_v1`。
时间说明：
- 服务器事件时间取自驱动日志里的 `t_ns`（服务器时钟）；本机时间标为“本机 UTC”。
- 服务器时钟比本机慢约 3 分 56 秒。

## 0. 结果一览

- **第 7 批**：COMMITTED。
- **第 8 批**：WRITE 外壳返回 1，结果为 hold → close_held（CLOSED_RESIDUAL），驱动随即停止（`driver_stop`，FAILED_HELD_CLOSED）。
- **其余各批**：第 9–20 批、dev、第 2–5 批、第 1 批都没有运行，产物目录都不存在。
- **没有做的事**：没有重试、跳批、续跑，没有改动任何已提交产物，没有删除任何文件，也没有碰旧 1 GiB HELD。

## 1. 预检数字

一次只读 SSH，本机 UTC 2026-10-27 16:43:13–16:45:46，退出码 0，stderr 0 B。

| 项 | 观测值 |
|---|---|
| 提交 token | 20 批的 recording 与索引 token 全部 COMMITTED（第 1 批为单笔 scenes 预占 `3d00322a…`，task_id、stage、output_root 与记录一致） |
| 非终态记录 | 只有旧 HELD `973eb53b…`；CL62 `809f58f1…` 为 CLOSED_RESIDUAL；r2 `c8f9bda2…` 为 COMMITTED |
| 18 个样本 `file_list.pkl` | 全部存在，SHA 已填入配置 |
| 其余 126 个绑定文件 | SHA 与预期一致 |
| dev 允许名单 | 2,915 个文件都存在，SHA 一致 |
| 必须不存在的路径 | 22 个都不存在 |
| 新鲜 free | 8,051,711,963,136 B |
| 隔离账本在途量 | `immutable=1` 读到 40,333,881,345 B；配置值为 42,422,243,329 B。差额来自 WAL，逐账本与 v0.60 吻合；保留配置值（依据见 `evidence\preflight\DECISIONS.json`） |
| 四闸干跑（第 7 批） | 实时 7,975,123,156,991 B；完成 7,437,016,059,903 B（门槛均为 4 TB） |
| autobot_h5 上限核算 | 已提交 70,072,086,528 + 已预占 1,073,741,824 + 固定 4,294,967,296 + 未来 571,199,918,080 + 本批 33,092,820,992，不超过上限 1.1 TB |

部署与启动：
- 一次 SSH，本机 UTC 16:47:49–16:47:57，退出码 0，stderr 0 B。
- 驱动 PID 2114188，PPID 1，SID 2114188，start_ticks 659673309。
- 配置 `22602f06…`，驱动版本 `cl63-serial-v3`。

## 2. 每批一行

| 位置 | 批次 | 状态 | H5 字节 | 目标数 | WRITE 墙钟 | VERIFY 墙钟 | int 形式条数 |
|---|---|---|---|---|---|---|---|
| 1/20 | train-s02-batch-0007 | COMMITTED | 26,045,494,934 | 38,063 | 2,794.58 s | 226.45 s | 243 |
| 2/20 | train-s02-batch-0008 | FAILED_HELD_CLOSED | 22,983,657,144（残留，未验证） | 实际 33,590 / 期望 33,589 | 2,165.87 s | 未运行 | 未计算 |
| 3–20/20 | 第 9–20 批、dev-v1、第 2–5 批、第 1 批 | 未运行 | — | — | — | — | — |

### 第 7 批明细

**时间与资源**
- 服务器时间 10-27 16:43:56 开始，17:35:06 结束，共 3,070.4 s。
- worker ru_maxrss：WRITE 1,432,484 KiB，VERIFY 895,620 KiB。
- 两个外壳的 cgroup `memory.peak` 都是 12,884,901,888（等于 MemoryMax）。
- 无 OOM，swap 0。

**门禁与验证**
- 门禁：checker PASS，期望目标数与实际目标数都是 38,063；ego 2,629/2,629；scene–sdc 映射 3,605/3,605；provenance PASS。
- 验证器 v2.1：结果 PASS；样本比较 708/708 逐条相等；§1.1 范围为 708/38063。

**预占与提交**
- 预占 33,092,820,992 B，提交 26,093,850,624 B。
- 两次快照的 tree_state 都是 `12a890ba…`，manifest `08218cb9…`，artifact `9dbed468…`。
- 最终取回时，14 个文件的大小与提交时 product_checks 记录的大小逐一相等。

### 第 8 批明细

**时间与资源**
- 服务器时间 10-27 17:35:06 开始，18:11:14 结束，共 2,168.1 s。
- WRITE worker 以退出码 1 结束；supervisor 状态为 FAILED；外壳 returncode 1；退出证明 ok。
- worker ru_maxrss 1,415,792 KiB；`memory.peak` 12,884,901,888。

**hold 与 close_held**
- hold 时 actual_written 为 23,024,943,104 B。
- close_held 结果：
  - 状态 CLOSED_RESIDUAL，artifact `b10cc092…`；
  - 残留 23,024,943,104 B，释放未用 6,241,189,888 B；
  - 12 个文件，tree_state `096c4181…`；
  - `files_modified_or_deleted: false`。

## 3. 失败批次的判据原文

**驱动**（`progress.jsonl` 与 `BATCH_RECEIPT.json`）：

```
"failure": "Stop: WRITE shell returned 1", "status": "FAILED_HELD_CLOSED"
```

**worker 门禁报告**（`P/data/h5/train-s02-batch-0008-autobot-full/gate_report.json`）：

```
"status": "FAIL", "error": "RuntimeError: checker exited 1", "checker_returncode": 1,
"checker": {"status": "FAIL", "targets_actual": 33590, "targets_expected": 33589,
            "unexpected_count": 1, "missing_count": 0, "duplicate_identity_count": 0, "unmapped_count": 0,
            "expected_ego_training_targets": 2701, "expected_ego_training_targets_present": 2701,
            "scene_sdc_mappings_expected": 3617, "scene_sdc_mappings_passed": 3617},
"provenance": {"status": "PASS", "h5_groups": 33590, "provenance_lines": 33590, ...}
```

**checker**（`checker.stdout.json`，代码 `dee55254…`）：
- 在 `identity_count_table` 的 33,590 行中，只有一行实际数与期望数不等：

```
{"identity": ["2021.05.26.17.38.48_veh-47", 1622065746000411, "ego"], "expected": 0, "actual": 1}
```

- 该锚点的 `scene_sdc_evidence` 中各项检查都是 true，scenario_id 为 `ee974e47c43b5421`，sdc_id 为 `ego`。
- 该锚点共 11 行：期望 10、实际 11。多出的一条是 `ego`，另外 10 个 track id 的期望与实际都是 1。
- 全批 ego 行：期望 2,701，实际 2,702。
- 其余各项（cheap_identity_check、scene_sdc、重复、未映射）都通过。

**本地对照**（只读本机副本，未连服务器）：
- 冻结 A 列表 `train_anchors_stride_02s_cap500.csv.gz`（SHA `355221cd…`，与配置绑定一致）中该锚点只有一行：
  - recording `2021.05.26.17.38.48_veh-47`，actual_anchor_timestamp_us `1622065746000411`；
  - `eligible_vehicle_target_count` 为 10，`eligible_vehicle_track_ids_json` 列出 10 个 id，不含 `ego`。
- 期望集合的来源：`frozen_sample_expectations.build_expectations` 只取 A 列表的 `eligible_vehicle_track_ids_json`。

**未核**（本会话没有查）：
- W 为什么在该锚点写出 `ego` 目标；
- 阶段 1 的第 8 批样本（688 个目标）是否包含该锚点。

## 4. dev 的 ego 缺失清单与 FILTER_CONFIRMED 计数

dev-v1 没有运行（序列在第 2/20 位停止），因此没有清单，也没有计数。`P/data/h5/dev-v1-autobot-full` 不存在。

## 5. 观察过程

- 后台只读轮询共 16 次（`evidence\polls\poll_001…016.json`），间隔 30 分钟，每次一个 SSH。
  - 第 1 次（本机 UTC 17:18）：驱动存活，第 7 批 WRITE 进行中。
  - 第 2–15 次（本机 UTC 17:48 至次日 00:21）：全部是 `ssh: connect to host 10.4.42.243 port 22: Connection timed out`（退出码 255），没有连上服务器。
  - 第 16 次（本机 UTC 00:51）：连上，看到 progress 两行，驱动已退出。
- 因此第 7 批完成（服务器 17:35）和第 8 批失败（服务器 18:11）都是在本机 UTC 00:51 才观测到。
- 最终只读取回：一次 SSH，本机 UTC 2026-10-28 00:55:26–00:55:28，退出码 0，stderr 0 B，stdin SHA `d01eacab…`。取回内容在 `evidence\final\`：
  - `stdout.jsonl`；
  - `files\`：控制目录全部文件；两批产物目录中的小文件和诊断文件全文；大文件只取 SHA 和首尾 64 KiB。

最终取回时服务器状态：

| 项 | 观测值 |
|---|---|
| nvidia-smi | returncode 0 |
| 驱动 PID 2114188 | `/proc` 中已不存在 |
| 进程 | 命令行含 CL72 代码目录或控制目录的进程：0 个 |
| 3 个外壳 scope | `h5-…0007-e6873295`、`h5-…0007-99afca45`、`h5-…0008-7a347d8d` 都是 LoadState=not-found、ActiveState=inactive |
| 代码目录 | 12 个文件，SHA 与部署清单逐一相等，权限 0444 |
| 控制目录配置 | SHA `22602f06…`，权限 0444 |
| 生产账本（只读 RPC `status`） | `12840f22…` COMMITTED（26,093,850,624 B）；`b7e7505a…` CLOSED_RESIDUAL（23,024,943,104 B）；非终态记录只有旧 HELD `973eb53b…`（1,073,741,824 B）；记录总数 2,014 |
| autobot_h5 账本合计 | 已提交 119,190,880,256 B，等于 70,072,086,528 加上两批的 26,093,850,624 与 23,024,943,104；已预占 1,073,741,824 B |
| 新鲜 free | 8,002,413,809,664 B |
| 其余 18 个产物目录 | 都不存在 |
| loginctl | State=active，Linger=no，user manager 为 running，会话数 1,804 |

## 6. 留在服务器上的文件

| 路径 | 内容 | 账本状态 |
|---|---|---|
| `P/code/task_CL72_h5_serial/` | 9 个代码文件和 `inputs/` 下 3 个派生文件，权限 0444 | — |
| `P/runtime/task_CL72_h5_serial/` | `serial_config_v0_72.json`、驱动的 stdout/stderr 日志（stderr 0 B）、`progress.jsonl`（2 行）、`train-s02-batch-0007/run-1793119436212479036/`（回执、两份 plan、两份外壳 stderr）、`train-s02-batch-0008/run-1793119436212479036/`（回执、WRITE plan、WRITE 外壳 stderr） | — |
| `P/data/h5/train-s02-batch-0007-autobot-full/` | 14 个文件，逻辑 26,093,801,005 B | COMMITTED `12840f22…` |
| `P/data/h5/train-s02-batch-0008-autobot-full/` | 12 个文件，逻辑 23,024,904,036 B（含 `0.h5` 22,983,657,144 B）；没有 verification 和 VERIFY 回执 | CLOSED_RESIDUAL `b7e7505a…` |

服务器写入范围：
- 我方唯一一次有写入的 SSH 是部署与启动，只在上述两个新建目录内用 `xb` 创建文件；
- 驱动写入的是两个新建产物目录和账本中这两批的记录；
- 预检、轮询和最终取回都是只读；
- 全程没有执行任何删除命令，旧 HELD `973eb53b…` 原样未动。

## 7. 本地证据位置（`launch_v0_72\evidence\`）

| 目录 | 内容 |
|---|---|
| `local_tests\` | 换绑与改动后的本地测试输出（8 份，全部 PASS） |
| `preflight\` | 预检脚本、载荷、原始输出、结果，以及 `DECISIONS.json` |
| `launch\` | 部署与启动脚本、载荷清单、原始输出、`SSH_EXIT.json` |
| `polls\` | 轮询脚本与 16 份轮询记录 |
| `final\` | 最终取回脚本（`remote_final.py` 只读，`run_final.py`）、`PAYLOAD.json`、`stdout.jsonl`、`attempt_01.json`、`SSH_EXIT.json`、`files\` |
