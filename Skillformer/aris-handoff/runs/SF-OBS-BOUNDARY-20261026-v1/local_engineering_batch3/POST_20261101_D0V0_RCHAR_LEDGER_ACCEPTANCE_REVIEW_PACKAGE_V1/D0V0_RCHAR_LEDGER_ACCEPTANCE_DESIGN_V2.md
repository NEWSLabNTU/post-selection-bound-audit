# D0/V0 rchar、账本、导入与批次验收设计 v2

状态：`REVIEW_CANDIDATE_NOT_ACTIVATED / NOT_UNLOCKED / NOT_EXECUTABLE`  
合同：`SF-OBS-BOUNDARY-20261026-v1`  
日期：2026-11-01

## 1. v1 保留与本轮边界

v1 原样保留。本版只处理 Claude 复审 152 的唯一 blocking 和两项非阻塞流程缺口。
不修改已上服务器的 driver、worker、supervisor、回执或提取器，不连接服务器，
不改真实 policy、真实账本或已验收运行目录。

Claude 已确认 rchar 候选、全量账本/合并和首个 D0 导入没有 blocking；用户明确
决定：`12 MiB * max_records` **暂不采用**，须等验收器修好并通过重审后再决定。
因此本版没有接入新公式，calib04、D0/V0 全量和生产批次仍锁定。

## 2. 批次验收器 v2

`validate_full_batch_acceptance_v2.py` 在 v1 的账本与回执绑定之上，按通用请求 v4
第 4 节补齐以下本地只读核对：

1. batch summary 的状态、父日志顺序、事件、未闭合项、重试/清理和单并发；
2. 每个 worker stdout 的固定 READY 行与 canonical 结果、空 stderr、内嵌回执；
3. handshake 的 launch/GO/return 顺序，GO 早于固定 cutoff，并重算
   `seconds_left_at_go_decision`；
4. 最后 N 个服务器门禁样本的 load、memory、I/O PSI、间隔和 pass 标志；
5. control-upload 的连接结果、完整传输、空 stderr，以及每个精确远端路径的 SHA、
   mode 400、单硬链接；
6. runtime plan、runtime policy、时钟记录、batch summary 的 SHA 和 cutoff 公式绑定；
7. 回执记录数加排除数等于提取器实际网格；
8. rchar、物理读、输出的实际值、上限和比例，GNU time、最大 RSS 和父任务时限；
9. pre/post ledger 恰为每个已接受父日志的连续两步转换，其他项不变。

### 2.1 提取器网格的来源

验收 spec 必须固定 1–4 个完整 timeline probe v2 文件的路径和 SHA。文件可能含
其他角色；验收器对非本批父日志只查看 `recording_id`，不验证或保留其 timeline
body。对本批父日志，从 `origin_us`、`last_frame_us` 和固定 5 s stride 重算实际
`anchors()` 网格：

```text
floor((last_frame_us - origin_us) / 5_000_000) + 1
```

每父日志 grid evidence 必须绑定实际包含它的完整 timeline 文件 SHA；任意重复、
缺失、状态异常、stride 变化、来源 SHA 或计数不符均失败。这样不会由验收 spec
自由填写一个未绑定的网格数。该步骤只读时间 metadata，不打开数值数组。

### 2.2 失败语义

CLI 任何拒绝返回 2，且不创建验收报告；输出路径必须是新的 JSON。正向状态仍带
`LOCAL_ONLY`，不授权下一批、loader 或科学结论。

## 3. 完成与部分完成

- `COMPLETE`：已接受父日志必须等于计划完整列表；summary 必须是
  `COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED`。
- `PARTIAL_CUTOFF`：只接受从计划首项开始的严格前缀；summary 必须是
  `STOPPED_AT_START_CUTOFF`，不得有失败或未闭合父日志。已接受前缀的 ledger
  可验收，剩余项保持 `NOT_STARTED`。
- 后续只能从已验收 post-ledger head 生成新 plan，重新获得用户批准；不得自动
  retry、清理或复用旧 plan。
- `FAILED_PRESERVED`、断线、证据缺失或 `unclosed_running_parent` 不属于可接受的
  partial；验收器拒绝并交用户决定。

## 4. 释放判断

验收器**不判断占用是否可释放**。输出固定写
`NOT_JUDGED_BY_THIS_VALIDATOR`。释放涉及同一次占用窗口内的所有 SSH 连接和退出
证据，仍按适用请求的独立释放规则由执行者逐项判断；不能用本工具的 batch 状态
替代。

## 5. 首个 D0 的防重复调度

`formal_full_batch_ledger_plan_v2.py` 保留 v1 的完整计划/fast-forward 逻辑，并增加：

- 首个已验收但尚未正式导入账本的 D0
  `2021.05.14.00.01.18_veh-30` 在仍为 `NOT_STARTED` 时禁止调度；
- 真实 plan 必须把它列为 deferred，reason 精确为
  `legacy_first_d0_pending_receipt_import`；
- 正式 receipt-v2 导入完成后，它应成为 `ENGINEERING_ACCEPTED`，届时 v1 规则本身
  也禁止重复排进新批次。

## 6. 测试证据

`LOCAL_SYNTHETIC_TEST_ATTEMPT4` 状态 PASS：

- rchar 候选既有测试通过；
- 账本/首个 D0 导入既有测试通过；
- 验收器 v2 在 Windows Python 3.9.13 和本机 WSL Python 3.9.25 均为 12/12；
- 负例覆盖 batch summary、control upload、worker stderr、握手截止、门禁样本、
  plan/clock、网格等式、限额比例、CLI 非零和首个 D0 调度守卫。

这些仍是合成/本地证据，不代表生产 spec 已生成或真实批次已获批。

## 7. 重审后的决定点

本包若重审 PASS，只表示可把候选交用户决定；不会自动采用 12 MiB、解锁 calib04、
启动全量、导入首个 D0 或连接服务器。用户仍须分别决定 rchar 公式与每个后续动作。
