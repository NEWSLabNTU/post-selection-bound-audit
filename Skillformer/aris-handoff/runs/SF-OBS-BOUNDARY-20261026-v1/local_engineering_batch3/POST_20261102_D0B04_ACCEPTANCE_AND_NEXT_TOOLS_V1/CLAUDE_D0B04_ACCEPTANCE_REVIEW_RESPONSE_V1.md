VERDICT: PASS

范围只限复审请求第 1、2 项：d0b04 验收器 v4 和 d0b04 已存证据。同包其他工具的结论见 `CLAUDE_CROSS_MODEL_REVIEW_RESPONSE_V1.md`，那份是 BLOCK，但它的 3 个 blocking 都不涉及本范围。

这个 PASS 只说明 d0b04 可以由用户决定是否登记 `record-result PASS`。它不是服务器授权，不授权下一批，也不是科学结论。

## Blocking：0

## 第 1 项：验收器 v4，成立

`validate_full_batch_acceptance_v4.py`（SHA `7e077fd3…d067`）相对 v3 只改了一处：计划工具的父日志列表，与 runtime 列表比较时不看顺序，但必须是无重复的精确集合相等。

我在 spec 副本上跑了真实 `validate` 全流程，不只是单测那个比较函数：

| 副本上的改动 | 结果 |
|---|---|
| 计划列表倒序 | 通过 |
| 计划列表缺一个 | 拒绝：`plan-tool and runtime parent sets differ` |
| 计划列表多一个 | 拒绝：同上 |
| 计划列表重复一个 | 拒绝：`plan-tool parent list contains a duplicate` |
| summary 的 accepted 顺序对调 | 拒绝：`batch summary identity or fail-closed fields differ` |
| summary 的 events 顺序对调 | 拒绝：`batch event order differs` |
| runtime jobs 顺序对调 | 拒绝：`accepted parents are not an exact planned prefix` |
| spec 的 receipt 行顺序对调 | 拒绝：同上 |

v3 的其他检查没有回退。pinned v3 拿到的 v2 就是 v4 加载的那个对象，`v2.validate_limits_and_receipt` 确实是 v3 带 rchar 公式的版本。依赖 v1、v2、v3 的 SHA 由 v4 固定。

有两点不是回退，但需要知道：

- `plan_tool`、`receipt_tool`、`ledger_tool` 的路径和 SHA 仍由 spec 给出，这是 v1 起已复审的行为。d0b04 的 spec 用的是 `formal_full_batch_ledger_plan_v3.py`、`formal_parent_receipt_v4.py` 和 `formal_extraction_ledger_v2.py`。
- v4 新增要求 plan spec 只含一个 batch。这比之前严格，属于 fail-closed。

## 第 2 项：d0b04 证据，成立

- **验收结果可复现。** 我重跑 v4，输出与 Codex 的 `D0B04_ACCEPTANCE_VALIDATION_V4_RESULT.json` 逐字节相同（SHA `b1c98a65…53db`）。
- **独立证据检查没有失败项。** 我用自己的脚本读已存证据，12/12 全部通过：READY 行、worker 结果和回执逐字节一致、worker stderr 为 0、状态和回执边界字段、rchar 公式、三项资源都低于上限、`worker_argv → worker_request → extraction_argv` 链和 CUDA token、records + exclusions = 网格。
- **合计。** 3,372 + 1,137 = 4,509，与固定 timeline 网格相符。物理读 4,836,839,424 B，rchar 24,387,974,865 B，输出 577,571,571 B。
- **账本。** revision 48，SHA `b1eb2287…6813`，链无断点。本角色 24 个 ENGINEERING_ACCEPTED，150 个 NOT_STARTED。
- **控制上传。** 36 条 `FINAL … mode=400 nlink=1`，stderr 为 0。
- **policy。** 真实 policy 仍是 `9d2dcd1f…5f2a`，没有打开的条目。d0b04 的 batch-extract 仍是 `PENDING_EVIDENCE_INTERPRETATION`，等待登记。
- **占用释放。** `RELEASE_RECORD.md` 写明按用户决定释放，时刻取首次可核验的本机时间，并写明不授权新动作。释放判断由用户作出，不由验收器作出。

## 要带到后面的事实（不影响 PASS）

- 第 6 个父日志（`2021.09.02.15.02.56_veh-40`）的门禁等了 451 秒，其间 load1 最高 157.90，I/O some/full 最高 37.88/23.97。工具一直等到两次连续合格才开始读数据，门槛没有放宽。这段高负载的来源不明。
- 该父日志排除比例 57%（179/312），是本批最高。各父日志的比例差别很大，原因还没查。这要在 K 和统计之前处理，本 PASS 不解释它。
- 数值数组没有打开，没有运行 loader，这只是工程验收。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，Claude 家族。作者是 Codex，属于 cross-family。

**会话不是 fresh。** 这批的构成、calib04 并入和这轮工具清单都是本会话提议的。

运行和读取范围见 BLOCK 那份回复的第 5 节。
