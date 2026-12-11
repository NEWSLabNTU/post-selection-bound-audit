# CL v0.96 工具说明：源码口径对照与未复现项

行号前缀：`CSL` = `task-4/task_C_v1_2/code/cross_stage_ledger.py`（81af7620…）；`SD` = `cl83_driver_v4_1/serial_driver.py`（4ef75682…）；`SB` = `shared_budget.py`（69d650f2…）；`RC` = `cl88_1_c2r_tools/remote_c2r_v4_1.py`（fa71d0e8…）；`RG` = `remote_g2_preflight.py`；`RN` = `run_g2_preflight.py`。

## 1. 树算法（附言第 4 点）

`_tree_state` 在 CSL L84–110，驱动经 SD L1051（`product_identity`）调用，SD L1509 比五键。RG L354 起逐项对应：

| 项 | 源码 | 工具 | 差异 |
|---|---|---|---|
| 遍历 | `[root, *root.rglob("*")]`（L90） | 先 root，再同一个 `root.rglob("*")` 惰性取下一项 | 无。用本解释器的 pathlib，不自行排序。服务器上若由同一解释器运行，顺序同驱动 |
| 目录自身 | 第一行 `"."`（L96） | 相同 | 无 |
| 行字段 | `(relative, kind, st_size, alloc, st_mtime_ns)`（L98） | 相同 | 无 |
| 分配字节 | `st_blocks * 512`（L94–95） | 相同 | 无 |
| 路径 | `relative_to(root).as_posix()` | 相同 | 无 |
| 序列化 | `json.dumps(ensure_ascii=False, sort_keys=True, separators=(",", ":"))`（L60） | 相同 | 无 |
| 五键 | L104–110 | 相同 | 无 |
| 符号链接 | 抛 `StateRejected`（L91–92） | 抛 `Refused`，不出 SHA | 只有异常类型不同 |
| 根 | `exists` + `is_symlink`（L86） | `check_components`：祖先各级也不得是链接 | **收紧**：祖先是链接时源码能算、工具拒绝 |
| 不可列目录 | pathlib 静默跳过，源码照算 | 不出 SHA，记 `read_failed` | **收紧**：源码会在部分集合上出值 |
| 条目数 | 无上限 | 5,000，到上限不出 SHA | **收紧**，附言要求；历史条目数 9 |
| 遍历中条目消失 | 抛 `FileNotFoundError` | 不出 SHA，记 `read_failed` | 记录方式不同 |

夹具用**合成**目录直接调用绑定原函数对照（含嵌套、空目录、稀疏文件、非 ASCII 名、固定 mtime），并确认夹具的遍历顺序不是排序序。变异检查覆盖排序、去目录行、去分配字节、去 mtime、改路径、改分隔符。

**没有证明的：** 工具算出的值与服务器历史树值相等，只能在 G2 现场得知。

## 2. 进程引用（附言第 4 点）

| 项 | 源码 | 工具 | 差异 |
|---|---|---|---|
| 判定函数 | `_processes_referencing`（CSL L131–176），SD L1517 调用 | `driver_reasons`（RG L573） | |
| cmdline | NUL 换空格后子串匹配（L151–153） | 相同，不用 RC 的 `arg_hits` | 无 |
| cwd | `_path_is_under(root, readlink)`（L157） | 文本 `under` | 见下 |
| fd | 去 ` (deleted)`，须绝对路径，首个命中即停（L162–169） | 相同 | 见下 |
| 忽略 | 只 `{os.getpid()}`（SD L1517） | 只本 pid | 无（父链也判） |
| 解析 | `Path.resolve()` | 不解析 | `/proc` 链接已由内核解析；根已过 `check_components`。真实 `/proc` 夹具与原函数逐 pid、逐理由一致 |
| 范围 | 所有 pid；不可读的静默放过（L154、L159、L172，docstring 明说） | **只本账号**，其他账号只计数 | 附言要求。**差异：** 源码还会读其他账号可读的 `cmdline`。G3 驱动自身仍按源码扫描，所以其他账号的命令行若含 `OUT`，G2 看不到而 G3 可能拦截 |
| 不可读 | 放过 | 单列，判据记 None | 附言要求 |

另外保留 RC L482–572 的已审扫描规则：`project_processes`、`references`、`unreadable_same_account`、`ledger_daemons`、`own_chain`、`(sd-pam)` 的 D-k 例外。原因是隔离账本的打开前提依赖它的 `ok`（RC L774）。对 RC 的改动：

- 其他账号不再读 items（附言要求）；`blind_spots_other_users` 取消，改为范围外计数。
- 新增 `driver_rule_references`、`h5_scope_processes`（计划 §3.2「无 h5-* scope」，读本账号 `cgroup`）、`coverage`。
- 同账号僵尸单列，不算缺口。CL88.1 的 `exited_during_scan` 当时有 124 条，全是僵尸（uid 1000005 有 97 条，root 有 27 条）；这些在本工具里属其他账号，只计入范围外。
- `SD_PAM_HISTORY` 对比去掉（只作对照，不是条件），因为它含历史 PID 常量，且不影响判定。
- `status_unreadable`、`h5_scope_processes` 进入 `stop_reasons`。

**已知限制：** 账号判定读 `status` 的 euid。别的 mount namespace 里的进程，其链接按它自己的视图显示。`hidepid` 挂载下其他账号进程不可见。

## 3. 四闸（附言第 1 点）

计算在 runner 本地（RN L417 `four_gates`），用 `load_shared_budget` 加载 SHA 绑定的 `shared_budget.py`，调用原 `evaluate`（SB L12–37）。服务器上不 import。

| 输入 | 取值 | 依据 |
|---|---|---|
| `free` | `statvfs(P)`：`f_bavail × f_frsize` | SD L1312–1314 |
| `unwritten` | `status.inflight_unwritten_bytes` + external | SD L1305–1310、L841 |
| external | `max(配置 external_inflight_bytes, 隔离账本 active_held_reserved 合计)` | RC L1003、L1016 |
| `artifacts` | 每阶段 `committed_bytes` | SD L842 |
| `reservations` | ACTIVE / HELD 行 | SD L843 |
| `budgets` | 每阶段 `cap_bytes`、`fixed_overhead_bytes` | SD L844 |
| `reserve_free_bytes` | `status.reserve_free_bytes`，须等于 `SB.FLOOR` | SB L14 |
| `next`、`future` | `{'autobot_h5': 0}` | 11:10 裁定第 1 点 |

**口径（11:10 裁定）：** 磁盘闸扣 in-flight（ACTIVE / HELD 未写入量）+ external；阶段闸加这些记录的完整预占；CLOSED_RESIDUAL 在 committed 内。三者不重复扣除。隔离账本读的是完整预占，不是未写入量，报告里标明 `external_isolation_active_held_reserved`。结果里附 `next_future_scope`，把 next = future = 0 的理由限定在本次评估范围。

**缺失即未知：** free、配置值、隔离读数、in-flight、阶段字段、ACTIVE / HELD 行任一缺失或不完整，对应判据记 None。不代入任何默认值。只能算一半时，另一半的结果不被采用：磁盘输入齐全时算两道磁盘闸，阶段输入齐全时算两道阶段闸。确定的 False 不被其他未知掩盖。

**新增一致性核对（只读）：** 每阶段 `reserved_bytes` 须等于 ACTIVE / HELD 行之和，in-flight 须等于 `Σmax(reserved − actual, 0)`（CSL L354–365）。不等时阶段闸记未知。

**CL88.1 的 `isolation_fresh_not_above_configured`（RC L1004）未作判据：** 计划 §3.3 和附言都按 max 口径，fresh 超过配置值只会抬高 external。读数照报。

## 4. 候选配置与载荷（附言第 2 点）

- RN L201 `check_candidate`：内存中核两个 SHA；结构差异须正好是 `['$.acceptance[1]']`；batch_id 不重复；`acceptance[1]` 键集与各字段比提示 §1 的值。
- RN L251 `build_payload`：批次字段全部从候选读出。RG 里没有 32 / 64 位十六进制串、批次名、服务器路径，由 `check_payload` 扫描保证。
- RN L276 `stdin_bytes`：`PAYLOAD_B64 = '…'` 一行 + 脚本。候选 SHA 也在载荷里，所以候选任何字节变化都改变 stdin SHA，`EXPECTED_STDIN_SHA` 不符即拒绝，旧审批不能沿用。
- 远端 `base_config` 段实读基底 SHA，判据 `server_config_sha_equals_base` 比对。候选不写服务器，也不声称已部署或已过 `load_config`。

## 5. 未复现或未纳入的项

| 项 | 状态 | 说明 |
|---|---|---|
| 服务器路径型 `load_config` | **未执行**，如实登记 | G1 未做；裁定也不要求。本地 `check_candidate` 只做结构核对，**不是** `load_config` 的复现 |
| `identities.json` SHA（计划 §3.2） | **未纳入** | 提示 §2 未列。见第 6 节 |
| manifest、cbound、A、mapping、ego 排除、批 6 参照（计划 §3.2） | **未纳入** | 提示 §2 未列，且写明不读其他批次产物。计划第 93 行的这些判据 G2 不覆盖，G3 驱动会自核 |
| `CTRL/acceptance` 里 0008 记录 e85e1ae1…（计划 §3.2） | **未纳入** | 附言只列四条路径 |
| 内存、swap、PSI、oomd、InvocationID（计划 §3.2，只登记） | **未纳入** | 提示 §2 未列 |
| GPU 其他进程 | 已含 | `--query-compute-apps` |
| `provenance.jsonl` 只 stat | 已含 | 树行里有大小。但工具**没有**「等于记载值」的判据，因为 checker_plan 没有它的绑定值，只有树 SHA 间接覆盖 |
| sd-pam 例外的历史对比 | 去掉 | 见第 2 节 |

口径未复现（提示 §2.4 的停止情形）：**无**。树算法用 pathlib 同体复现，未触发。

## 6. 需要在 G2 批准时定的事

1. **SSH 超时。** 计划写明「SSH 超时在 G2 批准时定」，所以 runner 没有默认值，`--ssh-timeout-s` 必填。超时时本地 ssh 被结束，远端写 stdout 失败后退出，attempt 目录保留。10.8 GB 全读的时长没有测过，工具不预测。
2. **计划行未纳入的项（第 5 节）。** 工具按提示 §2 的闭合清单做。若要把 `identities.json` 等加入，须改远端脚本，stdin SHA 随之改变。
3. **启动行。** 写死在 runner：`批准 CL v0.96：G2 只读预检`。

## 7. 工具限制

- WSL 夹具的 Python 是 3.10.12，服务器记载 3.10.22（CL90 第 4 行）。同一小版本；pathlib 的遍历实现在 G2 中由服务器解释器自己决定。
- `sqlite3` 在服务器 `-B -I -S` 下未实测。CL88.1 用 `-B -I` 跑过；`-S` 只去掉 site，标准库和 `lib-dynload` 还在。导入失败时隔离账本行带 error，外部口径未知，不会误判通过。
- 真实 `/proc` 夹具只在 WSL 上跑过；`(sd-pam)` 路径只用替身测过，真实形态只有 CL88.1 的记录。
- `immutable=1` 不读 `-wal`。这是先例的既定读法：若某隔离库的数据还在 `-wal` 里，这个读数看不到。CL88.1 的记录（10-30）里，66 个库有 38 个带 `reservations` 表，其中 4 个有非空 `-wal`（`d26_e2e_a2`、`d46_final_a1`、两个 `task_D_missing_root_close_recovery_v0_9`）。当时合计 40,333,881,345 B，低于配置值 42,422,243,329 B。工具沿用既定读法，每行带旁文件 stat 可供审阅，但**不能**说这些库的 `-wal` 里没有未计入的预占。
- `real_uid_own_but_privileged`（真实 uid 是本账号、有效 uid 不是）只记录不读，也不算缺口。
- 判定 `process_reference_driver_rule` 遇到 PID 消失会记 None。真实服务器进程多，这种情况可能出现，届时须人工看 `coverage`。
- 读 10.8 GB 发生在 SSH 会话 cgroup 中，页缓存计入该 cgroup（计划 §3.2 已述）。工具不做 fadvise，不增加任何监控或中止。
