# CL v0.61 阶段 0 报告

按提示第 4 节逐项记录，每项标注"已核 / 未找到 / 无法判断"。只写观测到的事实。

**结论：阶段 0 各项均已通过。**
- 没有写生产账本，也没有打开生产账本或任何已有隔离账本。
- 服务器上只在 `isolation/cl61_shell_a1` 下写入，全部文件列在第 6 节。
- 有两部分代码尚未在真实环境中运行，见第 5 节。

文中缩写：`T5` = `D:\Codex\2026-10-23\task-5`，`P` = `/mnt/disk1/thsxw/unitraj_av2_v1`，`E/` = `T5\task_D_batch6_index_gate_native_v0_6\package\E\`。机器可读的汇总见 `HANDOFF.json`（SHA `8b383b69…`）。

**SSH 会话，共 4 次，均为单次运行、没有重试。** 每段服务器脚本开头都运行并记录了 `nvidia-smi`。SSH 参数取自 v0.50 的 `deploy_once.py`。

| 会话 | 内容 | 写入 | 退出 |
|---|---|---|---|
| readonly_pass | 1.3、1.4、旧 HELD 目录 | 无 | 0，stderr 540 B（numpy DeprecationWarning） |
| MAIN | 部署 `pkg/`，运行 V0–V6、V7A、V8 | 仅 `cl61_shell_a1` | 0，stderr 0 B |
| V7B | 本地在第 20.1 s 主动断开 SSH | 仅 `cl61_shell_a1/v7b` | 本地 kill，按设计 |
| POSTCHECK | 事后检查与目录清单 | 无 | 0，stderr 0 B |

**§1.3 的规则来源：** 我读取时，`PROMPT_CL_v0_61.md`（SHA `c5c97cf2…`）的 §1.3 仍是原规则。实际执行的是用户 2026-10-27 消息中给出的三条规则：cbound 桥接，并先核对 SHA。

---

## 1. §1.3 首批关联与 §1.4 dev 材料

### 1.1 首批关联（§1.3）：已核，闭合（CLOSED）

**cbound 名单：**
- 文件 `P/runtime/task_D_train_s02_batch_0001_v0_7_attempt2/lists/train-s02-batch-0001.cbound.json`，只读取回，1,558,498 B。
- SHA `9bdb210e…d965`，等于 `batch_index.json`（`062ad7d3…`）中的 `bound_list_sha256`。
- 共 1,416 行，`start_token` 无重复。

**首批场景文件：**
- 1,416 个文件的 SHA 与 `batch_index.json` 全部一致，读取前后 stat 稳定。
- 用受限 unpickler 读取：只放行 numpy、collections、builtins 的全局对象，没有导入 SDK。

**逐条判据（1,416 条全部满足）：**
- `metadata.scenario_id` 等于 cbound 行的 `start_token`，且等于文件名中的 token；
- `metadata.log_name` 以 `recording_id + "_"` 开头；
- cbound 行的 `(recording_id, actual_anchor_timestamp_us, actual_anchor_token)` 等于 A 名单（`355221cd…`）中的对应行。

**汇总：**
- 1,416 条一一对应；身份唯一 1,416 个，路径唯一 1,416 个；cbound 每一行都被使用。
- 8 条已知关联中 8/8 一致（身份、路径、SHA、A 行号）。
- problems 为 0。
- 首批 A 登记目标数合计 15,772。
- 结果文件：`evidence\association\FIRST_BATCH_ASSOCIATION.json`（SHA `ccfd7013…`）。cbound 的本地副本在同一目录。

### 1.2 dev 允许名单（§1.4）：已核

- 2,915 个文件逐个计算了 SHA，并读出 `metadata.scenario_id`。
- 路径、SHA、scenario_id 各自唯一，都是 2,915 个；合计 11,106,979,649 B。
- 文件名都等于 `sd_nuplan_v1.1_<scenario_id>.pkl`。
- 参考信息（不作判据）：每个 scenario_id 都能在本地 dev cbound（`7ac982fa…`）中找到相同的 `start_token`（2,915/2,915）；`log_name` 前缀与 recording_id 相符 2,915/2,915；`sdc_id` 全部为 `ego`。
- 名单文件：`evidence\dev_allowlist\DEV_ALLOWLIST.json`，SHA `9a2237f8c40574bc5b64897b10c8a2a3ef9ab8bac0ba511e8d73632148d12cb2`。
- "ego 未通过冻结过滤器的 dev 锚点清单"：按 §6 的安排，它属于 dev 回执；需要运行原生预处理才能得到。本阶段**没有计算**。

### 1.3 `production_entry.py` 两个版本的差异（§1.4）：已核，只列差异

dev 版 `550cc8e0…` 与最终版 `996550b5…` 的完整 diff 见 `evidence\production_entry_diff\…diff`。

**差异：**
1. 新增导入：`time`、`typing.Any`、`reservation_for_logical_limit`。
2. `convert_scenarios` 新增 `client` 关键字参数。
3. runtime 目录：
   - dev 版要求 runtime 目录等于 `output/.runtime`，并调用 `configure_process(runtime_root)`；
   - 最终版要求单独预占的 runtime guard、`prepare_only`、且 runtime 目录不与产物目录重叠，在 `convert_scenarios` 中不再调用 `configure_process`。
4. 最终版在检查点前、以及每次 `build_converted_anchor` 调用前后，都调用 `runtime.authorize_remaining()`。
5. 最终版新增导出文件名的安全检查。
6. 最终版逐场景追加 `published` 行（recording_id、ts、export_name、scenario_id、payload 的 SHA），manifest 新增 `published` 和 `dispatch_context` 两个键。
7. 结尾：dev 版在转换器内 `commit` 并返回 COMMITTED；最终版只做 checkpoint，返回 `PREPARED_NOT_COMMITTED` 和 `publish_snapshot`。
8. 异常路径：dev 版忽略 hold 失败；最终版把 hold 结果或 hold 错误记录在异常对象上。
9. 最终版新增 `reserve_h5_logical`，以及 `reserve-logical`、`close-held` 两个 CLI 子命令；H5 阶段禁止用原始 `--bytes` 预占。

**两版相同的行（在 diff 中作为上下文出现）：**
- `build_converted_anchor(row, args.dbroot, args.map_root)`
- `pickle.dumps(materialized, protocol=pickle.HIGHEST_PROTOCOL)`
- `_write_guarded(session, scenarios / export_name, payload)`

## 2. 代码与本地单测：已核（仅本地）

代码在 `code\`，各文件 SHA 见 `evidence\CODE_MANIFEST.json`。

| 文件 | 作用 | SHA 前 16 位 |
|---|---|---|
| `base_dataset_provenance.py` | 由 `make_provenance_patch.py` 从绑定的 `base_dataset.py`（`c190bd89…`）生成，只插入行。补丁见 `PROVENANCE_PATCH.diff`（86 行，没有删除行）；去掉带 `# CL61-PROVENANCE` 标记的行后与原文件逐字节相同（生成脚本中有断言） | `8eb457b6c74432e0` |
| `run_full_autobot_h5.py` | 全批 writer。导入未改动的 W（`74afc0e0…`），直接调用 `W.native_write`、`W.Quota`、`W.validate_gate`。增加的部分：允许名单（每个文件读取前核 SHA，读取后核 scenario_id）、`.work` 移到 tmpfs、provenance 核验、按全批构造期望后用未改动的检查器 `dee55254…` 核对。不调用账本 | `e7f999e01b81b05f` |
| `verify_full_h5.py` | 在外壳内，用未打补丁的 `c190bd89` 按训练读取方式全量读出、collate(batch_size=1)，核对 dtype/shape；并做 §1.1 的 v0.50 精确比较 | `189b8a72b700f017` |
| `supervisor.py` | 命名空间 1 号进程：挂 tmpfs、设置环境变量、启用 Landlock、设置 RLIMIT、等待并回收子进程、写回执 | `5c94f67890116481` |
| `d_parent.py` | 预算四闸（未改动的 `shared_budget.py` `69d650f2…`）→ reserve 一次 → `authorize_write(0, reserved)` 一次 → 两次外壳运行（WRITE、VERIFY）→ 退出证明 → 产物检查 → 两次快照 → commit；任一步失败则 hold → close_held（带外层 PID 身份），不重试，不删除 | `1f6d777b9ee3aa42` |

单测（输出保存在 `evidence\local_tests\`，三项均为 PASS）：
- **`test_provenance_patch`**：原版与补丁版对两个合成场景跑真实的 preprocess/process/postprocess（numpy、torch、scipy 用真实库，只 stub 本机没有的 metadrive、scenarionet、hydra、omegaconf、h5py、可视化模块）。
  - 484 个记录值逐键完全相等；`process_data_chunk` 写出的 22 个 group、484 个 dataset 完全相同。
  - 补丁版只多出 `provenance.jsonl`。
  - 22 行 `slot_object_ids` 与按世界坐标距离规则手算的结果一致，其中 4 行有补齐（`None`）。
  - 每行 `slot[0] == center_objects_id`；没有有效历史帧的对象不出现在槽位中。
- **`test_d_parent`**：用真实账本代码 `cross_stage_ledger.py`（`81af7620…`，本地临时 SQLite，进程内调用，不走 socket）。
  - 成功路径：COMMITTED；只有一次 `authorize_write`，参数为 `actual=0, next=reserved`；commit 字节数等于产物树分配字节；commit 前后树相同。
  - 以下 6 种失败都得到 hold → CLOSED_RESIDUAL，worker 身份记为 `PID_START_IDENTITY_EXITED`，产物文件一个不少：writer 退出码 1、退出证明失败、17 个文件、记录到 OOM、swap 非 0、两次快照之间树发生变化。
  - 以下 3 种在预占之前就被拒，且没有建目录：free 不足、未来义务超出阶段上限、产物目录已存在。
- **`test_writer_and_supervisor_logic`**：
  - 允许名单与全批期望：3 个场景、6 个目标；
  - 以下情况都被拒：名单大小不符、mapping 指向别处、SHA 不符、scenario_id 不符；
  - Landlock ABI 4 下处理的写类权限为 32754，读和执行不受限；
  - plan 校验；
  - `shell_command` 与 §2 的命令行结构一致。

## 3. 外壳验证 V0–V8：已核，全部通过

除特别说明外，参数为：M=12 GiB，`MemorySwapMax=0`，`TasksMax=64`，T=2 GiB，`/dev/shm`=64 MiB，FSIZE=8 MiB。

| 编号 | 观测到的原始数字 | 结论 |
|---|---|---|
| V0 | 内核 6.8.0-136；lsm 含 landlock；ABI=4；userns=1；max_user_namespaces>0；apparmor_restrict=0；cgroup2 已挂载；controllers 为 `memory pids`；空 scope 返回 0；MemAvailable 42,062,737,408 ≥ 2×M | 通过 |
| V1 | `/tmp` 为 `size=2097152k`，`/dev/shm` 为 `size=65536k`；`memory.max`=12884901888，`memory.swap.max`=0，`pids.max`=64；TMPDIR、MPLCONFIGDIR、XDG_CACHE_HOME、NUMBA_CACHE_DIR、HOME 都在 `/tmp` 下 | 通过 |
| V2 | 父目录上的 8 种操作全部返回 EACCES：创建文件、mkdir、硬链接、改名移出、符号链接、truncate、追加、unlink；`sh` 重定向返回 2（Permission denied）。产物目录内的 4 种操作（创建、mkdir、改名、truncate）和 `/tmp`、`/dev/shm` 写入全部成功。父目录事后只有 `existing.txt plan.json product shell.stderr`；`existing.txt` 的 SHA 不变（`516ad7b3…`） | 通过 |
| V3 | `/tmp` 写到 2,147,483,648 B 时出现 ENOSPC；`/dev/shm` 写到 67,108,864 B 时出现 ENOSPC。Python 写超过 FSIZE 时得到 EFBIG，文件停在 8,388,608 B；`head` 写超过 FSIZE 时被 SIGXFSZ 终止（sh 返回 153），文件同为 8,388,608 B | 通过 |
| V4 | 单独的 scope，`MemoryMax=512M`、tmpfs 256m。向 tmpfs 写入 200 MiB 后，`memory.current` 从 14,565,376 增到 224,448,512。两个子进程退出码都是 −9；`oom_kill 2`；`memory.peak` 为 536,870,912；`memory.swap.current`、`memory.swap.peak` 以及全程采样的最大值都为 0 | 通过 |
| V5 | 起了 61 个 `sleep` 后 fork 返回 EAGAIN；此时 `pids.current`=64，`pids.events`=`max 2` | 通过 |
| V6 | 孤儿进程（double-fork + setsid）已启动；supervisor 写回执前命名空间已空；scope 显示 not-found/inactive，无成员进程；没有残留的 `sleep 3601` | 通过 |
| V7A | 外部对 supervisor 的外层 PID 发送 SIGKILL，unshare 返回 −9；没有写出回执（按失败运行记录）；scope 消失，无成员进程，没有残留标记进程 | 通过 |
| V7B | 本地在第 20.1 s 断开 SSH，断开前收到 10 条心跳。POSTCHECK：该 scope 显示 not-found/inactive，无成员进程，没有残留标记进程。`v7b/product/supervisor_receipt.json`（2580 B）存在，内容没有读回 | 通过 |
| V8 | 产物 1,024 B、1,048,576 B、8,283,750 B；本地收到的字节 SHA 与 supervisor 回执中的 SHA 一致；文件数 4 ≤ 16 | 通过 |

另外观测到的事实：
- 所有外壳运行中，回执里的 `plan_sha256` 都与 harness 写出的 plan 一致；退出证明都在第 1 次检查时成立。
- scope 的 cgroup 中**没有 `cpu.max`**，因为 `user@1000090.service` 只委派了 `memory pids` 两个控制器。`CPUQuota=100%` 被 systemd-run 接受，但没有生效。
- Landlock 规则只覆盖四个路径：`/tmp`、`/dev/shm`、产物目录（写类权限 32754）以及 `/dev/null`（只允许写文件和 truncate）。

## 4. 旧 1 GiB HELD `973eb53b…`：已核（只读）

- 输出根 `P/data/h5/train-s02-batch-0001-autobot-sample-gate`：**不存在**。
- 父目录 `P/data/h5` 存在，其中只有 `train-s02-batch-0001-autobot-sample-gate-recovery-v0-12` 一项。
- 分配字节：目录不存在，无法统计。
- 因此 `close_held` 的路径静止模式会在 `_tree_state` 处抛出 `StateRejected("residual root is missing or a symlink")`（`cross_stage_ledger.py:86-87`，由 `close_held` 在 `:529` 调用）。
- 按提示，阶段 1 时不强制关闭。

## 5. 阶段 0 没有运行的部分

以下各项的实际行为均为"无法判断"：
- `run_full_autobot_h5.py` 和 `verify_full_h5.py` 都没有在真实 UniTraj/h5py 环境中运行过。本地只运行了不依赖它们的部分（允许名单、期望、受保护读取）。阶段 1 将是它们第一次真正运行。
- `d_parent.run_batch` 没有连过生产账本，也没有通过 socket 连过任何账本。
- 阶段 1 的配置（未来义务数额、各输入的 SHA 绑定）没有生成。按 §3 公式，第 6 批的数值是：3,532 个锚点、41,600 个 A 登记目标，预占 = FSIZE = 36,118,081,536 B。
- 下列行为写在代码里，但没有专门验证：
  - D 父进程的预算四闸只读取生产账本的在途量；v0.60 记录的隔离账本未结承诺（约 42.4 GB）不计入。
  - 全批 writer 沿用 W:414 的 `batch_id + '_sample'` 作为 group 名前缀（只影响 group 名和 `file_list.pkl` 的键，不影响记录的键和值）。
  - `W.Quota` 会把 tmpfs 中 `0.pkl` 的大小也计入逻辑字节与辅助字节合计。

## 6. 服务器上留下的文件（不删除）

`P/isolation/cl61_shell_a1` 下共 39 个文件、20 个目录（不含根目录本身），分配字节合计 26,406,912 B。逐项路径、大小、SHA 见 `HANDOFF.json` → `server_writes`。

- `pkg/`：`cross_stage_ledger.py`（`81af7620…`）、`d_parent.py`（`1f6d777b…`）、`supervisor.py`（`5c94f678…`）、`synth_worker.py`（`10ddff67…`），与本地 SHA 一致。
- `v1`–`v8`、`v7a`、`v7b`：各有 `plan.json`、`shell.stderr` 和 `product/`。`product/` 里除 V7A 外都有 `supervisor_receipt.json`；另外：
  - V2：`src.txt`、`src2.txt`、`b.txt`、目录 `d`，以及父目录中的 `existing.txt`；
  - V3：`big_python`、`big_sh`，各 8 MiB；
  - V8：3 个随机字节文件。
- 不在磁盘上的写入：命名空间内私有 tmpfs 中的写入（V3 的填充文件由 worker 在 tmpfs 内自行删除，以便写出结果）；systemd 的 10 个临时 scope 单元（事后都已是 not-found）；journald 日志（未检查）。

## 7. 交付

- `STAGE0_REPORT.md`：本文件。
- `HANDOFF.json`：代码清单与 SHA、V0–V8 逐项结果、首批关联、dev 名单 SHA、diff 摘要、旧 HELD 目录、服务器文件清单。
- `evidence\`，其中：
  - `readonly_pass`、`association`、`dev_allowlist`、`production_entry_diff`；
  - `shell_validation\{MAIN,V7B,POSTCHECK}`，各含 stdin、stdout、stderr、`SSH_EXIT`；
  - `local_tests`；
  - `CODE_MANIFEST.json`；
  - 各个运行脚本与生成脚本。
