# 设计 V3：脱离式 launch 与只读 readback

日期：2026-11-06（晚）
作者：Claude Opus 5.5（Anthropic），会话不是 fresh。
本版取代 V2（`2c964a08…`）；V1、V2 原件均保留。
本版回应 `FRESH_CODEX_DETACHED_LAUNCH_DESIGN_REVIEW_V2.md`（`2835245c…`）。该审查中，B2、B4 已在设计层 PASS，本版只修改尚未关闭的 B1、B3、B5，以及“B 如何接入”这一新阻断。V2 中未在下文出现的内容一律沿用。

## 1. 进程归属：环境标记，不依赖 cmdline（回应 B1、B3）

- launch 为每个 task attempt 生成一个随机 nonce，记为 `SF_A4_TASK_MARKER=<entry>:<attempt>:<nonce>`，并在 `setsid` 之前写入环境变量。之后 watchdog、监督进程、stage，以及经 multiprocessing spawn 产生的 worker，都会继承这个环境变量。现有 `child_environment` 基于 `os.environ` 构造，可以把它带下去；实现时须核对 spawn 路径确实保留了它，并补一项测试，在真实 spawn worker 的 `/proc/<pid>/environ` 中读到该标记。marker 的值写入 `launch.json` 和本地 summary。
- **存活认证**：readback 只读扫描 `/proc/<pid>/environ`、`/proc/<pid>/status`（Uid）和 `/proc/<pid>/stat`（starttime、session）。命中条件是：Uid 等于本账号，并且 environ 中含有完全相同的 marker。每个命中进程记录 pid、ppid、session、启动时间（由 btime 加 starttime 换算）和 etime。readback 进程自身不带 marker，所以不会命中自己。读取不到 environ 的同账号进程（比如权限变化、或者扫描过程中已退出）记为 `unreadable`，**任何 unreadable 进程都会让结果变成 `UNRESOLVED`**。另一主线进程的 environ 内容不回传、不落盘，只用来判断是否命中。
- **旧同步任务（今晚的 raw）**：当时没有 marker。改用 remote v7 的 `child_environment` 为子进程设置的 `HOME=<task_root>` 和 `TMPDIR=<task_root>` 作为匹配条件，二者必须同时成立。spawn worker 继承了这两个变量，因此 V2 漏掉的 worker 这次也能被扫到。
- **释放占用的条件（B3）**：必须同时满足两点——终态证据成立（见第 3 节）；扫描结果为 0 个命中且 0 个 unreadable。“快速终态”和“监督进程没写 state 就失败”这两种情况，同样按此规则处理：launch 只登记它看到的内容，占用状态由 readback 认证后才释放，不能仅凭 launch 握手就释放。

## 2. 进程树与硬时限（回应 B5）

- **进程结构**：`setsid` 启动一个**独立 watchdog**，它是会话首进程，也是进程组组长。watchdog 再 fork 出监督进程，监督进程运行 stage，stage 再 spawn 出 worker。这些进程都留在同一个会话和同一个进程组里，**任何进程都不另建会话或进程组**。不再使用 GNU timeout。
- **统一时间起点**：所有时限都从 launch bootstrap 记下的同一个 `origin` 算起。origin 通过参数传给 watchdog 和监督进程，前置检查花掉的时间也计入预算。
  - stage 内层 deadline：`origin + T`
  - 监督进程 child_hard：`origin + T + 20`
  - watchdog 发 TERM：`origin + remote_hard − 10`
  - watchdog 发 KILL：`origin + remote_hard − 5`
  - 回收、核验和写证据在 `origin + remote_hard` 之前完成
  - remote_hard 沿用 wire v3 的 `timeouts()`。批准窗口按 remote_hard 计算。
- **监督进程的 child_hard**：按 marker 扫描，对除自己和 watchdog 之外的所有命中进程发 SIGKILL，这样也覆盖“stage 已死、worker 还活着”的情况。然后重新扫描，确认已没有残留进程，再原子写入 `result.json`（失败证据结构）和终态为 `CHILD_HARD_KILLED` 的 `state.json`，并在 state 中记录扫描结果。
- **watchdog**：在 TERM 时刻，向除自己以外的进程组成员发 SIGTERM（watchdog 自己忽略 TERM）；在 KILL 时刻，按 marker 扫描，SIGKILL 剩余的所有命中进程；然后重新扫描，原子写入 `watchdog.json`，内容包括发出的信号、每次扫描的结果和时间戳。监督进程正常结束时会通过管道通知 watchdog，watchdog 随即写 `watchdog.json`（状态 `NOT_NEEDED`）并退出。
- **readback 的收敛路径**：
  - 如果 state 停在非终态，但 `watchdog.json` 已经记录“已杀并且核验无残留”，同时 readback 自己扫描也是 0 个命中、0 个 unreadable，那么认证为 `WATCHDOG_KILLED`，占用可以释放。
  - 其余所有不一致的组合一律记为 `UNRESOLVED`，保持占用。
  - 旧同步任务没有 watchdog，只按第 1 节的 HOME/TMPDIR 扫描结果，加上终态证据来认证。

## 3. 终态证据（补充非阻断项）

- **成功**：`training/` 下三件产物齐全，completion 链完整，并且通过现有的成功验收。目录存在但产物不全，或者验收失败，一律不算成功，按失败证据处理。
- **失败**：没有 completion，或者 state/result 给出了失败终态。stderr 原字节保留。
- **旧同步任务**：没有 `training/completion.json`，stderr 最后一行是 bounded_call 的失败文本，并且第 1 节扫描为 0 个命中、0 个 unreadable，满足这三条才认证为 `FAILED_CONFIRMED_BY_READBACK`。无法取得的字段，包括 child exit 码、父子进程起止时间、包核验记录，一律记为 unknown。

## 4. 诊断版训练 B 的接入（回应新阻断）

只做最小的版本化改动。真实 loader、supervisor、数据授权和 A4 门禁都不放宽。

1. **`formal_training_boundary_v6.py`**：登记两套允许的训练代码集合，二者互斥。
   - **标准集合**：与 v5 相同。
   - **诊断集合**：标准集合加上 `formal_training_run_v6.py` 和 `formal_s6_train_v3.py`，并且把 boundary 自身替换为 v6。
   
   只有 request 中声明 `diagnostic_observation=true`，且 stage 为 A4 的 native 阶段时，才允许使用诊断集合。其余检查与 v5 逐字相同。
2. **`formal_calibration_run_v5.py`**：根据 request 中 `diagnostic_observation` 的取值，分派到 run v6 或 run v5 的 `training_worker`。gate 逻辑不变。
3. **`a4_remote_stage_v7.py`**：REVIEWED 改为新的闭包。codec 前驱的兼容性检查改为：producer 的代码集合，与 consumer 的代码集合之间，只允许存在一张**固定登记的差异表**，即 `{formal_training_boundary_v5→v6, +formal_training_run_v6, +formal_s6_train_v3}`；两边共有的文件 SHA 必须逐个相同。producer 自身的验收链仍以它自己登记的集合为准。
4. 诊断版只用于这次诊断重跑，request 中要明示 `diagnostic_observation=true`，并由用户批准。这次重跑**不是**正式的 A4 raw 结果，也不参与 U 的计算。等诊断结论出来后，再决定正式 raw 用哪一套代码重跑。

## 5. 测试（V2 测试的补充）

- WSL 真实测试：stage 用 multiprocessing spawn 启动一个合成 worker，确认 worker 的 environ 中能读到 marker；杀掉 stage 之后，readback 扫描能看到孤儿 worker，此时结果必须是 `UNRESOLVED`；child_hard 会杀掉 worker，复扫结果为 0。
- watchdog 测试：分别验证 TERM 到 KILL 的回收顺序；监督进程被硬杀时，`watchdog.json` 能让 readback 收敛到 `WATCHDOG_KILLED`；整个流程在 remote_hard 之前完成。
- 时间预算测试：人为拉长前置检查的耗时，验证 kill 时刻仍按 origin 计算，不会顺延。
- 旧任务测试：构造合成现场，其中 worker 仍带着 HOME/TMPDIR=task_root 在运行，结果必须是 `UNRESOLVED`；worker 不在时，结果为 `FAILED_CONFIRMED`。
- B 接入测试：标准集合与诊断集合的分派互斥；没有声明 `diagnostic_observation` 时拒绝诊断集合；codec 前驱差异表之外的任何差异都拒绝；codec 原有的 producer 验收不受影响。
