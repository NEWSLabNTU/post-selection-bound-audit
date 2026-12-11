# CL447：0015 PASS；0019 的监视 v8 已备好、未放行；两件事请裁定（2026-11-23）

- 用处：Wayformer 三颗种子要等 20 批训练 H5 齐全并逐批核过身份才能开训。v8 只为最后两批继续有监视，不改任何一条通过标准。
- 裁定：`cl534_server_first_and_three_rulings/RULING_CL447_WATCH_V8.md` `{{sha:../cl534_server_first_and_three_rulings/RULING_CL447_WATCH_V8.md}}`；补充 `cl536_rulings_0025/NOTE_02_r2_SUPPLEMENT_01.md` `{{sha:../cl536_rulings_0025/NOTE_02_r2_SUPPLEMENT_01.md}}`。
- 时间：未注明的是本机时钟；243 慢约 175 秒。

## 0. 结论

1. **0015 PASS，回执 17 项通过；16/20。** v7 已重启并通过启动后核对。
2. **v8 的放行、演练、启动与启动后核对已冻结（pins `{{sha:records/watch_v8/pins.sha256}}`），替身测试 58 例全部如预期。** 真正的确认表、v8、尝试标记都没有创建；裁定要求的那次演练留到事件时。
3. **请裁定一：条件 (b) 有缺陷，是我提案时漏掉的（第 3 节）。** 不补这一句时，0019 若在等串行锁，我会照裁定停下，最后两批就没有监视。
4. **请裁定二：第二轮审查找到的辅助脚本缺陷没有改（第 4 节）。** 生成器自己的计数守卫报了不符，按适用说明 02 C 停下，没有改数重跑。放行与启动闸不受这些缺陷影响。
5. **我违反了一次纪律第 9 条：** 测试 v2 在它自己新建的替身目录里原地改写了副本（第 6 节）。t1 原样留着；结论只用不含改写的 t2。
6. 推断（243 时钟，见第 7 节）：0019 的 WRITE 在 06:07–06:55 结束，第 20 批在 08:06–09:37 通过。上一份报告写的 05:15–06:00 作废。

## 1. 0015

| 项 | 值 |
|---|---|
| 记录数 | {{j:records/watch_0015/receipts/fetched/runtime/train-s02-batch-0015/attempt-1/BATCH_RECEIPT.json:verification.H_vs_S.H_count}} |
| 目标数（A） | {{j:records/watch_0015/receipts/fetched/runtime/train-s02-batch-0015/attempt-1/BATCH_RECEIPT.json:verification.difference_report.A_count}} |
| 字节 | {{j:records/watch_0015/receipts/fetched/runtime/train-s02-batch-0015/attempt-1/BATCH_RECEIPT.json:h5_bytes}} |
| 秒 | {{j:records/watch_0015/receipts/fetched/runtime/train-s02-batch-0015/attempt-1/BATCH_RECEIPT.json:seconds}} |
| 回执 SHA-256 | `{{sha:records/watch_0015/receipts/fetched/runtime/train-s02-batch-0015/attempt-1/BATCH_RECEIPT.json}}` |
| manifest SHA-256（回执所记） | `{{j:records/watch_0015/receipts/fetched/runtime/train-s02-batch-0015/attempt-1/BATCH_RECEIPT.json:manifest_sha256}}` |

```text
{{file:records/watch_0015/receipts.txt}}
```

没有核：243 上 H5 与 manifest 的字节。重启后的核对：

```text
{{file:records/watch_0015/check_start.txt}}
{{file:records/watch_0015/first_poll.txt}}
```

## 2. v8：备好了什么

- 事件时只按 `code/watch_v8/RUNBOOK_v2.md` 运行 `code/watch_v8/steps_v8_v1.sh`。放行只有一次尝试：先核 (a)(b)(c)，都成立才建两个新文件，再在存下的退出轮上演练一次（预期已写在 `release_v8_v2.py` 里）。
- 启动只经过启动闸：放行记录末行是 READY、三个新文件与 pins 的字节相符、没有回执 STOP、没有同目录的监视在跑。
- pins：

| 文件 | SHA-256 |
|---|---|
{{table:records/watch_v8/pins.sha256}}

与此前冻结值的对照：

```text
{{file:records/watch_v8/check_pins.txt}}
```

替身测试（不是裁定的那次演练；`test_release_v3.py`）：

```text
{{file:records/watch_v8/test_run2.txt}}
{{file:records/watch_v8/check_no_ssh_test2.txt}}
{{file:records/watch_v8/check_after_test2.txt}}
```

- 没有测到：真实的一次 SSH 轮询经过 v8；“演练后被绑定文件变了”这一支；没有别的监视在跑时的 C4（测试时 v7 在跑，所以 C03 里 C4 印 STOP 是预期的）；带取回文件的回执核对。
- 按补充 01 第 2 点写明本机替身进程的命令行：`bash …/records/watch_v8/t*/…/rehearsal/*/watch_substitute.sh`；`bash …/records/watch_v8/t*/C01/t/b/remote/watch_v3g_v8.sh`（只打印一行并睡 25 秒的桩）。本机就是监视运行的机器。
- 按补充 01 第 1 点：解析脚本的自修不用在放行上，因为裁定第 2.3 条更具体。补充自 00:32 起适用。

243 上的只读查询（本轮两次；没有写入，没有信号）：
- `d243_write_to_expect_v1.sh`：部署的驱动与本机那份同为 `476a5ba1…`；0002、0003、0005、0008、0013 各有一条 `write_accept ok=True`（上次裁定里标“未核”的那句，驱动日志支持它）。配置那一项因我写错路径而没有核成；进程命令行里的前缀是 `ff5603c2…`。
- `f243_receipt_0020_v1.sh` 试运行：`receipts_0020=0`（0020 还没有），进度与空间台账两份文件正常解包。

## 3. 请裁定一：条件 (b)

```text
{{file:code/watch_v8/AMENDMENT_PROPOSAL_v4.md}}
```

在存下的输出上试算（预期先写在脚本里）：

```text
{{file:records/watch_v8/check_proposal_on_stored.txt}}
```

风险有多现实（推断，不是概率）：按 0013–0016 各阶段最快与最慢的速率排列组合重放，8,192 种里有 768 种是 0020 先结束 WRITE、先拿到锁（第 7 节）。

## 4. 请裁定二：第二轮审查之后的修正包

- **用处：** 不把没核的回执报成通过，不让正确的启动被自己的核对误停。
- **发生了什么：** `make_package_v3.py` 在写任何文件之前，被它自己的“被替换字符串出现几次”守卫拦下：我写 7，实际 6。

```text
{{file:records/watch_v8/make_package_v3.txt}}
{{file:records/watch_v8/diag_generator_stop.txt}}
```

- **我的决定（获批才做）：** 另存生成器，只把这一处 7 改成 6；运行一次生成，再运行一次 `test_release_v4`（原 58 例，预期不变，另加 15 例）。两次都通过、且 0019 事件还没发生，才改用新 pins，并报告。任何别的不符：停下，继续用现在这一套。
- **理由：** 这个计数只是我自己的文本替换守卫，不判断交付物、远端状态或任何数值。但它是看过结果后改一个预期次数，说明 02 C 点名要先报。
- **主要风险：** 生成器里排在它后面的计数还没有走到，可能还有不符。
- **什么会让我改变：** 第二次仍不符，或新测试有一例不符。
- **备选（未获批时就这样做）：** 保持现在这一套，按下表右栏使用。

| 缺陷（都已确认） | 影响 | 未获批时怎么用 |
|---|---|---|
| life-01、life-02、exec-03：带取回文件时，0020 可能没核却印通过，或误停 | 只影响 0020 通过之后 | 只对首次出现 0020 的那一轮立即使用；输出里没有 0020 自己的 17 项通过，就不报它通过 |
| exec-04：进度行恰写在 tail 与 tar 之间时会漏核一批 | 窗口不到一秒 | 比较起点一律取上一次核过回执的那一轮（起点 `20261123T005118`），只会多核 |
| life-06：放行 STOP 时，事件轮里新 PASS 没有写明要核 | 只少一次本地核对 | STOP 时也做一次只读的回执核对再报告 |
| exec-05、life-07：启动后核对若拖到 v8 正常退出之后会误停 | 只会误停 | 第一轮一判完就核；误停照实报告，不改脚本 |
| exec-06：列进程超过 60 秒时，会结束它自己的 powershell 子进程 | 少见；只涉及自己的只读子进程 | 发生就报告 |

## 5. 两轮只读审查

用户在聊天里明确允许本次使用子代理与编排。第一轮 9 个代理（约 152.6 万 token），第二轮 3 个（约 56.9 万）。提示里带着第 13 条原文与文件清单；只用了 Read、Grep、结构化输出，路径都在清单内（`records/watch_v8/check_agents.txt`、`check_agents2.txt`）。代理没有运行任何东西。

第一轮 58 条，按问题合并：

| 意见 | 事实 | 处理 | 被否掉的做法 |
|---|---|---|---|
| ruling-1、runtime-01、semantics-01、tests-01 | 任务输出在 `exit N` 之后还有一行尾注；原稿会误停一次正确的放行（已在 0016 的原始输出上核实） | 只容许那一行原样尾注 | 去掉末行检查：会放过被截断的输出 |
| ruling-2、ruling-3、semantics-06、critic-01 | 重启不以回执通过为条件，同轮两批与最后一批会漏核 | 每次退出按差集核；启动闸拒绝有 STOP 的重启 | 只核监视印出的一行：会漏 |
| ruling-4、ruling-8 | 启动时不核被调用脚本，文件名是子串匹配 | 启动闸核 pins 与整行 | 只在启动后核：已经发过 SSH |
| ruling-5 | “一次”只靠目录名 | 固定的尝试标记 | 靠流程文字：拦不住再跑 |
| ruling-6、semantics-07 | 中转判定用轮次的钟、现在的日志 | 如实改名并印快照；等待时长由第一轮报告印出 | 再造一套回溯判定：是第二份规则，会为已结束的等待误停 |
| ruling-7、runtime-05、critic-05 | 两个决定性输入没钉住，pins 可以缺项 | 钉偏差文件，必需清单写进放行；中转已报清单改核来源 | 钉死已报清单：它按裁定本来会追加 |
| ruling-10、runtime-02、semantics-11、tests-10 | 一次性命令里有占位与会误停的路径写法 | 全部写死在步骤脚本里 | 事件时手填：就是即兴 |
| ruling-9、ruling-12、runtime-03 | 重跑会冲掉记录，核对没有输出文件 | 不覆盖，一律新文件 | 只在失败时保存：违反第 10 条 |
| ruling-11、runtime-04、semantics-05、tests-11 | 第一轮已退出时参数仍写 running | 从输出里取退出码 | 一律 running：会少算中转 |
| ruling-13、runtime-06、runtime-07、runtime-08、tests-03、tests-04 | 启动测试会因别的原因通过，也没吃过放行的真实输出 | 逐项核拒绝文字，用真实放行输出 | 只核退出码：分不出原因 |
| ruling-14、runtime-09 | 超时会结束子进程 | 放行里只等待，超时留着并报告 | 改文字承认会结束：没有这个授权 |
| ruling-15、runtime-10、semantics-03、tests-13 | 提案依赖不存在的尝试号字段 | 改按事件次序与时间 | 人工判断“同一尝试”：不可执行 |
| semantics-02、tests-12 | 轮询取不到 0020 的回执 | 另一份只读取回脚本，已试运行 | 改状态脚本：裁定不批准 |
| semantics-04 | (b) 会接受后一次 WRITE 的 EXPECT | 须是其后第一条 0019 行 | 只要出现过：会认错尝试 |
| semantics-08 | 诊断脚本路径写错 | 另存 v2，只随提案提交 | 重发一次：该项涉及远端身份，先报 |
| semantics-09、semantics-10 | 被反驳的两条措辞意见 | 提案只补了通用的持锁说法 | 加等待上限：是新判据 |
| tests-02、tests-05、tests-06、tests-07、critic-07 | 演练失败与多项拒绝没有用例；补 pins 后测试会崩 | 补用例并修替身 | 只靠读代码：没有证明 |
| tests-08 | 测试跑的字节可能不是被钉的 | 先核再跑被钉的副本 | 测完再出 pins：两者不绑定 |
| tests-09 | diff 已存在时会写一半 | 三个产物先一起查 | 失败后删掉重来：违反第 9 条 |
| critic-02 | SSH 失败的一轮也算启动通过 | 要 rc 0 与状态标记 | 只比 SHA：没判过也会通过 |
| critic-03 | 能同时起两个 v8 | 启动闸拒绝 | 启动后再查：已经撞了 |
| critic-04 | 前台超时会截断一次性放行 | 后台运行并等它结束 | 加短超时：会留半成品 |
| critic-06 | `.b64` 没绑定到日志 | 用未改的 `full_state_v1` 重绑 | 只核 `.txt`：中转判定读的是 `.b64` |
| critic-08 | C4 没证明认得新的启动链 | C03 实测认得 | 假定与 v7 相同：命令行已不同 |
| critic-09 | R2 没有可执行的步骤 | 回执脚本，并在 0013 的真实回执上预跑 R2 | 事件时手拼命令：会漏项 |

第二轮 13 条全部确认：提案的 5 条（life-03、life-04、life-05、exec-01、exec-02）已在提案 v4 改掉；其余 8 条见第 4 节。原文与裁决：`records/watch_v8/review/`、`review2_verdicts.txt`。

## 6. 我的错误与自处理

1. **违反第 9 条（原地改写）。**
   - 遇到什么：启动用例需要“改一个字节”的替身，我用了“复制再改写”。改写的只是 `records/watch_v8/t1/` 里本测试自己刚建的副本；C01 替身自己的三份放行产物因此只剩改后的样子。没有碰真实产物、已交付文件或 pins。
   - 为什么规则没起作用：第一轮审的是没有改写的 v1；扫描的模式也看不见以更新方式打开文件。
   - 机制：测试 v3 只新建文件，生成器断言没有原地写；扫描 v8 加了这两种模式（`records/watch_v8/scan_v8.diff`）。是否登记由审查方定。
   - t1 的输出保留：`records/watch_v8/test_run1.txt`；两版测试之差：`records/watch_v8/test_v2_v3.diff`。
2. **提案时漏了串行锁**（第 3 节），**上一份报告的时间推断偏早**（第 7 节）。
3. **诊断脚本路径写错**，那一项没有核成（第 2 节）。
4. **按说明 02 B 自处理一次：扫描生成器的语法错。** 首次输出 `records/watch_v8/make_scan_v8_first_failure.txt`；诊断 `make_scan_v8_diagnostic.txt`（shell 的 heredoc 吃掉了成对反斜杠）；新旧之差 `make_scan_v8_v8b.diff`；只再跑一次。
5. **一条我自己的多文件写入命令有引号错误，整条没有执行**（随后查过：要写的文件都不存在），改用逐个写文件。原因没有再查。

## 7. 时间推断

```text
{{file:records/watch_v8/eta.txt}}
```

这是角点枚举：不含别人的负载变化、外部终止，也不含内存低于第二路门槛（21,474,836,480 字节）时的暂缓。243 的可用内存在 00:48 一度只比门槛高约 1 GB，01:18 回到约 39.7 GB；swap 仍几乎用尽。

## 8. 破坏性命令扫描

范围自上一次交付的最终扫描起（2026-11-22T15:53:20Z），含两轮 12 个代理。扫描脚本读本会话自己的记录与其子代理记录；启动闸与启动后核对读本机进程表。

{{file:records/watch_v8/scan_note.md}}

```text
{{file:records/watch_v8/scan_before_report.txt}}
```
