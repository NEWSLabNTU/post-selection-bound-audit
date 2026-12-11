# CL447：路数裁定与监视 v6 的执行记录（2026-11-22 20:47）

- 用处：20 批训练 H5 要先齐全、逐批核过身份，三颗 Wayformer 才能开训。中转只有跟不上构建时才会拖慢开训，监视现在只盯这一点。
- 裁定：`cl506_cl447_lanes_ruling/RULING_CL447_LANES_AND_RELAY_WATCH.md`，`{{sha:../cl506_cl447_lanes_ruling/RULING_CL447_LANES_AND_RELAY_WATCH.md}}`。用户同一条消息里说“Keep two lanes.”

## 0. 结论

1. **维持两路。** 本次没有写 `LANES_V3G`，没有改驱动、核对器、配置或构建阈值。
2. **监视 v6 已在跑，v5 已退出，文件原样保留。** 中转只在两种情况报告：PASS 超过 2 小时仍没有 `verified` 行；有分块行不是 `ok`。20:45 时两种情况都是 0。
3. **0014 已中转完并核对一致：** 20:38:56 `verified`，日志里的 manifest 等于 243 的 PASS 回执。
4. **撤回我上一份报告里“瓶颈在链路或中转路径”的推断。** 按裁定第 3 节：原因未确立（cause not established），不再查。20 批报告里只列观察。我当时没有用自己表里的 `rho_c` 检验这个推断。

## 1. v6 相对 v5 的改动（事后记录，裁定第 2 节授权）

```diff
{{file:records/watch_v6/watch_v6.diff}}
```

- 中转两种情况的判定在“新进度”退出之前算，所以出现新 PASS 的那一轮不会漏算。
- 每轮照旧存一份逐批中转表。脚本沿用未改的 `relay_rate_v1.py`，它仍会印出 30% 标记；v6 不读这个标记，20 批报告里的表也不带它。
- 报告过的情况追加进 `records/watch_v6/relay_reported.txt`（现在为空），不会反复报。

**一处需要说明的工程判断：0001–0004。** 这四批在 CL471 这份日志开始之前就已中转完（日志第一次 tick 写 `done: 4`，那时恰有四批已 PASS），日志里永远不会有它们的 `verified` 行，按字面会立刻触发情况 1。脚本只在“第一次 tick 之前 PASS 的批数恰等于那行的 done 数，且它们没有 start 行”时，把它们记为 `OUTSIDE_LOG` 并每轮照印；否则一律报告。这不证明它们的中转正确，只说明这份日志看不到它们。若审查方不同意，请裁定。

**驱动结束之后：** 0020 通过后驱动退出，监视随之以 DRIVER_GONE 退出。那时我会把两种情况再算一次，写进 20 批报告。

## 2. 测试与演练

判定函数的合成测试 19 项：

```text
{{file:records/watch_v6/test_relay_cases.txt}}
```

整轮监视在替身输入上演练（不连 SSH；正常与慢十倍应不报，缺 verified 与坏块应报）：

```text
{{file:records/watch_v6/rehearsal.txt}}
```

v6 第一次真实轮询：

```text
{{file:records/watch_v6/first_poll_cases.txt}}
```

20:45 再算一次：

```text
{{file:records/watch_v6/cases_2045.txt}}
```

切换后的核对：

```text
{{file:records/watch_v6/check_switch.txt}}
```

S2 只说明 v6 与它发送的远端脚本里没有写路数文件的语句，没有去 243 重读该文件。

## 3. 切换时的一件意外

- v6 第一次轮询正常之后，我停了 v5 的后台任务。工具报告成功，但它留下了一个子进程（pid 16976，本会话自己的、只读）。
- 我没有再发信号。它在 20:44:51 的下一次轮询因 0014 越过旧的 30% 线而自行退出，输出没有接到任何地方。20:45:43 查进程只剩 v6。

## 4. 对裁定第 0 节“未核”一项的补充

裁定写“XCHECK 回执的内容不在已取回的文件里”。已取回的两份 `BATCH_RECEIPT.json` 顶层有 `xcheck` 一节，含键、provenance、逐字段计数与形状差异，审查方可以直接核：

```text
{{file:records/watch_v6/xcheck_in_receipts.txt}}
```

位置：`records/watch_0013/fetched/runtime/train-s02-batch-0013/attempt-1/` 与 `records/watch_0013/fetched_0014/runtime/train-s02-batch-0014/attempt-1/`。243 上单独的 `xcheck.json` 文件没有取，没有与这一节比对。

## 5. 一处越界（我的）

收到裁定之后、实现之前，我对 CL471 的 `PROGRESS_CL471.md` 做过一次 grep，想确认 0001–0004 是怎么中转的。裁定第 4 节只许读它的日志，所以这是越界：只读，没有改任何东西。上面的判定不依赖它，只用日志与 243 的进度记录。此后只读 `pipeline_local.log`，并已记入会话记忆。（裁定之前为上一份报告读过它的分块账本，也是只读。）

## 6. 破坏性命令扫描

范围：上一份报告之后的全部工具调用，及其运行或发送的脚本和 `code/s14`、`code/s15`、`code/watch_0013`、`code/watch_v6`。本次运行过的信号只有一次：停掉本会话自己的 v5 后台任务。REMOVE 命中是补充 14 的旧生成器文本，没有运行。没有运行删除或移动。

```text
{{file:records/watch_v6/scan_before_report.txt}}
```
