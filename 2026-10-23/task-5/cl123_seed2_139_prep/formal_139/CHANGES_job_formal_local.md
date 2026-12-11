# job_formal_local.py：相对 CL99 `job_formal.py`（de7f8d0d…）的改动

完整差异：`DIFF_job_formal_to_job_formal_local.diff`。其余全部核对保留（等卡与卡上他人记录、决定项、控制路径、恢复的父链 F8(2)、步记录、曝光、样本身份、事件、lineage、预算日志行、结束记录、计时、run tree、OOM 判定）。

| # | 位置 | 改动 | 理由（W9 条文） |
|---|---|---|---|
| 1 | 文档字符串 | 说明本文件是无账本版本、入口版本由 payload 决定、numpy 核对随 D2 | 如实描述 |
| 2 | 导入与常量 | 去掉 `socket` 导入与 `STATUS_REQUEST`（不再有账本 socket） | "删去账本核对" |
| 3 | 原"the ledger"一节 | `read_status`、`ledger_problems`、`ledger_after` 删去；新增 `local_budget_problems`（预占前只读：payload 的 `local_budget` 形状、配额 = 本运行预占、输出根不存在、`statvfs(write_domain)` 的 剩余 − 配额 ≥ 下限，即入口本地预算的开始规则）、`local_after`（运行后读一次剩余空间） | "删去账本核对，改用入口的本地预算模式"（入口自身的 `LocalBudgetBackend` 才是执行者；job 这里只读、只提前拒绝） |
| 4 | 新函数 `numpy_seed_state_sha(seed)` | 不依赖 numpy，按旧式 MT19937 的 32 位整数播种（init_genrand，pos 624，无缓存高斯）计算 `np.random.seed(seed)` 之后的状态 SHA，写法与 `entry_determinism.numpy_state_sha` 相同 | job 以 `-I -S` 运行，没有 numpy；测试核对它与 numpy 一致，并与 139 实测日志（20261006 → 6bf926f1…，20261007 → af0b88a4…）一致 |
| 5 | `event_problems` | `data_order_seed == seed`：保留原核对（seeded 状态 = shuffle 前状态 = 第一次 shuffle 的 state_before），并要求没有 `data_order_seeded` 事件；不相等：要求恰好一个 `data_order_seeded` 事件且其 data_order_seed 与 numpy 状态正确，shuffle 前状态与第一次 shuffle 的 state_before 都等于 `numpy_seed_state_sha(data_order_seed)` | "把'seeded 与 shuffle 前 numpy 状态相等'的核对改成随 D2 变化" |
| 6 | `budget_problems` 的结算核对 | 账本的 artifact_id/committed_bytes 换成入口本地结算：`mode = local_budget`、`state = LOCAL_SETTLED`、`quota_bytes` = 预占、`used_allocated_bytes` 为整数且 ≤ 预占 | 本地预算模式的结算 |
| 7 | `decision_problems` | 去掉"formal_stage_cap_bytes 等于账本 stage cap"（无账本；CL117 报告第 8 节第 5 条：只做文件一致性核对）；新增：`entry_revision` 只能是 rev11/rev12，rev12 必须写出 `cpu_numerics_env`，rev11 不得带它（固定 CPU 数值环境必须用 rev12）；`data_order_seed` 必须是整数；payload 不得指名账本 | "入口版本（rev11 或 rev12）由 payload 决定" |
| 8 | `do_run` | 账本读取 → `local_budget_problems`（失败状态 `stopped_local_budget`）；`ledger_after` → `local_after`；传给启动器的环境里去掉 `ATEN_CPU_CAPABILITY`、`MKL_CBWR`（不从 job 环境继承；rev12 映射时由启动器写入） | 同上；不让外部环境悄悄决定 CPU 数值 |
| 9 | 模块全局 | `LEDGER = PAYLOAD['ledger']` → `LOCAL = PAYLOAD['common']['local_budget']`；`CPU_NUMERICS_KEYS` | 同上 |

本地测试（`formal_139\tests\test_formal_139.py` 的 JobTests）：第 4 条与 numpy、与 139 日志一致；第 5 条两种 D2 分支各有通过与拒绝的用例。job 本身没有在任何服务器上运行。
