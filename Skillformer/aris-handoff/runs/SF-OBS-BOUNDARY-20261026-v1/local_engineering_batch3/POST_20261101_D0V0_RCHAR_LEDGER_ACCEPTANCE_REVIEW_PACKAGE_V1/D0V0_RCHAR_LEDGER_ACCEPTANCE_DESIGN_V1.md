# D0/V0 rchar、全量账本/合并、首个 D0 导入与验收设计 v1

状态：`REVIEW_CANDIDATE_NOT_ACTIVATED / NOT_UNLOCKED / NOT_EXECUTABLE`  
合同：`SF-OBS-BOUNDARY-20261026-v1`  
日期：2026-11-01

## 1. 边界

本包落实用户的最新顺序决定：D0/V0 全量准备不再等待 A，rchar 记录数项
的建议值只使用现有 7 个已通过工程验收的 D0/V0 父日志。本包不修改已
上服务器的生产工具，不改 policy，不连接服务器，不读真实/mini 数据或数组，
不授权任何批次、calib04、loader、GPU 或训练。

只有本包获得 Claude 跨模型 `PASS`、所有 blocking 关闭，再经用户明确决定后，
才可准备生产接入、服务器动作或逐批执行请求。

## 2. rchar 候选公式

现行基线保持：

```text
base_rchar_bytes = 4 * (shard_bytes + map_bytes) + 512 MiB
```

本包候选：

```text
rchar_limit_v3_candidate_bytes
    = base_rchar_bytes
    + 12 MiB * pre_run_pinned_max_records
```

### 2.1 系数选择

七点原始表 SHA-256 为
`4f22333023ab74bfff3ad4905e427c59b162ed095cccccb0e964aa72ee659541`。对每个点精确计算

```text
ceil(actual_rchar / accepted_records)
```

再取七点最大值，向上取整到整 MiB，得到 `12 MiB = 12,582,912 B`。七点最大
原始比值是 `12,387,396.86 B/record`。该方法故意把每父日志的固定启动、导入和
时间线成本都算入每记录系数，而且候选公式仍叠加旧基线；这使它在现有七点上
粗糙保守，但不是拟合优化或统计保证。

`record_budget` 绑定到打开 DB 前已写入请求并锁定的 `max_records`，不使用运行后才
知道的实际记录数。七份提取请求的路径、SHA 和 `max_records` 均在
`RCHAR_SEVEN_POINT_COEFFICIENT_INPUT_V1.json` 中固定，合成测试会回读核对。

### 2.2 七点回代只是算术检查

| 父日志 | 实际记录 | max_records | 实际 rchar | 实际/候选上限 |
|---|---:|---:|---:|---:|
| `2021.08.25.18.10.09_veh-28` | 29 | 42 | 359,234,509 | 15.89% |
| `2021.06.14.13.29.49_veh-16` | 44 | 52 | 420,136,748 | 11.30% |
| `2021.09.30.07.54.03_veh-50` | 149 | 164 | 860,398,349 | 20.35% |
| `2021.09.30.20.55.20_veh-44` | 58 | 191 | 290,931,724 | 7.70% |
| `2021.09.10.15.00.33_veh-45` | 205 | 388 | 976,240,287 | 14.66% |
| `2021.09.28.08.05.03_veh-53` | 436 | 550 | 2,301,273,344 | 23.66% |
| `2021.06.12.11.48.53_veh-35` | 1,022 | 1,197 | 8,600,393,467 | 28.32% |

这只证明七个已观测点在候选公式下不超限，不证明其他父日志安全。七点样本小、
每记录固定成本与数据内容混合，且旧的三个描述模型留一误差仍很大。A 不读未来
坐标/朝向/物体/目标，因此“系数对 A 可能偏保守”只是待首个 A 工程点后核对的
假设，不是结论。

### 2.3 不变的保护

```text
physical_read_limit = shard_bytes + map_bytes + 2 GiB
```

I/O PSI 仍为：启动 `some avg60 <= 2.0` 且 `full avg60 <= 1.0`，连续两次；硬门槛
`some avg60 <= 10.0` 且 `full avg60 <= 5.0`。本包不改任何数值。

## 3. 全量账本与“合并”流程

1. 每个角色只有一条权威 ledger SHA 链；批次计划必须 pin 当前 head。
2. 每批计划必须覆盖权威 ledger 中所有未验收父日志：排进后续批次或明示
   deferred，不允许漏掉、重复调度或跨角色。
3. 一次只运行一个父日志。正常成功的每个父日志必须产生两个连续修订：
   `NOT_STARTED -> RUNNING -> ENGINEERING_ACCEPTED`。
4. 任一父日志失败、断线或状态不明即停整批，不自动重试。失败历史保留；
   retry 只能通过现有 ledger v2 的显式用户批准转换。
5. “合并”只表示验证新 head 是旧 head 的完整后代后快进。相同 head 可接受，
   任何分叉都拒绝，不自动拼接两条链。

这部分使用已保留的 `formal_full_batch_ledger_plan_v1.py`，不修改生产 ledger v2。

## 4. 首个 D0 历史工程提取导入

`prepare_first_d0_import_v1.py` 只做本地 JSON-only readiness：

- 固定首个 D0 的原请求、policy、summary/manifests/exclusions、监督器回执、stat/map
  报告和复审 086；
- 不打开 `.npy`，不运行 loader，不改原运行目录或 ledger；
- stdout/stderr/GNU time/退出码等非 JSON 只检查路径身份，实际内容重哈希与数组
  stat 必须留到另行批准的服务器 receipt-v2 动作；
- receipt-v2 回读并复审通过后，用户还须另行批准本地的两步 ledger 转换。

因此“准备就绪”不等于首个 D0 已导入或已能被全量消费。

## 5. 批次验收脚本

`validate_full_batch_acceptance_v1.py` 是本地、只读、fail-closed 验收器：

1. pin 并重验全量 plan tool/plan spec、ledger tool、receipt tool、pre/post ledger 和每个
   receipt；
2. 要求验收的批次恰好是 plan 的下一批，父日志列表与 receipt 列表完全相同；
3. 验证 post head 是 pre head 的后代，修订差恰好为每父日志两步；
4. 对每个父日志逐步比较 ledger entry，要求 attempt/request/policy/receipt 绑定一致，
   非本父日志 entry 在该步完全不变；
5. 只有全部通过才在新路径写本地验收 JSON。任何失败使 CLI 返回 `2`，不创建
   新验收报告；已存在的输出也不覆盖。

它不打开数组、不运行 loader、不计算科学量，不修改 ledger，也不自动授权下一批。
它是对已有每父日志 receipt/ledger 工程证据的批次级再验证，不替代 worker 内的
回执生成与单父日志验收。

## 6. 生产接入前仍需的决定和工作

- Claude 对本联合包的代码、旧账本/导入工具、测试与披露做跨模型复审并
  `PASS`。
- 用户决定是否采用 `12 MiB/max_records` 系数；PASS 本身不采用。
- 如采用，另起生产 driver/worker/supervisor/request 版本，绑定公式、系数和工具 SHA，
  并重跑完整包装链测试和跨模型代码复审。
- 首个 D0 导入需独立的服务器 metadata-only 动作、回读/复审与用户批准的
  ledger 转换。
- calib04 仍锁定；新公式经复审和用户明确决定后才可作为并入全量的前置条件。
- 首个真实 A 工程验收后要核对“该系数对 A 偏保守”的预期；不因此重新开放
  D0/V0 的当前本地准备顺序。
